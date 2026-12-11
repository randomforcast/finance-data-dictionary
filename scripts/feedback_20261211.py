"""2026-12-11: apply Xinyu Cui / LinkedIn feedback.
- add currency factors, Koijen-Yogo demand system, DIME, SEC Form ADV
- Bushee: complement (not substitute) to Thomson 13F type codes
- Baker-Wurgler: link Wurgler's own updated SENTIMENT.xlsx
- per-entry verification dates: 'verified' (link last opened) and 'hand' (date the
  files/variables/coverage text was checked by hand against the source page, or null)
Run from repo root: python3 scripts/feedback_20261211.py
"""
import json
P = "public/data.json"
TODAY = "2026-12-11"
d = json.load(open(P, encoding="utf-8"))
E = d["entries"]
ix = {e["id"]: e for e in E}

# 1. verification fields for every entry: all links were opened on 2026-12-10, no entry hand-checked yet
for e in E:
    e.setdefault("verified", "2026-12-10")
    e.setdefault("hand", None)

# 2. Bushee
b = ix["bushee"]
b.pop("freealt", None)
b["papers"] = "Bushee (1998 TAR; 2001 CAR); Abarbanell, Bushee & Raedy (2003 JB); Bushee & Goodman (2007 JAR); Blouin, Bushee & Sikes (2017 TAR)"
b["vars"] = [["机构投资者类型（法律类型）", "Institution type (legal type)"], ["短期机构持股", "Transient ownership"], ["准指数型持股", "Quasi-indexer ownership"], ["专注型持股", "Dedicated ownership"], ["税收敏感机构", "Tax-sensitive institutions"]]
b["zh"].update({
    "what": "按交易行为给 13F 机构分类（短期型 / 准指数型 / 专注型，另有投资风格和税收敏感性），并附一份修正过的法律类型代码。它与 Thomson 13F 的类型代码是互补关系，不是替代：Thomson 按法律类型分（银行、保险、投资公司等），Bushee 按交易行为分。使用时仍需 13F 持仓数据。",
    "files": [
        "iiclass.txt（机构-年）：mgrno（Spectrum 机构编号）、管理人编号版本、permanent key、year",
        "type：修正后的法律类型（BNK 银行信托、INS 保险、INV 投资公司、IIA 独立投顾、CPS 企业养老金、PPS 公共养老金、UFE 大学与基金会、MSC 其他）。Thomson 的类型代码 1998 年后不可靠，此字段对此做了修正",
        "TRA / QIX / DED 交易行为分类及其“永久”版本（取各年众数）",
        "投资风格（LVA/LGR/SVA/SGR）、成长风格（GRO/VAL/G&I）、税收敏感性（TSI/TII，1991 年起）",
    ],
    "uses": [
        "短期型机构持股与研发投入、盈余管理（Bushee 1998）",
        "准指数型机构与公司治理",
        "与 Thomson 法律类型同时使用：同一法律类型内比较不同交易行为的机构",
    ],
    "ids": "以 mgrno + 管理人编号版本 + year 为键，并入 Thomson/WRDS 13F 持仓计算各类机构持股比例。作者提醒不要只用 mgrno（编号会被重复使用）。",
    "ver": "每年更新（2026 年 7 月更新至 2025 年）。",
    "cite": "引用 Bushee (1998, 2001) 及对应分类的原始论文。",
})
b["en"].update({
    "what": "Classifies 13F institutions by trading behaviour (transient, quasi-indexer, dedicated; also investment style and tax sensitivity) and adds a corrected legal-type code. It complements, not replaces, the Thomson 13F type code: Thomson classifies by legal type (banks, insurers, investment companies and so on), Bushee by trading behaviour. You still need 13F holdings to use it.",
    "files": [
        "iiclass.txt (institution-year): mgrno (Spectrum manager number), manager number version, permanent key, year",
        "type: corrected legal type (BNK bank trust, INS insurer, INV investment company, IIA independent adviser, CPS corporate pension, PPS public pension, UFE university/foundation endowment, MSC other). Thomson type codes are unreliable after 1998; this field corrects them",
        "TRA / QIX / DED behavioural classification and a 'permanent' (modal) version",
        "Investment style (LVA/LGR/SVA/SGR), growth style (GRO/VAL/G&I), tax sensitivity (TSI/TII, from 1991)",
    ],
    "uses": [
        "Transient ownership and R&D or earnings management (Bushee 1998)",
        "Quasi-indexers and governance",
        "Use with Thomson legal types: compare institutions with different trading behaviour within the same legal type",
    ],
    "ids": "Key on mgrno + manager number version + year and merge into Thomson/WRDS 13F holdings to compute ownership by group. The author warns against using mgrno alone (numbers are recycled).",
    "ver": "Updated yearly (July 2026 update runs to 2025).",
    "cite": "Cite Bushee (1998, 2001) and the paper behind each classification.",
})
b["verified"] = TODAY; b["hand"] = TODAY

