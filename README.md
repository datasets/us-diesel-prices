On 21 September 2026 diesel cost $6.53 a gallon at the average US pump, the most since the government began this survey in 1994. In California it was $8.25. After inflation, 2008 and June 2022 were dearer. This dataset has the price every week since then, for the country and ten regions, from the US Energy Information Administration (EIA).

## What stands out

- **Diesel nearly doubled in 2026.** It went from $3.48 a gallon on 5 January to $6.53 on 21 September, and was back to $4.79 by 21 December.
- **The biggest jump came in one week.** Between 2 and 9 March the average rose by 96 cents, a quarter.
- **Every region set a record in autumn 2026**: the Rocky Mountains on 26 October, all the others on 21 September. The peaks of earlier years were in May and June 2022.
- **After inflation it was no record.** In November 2026 money, 14 July 2008 comes to $7.28 and 20 June 2022 to $6.59, against $6.51 for the peak of 2026, by the [consumer price index](https://datahub.io/core/cpi-us).
- **Diesel pulled away from gasoline.** On 2 November 2026 it cost $2.14 a gallon more than [regular gasoline](https://datahub.io/core/us-gasoline-prices), the widest gap since 1994. In May 2007 it was 42 cents cheaper.

## Data

- `data/weekly.csv`: one row per week, with the average price for the United States and each region, in dollars a gallon.

## Caveats

- **Prices include taxes**, which differ by state. That is part of why California is dearer.
- **They come from a survey** of filling stations and truck stops, taken on Mondays: cash, self-serve prices on the mainland, without Alaska and Hawaii. Small differences between weeks or regions can be chance.
- **New sample in June 2022.** From 13 June 2022 the EIA surveys a new set of stations and says that week is not directly comparable with the one before. On 6 June 2022 the new set put the average 5 cents lower.
- **Regions overlap.** New England, the Central Atlantic and the Lower Atlantic are parts of the East Coast, and California is part of the West Coast. Don't average the columns.
- **Series start at different times**: most in March 1994, California in July 1995, parts of the East Coast in May 1997, and the West Coast without California in December 2011.
- **The fuel changed.** Road diesel moved to a much cleaner, ultra-low sulfur type from 2006. The figures cover all types on sale at the time.

## Source and licence

US Energy Information Administration, [Gasoline and Diesel Fuel Update](https://www.eia.gov/petroleum/gasdiesel/), retrieved 26 December 2026. US government work, in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We picked out the weekly series and gave the columns clear names.

## Upkeep

Updated weekly: the EIA publishes on Tuesday, or on Wednesday after a holiday, and a job fetches and checks the new prices. Figures quoted here and in the chart text are as of 21 December 2026.
