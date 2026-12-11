"""AQR data sets: QMJ, BAB, HML Devil, UMD, market and RF by country, monthly.

Source : https://www.aqr.com/Insights/Datasets
File   : https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Quality-Minus-Junk-Factors-Monthly.xlsx
         Other AQR files (Betting-Against-Beta-Equity-Factors-Monthly.xlsx,
         The-Devil-in-HMLs-Details-Factors-Monthly.xlsx, ...) use the same layout, so the same
         reader works: one sheet per factor ("QMJ Factors", "MKT", "SMB", "HML FF", "HML Devil",
         "UMD", "RF", ...), a block of notes on top, then a header row starting with "DATE".
Units  : DECIMAL monthly returns in USD (0.012 = 1.2%), long-short factors are excess returns.
Keys   : date (month-end) x country column (AUS ... USA, plus Global, Global Ex USA, Europe,
         North America, Pacific).
Terms  : free for research; see the terms on the AQR page. Cite Asness, Frazzini & Pedersen (2019 RAS)
         for QMJ, Frazzini & Pedersen (2014 JFE) for BAB, Asness & Frazzini (2013 JPM) for HML Devil.
         AQR revises history when underlying data change, so save the file.
Needs  : pip install pandas requests openpyxl
"""
import io

import pandas as pd
import requests

BASE = "https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/"


def load_aqr(file="Quality-Minus-Junk-Factors-Monthly.xlsx", sheet="QMJ Factors"):
    r = requests.get(BASE + file, timeout=120, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    raw = pd.read_excel(io.BytesIO(r.content), sheet_name=sheet, header=None)
    hdr = raw.index[raw.iloc[:, 0].astype(str).str.strip().str.upper() == "DATE"][0]
    df = raw.iloc[hdr + 1:].copy()
    df.columns = [str(c).strip() for c in raw.iloc[hdr]]
    df = df.loc[:, [c for c in df.columns if c not in ("nan", "")]]
    df["DATE"] = pd.to_datetime(df["DATE"], format="mixed", errors="coerce")  # strings like 07/31/1957 or Excel dates
    df = df.dropna(subset=["DATE"]).set_index("DATE").rename_axis("date")
    df.index = df.index + pd.offsets.MonthEnd(0)
    return df.apply(pd.to_numeric, errors="coerce").dropna(how="all")


if __name__ == "__main__":
    qmj = load_aqr()
    print(qmj[["USA", "Global"]].dropna().tail())
    print(qmj.shape)
