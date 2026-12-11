"""Economic Policy Uncertainty indexes (policyuncertainty.com): US and mainland China, monthly; US daily.

Source : https://www.policyuncertainty.com/
Files  : media/US_Policy_Uncertainty_Data.xlsx  (sheet "Main News Index": Year, Month,
         News_Based_Policy_Uncert_Index, newest first; "Legacy Three Component EPU")
         media/China_Mainland_Paper_EPU.xlsx  (Davis, Liu & Sheng: sheets "EPU 1949-1978",
         "EPU 1979-1999", "EPU 2000 onwards", "TPU 2000 onwards"; columns year, month, EPU/TPU)
         media/All_Daily_Policy_Data.csv  (US daily news index: day, month, year, daily_policy_index)
Units  : index, normalised to mean 100 over a base period (see each paper). Not a percentage.
Keys   : date (month-end; daily file: calendar day).
Terms  : free with attribution; cite Baker, Bloom & Davis (2016 QJE) and, for China,
         Davis, Liu & Sheng (2019). Recent months are revised as more newspapers are indexed.
Needs  : pip install pandas requests openpyxl
"""
import io

import pandas as pd
import requests

BASE = "https://www.policyuncertainty.com/media/"
UA = {"User-Agent": "Mozilla/5.0"}


def _xlsx(name):
    r = requests.get(BASE + name, timeout=60, headers=UA)
    r.raise_for_status()
    return pd.ExcelFile(io.BytesIO(r.content))


def _monthly(df, y, m):
    df = df[pd.to_numeric(df[y], errors="coerce").notna()].copy()  # drops the "Source: ..." footer
    df["date"] = pd.to_datetime(dict(year=df[y].astype(int), month=df[m].astype(int), day=1)) + pd.offsets.MonthEnd(0)
    return df.drop(columns=[y, m]).set_index("date").sort_index()


def load_us_epu():
    x = _xlsx("US_Policy_Uncertainty_Data.xlsx")
    return _monthly(pd.read_excel(x, "Main News Index"), "Year", "Month")


def load_china_epu():
    x = _xlsx("China_Mainland_Paper_EPU.xlsx")
    parts = [pd.read_excel(x, s, usecols="A:C") for s in x.sheet_names if s.startswith("EPU")]
    return _monthly(pd.concat(parts, ignore_index=True), "year", "month")


def load_us_daily():
    df = pd.read_csv(io.StringIO(requests.get(BASE + "All_Daily_Policy_Data.csv", timeout=60, headers=UA).text))
    df["date"] = pd.to_datetime(df[["year", "month", "day"]])
    return df.set_index("date")["daily_policy_index"]


if __name__ == "__main__":
    print(load_us_epu().tail(3))
    print(load_china_epu().tail(3))
    print(load_us_daily().tail(3))