# 3. Baker-Wurgler
w = ix["bw"]
w["url"] = "https://pages.stern.nyu.edu/~jwurgler/main.htm"
w["zh"].update({
    "name": "Baker-Wurgler 投资者情绪指数",
    "what": "Jeffrey Wurgler 主页上持续更新的 Baker-Wurgler 情绪指数（SENTIMENT.xlsx），由封闭式基金折价、IPO 数量与首日收益、股票发行占比等代理变量的第一主成分构造，目前到 2025 年 12 月。Huang-Jiang-Tu-Zhou (2015) 的 PLS 对齐情绪指数另见 Mendeley 版本（到 2014 年 12 月）。",
    "files": [
        "SENTIMENT.xlsx：BW 情绪指数月度序列，1965.07–2025.12",
        "同页其他文件：S&P 500 成分调入调出（1976–2000）、新发行中股权占比（1927–2007）、长期债务占比（1945–2004）、行业投资对增加值弹性（65 国）",
        "HJTZ 对齐情绪指数：data.mendeley.com/datasets/nndf9yy426/2（SentimentIndices_Dec2014.xls，止于 2014.12）",
    ],
    "cov": "1965.07–2025.12",
    "fmt": "XLSX",
    "ver": "作者主页不定期更新；论文中注明下载日期，旧版本数值可能因修订不同。",
    "cite": "引用 Baker & Wurgler (2006 JF; 2007 JEP)。",
})
w["en"].update({
    "name": "Baker-Wurgler investor sentiment index",
    "what": "The Baker-Wurgler sentiment index kept up to date on Jeffrey Wurgler's homepage (SENTIMENT.xlsx), the first principal component of closed-end fund discount, IPO volume and first-day returns, equity share in new issues and related proxies; now to December 2025. The Huang-Jiang-Tu-Zhou (2015) PLS aligned index is on Mendeley (to Dec 2014).",
    "files": [
        "SENTIMENT.xlsx: monthly BW index, Jul 1965–Dec 2025",
        "Also on the page: S&P 500 additions and deletions (1976–2000), equity share in new issues (1927–2007), long-term share of debt issues (1945–2004), industry investment–value added elasticities (65 countries)",
        "HJTZ aligned index: data.mendeley.com/datasets/nndf9yy426/2 (SentimentIndices_Dec2014.xls, ends Dec 2014)",
    ],
    "cov": "Jul 1965–Dec 2025",
    "fmt": "XLSX",
    "ver": "Updated from time to time on the author's page; record your download date, as values can be revised.",
    "cite": "Cite Baker & Wurgler (2006 JF; 2007 JEP).",
})
w["papers"] = "Baker & Wurgler (2006 JF; 2007 JEP); Huang, Jiang, Tu & Zhou (2015 RFS)"
w["pit"] = ["look", "rev"]
w["verified"] = TODAY; w["hand"] = TODAY

# 4. new entries
def new(**k):
    base = dict(snip="", teach=False, pit=[], nonfin=False, ai=False, batch=4,
                check=["已核实链接", "Link verified"], verified=TODAY, hand=TODAY)
    base.update(k); return base

