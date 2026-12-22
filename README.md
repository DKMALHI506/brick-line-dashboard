# Did the brick line really get better?

One Power BI page comparing a brick production line before (22 Sep to 18 Dec 2025, 62 working days) and after (30 Jan to 3 Apr 2026, 43 working days) a Lean Six Sigma improvement.

## What I found

| Daily average | Before | After |
|---|---|---|
| Good pieces | 31,071 | 30,225 |
| Unplanned stop minutes | 99.7 | 95.3 |
| Defect rate (pooled) | 1.50% | 3.18% |
| OEE, as the software exported it | 59.1% | 64.3% |
| OEE, planned time counted one way | 62.7% | 64.6% |

The exported figures suggest a gain of about 5 points. Counting planned time the same way on every day leaves about 2. Unplanned stops fell a little, but the defect rate roughly doubled and daily good output did not rise. I would not call this a clear improvement without knowing why rejects went up.

The defect jump is not just a few bad days: the median daily rate also rose, from 1.1% to 1.9%.

Stops at the extruder press went from 45.5 to 55.0 minutes a day, while cutter stops fell from 12.0 to 4.0. These exclude stops marked as not included in OEE.

## Why the OEE correction matters
On 13 days in October the system had a second shift scheduled that was not worked, and some cleanings were left out of planned time. The dataset authors document both. I use planned time = run time + unplanned stops + planned stops included in OEE.

## Limits
- The product mix differs between days and periods, and piece counts for different brick sizes are not equivalent.
- This is a before and after comparison. It cannot show that the changes caused any difference.
- Stop reason codes changed between periods, so I compare by location.
- A location dropping to almost zero may also reflect how operators logged it.

## Open it
1. Install Power BI Desktop (Windows). If it does not open the project, turn on the Power BI Project (.pbip) and PBIR preview options.
2. Open `BrickLine.pbip`.
3. Transform data > Edit parameters > set `DataFolder` to the full path of the `data` folder.
4. Click Refresh.

`prepare_data.py` rebuilds `data/` from the original files placed in `raw/` (needs Python and pandas).

## Data and credit
Ntoas, P. and Kyprianou, A., University of Cyprus, [OEE and downtime datasets, heavy clay production line](https://doi.org/10.5281/zenodo.24553268), CC BY 4.0. I did not collect this data. Changes: empty rows and columns removed, column names standardised, two location labels and Greek look-alike letters in product codes converted, OEE recalculated. Operator comments are left out.
