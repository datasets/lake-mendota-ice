Lake Mendota in Madison, Wisconsin, now stays frozen about 76 days a winter, down from 114 in the second half of the 1800s. Over the last 20 winters it froze around 1 January and thawed around 25 March; in 1855-1899 it froze around 16 December and thawed around 9 April. This dataset has the freeze-over date, thaw date and days of ice cover for every winter since 1852-53, one of the longest lake-ice records in North America, from the Wisconsin State Climatology Office.

## What stands out

- **About 40 fewer days of ice.** Winters averaged 114 days of ice in 1855-1899, 102 in 1900-1949, 99 in 1950-1999 and 82 since 2000; the last ten winters averaged 76.
- **Shortest winters are recent.** The four shortest are 2001-02 (21 days), 2023-24 (44), 1997-98 (47) and 1999-2000 (53). The longest was 1880-81, at 161 days.
- **Later freeze, earlier thaw.** The freeze has moved about two weeks later and the thaw about two weeks earlier since the 1800s.

## Data

- `data/lake-mendota-ice-winters.csv`: one row per winter since 1852-53: first freeze-over date, final thaw date, days of ice cover, number of freeze-over periods, and the 10-winter average.
- `data/lake-mendota-ice-periods.csv`: one row per freeze-over period; eight winters froze, thawed and froze again.

## Caveats

- **Days of ice are as the Climatology Office gives them,** summed over all freeze-over periods. In 1998-99 the given 82 days is one more than the dates imply; it is kept as published.
- **1852-53 to 1854-55 are incomplete** (a freeze or thaw date missing), so they have no day count.

## Source and licence

Wisconsin State Climatology Office (University of Wisconsin-Madison), [History of Ice Freezing and Thawing on Lake Mendota](https://climatology.nelson.wisc.edu/first-order-station-climate-data/madison-climate/lake-ice/history-of-ice-freezing-and-thawing-on-lake-mendota/), retrieved 19 December 2026 and archived in `archive/`.

The page states no licence (the site carries a University of Wisconsin copyright notice). Freeze and thaw dates are facts, not copyrightable in the US, so the table is shared as public domain; credit the Wisconsin State Climatology Office.

Changes made here: dates converted to ISO format with the right year, winters with two freeze-overs combined into one row (first freeze, last thaw), and the 10-winter average computed.

## Upkeep

Living: updated weekly. A GitHub Actions workflow re-downloads the Climatology Office's page every Monday, rebuilds `data/`, checks it with the DataPressr data gate and commits any change. During a winter the current row may have a freeze date and no thaw date yet.
