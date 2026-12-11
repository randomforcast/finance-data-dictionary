"""SEC EDGAR XBRL APIs (data.sec.gov): one accounting item for every filer, plus ticker map.

Source : https://www.sec.gov/search-filings/edgar-application-programming-interfaces
Calls  : frames API  /api/xbrl/frames/us-gaap/<tag>/<unit>/<period>.json -> one value per company
         for a calendar period (CY2024Q4I = instant at end of 2024Q4; CY2024 = annual duration).
         company_tickers.json -> CIK, ticker, company name.
Units  : as tagged (USD for Assets). 'end' = period end; 'accn' = accession number of the filing.
Keys   : CIK (SEC). Ticker is the CURRENT ticker only; to merge with CRSP/Compustat use a
         CIK-gvkey link (WRDS) or match on CIK in Compustat's 'cik' field.
Terms  : public. SEC fair-access rules: send a User-Agent with your name and e-mail, and stay
         under 10 requests per second.
Needs  : pip install pandas requests
"""
import pandas as pd
import requests

HEADERS = {"User-Agent": "Your Name your.email@university.edu"}  # <- required by the SEC: put yours


def load_frame(tag="Assets", unit="USD", period="CY2024Q4I", taxonomy="us-gaap"):
    url = "https://data.sec.gov/api/xbrl/frames/%s/%s/%s/%s.json" % (taxonomy, tag, unit, period)
    r = requests.get(url, headers=HEADERS, timeout=60)
    r.raise_for_status()  # 403 = the SEC wants a real name and e-mail in HEADERS
    j = r.json()
    df = pd.DataFrame(j["data"])
    df["end"] = pd.to_datetime(df["end"])
    return df.rename(columns={"val": tag})


def load_tickers():
    r = requests.get("https://www.sec.gov/files/company_tickers.json", headers=HEADERS, timeout=60)
    r.raise_for_status()
    j = r.json()
    return pd.DataFrame(j.values()).rename(columns={"cik_str": "cik"})


if __name__ == "__main__":
    assets = load_frame()
    df = assets.merge(load_tickers()[["cik", "ticker"]], on="cik", how="left")
    print(df.sort_values("Assets", ascending=False).head(10)[["cik", "ticker", "entityName", "end", "Assets"]])
