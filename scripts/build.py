#!/usr/bin/env python3
"""US diesel prices at the pump, every week since 1994, by region, from the US Energy Information Administration.

pip install xlrd==2.0.1
python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, sys, time, urllib.request
from pathlib import Path
import xlrd
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://www.eia.gov/petroleum/gasdiesel/xls/psw18vwall.xls'
RAW = ROOT / 'archive' / 'psw18vwall.xls.gz'
# column: (EIA area code, words the heading must have, first week)
AREAS = {
    'united_states': ('NUS', 'Weekly U.S. No 2 Diesel', '1994-03-21'), 'east_coast': ('R10', 'Weekly East Coast No 2 Diesel', '1994-03-21'),
    'new_england': ('R1X', 'Weekly New England (PADD 1A) No 2 Diesel', '1997-05-26'), 'central_atlantic': ('R1Y', 'Weekly Central Atlantic (PADD 1B) No 2 Diesel', '1997-05-26'),
    'lower_atlantic': ('R1Z', 'Weekly Lower Atlantic (PADD 1C) No 2 Diesel', '1997-05-26'), 'midwest': ('R20', 'Weekly Midwest No 2 Diesel', '1994-03-21'),
    'gulf_coast': ('R30', 'Weekly Gulf Coast No 2 Diesel', '1994-03-21'), 'rocky_mountain': ('R40', 'Weekly Rocky Mountain No 2 Diesel', '1994-03-21'),
    'west_coast': ('R50', 'Weekly West Coast No 2 Diesel', '1994-03-21'), 'california': ('SCA', 'Weekly California No 2 Diesel', '1995-07-03'),
    'west_coast_without_california': ('R5XCA', 'Weekly West Coast (PADD 5) Except California No 2 Diesel', '2011-12-12'),
}
live = '--offline' not in sys.argv
if live:
    req = urllib.request.Request(URL, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: raw = urllib.request.urlopen(req, timeout=180).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(10 * (i + 1))
    RAW.write_bytes(gzip.compress(raw, 9, mtime=0))
book = xlrd.open_workbook(file_contents=gzip.decompress(RAW.read_bytes()))
sheet = next(s for s in book.sheets() if s.name != 'Contents' and s.ncols > 9 and str(s.cell_value(2, 1)).startswith('Weekly') and s.cell_value(1, 1) == 'EMD_EPD2D_PTE_NUS_DPG')
col = {sheet.cell_value(1, c): c for c in range(1, sheet.ncols)}
day = datetime.date.fromisoformat
rows = []
for r in range(3, sheet.nrows):
    if sheet.cell_type(r, 0) not in (xlrd.XL_CELL_NUMBER, xlrd.XL_CELL_DATE): continue
    d = xlrd.xldate_as_datetime(sheet.cell_value(r, 0), book.datemode).date().isoformat(); row = {'week': d}
    for a, (code, words, first) in AREAS.items():
        c = col[f'EMD_EPD2D_PTE_{code}_DPG']; head = sheet.cell_value(2, c)
        assert head.startswith(words) and 'Retail Prices' in head and '(Dollars per Gallon)' in head, ('heading or unit changed', head)
        has = sheet.cell_type(r, c) == xlrd.XL_CELL_NUMBER
        assert has == (d >= first), ('blank or unexpected price', d, a)
        row[a] = f'{sheet.cell_value(r, c):.3f}' if has else ''
        assert not has or .5 < float(row[a]) < 15, ('implausible', d, a, row[a])
    rows.append(row)
weeks = [r['week'] for r in rows]
assert len(rows) >= 1710 and weeks[0] == '1994-03-21' and all((day(b) - day(a)).days == 7 for a, b in zip(weeks, weeks[1:])), ('short file or a week missing', len(rows))
if live: assert (datetime.date.today() - day(weeks[-1])).days <= 16, ('source has stopped', weeks[-1])
f = ROOT / 'data' / 'weekly.csv'
old = {r['week']: r for r in csv.DictReader(open(f))} if f.exists() else {}
assert not set(old) - set(weeks) and sum(old[r['week']] != r for r in rows if r['week'] in old) <= 4, 'published weeks gone or rewritten'
for r in rows:
    o = old.get(r['week'])
    if o: assert all(o[c] == r[c] or abs(float(r[c]) / float(o[c]) - 1) < .05 for c in AREAS), ('published price changed a lot', r['week'])
for a, b in zip(rows, rows[1:]):
    if old and old.get(b['week']) != b:
        for c in AREAS: assert not a[c] or .75 < float(b[c]) / float(a[c]) < 1.35, ('jump', b['week'], c, a[c], b[c])
with open(f, 'w', newline='') as h:
    w = csv.DictWriter(h, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), 'weeks to', weeks[-1], rows[-1])
