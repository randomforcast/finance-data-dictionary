"""Hou-Xue-Zhang q-factors and q5 (global-q.org), monthly.

Source : https://global-q.org/factors.html
File   : q5_factors_monthly_<YEAR>.csv. The year in the name changes with each annual
         release, so the script reads the current link from factors.html.
Units  : PERCENT per month. R_F = 1-month T-bill, R_MKT = market excess return,
         R_ME size, R_IA investment, R_ROE profitability, R_EG expected growth.
Keys   : date (month-end); merge on month.
Terms  : free for research; cite Hou, Xue & Zhang (2015 RFS) and Hou, Mo, Xue & Zhang (2021 RF).
Needs  : pip install pandas requests
"""
import io
import re

import pandas as pd
import requests

PAGE = "https://global-q.org/factors.html"
UA = {"User-Agent": "Mozilla/5.0"}


def load_q5(freq="monthly"):
    html = requests.get(PAGE, timeout=60, headers=UA).text
    m = re.search(r'href="([^"]*q5_factors_%s_\d{4}\.csv)"' % freq, html)
    if not m:
        raise RuntimeError("q5 %s link not found on %s; the page layout changed" % (freq, PAGE))
    url = requests.compat.urljoin(PAGE, m.group(1))
    df = pd.read_csv(io.StringIO(requests.get(url, timeout=60, headers=UA).text))
    df["date"] = pd.to_datetime(dict(year=df.year, month=df.month, day=1)) + pd.offsets.MonthEnd(0)
    return df.drop(columns=["year", "month"]).set_index("date")


if __name__ == "__main__":
    df = load_q5()
    print(df.tail())
    print(df.index.min(), df.index.max(), df.shape)
