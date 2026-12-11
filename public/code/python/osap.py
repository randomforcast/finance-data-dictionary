"""Open Source Asset Pricing (Chen & Zimmermann): long-short returns of ~200 published predictors, monthly.

Source : https://www.openassetpricing.com/data/  -> data now on Hugging Face (parquet):
         https://huggingface.co/datasets/OpenSourceAP/CrossSection
File   : Portfolios/Full Sets OP/PredictorLSretWide.parquet  (~1.4 MB; one column per predictor,
         long-short portfolio built as in the original paper). Pin a release branch such as
         "Data-Release-2026.10" instead of "main" to make your results reproducible.
         Firm-level signals (Firm Level Characteristics/Predictors.parquet, ~2 GB) are in the same repo;
         the official helpers are `pip install openassetpricing` and the R package OpenSourceAP.DownloadR.
Units  : PERCENT per month (1.0 = 1%).
Keys   : date (month-end). Signal names follow SignalDoc.csv (Acronym column).
Terms  : free for research; cite Chen & Zimmermann (2022, Critical Finance Review).
Needs  : pip install pandas requests pyarrow
"""
import io

import pandas as pd
import requests

REV = "main"  # or a release branch, e.g. "Data-Release-2026.10"
HF = "https://huggingface.co/datasets/OpenSourceAP/CrossSection/resolve/%s/" % REV


def load_osap_ls():
    r = requests.get(HF + "Portfolios/Full%20Sets%20OP/PredictorLSretWide.parquet", timeout=120)
    r.raise_for_status()
    df = pd.read_parquet(io.BytesIO(r.content))
    df["date"] = pd.to_datetime(df["date"]) + pd.offsets.MonthEnd(0)
    return df.set_index("date").sort_index()


def load_signal_doc():
    return pd.read_csv(io.StringIO(requests.get(HF + "SignalDoc.csv", timeout=60).text))


if __name__ == "__main__":
    ls = load_osap_ls()
    print(ls.shape)
    print(ls[["BM", "Mom12m", "AssetGrowth"]].dropna().tail())
    print(load_signal_doc()[["Acronym", "LongDescription"]].head())
