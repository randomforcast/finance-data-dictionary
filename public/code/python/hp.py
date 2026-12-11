"""Hoberg-Phillips Data Library: TNIC-3 text-based industry peers (and FIC industries).

Source : https://hobergphillips.tuck.dartmouth.edu/industryclass.htm
Files  : idata/tnic3_data.zip (~150 MB zip, ~680 MB text: year, gvkey1, gvkey2, score)
         idata/FIC_Data.zip   (~0.9 MB: gvkey, year, icode25 ... icode500)
Units  : score = cosine similarity of 10-K product descriptions (0-1); pairs listed only when
         above the TNIC-3 threshold, so a missing pair means "not a peer".
Keys   : gvkey (Compustat) and fiscal year -> merge with Compustat/CCM. Pairs appear in both
         directions (gvkey1->gvkey2 and gvkey2->gvkey1).
Terms  : free for academic research; cite Hoberg & Phillips (2010 RFS; 2016 JPE). Read the
         readme inside each zip before use (the authors recommend TNIC over FIC).
Needs  : pip install pandas requests
"""
import io
import os
import tempfile
import zipfile

import pandas as pd
import requests

BASE = "https://hobergphillips.tuck.dartmouth.edu/idata/"


def _download(name):
    path = os.path.join(tempfile.gettempdir(), name)
    if not os.path.exists(path):  # cache: the TNIC zip is large
        with requests.get(BASE + name, stream=True, timeout=600) as r:
            r.raise_for_status()
            with open(path + ".part", "wb") as f:
                for chunk in r.iter_content(1 << 20):
                    f.write(chunk)
        os.replace(path + ".part", path)
    return path


def load_tnic3(years=None):
    """Return TNIC-3 pairs; pass years=range(2010, 2021) to keep memory low."""
    z = zipfile.ZipFile(_download("tnic3_data.zip"))
    name = next(n for n in z.namelist() if n.endswith("_data.txt"))
    dtypes = {"year": "int16", "gvkey1": "int32", "gvkey2": "int32", "score": "float32"}
    parts = []
    with z.open(name) as f:
        for chunk in pd.read_csv(f, sep="\t", dtype=dtypes, chunksize=2_000_000):
            parts.append(chunk if years is None else chunk[chunk.year.isin(list(years))])
    return pd.concat(parts, ignore_index=True)


def load_fic():
    z = zipfile.ZipFile(_download("FIC_Data.zip"))
    name = next(n for n in z.namelist() if n.lower().endswith("_data.txt"))
    with z.open(name) as f:
        return pd.read_csv(f, sep="\t")


if __name__ == "__main__":
    tnic = load_tnic3(years=[2020])
    print(tnic.head())
    print("peers per firm:", tnic.groupby("gvkey1").size().median())
