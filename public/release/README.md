# Finance Research Data Dictionary / 金融研究数据索引 — catalogue release

Website: https://finance-data-dictionary.pages.dev

## What this is
A link-verified, bilingual (English / Chinese) catalogue of **free** data sources and research reports for academic finance research. It covers professor data libraries (e.g. Kenneth French Data Library, Stambaugh, global-q, Open Asset Pricing, AQR, Hoberg-Phillips), journal replication packages, central-bank and statistics-office sources for the top world markets, a China section and an AI topic. Subscription databases are excluded.

Each entry describes what the source contains (files, variables, frequency, coverage), what research it supports, identifier/merge notes, version notes and common pitfalls, and links to the original provider.

## Files
- `data.json` — dataset catalogue (252 entries as of 2026-12-11). Main fields per entry: `id`, `cat` (topic), `url` (original source), `prov` (provider), `papers` (source papers), `vars` (key variables), `countries`, `en` / `zh` (English / Chinese descriptions and usage notes), `pit` (pitfalls), `freealt` (free alternative to a paid database), `teach`, `ai`, `score` (ranking score), `verified` (date the link was last opened and checked), `hand` (date the description was checked item by item against the source, or null). Top-level keys also hold topics, journals, factor comparison table, starter paths, pitfalls, conference deadlines and a changelog.
- `reports.json` — catalogue of 212 free research reports (2022–2026) from central banks, international organisations, regulators and research institutes, with bilingual summaries, topics, countries and cross-links (`datasets`) to `data.json` ids.

## Licence and scope
The catalogue itself (structure, descriptions, summaries and notes written for this project) is released under **CC BY 4.0**.

This release contains **no third-party data**. All datasets, reports and papers listed belong to their respective owners and remain under their own terms of use; the catalogue only links to and describes them. Check each provider's terms before using their data.

## How to cite
Sun, Yuanchi (2026). *Finance Research Data Dictionary* (catalogue release, v1.0). Zenodo. https://doi.org/10.5281/zenodo.25074701

## Updates
The website is updated monthly. Later catalogue versions will be published as new versions of this Zenodo record.