N = [
new(id="currfactors", cat="factor", url="https://www.currencyfactors.com/currency-data",
    prov="Pasquale Della Corte & Steven Riddiough",
    papers="Della Corte & Riddiough (2026 ARFE, “Currency Speculation”); Lustig, Roussanov & Verdelhan (2011 RFS); Menkhoff, Sarno, Schmeling & Schrimpf (2012 JF, 2017 RFS)",
    mkt=["全球", "Global"], countries=["GL"], score=8, start=1976, teach=True, pit=["rev"],
    vars=[["美元因子", "Dollar factor"], ["套息交易收益", "Carry trade returns"], ["汇率动量", "Currency momentum"], ["汇率价值因子", "Currency value"], ["外汇波动率因子", "FX volatility factor"]],
    zh=dict(name="货币因子与货币组合（Della Corte-Riddiough）",
        what="按远期升贴水、实际汇率、过去收益、波动率、偏度和峰度给货币排序形成的月度组合与多空因子，分交易成本前后两个版本，可直接用于外汇资产定价检验。",
        files=["13 组策略：Dollar、Dollar Carry、Carry、Value、1/3/6/12 个月动量、Volatility、Skewness、Kurtosis，以及因子汇总与组合策略（Factors、Combined）",
               "每组含排序组合与多空因子收益",
               "两个版本：交易成本前（中间价）与交易成本后（按报价价差的 25% 扣除）",
               "6 个货币样本：全部、资本账户开放、浮动汇率、高交易量、G20、G10"],
        uses=["检验套息、动量、价值等外汇异象及其风险解释",
              "作为外汇定价因子解释国际资产收益",
              "教学：复制 Lustig-Roussanov-Verdelhan 美元与套息因子"],
        cov="1976.01–2026.09", freq="月", fmt="XLSX（Google Sheets 导出）",
        ids="月度时间序列，按月末日期合并；组合在 t 月末用滞后一个交易日的信号构建，持有到 t+1 月末。",
        ver="作者计划定期更新；论文中注明下载日期。",
        cite="可免费用于学术研究，需引用 Della Corte & Riddiough (2026)。"),
    en=dict(name="Currency factors and portfolios (Della Corte-Riddiough)",
        what="Monthly currency portfolios and long-short factors sorted on forward discount, real exchange rate, past returns, volatility, skewness and kurtosis, before and after transaction costs; ready for FX asset pricing tests.",
        files=["13 strategies: Dollar, Dollar Carry, Carry, Value, 1/3/6/12-month Momentum, Volatility, Skewness, Kurtosis, plus Factors and Combined",
               "Each with sorted portfolios and a long-short factor",
               "Two versions: gross (mid quotes) and net of costs (25% of the quoted bid-ask spread)",
               "Six currency samples: All, Open capital account, Floating regime, High turnover, G20, G10"],
        uses=["Test carry, momentum and value anomalies in FX and their risk explanations",
              "Use FX factors to price international asset returns",
              "Teaching: replicate the Lustig-Roussanov-Verdelhan dollar and carry factors"],
        cov="Jan 1976–Sep 2026", freq="Monthly", fmt="XLSX (Google Sheets export)",
        ids="Monthly time series, merge on month-end date. Portfolios formed at month-end t on signals lagged one business day, held to month-end t+1.",
        ver="Authors plan regular updates; record your download date.",
        cite="Free for academic use; cite Della Corte & Riddiough (2026).")),
new(id="koijenyogo", cat="inst", url="https://koijen.net/code-and-data.html",
    prov="Ralph Koijen (Chicago Booth) & Motohiro Yogo (Princeton)",
    papers="Koijen & Yogo (2019 JPE, “A Demand System Approach to Asset Pricing”); Koijen, Richmond & Yogo (2024 REStud); Koijen & Yogo (2026 JPE, global demand system)",
    mkt=["美国", "US"], countries=["US", "GL"], score=8.5, start=1980, pit=["def"],
    vars=[["机构需求弹性", "Institutional demand elasticity"], ["修正机构类型", "Corrected institution type"], ["市值工具变量", "Instrument for market equity"], ["长期预期收益", "Long-run expected returns"]],
    zh=dict(name="Koijen-Yogo 需求系统资产定价代码与数据",
        what="需求系统资产定价（demand system asset pricing）的作者代码与衍生数据：用 13F 持仓估计机构对股票特征的需求函数，并做反事实分析。持仓和价格原始数据（Thomson 13F、CRSP、Compustat）需自己从 WRDS 获取。",
        files=["Koijen 主页：JPE 2019 代码（估计、数据构建、反事实）及衍生数据：流动性指标、市值工具变量、修正后的机构管理人代码与类型、长期预期收益（Dropbox 文件夹）",
               "Yogo 主页：同样的修正机构类型、工具变量、流动性、长期预期收益 Excel；JPE 期刊补充材料中的复制文件",
               "相关复制包：Koijen-Richmond-Yogo (2024 REStud) Zenodo 10.5281/zenodo.8192998；Koijen-Yogo 全球需求系统 (2026 JPE) Harvard Dataverse 10.7910/DVN/9KNRFO"],
        uses=["估计机构需求弹性与价格冲击（需求驱动的资产定价）",
              "识别哪些投资者对估值和预期收益最重要",
              "用修正机构类型替代 Thomson 1998 年后不可靠的类型代码"],
        cov="美国机构持仓，约 1980 年起（以复制包为准）", freq="季", fmt="代码 + Excel/数据文件",
        ids="机构以 13F mgrno 识别，股票以 CRSP PERMNO 识别；季度。",
        ver="随论文复制包固定；后续论文各有独立复制包。",
        cite="引用 Koijen & Yogo (2019) 及所用后续论文。"),
    en=dict(name="Koijen-Yogo demand system code and data",
        what="Authors' code and derived data for demand system asset pricing: estimate institutions' demand for stock characteristics from 13F holdings and run counterfactuals. Raw holdings and price data (Thomson 13F, CRSP, Compustat) must come from WRDS.",
        files=["Koijen's page: JPE 2019 code (estimation, data construction, counterfactuals) and derived data: liquidity measures, instrument for market equity, corrected manager codes and types, long-horizon expected returns (Dropbox folder)",
               "Yogo's page: Excel with corrected institution types, the instrument, liquidity and long-run expected returns; JPE supplementary replication files",
               "Related packages: Koijen-Richmond-Yogo (2024 REStud) Zenodo 10.5281/zenodo.8192998; Koijen-Yogo global demand system (2026 JPE) Harvard Dataverse 10.7910/DVN/9KNRFO"],
        uses=["Estimate institutional demand elasticities and price impact (demand-based asset pricing)",
              "Identify which investors matter for valuations and expected returns",
              "Replace Thomson type codes, unreliable after 1998, with corrected institution types"],
        cov="US institutional holdings, from about 1980 (see package)", freq="Quarterly", fmt="Code + Excel/data files",
        ids="Institutions by 13F mgrno, stocks by CRSP PERMNO; quarterly.",
        ver="Fixed with each paper's replication package.",
        cite="Cite Koijen & Yogo (2019) and any follow-up paper you use.")),
new(id="dime", cat="corp", url="https://data.stanford.edu/dime",
    prov="Adam Bonica (Stanford)",
    papers="Bonica (2014 AJPS, “Mapping the Ideological Marketplace”); Bonica (2016 DIME Plus)",
    mkt=["美国", "US"], countries=["US"], score=8, start=1979, nonfin=True,
    vars=[["政治捐款", "Campaign contributions"], ["CFscore 意识形态得分", "CFscore ideology"], ["高管与董事政治倾向", "Executive and director partisanship"]],
    zh=dict(name="DIME 政治捐款与意识形态数据库（Bonica）",
        what="美国 1979–2024 年地方、州和联邦选举超过 8.5 亿笔个人与机构政治捐款，并给每个候选人和捐款人估计意识形态得分（CFscore）。金融研究常用于测度 CEO、董事、基金经理和公司 PAC 的政治倾向。",
        files=["逐笔捐款记录：偶数年 .csv.gz（1980–2024），另有总统、州长、司法选举分组文件",
               "汇总 CFscore：候选人/接收方文件与捐款人/PAC 文件（.csv.gz 或 .rdata）",
               "完整 v4.0 SQLite 数据库与 R 示例脚本；稀疏捐款矩阵",
               "精选人群：联邦法官、财富 500 强董事与 CEO、州最高法院法官、联邦任命官员等",
               "DIME Plus：国会投票、国会记录文本、法案与提案（2003–2014）"],
        uses=["高管/董事政治倾向与公司政策、ESG、投资决策",
              "公司 PAC 捐款与政治关联价值",
              "基金经理与分析师党派性"],
        cov="1979–2024 选举周期", freq="逐笔 / 选举周期", fmt="CSV.gz、RData、SQLite",
        ids="以捐款人 ID（bonica.cid）和候选人 ID 连接；与公司数据需按雇主名称或姓名模糊匹配。",
        ver="公开版 4.0（2024）；部分 CRP/NIMSP 数据需邮件联系作者获取。",
        cite="ODC-BY 1.0；引用 Bonica (2024) DIME Public version 4.0。"),
    en=dict(name="DIME: Database on Ideology, Money in Politics, and Elections (Bonica)",
        what="Over 850 million itemised contributions by individuals and organisations to US local, state and federal races, 1979–2024, with ideology scores (CFscores) for every candidate and donor. In finance it measures the partisanship of CEOs, directors, fund managers and corporate PACs.",
        files=["Itemised contribution records: .csv.gz for even years 1980–2024, plus presidential, gubernatorial and judicial files",
               "Aggregate CFscores: candidate/recipient and donor/PAC files (.csv.gz or .rdata)",
               "Full v4.0 SQLite database with an example R script; sparse contribution matrix",
               "Curated sets: federal judges, Fortune 500 directors and CEOs, state supreme court justices, federal appointees",
               "DIME Plus: congressional votes, Congressional Record text, bills and amendments (2003–2014)"],
        uses=["Executive and director partisanship and corporate policy, ESG, investment",
              "Corporate PAC giving and the value of political connections",
              "Partisanship of fund managers and analysts"],
        cov="1979–2024 election cycles", freq="Transaction / cycle", fmt="CSV.gz, RData, SQLite",
        ids="Link via donor ID (bonica.cid) and candidate ID; matching to firms needs employer or name matching.",
        ver="Public version 4.0 (2024); some CRP/NIMSP records require emailing the author.",
        cite="ODC-BY 1.0; cite Bonica (2024), DIME Public version 4.0.")),
new(id="formadv", cat="inst", url="https://www.sec.gov/foia-services/frequently-requested-documents/form-adv-data",
    prov="U.S. SEC",
    papers="Dimmock & Gerken (2012 JFE); Dimmock, Gerken & Graham (2018 JF)",
    mkt=["美国", "US"], countries=["US"], score=8, start=2000,
    vars=[["投资顾问管理资产", "Adviser AUM"], ["私募基金规模", "Private fund size"], ["客户类型", "Client types"], ["违规披露", "Disciplinary disclosures"], ["利益冲突", "Conflicts of interest"]],
    zh=dict(name="SEC Form ADV 投资顾问数据",
        what="在 SEC 注册的投资顾问与豁免报告顾问（含对冲基金、私募股权管理人）提交的 Form ADV 申报数据：规模、客户、费用、私募基金、违规记录与利益冲突。对冲基金与资产管理研究常用。",
        files=["Form ADV Part 1 历史申报（.csv 多表，2000.10–2024.12）：规模、客户、雇员、费用、是否管理私募基金、违规披露等，需按申报 ID 连接各表",
               "Part 2 说明书（PDF，按月打包）与映射 .csv；Part 3 / Form CRS（2020 年起）",
               "Form ADV-W 注销申报（2000–2024）",
               "另一页面：每月注册投资顾问与豁免报告顾问快照（2006 年起，XLSX/ZIP，列对应 Form ADV 各项）",
               "2025 年起的申报在 adviserinfo.sec.gov（IAPD）"],
        uses=["对冲基金与私募基金管理人的规模、客户结构和运营风险",
              "投资顾问违规、欺诈预测与监管",
              "收费结构与利益冲突"],
        cov="2000.10 起；月度快照 2006 起", freq="申报 / 月", fmt="CSV、XLSX、PDF（ZIP）",
        ids="SEC 文件号（801-/802-）与 CRD 号；与 13F 需按名称或 CIK 匹配。",
        ver="历史文件按期打包；州注册顾问不在内（由 FINRA/州监管机构持有）。",
        cite="美国政府公开数据。"),
    en=dict(name="SEC Form ADV investment adviser data",
        what="Form ADV filings of SEC-registered investment advisers and exempt reporting advisers (including hedge fund and private equity managers): size, clients, fees, private funds, disciplinary history and conflicts. Widely used in hedge fund and asset management research.",
        files=["Form ADV Part 1 history (.csv tables, Oct 2000–Dec 2024): size, clients, employees, fees, private fund activity, disciplinary disclosures; tables linked by filing ID",
               "Part 2 brochures (PDF, monthly zips) with mapping .csv; Part 3 / Form CRS (from 2020)",
               "Form ADV-W withdrawals (2000–2024)",
               "Separate page: monthly snapshots of registered and exempt reporting advisers (from 2006, XLSX/ZIP, columns follow Form ADV items)",
               "Filings from 2025 are on adviserinfo.sec.gov (IAPD)"],
        uses=["Size, client base and operational risk of hedge fund and private fund managers",
              "Adviser misconduct, fraud prediction and regulation",
              "Fee structures and conflicts of interest"],
        cov="Oct 2000–; monthly snapshots from 2006", freq="Filing / monthly", fmt="CSV, XLSX, PDF (zip)",
        ids="SEC file number (801-/802-) and CRD number; match to 13F by name or CIK.",
        ver="Historical files are released in bundles; state-registered advisers are excluded (held by FINRA/state regulators).",
        cite="US government public data.")),
]
ids = {e["id"] for e in E}
for n in N:
    assert n["id"] not in ids, n["id"]
    E.append(n)

