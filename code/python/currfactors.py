"""Della Corte-Riddiough currency factors (currencyfactors.com): dollar, carry, value, momentum ... monthly since 1976.

Source : https://www.currencyfactors.com/currency-data
Files  : "Factors" spreadsheets on Google Drive, before and after transaction costs (file ids below,
         from the Download links on the page; copy the new ids if the authors replace the files).
         Sheets = currency samples: All, Open, Floating, High, G20, G10.
Columns: date (YYYYMMDD, month-end), DOL (dollar), CDOL (dollar carry), CAR (carry), VAL (value),
         M1M, M3M, M6M, M1Y (momentum), VOL, SKEW, KURT. Long-short = top minus bottom quintile.
Units  : DECIMAL monthly excess returns for a USD investor (0.01 = 1%). "Net" = after effective
         bid-ask costs (25% of quoted spread).
Keys   : date (month-end).
Terms  : free for academic use; cite Della Corte & Riddiough (2026, Annual Review of Financial Economics).
Needs  : pip install pandas requests openpyxl
"""
import io

import pandas as pd
import requests

FILES = {"gross": "1jYjBxKLlHSK6XHb44gTt0A-N9duZVHEb",   # Factors_Gross.xlsx
         "net": "1bb90-kAe7BPTYovw-KoNJTgMu4FAPZ0_"}     # Factors, after transaction costs


def load_currency_factors(version="gross", sample="All"):
    url = "https://docs.google.com/spreadsheets/d/%s/export?format=xlsx" % FILES[version]
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    if not r.content.startswith(b"PK"):
        raise RuntimeError("Google did not return the Excel file; check the file ids on currencyfactors.com.")
    df = pd.read_excel(io.BytesIO(r.content), sheet_name=sample)
    df["date"] = pd.to_datetime(df["date"].astype("Int64").astype(str), format="%Y%m%d")
    return df.set_index("date").apply(pd.to_numeric, errors="coerce")


if __name__ == "__main__":
    fx = load_currency_factors()
    print(fx.dropna().tail())
    print((fx.mean() * 12).round(4))   # annualised mean excess returns
