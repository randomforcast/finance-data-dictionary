"""Welch-Goyal equity-premium predictors (Goyal, Welch & Zafirov 2024 update), monthly/quarterly/annual.

Source : https://sites.google.com/view/agoyal145  ("All data up to 2025 ... in excel format")
File   : Data2025.xlsx on Google Drive (file id below). Sheets: ReadMe (variable list with sample
         periods), Monthly (yyyymm), Quarterly, Annual. When Amit Goyal posts a new year the Drive
         file id changes: copy the new id from the "excel format" link on his page.
Columns: price, d12, e12, ret, retx (S&P 500 total and ex-dividend return), AAA, BAA, lty, ltr,
         corpr, tbl, Rfree, d/p, d/y, e/p, d/e, b/m, tms, dfy, dfr, infl, eqis, ntis, svar, cay, i/k,
         csp, ... plus the 2024 additions (vrp, skew, sntm, tail, ...). See the ReadMe sheet.
Units  : rates and returns are DECIMALS (0.05 = 5%). For the ratio variables (d/p, e/p, b/m ...)
         and each variable's sample period, see the ReadMe sheet.
Keys   : date (month-end). Merge on month.
Terms  : free for research; cite Welch & Goyal (2008 RFS) and Goyal, Welch & Zafirov (2024 RFS).
Needs  : pip install pandas requests openpyxl
"""
import io

import pandas as pd
import requests

FILE_ID = "17mw_IpaiLFDrGnrPRQ2o1ugV5nJsZuD1"  # Data2025.xlsx; update when a new year is posted


def _drive(file_id):
    url = "https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t" % file_id
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    if not r.content.startswith(b"PK"):
        raise RuntimeError("Google Drive did not return the Excel file; open the link on Goyal's page "
                           "in a browser, or check that FILE_ID is current.")
    return io.BytesIO(r.content)


def load_goyal(sheet="Monthly"):
    df = pd.read_excel(_drive(FILE_ID), sheet_name=sheet)
    key = df.columns[0]                                       # yyyymm / yyyyq / yyyy
    df = df[pd.to_numeric(df[key], errors="coerce").notna()].copy()
    k = df[key].astype(int).astype(str)
    if sheet == "Monthly":
        df["date"] = pd.to_datetime(k, format="%Y%m") + pd.offsets.MonthEnd(0)
    elif sheet == "Quarterly":
        df["date"] = pd.to_datetime(dict(year=k.str[:4].astype(int), month=3 * k.str[4:].astype(int), day=1)) + pd.offsets.MonthEnd(0)
    else:
        df["date"] = pd.to_datetime(k + "-12-31")
    df = df.drop(columns=key).set_index("date").apply(pd.to_numeric, errors="coerce")
    df["eqprem"] = df["ret"] - df["Rfree"]                    # simple excess return of the S&P 500
    return df


if __name__ == "__main__":
    gw = load_goyal()
    print(gw[["ret", "Rfree", "eqprem", "d/p", "tbl", "infl"]].dropna().tail())
    print(gw.shape)
