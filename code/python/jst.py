"""Jorda-Schularick-Taylor Macrohistory Database: 18 advanced economies, annual, 1870 onwards.

Source : https://www.macrohistory.net/database/
File   : JSTdatasetR<release>.xlsx (one sheet, country-year panel). The release number and the
         download link change with each release, so the script reads the current link from the page.
Units  : MIXED, read the documentation PDF before use. Rates of return (eq_tr, bond_tr, housing_tr,
         safe_tr, risky_tr, capital_tr, bill_rate, bond_rate) are DECIMALS (0.05 = 5%);
         stir and ltrate are in PERCENT; nominal levels (gdp, money, tloans ...) are in billions of
         local currency; cpi is an index; crisisJST is a 0/1 banking-crisis dummy.
Keys   : year x iso (ISO3 country code). Merge other country panels on iso and year.
Terms  : CC BY-NC-SA 4.0 (non-commercial, share alike; commercial data vendors may not
         redistribute). Cite Jorda, Schularick & Taylor (2017 NBER Macro Annual) and, for returns,
         Jorda, Knoll, Kuvshinov, Schularick & Taylor (2019 QJE).
Needs  : pip install pandas requests openpyxl
"""
import io
import re

import pandas as pd
import requests

PAGE = "https://www.macrohistory.net/database/"
UA = {"User-Agent": "Mozilla/5.0"}


def load_jst():
    html = requests.get(PAGE, timeout=60, headers=UA).text
    m = re.search(r'(?:https://www\.macrohistory\.net)?(/app/download/\d+/JSTdatasetR\d+\.xlsx)', html)
    if not m:
        raise RuntimeError("JST Excel link not found on %s; the page layout changed" % PAGE)
    r = requests.get("https://www.macrohistory.net" + m.group(1), timeout=120, headers=UA)
    r.raise_for_status()
    df = pd.read_excel(io.BytesIO(r.content))
    return df.set_index(["iso", "year"]).sort_index()


if __name__ == "__main__":
    jst = load_jst()
    print(jst.loc["USA", ["eq_tr", "bond_tr", "safe_tr", "stir", "crisisJST"]].dropna().tail())
    print(jst.shape, sorted(jst.index.get_level_values(0).unique()))
