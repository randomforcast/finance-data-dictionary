# Finance Research Data Dictionary / 金融研究数据索引

A searchable, bilingual (English / 中文) index of **free** academic finance datasets and research reports:
professor data libraries, journal replication packages, official statistics for the top world markets, and an AI topic.
Every entry is opened and checked by hand and lists concrete files, variables and research uses. The site links to sources only; it rehosts no data.

## Layout
- `public/` — the static site (`index.html`, `data.json`, `reports.json`). Cloudflare Pages serves this folder.
- `functions/api/` — Cloudflare Pages Functions backend for comments, link reports and community submissions (stored in Cloudflare D1).
- `scripts/` — the Python scripts used to build `data.json` and `reports.json`.

## For AI tools and scripts
- `/llms.txt`: site summary, field guide and a link to every entry ([llms.txt convention](https://llmstxt.org/)).
- `/llms-full.txt`: every dataset and report entry in English plain text.
- `/data.json`, `/reports.json`: the bilingual catalogues. Open CORS, no key.
- Single entry: `https://finance-data-dictionary.pages.dev/#d/<id>`.

After changing `data.json` or `reports.json`, run `python3 scripts/build_llms.py` to rebuild both text files.

## Hosting (Cloudflare Pages)
- Build command: none. Build output directory: `public`.
- Bindings: D1 database bound as `DB`. Tables are created automatically.
- Secret `ADMIN_TOKEN`: the owner's admin password (12+ characters). Open `/#queue` on the site and enter it to review submissions.

## Community rules
Submissions go to a moderation queue and are published only after the owner approves them. Links must be https, with no IP addresses, URL shorteners or executables, and a source paper or author is required. Comments that contain links wait for review; link problem reports are visible to the owner only. No visit counts are shown.

## Contributing
Know a free, reliable finance dataset that is missing? Use the "Submit data" page on the site, or open an issue here.

## How to cite
Sun, Yuanchi (2026). *Finance Research Data Dictionary* (catalogue release, v1.0). Zenodo. https://doi.org/10.5281/zenodo.25074701 — see `CITATION.cff`.
