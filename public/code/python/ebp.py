"""Gilchrist-Zakrajsek credit spread (GZ spread) and excess bond premium (EBP), monthly.

Source : https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html
File   : https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv  (updated monthly by Fed staff)
Units  : PERCENTAGE POINTS (gz_spread, ebp); est_prob = model probability of recession
         in the next 12 months (0-1).
Keys   : date = first day of the month. Merge on month.
Terms  : public; cite Gilchrist & Zakrajsek (2012 AER) and Favara et al. (2016 FEDS Notes).
Needs  : pip install pandas
"""
import pandas as pd

URL = "https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv"


def load_ebp():
    df = pd.read_csv(URL, parse_dates=["date"], storage_options={"User-Agent": "Mozilla/5.0"})
    return df.set_index("date")


if __name__ == "__main__":
    df = load_ebp()
    print(df.tail())
    print(df.index.min(), df.index.max(), df.shape)
