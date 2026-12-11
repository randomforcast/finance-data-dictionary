"""Baker-Wurgler investor sentiment index (Jeffrey Wurgler's data page), monthly.

Source : https://pages.stern.nyu.edu/~jwurgler/main.htm
File   : https://pages.stern.nyu.edu/~jwurgler/data/SENTIMENT.xlsx  (sheet "DATA"; notes in "README")
Columns: yearmo (YYYYMM), SENT (sentiment index), SENT_ORTH (orthogonalised to macro variables),
         components pdnd (dividend premium), ripo (first-day IPO return, %), nipo (number of IPOs),
         cefd (closed-end fund discount, %), s (equity share in new issues), plus macro series.
Units  : SENT and SENT_ORTH are standardised indexes (mean 0, sd 1 over the construction sample).
Keys   : date (month-end). Merge on month.
Terms  : free for research; cite Baker & Wurgler (2006 JF; 2007 JEP). Updated about once a year,
         and the whole history can change at each update (index re-estimated). Save the file.
Needs  : pip install pandas requests openpyxl
"""
import io

import pandas as pd
import requests

URL = "https://pages.stern.nyu.edu/~jwurgler/data/SENTIMENT.xlsx"


def load_bw():
    r = requests.get(URL, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    df = pd.read_excel(io.BytesIO(r.content), sheet_name="DATA")
    df = df[pd.to_numeric(df["yearmo"], errors="coerce").notna()]
    df["date"] = pd.to_datetime(df["yearmo"].astype(int).astype(str), format="%Y%m") + pd.offsets.MonthEnd(0)
    return df.drop(columns="yearmo").set_index("date")


if __name__ == "__main__":
    bw = load_bw()
    print(bw[["SENT", "SENT_ORTH"]].dropna().tail())
    print(bw[["SENT"]].dropna().index.min(), bw.index.max())
