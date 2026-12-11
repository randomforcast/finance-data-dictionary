"""Kogan-Papanikolaou-Seru-Stoffman (2017 QJE) patent values, extended by the authors.

Source : https://github.com/KPSS2017/Technological-Innovation-Resource-Allocation-and-Growth-Extended-Data
File   : KPSS_<YEAR>.zip (one CSV, ~270 MB unzipped, ~60 MB download). The year in the name
         changes with each update, so the script asks the GitHub API for the newest file.
Columns: patent_num, permno, issue_date, filing_date, xi_nominal, xi_real, cites
Units  : xi_nominal = value of the patent in MILLIONS of nominal USD; xi_real = millions of
         1982 USD (CPI-deflated); cites = forward citations.
Keys   : permno (CRSP) -> merge with CRSP/CCM; patent_num -> USPTO/PatentsView.
Terms  : free for research; cite KPSS (2017).
Needs  : pip install pandas requests
"""
import io
import re
import zipfile

import pandas as pd
import requests

REPO = "KPSS2017/Technological-Innovation-Resource-Allocation-and-Growth-Extended-Data"


def latest_file(prefix="KPSS_"):
    tree = requests.get("https://api.github.com/repos/%s/git/trees/HEAD" % REPO, timeout=60).json()
    names = sorted(t["path"] for t in tree["tree"] if re.fullmatch(prefix + r"\d{4}\.zip", t["path"]))
    return names[-1]


def load_kpss(firm_year=False):
    name = latest_file()
    url = "https://raw.githubusercontent.com/%s/HEAD/%s" % (REPO, name)
    r = requests.get(url, timeout=600)
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        with z.open(z.namelist()[0]) as f:
            df = pd.read_csv(f, dtype={"patent_num": "string", "permno": "Int64",
                                         "issue_date": "string", "filing_date": "string"})
    for c in ["issue_date", "filing_date"]:  # stored as YYYYMMDD (the README says mm/dd/yyyy)
        s = df[c].astype("string")
        fmt = "%m/%d/%Y" if s.str.contains("/").any() else "%Y%m%d"
        df[c] = pd.to_datetime(s, format=fmt, errors="coerce")
    if firm_year:  # sum of patent values per firm and issue year (the usual firm-level measure)
        df = (df.assign(year=df.issue_date.dt.year)
                .groupby(["permno", "year"], as_index=False)
                .agg(xi_nominal=("xi_nominal", "sum"), xi_real=("xi_real", "sum"),
                     cites=("cites", "sum"), n_patents=("patent_num", "size")))
    return df


if __name__ == "__main__":
    fy = load_kpss(firm_year=True)
    print(fy.tail())
    print(fy.shape)
