"""Jensen-Kelly-Pedersen (2023 JF) Global Factor Data: 153 factors, 13 themes, 93 countries.

Source : https://jkpfactors.com/data  (files served from https://data.jkpfactors.com/public/)
File   : [<region>]_[<theme>]_[<freq>]_[<weight>].zip, one CSV inside, long format:
         location, name, freq, weighting, n_factors (theme files) or direction (factor files),
         date, ret
         region : usa, jpn, gbr, chn, ... (ISO3, lower case) or world, developed, emerging ...
         theme  : all_factors (153 factors) or all_themes (13 theme averages)
         freq   : monthly or daily;  weight: vw_cap (capped value weight), vw, ew
Units  : DECIMAL excess returns in USD (0.0193 = 1.93% per month). Factors are signed so that
         the long side is the side the original paper predicts to earn more.
Keys   : date (month-end) x name. Pivot to wide with .pivot(index="date", columns="name").
Terms  : data licensed CC BY-NC 4.0 (non-commercial, attribute). Cite Jensen, Kelly & Pedersen (2023).
Needs  : pip install pandas requests
"""
import io
import zipfile

import pandas as pd
import requests


def load_jkp(region="usa", theme="all_factors", freq="monthly", weight="vw_cap", wide=True):
    name = "%5B{}%5D_%5B{}%5D_%5B{}%5D_%5B{}%5D.zip".format(region, theme, freq, weight)
    r = requests.get("https://data.jkpfactors.com/public/" + name, timeout=300)
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        with z.open(z.namelist()[0]) as f:
            df = pd.read_csv(f, parse_dates=["date"])
    if wide:
        df = df.pivot_table(index="date", columns="name", values="ret")
    return df


if __name__ == "__main__":
    df = load_jkp(theme="all_themes")
    print(df.tail())
    print(df.shape)
