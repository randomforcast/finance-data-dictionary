"""Kenneth R. French Data Library: Fama-French 5 factors (2x3) + momentum, monthly.

Source : https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
Files  : F-F_Research_Data_5_Factors_2x3_CSV.zip, F-F_Momentum_Factor_CSV.zip (official links)
Units  : PERCENT per month (1.23 = 1.23%). Divide by 100 for decimal returns.
Keys   : date (month-end). No firm identifiers; merge on month.
Terms  : free; cite Fama & French (1993, 2015) and Carhart (1997). History is revised as
         CRSP/Compustat change, so save the file and note the download date.
Needs  : pip install pandas requests
"""
import io
import zipfile

import pandas as pd
import requests

BASE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"


def read_french_zip(name):
    """Return the first table (the monthly or daily one) of a French CSV zip, indexed by date."""
    r = requests.get(BASE + name, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        text = z.read(z.namelist()[0]).decode("latin-1")
    lines = text.splitlines()
    # The header row is the first line that starts with a comma (",Mkt-RF,SMB,...").
    start = next(i for i, l in enumerate(lines) if l.startswith(","))
    rows = []
    for l in lines[start + 1:]:
        cell = l.split(",")[0].strip()
        if not cell.isdigit():  # a blank line or the "Annual Factors" title ends the table
            break
        rows.append(l)
    df = pd.read_csv(io.StringIO("\n".join([lines[start]] + rows)), index_col=0)
    df.columns = [c.strip() for c in df.columns]
    idx = df.index.astype(str).str.strip()
    if idx.str.len().max() == 6:  # YYYYMM -> month end
        df.index = pd.to_datetime(idx, format="%Y%m") + pd.offsets.MonthEnd(0)
    else:                         # YYYYMMDD
        df.index = pd.to_datetime(idx, format="%Y%m%d")
    df.index.name = "date"
    return df.apply(pd.to_numeric, errors="coerce").where(lambda x: x > -99.99)  # -99.99 = missing


def load_ff5_mom(daily=False):
    sfx = "_daily_CSV.zip" if daily else "_CSV.zip"
    ff5 = read_french_zip("F-F_Research_Data_5_Factors_2x3" + sfx)
    mom = read_french_zip("F-F_Momentum_Factor" + sfx)
    mom.columns = ["Mom"]
    return ff5.join(mom, how="left")  # Mkt-RF SMB HML RMW CMA RF Mom, in percent


if __name__ == "__main__":
    df = load_ff5_mom()
    print(df.tail())
    print(df.index.min(), df.index.max(), df.shape)
