"""Loughran-McDonald Master Dictionary and sentiment word lists (Notre Dame SRAF).

Source : https://sraf.nd.edu/loughranmcdonald-master-dictionary/
File   : Loughran-McDonald_MasterDictionary_1993-2025.csv on Google Drive (file id below; it changes
         when a new version is posted, so copy the new id from the "CSV Format" link if this fails).
Columns: Word (upper case), Seq_num, Word Count, Word Proportion, Average Proportion, Std Dev,
         Doc Count, Negative, Positive, Uncertainty, Litigious, Strong_Modal, Weak_Modal,
         Constraining, Complexity, Syllables, Source
Units  : sentiment columns hold the YEAR the word was added to that list (e.g. 2009); 0 = not in the
         list; a NEGATIVE year = removed in that version. So "in the list" means value > 0.
Use    : tone = (positive - negative) / total words, with words upper-cased and matched exactly.
Terms  : free for academic research; commercial use needs a licence. Cite Loughran & McDonald (2011 JF).
Needs  : pip install pandas requests openpyxl
"""
import io
import re
import sys

import pandas as pd
import requests

FILE_ID = "1iq2RUf8qGFEAk1g8wQntP3habOnR3fXF"  # 1993-2025 CSV; update when SRAF posts a new version
LISTS = ["Negative", "Positive", "Uncertainty", "Litigious", "Strong_Modal", "Weak_Modal", "Constraining", "Complexity"]


XLSX_ID = "1P3KtWuDyQT2Eu_VwTU3D2sEeQxR9dWCS"  # same dictionary as .xlsx; used if the CSV download is refused


def _drive_csv():
    url = "https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t" % FILE_ID
    r = requests.get(url, timeout=120)
    m = re.search(rb'name="uuid" value="([^"]+)"', r.content)  # Drive's "can't scan this file" page
    if m:
        r = requests.get(url + "&uuid=" + m.group(1).decode(), timeout=120)
    body = r.content.lstrip(b"\xef\xbb\xbf")  # the file starts with a byte-order mark
    if r.ok and body[:4].lower() == b"word":
        return pd.read_csv(io.BytesIO(body), keep_default_na=False, na_values=[""])
    print("CSV download refused (HTTP %s, %r); trying the .xlsx copy" % (r.status_code, body[:80]), file=sys.stderr)
    return None


def load_lm():
    md = _drive_csv()
    if md is None:  # fall back to the .xlsx copy
        r = requests.get("https://docs.google.com/spreadsheets/d/%s/export?format=xlsx" % XLSX_ID, timeout=120)
        if r.content[:2] != b"PK":
            raise RuntimeError("Google Drive returned neither file; copy the new ids from the SRAF page. "
                               "Got: %r" % r.content[:200])
        md = pd.read_excel(io.BytesIO(r.content), keep_default_na=False, na_values=[""])
    md["Word"] = md["Word"].astype(str)
    return md


def word_lists(md):
    return {c: set(md.loc[pd.to_numeric(md[c], errors="coerce") > 0, "Word"].str.upper()) for c in LISTS if c in md}


def tone(text, lists):
    words = re.findall(r"[A-Z]+(?:'[A-Z]+)?", text.upper())
    pos = sum(w in lists["Positive"] for w in words)
    neg = sum(w in lists["Negative"] for w in words)
    return {"words": len(words), "positive": pos, "negative": neg,
            "tone": (pos - neg) / len(words) if words else float("nan")}


if __name__ == "__main__":
    md = load_lm()
    L = word_lists(md)
    print({k: len(v) for k, v in L.items()})
    print(tone("The company reported a loss and faces litigation, but sales growth was strong.", L))
