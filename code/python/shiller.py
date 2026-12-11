"""Robert Shiller's US stock market data (Irrational Exuberance): S&P price, dividends, earnings, CPI, CAPE, since 1871.

Source : https://shillerdata.com/  (moved from econ.yale.edu/~shiller/data.htm)
File   : ie_data.xls, sheet "Data". The download link (a GoDaddy CDN address with a version tag)
         changes when the file is updated, so the script reads the current link from the page.
Units  : P = S&P Composite price (monthly average of daily closes); D, E = 12-month dividends and
         earnings per share (interpolated before 1926); CPI index; GS10 = 10-year Treasury yield in
         PERCENT; CAPE = real price / 10-year average real earnings. "Real" series are in today's dollars,
         so ALL real values change every month when the CPI base moves.
Keys   : date (month-end). The sheet stores months as 1871.01 ... 1871.1 (October!) ... 1871.12;
         the script converts them correctly.
Terms  : free; cite Shiller (2015) Irrational Exuberance, 3rd ed. Recent months are preliminary.
Needs  : pip install pandas requests xlrd
"""
import io
import re

import pandas as pd
import requests

PAGE = "https://shillerdata.com/"
UA = {"User-Agent": "Mozilla/5.0"}


def load_shiller():
    html = requests.get(PAGE, timeout=60, headers=UA).text
    m = re.search(r'(?:https:)?//img1\.wsimg\.com/[^"\' ]*?ie_data\.xls[^"\' ]*', html)
    if not m:
        raise RuntimeError("ie_data.xls link not found on %s; the page layout changed" % PAGE)
    url = m.group(0) if m.group(0).startswith("http") else "https:" + m.group(0)
    raw = pd.read_excel(io.BytesIO(requests.get(url, timeout=120, headers=UA).content),
                        sheet_name="Data", header=None)
    hdr = raw.index[raw.iloc[:, 0].astype(str).str.strip() == "Date"][0]
    names = [str(c).strip().replace("\n", " ") for c in raw.iloc[hdr]]
    df = raw.iloc[hdr + 1:].copy()
    df.columns = [n if n != "nan" else "col%d" % i for i, n in enumerate(names)]
    df = df[pd.to_numeric(df["Date"], errors="coerce").notna()]
    x = df["Date"].astype(float)
    year = x.astype(int)
    month = ((x - year) * 100).round().astype(int)          # 1871.1 -> 10, 1871.01 -> 1
    df["date"] = pd.to_datetime(dict(year=year, month=month, day=1)) + pd.offsets.MonthEnd(0)
    df = df.drop(columns=["Date"] + [c for c in df.columns if c.startswith("col")]).set_index("date")
    return df.apply(pd.to_numeric, errors="coerce")


if __name__ == "__main__":
    sh = load_shiller()
    print(list(sh.columns))
    print(sh[["P", "D", "E", "CPI", "CAPE"]].dropna(how="all").tail())
