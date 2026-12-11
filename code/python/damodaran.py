"""Aswath Damodaran's industry data (NYU Stern): betas, cost of capital, margins ... by industry, US.

Source : https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html
File   : https://pages.stern.nyu.edu/~adamodar/pc/datasets/betas.xls  (sheet "Industry Averages").
         Other US industry files in the same folder (wacc.xls, margin.xls, pbvdata.xls, ...) share
         the layout: notes on top, a header row starting with "Industry Name", ~95 industries,
         then "Total Market" rows. Global/regional versions add a suffix (betaGlobal.xls, betaEurope.xls ...).
Units  : ratios as DECIMALS (D/E 0.35, tax rate 0.12, std dev 0.40). Updated every January;
         older years are kept in the archive on the same site.
Keys   : Damodaran's own industry names (not SIC/NAICS/GICS); the page "Industry classification"
         file maps company to industry.
Terms  : free; cite Damodaran Online and the data year.
Needs  : pip install pandas requests xlrd
"""
import io

import pandas as pd
import requests

BASE = "https://pages.stern.nyu.edu/~adamodar/pc/datasets/"


def load_damodaran(file="betas.xls", sheet="Industry Averages"):
    r = requests.get(BASE + file, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    raw = pd.read_excel(io.BytesIO(r.content), sheet_name=sheet, header=None)
    hdr = raw.index[raw.iloc[:, 0].astype(str).str.strip() == "Industry Name"][0]
    df = raw.iloc[hdr + 1:].copy()
    df.columns = [str(c).strip() for c in raw.iloc[hdr]]
    df = df.dropna(subset=["Industry Name"])
    df = df.loc[:, [c for c in df.columns if c != "nan"]].set_index("Industry Name")
    return df.apply(pd.to_numeric, errors="coerce")


if __name__ == "__main__":
    b = load_damodaran()
    print(b.columns.tolist())
    print(b.head())
    print(b.loc[[i for i in b.index if str(i).startswith("Total Market")]])
