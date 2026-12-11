"""Robert Stambaugh's data: Pastor-Stambaugh liquidity factor and Stambaugh-Yuan mispricing factors.

Source : https://fnce.wharton.upenn.edu/profile/stambaug/  (Data tab)
Files  : liq_data_<start>_<end>.txt  (Pastor & Stambaugh 2003; the end year in the file name changes
           each year, so the script reads the current link from the profile page)
         M4.csv  (Stambaugh & Yuan 2017 mispricing factors MKTRF, SMB, MGMT, PERF, RF; ends 2016-12)
Units  : DECIMAL monthly. Liquidity file columns: aggregate liquidity level, innovations, and the
         traded liquidity factor (value-weighted long-short return); -99 marks missing values.
Keys   : date (month-end). Merge on month.
Terms  : free for research; cite Pastor & Stambaugh (2003 JPE) and Stambaugh & Yuan (2017 RFS).
Needs  : pip install pandas requests
"""
import io
import re

import pandas as pd
import requests

PAGE = "https://fnce.wharton.upenn.edu/profile/stambaug/"
FILES = "https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/"
UA = {"User-Agent": "Mozilla/5.0"}


def _yyyymm(s):
    return pd.to_datetime(s.astype(int).astype(str), format="%Y%m") + pd.offsets.MonthEnd(0)


def load_ps_liquidity():
    html = requests.get(PAGE, timeout=60, headers=UA).text
    m = re.search(r'https?://[^"\']+/liq_data_\d{4}_\d{4}\.txt', html)
    url = m.group(0) if m else FILES + "liq_data_1962_2025.txt"
    text = requests.get(url, timeout=60, headers=UA).text
    rows = [l.split() for l in text.splitlines() if re.match(r"^\s*\d{6}\s", l)]  # skip the % comment lines
    df = pd.DataFrame(rows, columns=["yyyymm", "agg_liq", "innov_liq", "traded_liq"][:len(rows[0])])
    df = df.apply(pd.to_numeric).replace(-99, float("nan"))
    df["date"] = _yyyymm(df.pop("yyyymm"))
    return df.set_index("date")


def load_mispricing():
    df = pd.read_csv(io.StringIO(requests.get(FILES + "M4.csv", timeout=60, headers=UA).text))
    df["date"] = _yyyymm(df.pop("YYYYMM"))
    return df.set_index("date")


if __name__ == "__main__":
    print(load_ps_liquidity().tail())
    print(load_mispricing().tail(3))
