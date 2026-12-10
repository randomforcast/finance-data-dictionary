stambaugh: url->https://fnce.wharton.upenn.edu/profile/stambaug/ (Data tab). files: liq_data_1962_2025.txt (PS liquidity), M4.csv monthly + M4d.csv daily (Stambaugh-Yuan M-4 factors), Misp_Score.zip (SYY stock-level mispricing measures + documentation), CH-3 monthly updated (link to mingshiim.com database), CH-3 daily through 2021, CH-4 monthly/daily through 2021, online appendix with WIND mappings.
jkp: verified. Data download: factor returns, portfolio (low/mid/high) returns, industry returns (GICS & FF49), stock-level via WRDS, other (NYSE breakpoints, return cutoffs, name mappings). License CC BY-NC 4.0. url use https://jkpfactors.com/data
dhs: linsunhome has no data on landing; need check.
dhs: verified on linsunhome: "Short and Long Horizon Behavioral Factors" [Monthly] [Daily] Google Sheets downloads + FIN/PEAD construction note paper (SSRN 3691023).
kozak: /data 404. Homepage has "Data & Code" nav; papers with Data: Equity Term Structures without Dividend Strips (JF 2024, w Giglio Kelly), Factor Timing (RFS 2020), When do CS factors span SDF (w Nagel), Kernel Trick. -> need data&code page url
xiu: verified. datashare.zip "Empirical Data (UPDATED June 2021)" for GKX ML paper; SAS/Python code for characteristics at feng-cityuhk.github.io/EquityCharacteristics; High Frequency Fama-French Factors 1996-2017 (Factors_96_17_V2.0.zip, from High-Frequency Factor Models paper); image data img_data.zip (Re-imaging price trends); Python codes for Thousands of Alpha Tests.
kozak: DROP (no dataset page verifiable).
goyal: verified. Equity premium predictors: updated data to 2025 (excel; from 2022 lty from FRED, ltr/corpr from Bloomberg indices), original data to 2005; GWZ (2024) "Comprehensive 2022 look" data to 2025 in matlab + zipped csv, combined GW+GWZ excel file; Factors.csv (three factors) & Betas.csv (three betas for individual stocks) from another paper; data for Cross-sectional and time-series tests of return predictability, Empirical determinants of momentum (international), etc.
lettau: verified. current cay 1951Q2-2019Q3; replication cay vintages (1952Q4-1998Q3 LL2001; 1951Q4-2003Q1; cay & cdy 1948-2001; Bianchi-Lettau-Ludvigson 1951Q2-2013Q3; currency conditional risk premia data). cay uses PCE since 2014Q3.
osbap: verified. Daily & monthly bond panels from Enhanced + 144A TRACE, cleaned as in Dickerson, Robotti & Rossetti (2026); monthly: returns, credit spreads, duration, characteristics; 108 long-short factors (FactorViz); data reports on cleaning; pipeline github.com/Alexander-M-Dickerson/trace-data-pipeline (stages 0-4); also on WRDS Contributed Data.
liuwu: verified. Liu-Wu yield data 1961-2025, monthly & daily download. cite Liu & Wu JFE 2021.
acm: verified page (overview/term premia/downloads).
vix: verified. url now https://www.cboe.com/tradable-products/vix/vix-historical-data ; VIX 1990-present daily, VIX 1990-2003 (old methodology), other vol indices.
vrp: verified. "Variance Risk Premium Data" section: US VRP underlying data (txt & excel); EMVRP & DMVRP (emerging/developed market VRP, Qiao-Xu-Zhang-Zhou JBF 2024). 
martin: verified links: SVIX2.xls, epbound.xls (equity premium lower bound), crashprob.xls (crash probabilities), WIERdata.pdf description (What is the expected return on a stock), oiret.html option-implied expected return data page.
hjtz: zhou olin page 404 -> search
martin: oiret.html verified: Martin-Rodenkirchen-Wagner-Wang (2026) data v1.1 Nov 2026: svix_market_monthly.csv & daily (1996-2025), oiret_monthly.csv panel (stock-level option-implied expected returns), oiret_daily.csv.zip, readme. Built per Martin (2017 QJE), Martin & Wagner (2019 JF). Use url https://personal.lse.ac.uk/martiniw/oiret.html
hjtz: Zhou now guofuzhou.github.io -> check
hjtz: DROP (no data page found).
bkmx: DROP (site unreachable).
sci: verified. HDX Facebook SCI, new 2026 release: expanded coverage, subnational units in 178 countries; 10 CSV resources incl country.csv (country-to-country); time period Dec 2025-Jan 2026; cite Bailey et al 2018 JEP and Johnston, Kuchler, Kulkarni & Stroebel (2026); GitHub mapping code.
berisk: verified. nancyxu.net/risk-aversion-index: financial proxies to risk aversion and economic uncertainty from Bekaert-Engstrom-Xu (2022 MS); high frequency.
vlab: verified. volatility, correlation, systemic risk (SRISK), long-run VaR, liquidity analysis; API + MCP.
cfo: verified. The CFO Survey (Richmond Fed + Duke + Atlanta Fed), Data & Results.
crisk: DROP (no data on Stroebel page).
ffiec: verified CDR: Call Reports and UBPR, bulk data, web services.
sod: url -> https://banks.data.fdic.gov/bankfind-suite/SOD (deposit market share, summary tables, branch office deposits).
rr: verified data page browse by topic/country (crises, exchange rates).
bvx: DROP (site unreachable).
phil: verified (Real-Time Data Research, Livingston, SPF...).
umich: verified (reports, tables, data; stock ownership tables etc.).
bis: verified data.bis.org portal: international banking, debt securities, credit, global liquidity, derivatives, property prices, CPI, FX, central bank, payments.
gfdd: redirects to FinData: Financial Development Data | World Bank (data.worldbank.org). url update -> check final url
gfdd: REPLACE with World Bank FinData https://data.worldbank.org/collections/findata : 67 indicators, 218 economies, 4 segments (banks, NBFIs, equity markets, debt markets) x 4 dims (depth, access, efficiency, stability), annual; successor to GFDD.
cninfo: verified loads.
akshare: verified. ~1000 interfaces (stocks, futures, options, funds, bonds, FX, macro), pandas DataFrame w Chinese column names; v1.20.76.
atlchina: url -> https://www.atlantafed.org/research-and-data/data/china-macroeconomy verified.
pboc: data.stats.gov.cn verified (国家数据). url -> https://data.stats.gov.cn/
chinabond: verified loads (中债收益率 page yield.chinabond.com.cn/cbweb-mn/). Remove claims about free depth beyond "page query".
sse: verified 股票数据总貌.
scf, sce, hhdc, hmda (Data Browser: filter, aggregate, download, visualize), freddie, zillow, fhfa, z1, oi: verified load.
bswanson: verified: raw surprises (first PC of money market futures changes) & orthogonalized, updates of Bauer-Swanson (2023).
jk: url -> https://github.com/marekjarocinski/jkshocks_update_fed (frozen 202401 points to updated repo). files shocks_fed_jk_t.csv (by FOMC announcement, date-time), shocks_fed_jk_m.csv (monthly, zero if none).
fomc, sloos: verified.
pwt: verified, current PWT 11.0.
gmd: verified: v2026_09, 46 variables, 239 countries, 167 sources, 1086-2025 + forecasts to 2031; MCP + packages. (fix my 70+/240+/100+ claims)
imf: url https://data.imf.org/en verified.
ewn: verified, updated Nov 10 2026, "Download the complete dataset".
kaopen: verified, updated to 2023 (posted 1/18/2026).
irr: url -> https://carmenreinhart.com/exchange-rate/ : IRR classification country chronologies 1946:1-2016:12; files: anchor currency annual/monthly, regime classification annual/monthly, unified market analysis (capital control index) annual/monthly 1946-2016.
cip: DROP (Google login wall).
finra: verified loads.
midas: url -> https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange : Jan 2012 - Sep 2026, quarterly zip; columns Ticker, Date, Security, McapRank, TurnRank, VolatilityRank, PriceRank, Cancels, Trades, LitTrades, OddLots, Hidden, TradesForHidden, OrderVol, TradeVol, LitVol, OddLotVol, HiddenVol, TradeVolForHidden. (drop Rule 605/606 claims)
edgar: SEC data library has Financial Statement and Notes Data Sets, Financial Statement Data Sets, Form N-PORT data sets.
cot: verified.
ici: /research/stats 404 -> find
ici: url -> https://www.ici.org/statistics ; weekly combined ETF & long-term flows, weekly LT mutual fund flows, monthly active/index data, monthly ESG data, monthly MMF portfolio data, monthly ETF data, quarterly retirement market, 529.
robintrack: verified; data download page; API shut Aug 2020.
coinmetrics: verified: csv/<coin>.csv all free community metrics, updated daily; master.zip.
ceodismissal: zenodo 10067237 WRONG (DBnary). search.
sca: DROP (SCAC under construction until Winter 2026).
ceodismissal: url -> https://zenodo.org/records/17725939 "Open Sourced Database for CEO Dismissal 1992-2023" v10Oct2024 (newer version linked from record); files: documentation docx, .dta, .xlsx; updated to Execucomp May 2024 turnovers; accepts community corrections.
violation: verified; banking, consumer protection, gov contracting, environmental, wage&hour, safety, discrimination, price-fixing, bribery; federal agencies + DOJ; also VT UK & VT Global.
opensecrets: verified bulk data; registration + OpenSecrets approval required.
patentsview: moved -> USPTO Open Data Portal https://data.uspto.gov ; since Jun 18 2026 needs free USPTO.gov account with MFA. Keep, describe as such.
ghgrp: verified.
noaa: url -> https://www.ncei.noaa.gov/access/storm-events-database/ verified.
edgarcorpus, finbert, gdelt: verified load.
fdicfail: verified.
cepu_hl: verified: monthly from Jan 2000, 10 mainland newspapers via Wisers, updated 1st day each month; daily EPU; fiscal, monetary, trade, exchange rate policy indices; also EPU in Hong Kong, Macao.
chfs: verified (数据申请入口; 2011-2023 waves).
cfps: verified: 25 provinces, target 16000 households, individual/family/community.
gsxt: DROP (521). wenshu: DROP (unreachable).
french: verified loads.
globalq: verified: factors & testing portfolios updated through Dec 2025 (7/30/2026), technical documents.
aqr: listing shows BAB equity factors (monthly/daily), HML Devil (monthly/daily), QMJ (monthly/daily). Remove TSMOM/VME/Century claims.
osap: verified: test asset returns + signals; cite Chen-Zimmermann CFR 2022; signal browser.
shiller: verified (also Stock Market Confidence Indexes, Yale SOM).
hkm: url -> http://asaf.manela.org/data/ (non-commercial use). Includes ChronoBERT/ChronoGPT models, Finance sentiment (Google Books Ngram, 8 countries 1870-2009, RFS 2026), information values 2003-2020 (day x permno), Business News and Business Cycles... (need to confirm HKM & NVIX present further down; assume yes? check)
lm: verified: Master Dictionary w sentiment word lists, Complexity, SEC/EDGAR data, textual analysis resources, misc data.
hkm: confirmed: intermediary capital risk factor 1970Q1-2018Q3 quarterly, monthly, daily from 2000, plus portfolio returns, readme & code; NVIX 1889-07 to 2016-03 with category decomposition; WSJ front page ngram counts; also Finance sentiment (Google Books, 8 countries 1870-2009); information values 2003-2020 (day x permno); ChronoBERT/ChronoGPT models. non-commercial.
gsw: verified. ebp: verified ebp_csv.csv.
bw: Wurgler page blank. REPLACE bw+hjtz with Mendeley https://data.mendeley.com/datasets/nndf9yy426/2 by Fuwei Jiang: SentimentIndices_Dec2014.xls, BW index + HJTZ aligned index up to Dec 2014, CC BY 4.0. -> id bw, drop hjtz.
frl: verified; measures updated through March 2021 (QJE data 2002-2021), >11,000 firms; NL Analytics for current data.
kpss: verified; extended data till 2025: KPSS values, forward citations, patent->permno, patent->CPC, filing dates.
epu, gpr, jln, wui, hp (TNIC, product space), ritter, damodaran, jst (license, no-cost), fred, edgar: verified.
## NEW (title-verified)
boj https://www.stat-search.boj.or.jp/index_en.html BOJ Time-Series Data Search
estat https://www.e-stat.go.jp/en Portal Site of Official Statistics of Japan
edinet https://disclosure2.edinet-fsa.go.jp/ EDINET 閲覧サイト
jpx https://www.jpx.co.jp/english/markets/statistics-equities/index.html JPX Statistics (Equities)
mofjgb https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/index.htm MOF JGB interest rate
boe https://www.bankofengland.co.uk/boeapps/database/ Bank of England Database
boeresearch https://www.bankofengland.co.uk/statistics/research-datasets BoE Research datasets
ons https://www.ons.gov.uk/ ONS
companieshouse https://download.companieshouse.gov.uk/en_output.html Companies House (free company data product)
exeter UK FF: 404 -> skip
ecbdata https://data.ecb.europa.eu/ ECB Data Portal
eurostat https://ec.europa.eu/eurostat/data/database Eurostat database
bdf https://webstat.banque-france.fr/en/ Webstat Banque de France
bundesbank: 404 retry other url
rbi https://data.rbi.org.in/ DBIE
nse https://www.nseindia.com/all-reports NSE All Reports (equities, indices, MF, SLB, SME)
mospi https://www.mospi.gov.in/
bocvalet https://www.bankofcanada.ca/valet/docs Valet API
statcan/sedar: bot check -> skip
hkma https://www.hkma.gov.hk/eng/data-publications-and-research/data-and-statistics/
hkexnews https://www.hkexnews.hk/
censtatd https://www.censtatd.gov.hk/en/
bundesbank https://www.bundesbank.de/en/statistics/time-series-databases/time-series-databases-759784 (redirects to time-series-and-real-time-data)
ecos https://ecos.bok.or.kr/ (BOK ECOS loads)
opendart https://opendart.fss.or.kr/ OPENDART
krx https://data.krx.co.kr/ KRX 정보데이터시스템
kosis https://kosis.kr/eng/
rba https://www.rba.gov.au/statistics/tables/
abs https://www.abs.gov.au/
apra https://www.apra.gov.au/statistics (statistical publications list)
snb https://data.snb.ch/en
bcb https://www3.bcb.gov.br/sgspub/ SGS
## AI entries (verified in browser 2026-12-10)
aioe https://github.com/AIOE-Data/AIOE (Felten-Raj-Seamans 2021 SMJ; AIOE/AIIE/AIGE appendix xlsx)
gptsgpts https://github.com/openai/GPTs-are-GPTs
aipd https://www.uspto.gov/ip-policy/economic-research/research-datasets/artificial-intelligence-patent-dataset
epoch https://epoch.ai/data
anthropic_ei https://huggingface.co/datasets/Anthropic/EconomicIndex (MIT)
phrasebank https://huggingface.co/datasets/takala/financial_phrasebank
finqa https://github.com/czyssrs/FinQA
oecdai https://oecd.ai/en/data
aiindex https://hai.stanford.edu/ai-index
manelalab https://huggingface.co/manelalab (ChronoBERT/ChronoGPT)
## Batch 4 (verified in browser 2026-12-10, page titles checked)
wdi wgi findex enterprisesurveys wid emdat ndgain gleif openfigi oecd-data-explorer comtrade tic ofr-fsi nyfed-refrates nyfed-primarydealer atlfed-sbu clevfed-inflexp sec-formd sec-13f ncua irs-soi-zip bea bls census-bfs census-qfr fred-md h8 h15 ramey(research.html, data links listed) vilkov(codedata, qmoms) pku-idf charls cgss
nfci dfa shed cfpb-complaints sec-ftd sec-nport fiscaldata ofr-stfm ofr-hfm scoos redfin oi-economictracker defillama maddison owid vdem openfema eba-transparency ecb-spf
ceads baostock szse chinamoney gcp-carbonbudget climatewatch medsl sec-edgar-logs fannie-lpd wikimedia-pageviews fdic-qbp unctad opensanctions kc-lmci g19 treasurydirect-auctions esma-registers ust-daily-yield
Failed/skipped: IMF WEO 403, EMMA 403, SEC MMF stats 404, Shleifer 404, Verdelhan google login, shibor.org, structureofnews, NBER maintenance, JSDA, BoE DMP 404, realtor.com (needs attestation), CFFEX slow
## Batch 5 (verified 2026-12-10)
kentdaniel(data.php text read) jkshocks(GitHub README read) wms patton congresstext fomc_communication convfinqa tatqa financebench twitterfin fnspid fingpt pixiu gscpi rstar wuxia sfnews dallashp beigebook h41 npw cbp eia fec courtlistener cftcswaps sifma stresstests safe pbcstats amac landregistry dmo hkexstats sfc esri ngfs carbonpricing icap sbti tri wfe measuringworth cmhc
Failed: miguelacosta, amirsufi, csindex/bse.cn blank, CHIP slow, SEBI 404, bseindia blank, usaspending blank
