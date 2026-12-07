# NHS Gynaecology Waiting Times: A Four-Trust Comparison (Apr–Sep 2026)

A personal data project exploring how Gynaecology waiting lists and 18-week performance changed across four English NHS trusts over six months, using published NHS England data and SQL.

> **Status:** Version 1. A Power BI dashboard is planned as the next step.
> **Disclaimer:** Personal project using public, aggregate NHS England data only. It is not connected to, and does not represent the views of, any employer or NHS organisation.

![Gynaecology waiting times chart](gynae_waiting_times_chart.png)

## Question

How did the Gynaecology waiting list and the percentage of patients waiting 18 weeks or less change between April and September 2026 at four trusts?

## Data

- **Source:** [NHS England, Referral to Treatment (RTT) waiting times](https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2026-27/), monthly "Incomplete Provider" files
- **Period:** April to September 2026 (six monthly files)
- **Measure:** Incomplete pathways, meaning patients still waiting to start treatment at month end
- **Specialty:** Gynaecology (treatment function code `C_502`)
- **Trusts compared:**
  - University Hospitals Coventry and Warwickshire (RKB)
  - University Hospitals of Leicester (RWE)
  - Sandwell and West Birmingham Hospitals (RXK)
  - Manchester University NHS Foundation Trust (R0A)

Only published aggregate data is used. No patient-level or internal data is included.

## Method

1. Downloaded the six monthly provider-level Excel files from NHS England.
2. Used Python (pandas) to read each file, find the header row, standardise column names, convert placeholder dashes to blanks, and load everything into one SQLite table (`rtt`, 21,072 rows).
3. Used SQL to filter to Gynaecology and the four trusts, and to compare April with September.
4. Built the chart from the query output.

## Results

| Trust | Waiting list, Apr → Sep | Change | % within 18 weeks, Apr → Sep | Change |
|---|---|---|---|---|
| Manchester (R0A) | 18,391 → 18,695 | +1.7% | 53.7 → 56.0 | +2.3 pts |
| UHCW (RKB) | 6,808 → 5,753 | −15.5% | 51.8 → 49.7 | −2.1 pts |
| Leicester (RWE) | 9,217 → 9,899 | +7.4% | 58.2 → 60.3 | +2.1 pts |
| Sandwell & W. Birmingham (RXK) | 5,069 → 5,224 | +3.1% | 59.6 → 58.1 | −1.5 pts |

**What the data shows:** the four trusts moved in different directions. Two improved on 18-week performance while their waiting lists grew slightly, and two saw performance fall. One trust's waiting list shrank by about 15% over the period, with 18-week performance recovering in the final two months.

## Limitations

- **Descriptive only.** The data shows what changed, not why. It cannot explain causes.
- **Short window.** Six months is not enough to call a long-term trend.
- **One specialty, four trusts.** Results should not be generalised to other specialties or trusts.
- **Missing submissions.** Some trusts did not submit data in some months, so national comparisons need care. All four trusts here have data for all six months.
- **Aggregate data.** Percentages are calculated from published totals, and trusts differ in size and case mix.
- **Total rows.** Each trust has a "Total" row (`C_999`) in the source files. It is excluded when comparing specialties, to avoid double counting.

## Files

| File | Purpose |
|---|---|
| `load_data.py` | Reads the monthly Excel files and loads them into SQLite |
| `queries.sql` | The SQL queries used in the analysis |
| `gynae_trend.csv` | Query output used to build the chart |
| `gynae_waiting_times_chart.png` | The chart above |

## How to reproduce

1. Download the six "Incomplete Provider" Excel files (Apr26 to Sep26) from the NHS England link above and put them in one folder with `load_data.py`.
2. Install the libraries: `pip install pandas openpyxl`
3. Run `python load_data.py` to create `nhs_rtt.db`.
4. Run the queries in `queries.sql` using any SQLite tool, such as DB Browser for SQLite.

## Next steps

- Build a Power BI dashboard on the same data
- Add more specialties and trusts
- Extend the time series and add the 52-week-plus waiters
- Compare against England-level performance

## Tools

Python (pandas), SQLite, SQL, DB Browser for SQLite