# 5. factor comparison row
if not any(r[-1] == "currfactors" for r in d["factors"]):
    d["factors"].append(["Currency factors (Della Corte-Riddiough)", "Dollar, Carry, Value, Momentum, Volatility…",
        "按远期升贴水、实际汇率、过去收益、波动率等给货币排序的多空因子，含交易成本前后版本", "Long-short currency factors sorted on forward discount, real exchange rate, past returns, volatility; gross and net of costs",
        "全球货币 1976–", "Global currencies 1976–", "月", "M", "currfactors"])

# 6. changelog
d["changes"] = [
    [TODAY, "每个条目显示“链接核实日期”，逐项人工核对过文件、变量和覆盖期的条目另标“人工核对”及日期", "Every entry now shows the date its link was last checked; entries whose files, variables and coverage were checked by hand against the source are flagged “Hand-checked” with a date", None],
    [TODAY, "新增 4 条：货币因子（Della Corte-Riddiough）、Koijen-Yogo 需求系统代码与数据、DIME 政治捐款数据库、SEC Form ADV 投资顾问数据", "Added 4 entries: currency factors (Della Corte-Riddiough), Koijen-Yogo demand system code and data, DIME campaign finance database, SEC Form ADV adviser data", None],
    [TODAY, "Bushee 机构分类改为与 Thomson 13F 类型代码互补（按交易行为 vs 按法律类型），不再列为免费替代", "Bushee classification now described as a complement to Thomson 13F type codes (trading behaviour vs legal type), no longer listed as a free alternative", "bushee"],
    [TODAY, "Baker-Wurgler 情绪指数改链到 Wurgler 主页的更新版本（至 2025 年 12 月）", "Baker-Wurgler sentiment now links Wurgler's own updated series (to Dec 2025)", "bw"],
] + d["changes"]
d["updated"] = TODAY
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False)
print(len(E), "entries")
