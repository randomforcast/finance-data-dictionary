"""FRED (St. Louis Fed): download any set of series as one tidy table, no API key.

Source : https://fred.stlouisfed.org/  (CSV endpoint behind each graph's "Download" button)
Units  : as published for each series (e.g. DGS10, BAA10Y in percent; UNRATE in percent;
         CPIAUCSL an index). Check the series page for units and seasonal adjustment.
Keys   : date. Mixed frequencies are aligned on the observation date; monthly series fall on
         the 1st of the month. Missing values come back as NaN.
Vintage: FRED shows the latest revised values. For real-time (as-first-published) data use ALFRED.
Terms  : public-domain series are free; some series carry third-party copyright (noted on the
         series page). Cite FRED and the original source.
Needs  : pip install pandas requests
"""
import io

import pandas as pd
import requests


def load_fred(series, start=None):
    url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=" + ",".join(series)
    r = requests.get(url, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    df = pd.read_csv(io.StringIO(r.text), na_values=["."])
    df = df.rename(columns={df.columns[0]: "date"})  # "observation_date" (older files: "DATE")
    df["date"] = pd.to_datetime(df["date"])
    df = df.set_index("date").apply(pd.to_numeric, errors="coerce")
    return df.loc[start:] if start else df


if __name__ == "__main__":
    df = load_fred(["BAA10Y", "DGS10", "UNRATE", "CPIAUCSL"], start="2000-01-01")
    print(df.dropna(how="all").tail())
    # Monthly average of the daily series:
    print(df[["BAA10Y", "DGS10"]].resample("ME").mean().tail(3))
