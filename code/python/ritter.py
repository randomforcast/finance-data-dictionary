"""Jay Ritter IPO data: IPO-level founding dates/VC/dual-class flags, and monthly IPO volume and underpricing.

Source : https://site.warrington.ufl.edu/ritter/ipo-data/
Files  : files/IPO-age.xlsx  one row per US IPO since 1975: offer date, IPO name, Ticker, CUSIP,
           ADR (2 = ADR), VC (1 = VC-backed), Dual (1 = dual class), Post-issue shares,
           Internet, CRSP Perm (PERMNO), Founding (year), Rollup
         files/IPOALL.xlsx   monthly: average first-day return (%), gross and net number of IPOs,
           % priced above the midpoint of the file range (no header row; notes on the right)
Units  : first-day return in PERCENT; counts are numbers of IPOs.
Keys   : PERMNO (CRSP), 8/9-character CUSIP (Excel drops leading zeros, so they are restored),
         ticker at the IPO. "." in the file means missing.
Terms  : free for research; cite Ritter's IPO data page and Field & Karpoff (2002) / Loughran &
         Ritter (2004) for founding dates.
Needs  : pip install pandas requests openpyxl
"""
import io

import pandas as pd
import requests

BASE = "https://site.warrington.ufl.edu/ritter/files/"
UA = {"User-Agent": "Mozilla/5.0"}


def _get(name):
    r = requests.get(BASE + name, timeout=120, headers=UA)
    r.raise_for_status()
    return io.BytesIO(r.content)


def load_ipo_age():
    df = pd.read_excel(_get("IPO-age.xlsx"), dtype={"CUSIP": str}, na_values=["."])
    df = df.loc[:, ~df.columns.astype(str).str.startswith(("Unnamed", "Citation"))]
    df["offer date"] = pd.to_datetime(df["offer date"].astype("Int64").astype(str), format="%Y%m%d", errors="coerce")
    cus = df["CUSIP"].str.strip()
    df["CUSIP"] = cus.where(~cus.str.fullmatch(r"\d{1,7}", na=False), cus.str.zfill(8))  # restore leading zeros
    df = df.rename(columns={"offer date": "offer_date", "CRSP Perm": "permno"})
    df["permno"] = pd.to_numeric(df["permno"], errors="coerce").astype("Int64")
    return df


def load_ipo_monthly():
    raw = pd.read_excel(_get("IPOALL.xlsx"), header=None, usecols="A:F", na_values=["na"])
    raw.columns = ["month", "yy", "first_day_ret", "n_gross", "n_net", "pct_above_mid"]
    raw = raw[pd.to_numeric(raw["month"], errors="coerce").between(1, 12)
              & pd.to_numeric(raw["yy"], errors="coerce").notna()].copy()
    yy = raw["yy"].astype(int)
    raw["year"] = yy.where(yy >= 60, yy + 100) + 1900          # 60..99 -> 1960s-1990s, 0..59 -> 2000s
    raw["date"] = pd.to_datetime(dict(year=raw.year, month=raw.month.astype(int), day=1)) + pd.offsets.MonthEnd(0)
    return raw.set_index("date")[["first_day_ret", "n_gross", "n_net", "pct_above_mid"]].apply(
        pd.to_numeric, errors="coerce").dropna(how="all")         # drop months the file has not filled yet


if __name__ == "__main__":
    ipo = load_ipo_age()
    print(ipo.tail(3)[["offer_date", "IPO name", "Ticker", "CUSIP", "VC", "permno", "Founding"]])
    m = load_ipo_monthly()
    print(m.tail(3))
    print(m.loc["2020":].resample("YE").agg({"n_net": "sum", "first_day_ret": "mean"}).tail())
