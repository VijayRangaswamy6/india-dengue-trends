"""Audit coverage before comparing reported counts across years."""
from pathlib import Path
import sys
import pandas as pd

SOURCE = 'MOH-IND-20152022-Y01-00'
HERE = Path(__file__).parent


def prepare(path):
    raw = pd.read_csv(path, encoding='latin1', low_memory=False)
    frame = raw.loc[(raw.UUID == SOURCE) & (raw.adm_0_name == 'India') &
                    (raw.case_definition_standardised == 'Total')].copy()
    start = pd.to_datetime(frame.calendar_start_date, format='%d-%m-%Y')
    end = pd.to_datetime(frame.calendar_end_date, format='%d-%m-%Y')
    assert start.dt.is_year_start.all() and end.dt.is_year_end.all()
    assert start.dt.year.equals(end.dt.year)
    assert frame.adm_1_name.notna().all() and frame.dengue_total.ge(0).all()
    return frame.assign(year=start.dt.year).pivot(
        index='adm_1_name', columns='year', values='dengue_total'
    ).astype('Int64').sort_index().rename_axis('region')


def compare(panel):
    assert list(panel.columns) == list(range(2015, 2022))
    assert panel.index.is_unique and panel.shape == (36, 7)
    assert panel.count().sum() == 250
    balanced = panel.dropna()
    summary = pd.DataFrame({
        'reporting_regions': panel.count(),
        'reported_cases': panel.sum(),
        'complete_regions': len(balanced),
        'complete_series_cases': balanced.sum(),
        'top_five_share': panel.apply(lambda col: col.nlargest(5).sum() / col.sum())
    })
    summary['complete_series_change_pct'] = summary.complete_series_cases.pct_change() * 100
    return summary


if __name__ == '__main__':
    if len(sys.argv) > 1:
        panel = prepare(sys.argv[1])
        panel.to_csv(HERE / 'regions.csv')
    else:
        panel = pd.read_csv(HERE / 'regions.csv', index_col='region').astype('Int64')
        panel.columns = panel.columns.astype(int)
        panel.columns.name = 'year'
    result = compare(panel)
    result.to_csv(HERE / 'results.csv', float_format='%.6f')
    print(result.to_string())
    print(panel[panel.isna().any(axis=1)])
