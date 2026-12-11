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
Needs  : pip install pandas requests
"""
import io
import re

import pandas as pd
import requests

FILE_ID = "1iq2RUf8qGFEAk1g8wQntP3habOnR3fXF"  # 1993-2025 CSV; update when SRAF posts a new version
LISTS = ["Negative", "Positive", "Uncertainty", "Litigious", "Strong_Modal", "Weak_Modal", "Constraining", "Complexity"]


def load_lm():
    url = "https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t" % FILE_ID
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    if not r.content.lstrip(b"\xef\xbb\xbf")[:4].lower().startswith(b"word"):  # may start with a BOM
        raise RuntimeError("Google Drive did not return the CSV; check FILE_ID on the SRAF page.")
    return pd.read_csv(io.BytesIO(r.content), encoding="utf-8-sig", keep_default_na=False, na_values=[""])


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
