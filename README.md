# How much does reporting coverage change the dengue trend?

**Vijay Rangaswamy · India · 2015–2021 · 250 regional reports**

Reported cases fell **46.3%** from 2017 to 2018 when summing every available region. Comparing the same 35 regions in both years gives a smaller decline of **32.8%**. West Bengal contributed 37,746 reported cases in 2017 and had no entry in 2018 or 2019.

Download [dashboard.html](dashboard.html) and open it locally. Compare both coverage definitions, then select West Bengal to see the gap. Choose Karnataka for an uninterrupted series.

| Year | Reporting regions | Available total | Same 35 regions |
|---|---:|---:|---:|
| 2015 | 36 | 99,913 | 91,397 |
| 2016 | 36 | 129,166 | 106,301 |
| 2017 | 36 | 188,401 | 150,655 |
| 2018 | 35 | 101,192 | 101,192 |
| 2019 | 35 | 157,315 | 157,315 |
| 2020 | 36 | 44,585 | 39,419 |
| 2021 | 36 | 193,245 | 184,981 |

## Method

The input contains six source identifiers for India. Combining overlapping national and regional records can double-count cases. The analysis selects one reporting series, `MOH-IND-20152022-Y01-00`, keeps annual records with the standardised definition `Total`, and verifies one observation per region and year. The selected extract ends in 2021 despite the source identifier.

The complete series excludes West Bengal throughout. Both series still show a fall in 2020 and a rebound in 2021. The data cannot separate shifts in reporting from changes in illness. Counts also depend on population size. Seven observations per complete region provide little support for long-range forecasting.

## Reproduce

From the repository root in a Python 3.13 virtual environment, run

```sh
python -m pip install -r requirements.txt
python analysis.py
```

[analysis.py](analysis.py) reads [regions.csv](regions.csv) and rebuilds [results.csv](results.csv), including the five largest reporters' combined share each year. Blank cells represent missing reports. The dashboard is an offline snapshot.

To rebuild the regional table from a matching source extract, run `python analysis.py /path/to/diseasedata.csv`. The import expects day-month-year dates. Coverage assertions flag changes between releases.

## Data credit

[OpenDengue](https://opendengue.org/) contributors, [dataset and releases](https://figshare.com/articles/dataset/24259573), [methodology](https://pmc.ncbi.nlm.nih.gov/articles/PMC10940302/). The table is an India-only subset reshaped to annual columns under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original local extract did not identify its release version.
