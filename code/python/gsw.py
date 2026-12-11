"""Gurkaynak-Sack-Wright (2007) US Treasury zero-coupon yield curve, daily (Fed staff).

Source : https://www.federalreserve.gov/data/nominal-yield-curve.htm
File   : https://www.federalreserve.gov/data/yield-curve-tables/feds200628.csv  (~17 MB)
Units  : PERCENT. SVENYnn = zero-coupon yield, continuously compounded, maturity nn years;
         SVENPYnn = par yield (coupon-equivalent); SVENFnn = instantaneous forward;
         BETA0..TAU2 = Svensson parameters. NA before a maturity is available.
Keys   : date (trading day).
Terms  : public staff research product (not an official release; may be revised without notice).
         Cite Gurkaynak, Sack & Wright (2007 JME).
Needs  : pip install pandas requests
"""
import io

import pandas as pd
import requests

URL = "https://www.federalreserve.gov/data/yield-curve-tables/feds200628.csv"


def load_gsw(prefix="SVENY"):
    text = requests.get(URL, timeout=120, headers={"User-Agent": "Mozilla/5.0"}).text
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("Date,"))  # skip the notes block
    df = pd.read_csv(io.StringIO("\n".join(lines[start:])), na_values=["NA"])
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.set_index("Date").rename_axis("date")
    return df.filter(regex="^%s\\d+$" % prefix) if prefix else df


if __name__ == "__main__":
    y = load_gsw()  # zero-coupon yields, 1-30 years
    print(y[["SVENY01", "SVENY02", "SVENY05", "SVENY10"]].dropna().tail())
    # Month-end curve: y.resample("ME").last()
