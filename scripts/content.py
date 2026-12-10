# id: (files_zh, uses_zh, en dict)
# en keys: name, what, files, uses, ids, ver, cov, freq, fmt, cite
C={}
def c(id,fz,uz,**en): C[id]=(fz,uz,en)

c("french",
 ["F-F_Research_Data_Factors：Mkt-RF、SMB、HML、RF（日/周/月/年）","F-F_Research_Data_5_Factors_2x3：加 RMW（盈利）、CMA（投资）","F-F_Momentum_Factor（UMD）、短期/长期反转因子","6/25/100 个规模×B/M 等双重排序组合；10 分位单变量组合","5/10/12/17/30/38/48/49 行业组合 + Siccodes 行业定义文件","Developed / Europe / Japan / Asia Pacific / North America 因子与组合","ME、BE/ME 等 NYSE 分位断点（Breakpoints）"],
 ["用 FF3/FF5+UMD 回归计算基金或策略的 alpha","用 25 个 Size-B/M 组合做 GRS 检验或 Fama-MacBeth 测试资产","用 Siccodes48 把 SIC 码映射成 FF48 行业做固定效应","用 NYSE 断点在自己的样本里复制排序，保证和文献可比"],
 name="Kenneth R. French Data Library",what="The standard source for Fama-French factors, sorted portfolios, industry portfolios and NYSE breakpoints, for the US and international regions.",
 files=["F-F_Research_Data_Factors: Mkt-RF, SMB, HML, RF (daily/weekly/monthly/annual)","F-F_Research_Data_5_Factors_2x3: adds RMW (profitability) and CMA (investment)","F-F_Momentum_Factor (UMD), short- and long-term reversal factors","6/25/100 Size x B/M double sorts; decile single sorts","5–49 industry portfolios plus Siccodes industry definition files","Developed, Europe, Japan, Asia Pacific, North America factors and portfolios","NYSE breakpoints for ME, BE/ME, etc."],
 uses=["Compute fund or strategy alphas with FF3/FF5+UMD","Use the 25 Size-B/M portfolios as test assets in GRS or Fama-MacBeth tests","Map SIC codes to FF48 industries for fixed effects with Siccodes48","Replicate sorts in your own sample using NYSE breakpoints"],
 ids="Portfolio/factor level, no firm IDs; merge on date (YYYYMM or YYYYMMDD).",ver="Updated monthly; history changes with CRSP/Compustat revisions. Save the file and note the download date.",
 cov="US 1926–present; international 1990–present",freq="Daily/weekly/monthly/annual",fmt="CSV, TXT (zipped)",cite="Cite Fama & French; values can shift slightly over time with data revisions.")
c("stambaugh",
 ["Pástor-Stambaugh 流动性：总流动性水平、流动性创新、可交易流动性因子（月度）","M-4 模型因子：MKTRF、SMB、MGMT（管理类错误定价）、PERF（绩效类错误定价）","中国因子 CH-3（MKT、SMB、VMG）与 CH-4（加换手率情绪因子 PMO）"],
 ["检验对冲基金、共同基金收益中的流动性风险暴露","用 M-4 替代 FF5 作基准，检验新异象是否只是错误定价","研究 A 股时用 CH-3 计算 alpha，避开壳价值污染的小盘股"],
 name="Robert Stambaugh data (liquidity, mispricing, China factors)",what="Liquidity factor, the M-4 mispricing factor model, and the CH-3/CH-4 China factors.",
 files=["Pástor-Stambaugh liquidity: aggregate level, innovations, traded liquidity factor (monthly)","M-4 factors: MKTRF, SMB, MGMT, PERF","China CH-3 (MKT, SMB, VMG) and CH-4 (adds turnover factor PMO)"],
 uses=["Measure liquidity risk exposure of hedge funds and mutual funds","Use M-4 instead of FF5 as a benchmark for new anomalies","Compute A-share alphas with CH-3, which excludes shell-value small caps"],
 ids="Factor level; merge on month.",ver="The liquidity factor is re-estimated as the sample grows; old values change.",cov="Liquidity 1962–present; China around 2000–present",freq="Monthly",fmt="XLS/TXT",cite="Cite the source paper. This page could not be opened from my environment; check the file list on the page.")
c("globalq",
 ["q 因子：R_MKT、R_ME、R_IA（投资）、R_ROE（盈利）","q5：加 R_EG（预期增长）","Testing portfolios：150+ 个异象的十分位组合收益（Hou-Xue-Zhang 2020 复制）"],
 ["做因子模型竞赛：比较 q5、FF5、M-4 对异象的解释力","用 150+ 异象组合作测试资产","检验新异象在 q5 下是否还有 alpha"],
 name="Global-q: q-factors and q5",what="The q-factor and q5 models, plus decile returns for 150+ replicated anomalies.",
 files=["q-factors: R_MKT, R_ME, R_IA (investment), R_ROE (profitability)","q5: adds R_EG (expected growth)","Testing portfolios: decile returns for 150+ anomalies (Hou-Xue-Zhang 2020)"],
 uses=["Factor model horse races (q5 vs FF5 vs M-4)","Use the anomaly deciles as test assets","Check whether a new anomaly survives q5"],
 ids="Factor level; merge on date. Anomaly portfolios are numbered by decile.",ver="Updated periodically with revisions to history.",cov="1967–present",freq="Daily/weekly/monthly/quarterly/annual",fmt="CSV",cite="Cite the source papers.")
c("aqr",
 ["Betting Against Beta: Equity Factors（美国+国际，日/月）","Quality Minus Junk: Factors","The Devil in HML's Details（HML Devil，用最新价格的价值因子）","Time Series Momentum: Factors（58 个期货/远期合约）","Value and Momentum Everywhere（股票、国家指数、债券、外汇、商品）","Century of Factor Premia；Credit Risk Premium 等"],
 ["用 BAB、QMJ 作控制因子，看新因子是否只是低风险或质量","研究 CTA/管理期货时用 TSMOM 作基准","做跨资产、跨国家的因子检验"],
 name="AQR Datasets",what="Industry-built factors (BAB, QMJ, HML Devil, time-series momentum, value and momentum everywhere) across 20+ countries and asset classes.",
 files=["Betting Against Beta: Equity Factors (US + international, daily/monthly)","Quality Minus Junk: Factors","The Devil in HML's Details (HML Devil)","Time Series Momentum: Factors (58 futures/forwards)","Value and Momentum Everywhere (stocks, country indices, bonds, FX, commodities)","Century of Factor Premia; Credit Risk Premium"],
 uses=["Control for low-risk or quality with BAB and QMJ","Benchmark CTA/managed futures with TSMOM","Run multi-asset, multi-country factor tests"],
 ids="Factor level; merge on date and country.",ver="Updated monthly; methods occasionally change, check version notes.",cov="Mostly from the 1920s–1980s, ongoing",freq="Daily/monthly",fmt="XLSX",cite="Free registration needed; note the version date.")
c("jkp",
 ["153 个特征因子收益（按国家/地区、市值加权或封顶加权）","13 个主题聚类因子（价值、动量、质量、投资、低风险等）","按国家 × 因子 × 频率下载的 CSV"],
 ["检验异象在 93 个国家是否成立","比较新因子与 153 个已有因子的冗余度","作为机器学习资产定价的标准因子集"],
 name="JKP Global Factor Data",what="Returns for 153 characteristic factors and 13 themes in 93 countries. Factor returns are free; underlying characteristics need WRDS.",
 files=["153 factor returns by country/region, value-weighted or capped","13 theme cluster factors (value, momentum, quality, investment, low risk, etc.)","CSV downloads by country x factor x frequency"],
 uses=["Test anomalies in 93 countries","Check a new factor's redundancy against 153 existing ones","Standard factor set for machine-learning asset pricing"],
 ids="Factor level (country x factor x date); characteristics need WRDS PERMNO/GVKEY.",ver="Released with version numbers; cite the version.",cov="US from 1926, international from about 1986",freq="Daily/monthly",fmt="CSV",cite="Cite JKP (2023).")
c("osap",
 ["signed_predictors_dl_wide：公司-月度信号值（PERMNO × yyyymm × 200+ 列）","PredictorPortsFull：每个信号的多空组合与分位组合收益（原论文方法）","SignalDoc：每个信号的原始论文、样本期、构建说明","全部 SAS/Stata/Python 构建代码（GitHub）"],
 ["直接取异象组合做测试资产或控制变量","把公司信号作为机器学习收益预测的特征","把代码迁移到 A 股或其他市场复制异象"],
 name="Open Source Asset Pricing",what="Firm-level values and portfolio returns for 200+ cross-sectional return predictors, with full construction code.",
 files=["signed_predictors_dl_wide: firm-month signals (PERMNO x yyyymm x 200+ columns)","PredictorPortsFull: long-short and quantile returns per signal","SignalDoc: source paper, sample and construction notes per signal","All SAS/Stata/Python construction code (GitHub)"],
 uses=["Use anomaly portfolios as test assets or controls","Use firm signals as ML features","Port the code to other markets such as China"],
 ids="Signals keyed by PERMNO + yyyymm; merge with Compustat through the CCM link table.",ver="Released by version (e.g. 2024); record it.",cov="1926–present (varies by signal)",freq="Monthly",fmt="CSV, Parquet; Python package",cite="Cite Chen & Zimmermann (2022). Signals that need CRSP are provided as code; some firm-level files need a WRDS account.")
c("dhs",
 ["PEAD 因子（盈余公告后漂移，短期行为因子）","FIN 因子（基于股票净发行与复合发行，长期行为因子）","日度与月度序列"],
 ["用 Mkt+PEAD+FIN 三因子行为模型做基准","检验新异象能否被有限注意或过度自信解释"],
 name="Daniel-Hirshleifer-Sun behavioral factors (FIN, PEAD)",what="A short-horizon factor (PEAD) and a long-horizon factor (FIN) forming a three-factor behavioral model.",
 files=["PEAD factor (post-earnings-announcement drift)","FIN factor (net and composite share issuance)","Daily and monthly series"],
 uses=["Use Mkt+PEAD+FIN as a behavioral benchmark","Test whether anomalies reflect limited attention or overconfidence"],
 ids="Factor level; merge on date.",ver="Updated occasionally by the authors.",cov="From 1972, ongoing",freq="Daily/monthly",fmt="CSV/XLSX",cite="The link is my guess at the author's page; check the download location.")
c("bali",
 ["BOND FACTORS：公司债市场、违约、信用、流动性、下行风险因子（Bai-Bali-Wen）","CATFIN：金融业系统性风险指标","LTM：左尾动量因子","FMAX：彩票需求（MAX）因子","FREG：投资者后悔因子","UNCERTAINTY：宏观风险指数","Call/Put/PutCall Asset Excess Returns：按风险中性偏度排序的期权组合","BBW 因子和 UNC-beta 的构建代码"],
 ["公司债横截面定价的基准因子","用 CATFIN 预测经济衰退或作系统性风险控制","研究彩票偏好、对冲基金宏观风险暴露"],
 name="Turan Bali data page",what="Corporate bond factors, a systemic risk measure, several equity factors (left-tail momentum, MAX, regret), a macro risk index and option portfolio returns.",
 files=["BOND FACTORS: bond market, downside risk, credit, liquidity (Bai-Bali-Wen)","CATFIN: systemic risk in the financial sector","LTM: left-tail momentum factor","FMAX: lottery demand factor","FREG: investor regret factor","UNCERTAINTY: macroeconomic risk index","Option portfolios sorted on risk-neutral skewness","Code for BBW factors and UNC-beta"],
 uses=["Benchmark factors for the corporate bond cross-section","Forecast downturns or control for systemic risk with CATFIN","Study lottery preferences or hedge fund macro risk exposure"],
 ids="Factor level; merge on month.",ver="See file dates on the page.",cov="Varies by dataset",freq="Monthly",fmt="XLSX/TXT + code",cite="Cite the source papers. For replication issues with BBW factors see Dickerson, Mueller & Robotti (2023).")
c("kozak",
 ["约 50 个异象的管理组合（managed portfolio）收益","约 80 个 WRDS 财务比率排序组合（推测）","日度与月度"],
 ["估计高维随机贴现因子（SDF）","比较稀疏因子模型与特征主成分模型"],
 name="Serhiy Kozak anomaly portfolios",what="Managed portfolio returns for about 50 anomalies used to estimate a shrinkage SDF.",
 files=["Managed portfolio returns for about 50 anomalies","About 80 WRDS financial-ratio portfolios (my guess)","Daily and monthly"],
 uses=["Estimate a high-dimensional SDF","Compare sparse factor models with characteristic PCs"],
 ids="Portfolio level; merge on date.",ver="See the page.",cov="From the 1960s",freq="Daily/monthly",fmt="CSV",cite="File list not verified.")
c("xiu",
 ["datashare：94 个公司特征（如 mvel1、beta、bm、mom12m、ill、retvol），PERMNO × 月（据公开资料）","8 个宏观预测变量（dp、ep、bm、ntis、tbl、tms、dfy、svar）","其他论文复制数据"],
 ["复制 Gu-Kelly-Xiu 的神经网络、随机森林收益预测","作为机器学习方法论文和课程的基准数据"],
 name="Dacheng Xiu data page (Gu-Kelly-Xiu characteristics)",what="The 94 stock characteristics and macro predictors used in Gu-Kelly-Xiu (2020), plus replication data for other papers.",
 files=["datashare: 94 characteristics (mvel1, beta, bm, mom12m, ill, retvol...), PERMNO x month (from public sources)","8 macro predictors (dp, ep, bm, ntis, tbl, tms, dfy, svar)","Replication data for other papers"],
 uses=["Replicate the Gu-Kelly-Xiu neural net and random forest forecasts","Benchmark data for ML methods papers and courses"],
 ids="PERMNO + month (my guess); returns need CRSP.",ver="Fixed sample (my guess).",cov="From 1957 (my guess)",freq="Monthly",fmt="CSV",cite="Contents and licence not verified on the page.")
c("goyal",
 ["PredictorData（xlsx，月/季/年三张表）：Index（S&P500）、D12、E12、b/m、tbl、AAA、BAA、lty、ntis、Rfree、infl、ltr、corpr、svar、csp 等","Goyal-Welch-Zafirov (2024) 新增的 20+ 个预测变量（推测）"],
 ["检验某个变量能否在样本外预测股权溢价（Campbell-Thompson R²）","构造宏观控制变量：违约利差 BAA−AAA、期限利差 lty−tbl","做预测组合或机器学习方法的基准"],
 name="Amit Goyal data (Welch-Goyal predictors)",what="The standard predictor dataset for equity premium prediction, updated to recent years.",
 files=["PredictorData (monthly, quarterly, annual sheets): Index, D12, E12, b/m, tbl, AAA, BAA, lty, ntis, Rfree, infl, ltr, corpr, svar, csp","20+ additional predictors from Goyal-Welch-Zafirov (2024) (my guess)"],
 uses=["Test out-of-sample predictability (Campbell-Thompson R²)","Build macro controls such as default and term spreads","Benchmark forecast combination or ML methods"],
 ids="Time series; merge on year-month.",ver="Updated yearly; definitions occasionally change, save versions.",cov="From 1871 (monthly from 1926)",freq="Monthly/quarterly/annual",fmt="XLSX",cite="Cite Welch & Goyal (2008).")
c("shiller",
 ["ie_data.xls：S&P 综合指数价格 P、股息 D、盈利 E、CPI、10 年期利率 GS10、CAPE、超额 CAPE 收益率","美国房价指数长序列（另一文件）"],
 ["用 CAPE 或 D/P 预测长期收益","泡沫与估值研究的长样本"],
 name="Robert Shiller online data",what="Long-run US stock prices, dividends, earnings, CPI, interest rates and CAPE.",
 files=["ie_data.xls: S&P price P, dividend D, earnings E, CPI, GS10, CAPE, excess CAPE yield","Long-run US home price index (separate file)"],
 uses=["Forecast long-horizon returns with CAPE or D/P","Long samples for bubble and valuation research"],
 ids="Time series; merge on year-month.",ver="Updated irregularly; recent months are estimates.",cov="1871–present",freq="Monthly",fmt="XLS",cite="Cite the Shiller data page.")
c("lettau",["cay 消费-财富比（季度，含最新估计版本）","其他论文数据"],["用 cay 预测股票超额收益","在条件 CAPM/CCAPM 中作状态变量"],
 name="Martin Lettau data (cay)",what="The consumption-wealth ratio cay and its updates.",files=["cay (quarterly, latest vintage)","Data for other papers"],uses=["Forecast excess stock returns with cay","State variable in conditional CAPM/CCAPM"],
 ids="Time series; merge on quarter.",ver="cay is re-estimated with new data; history changes.",cov="From 1952",freq="Quarterly",fmt="XLSX/CSV",cite="Link is my guess at the page.")
c("hkm",
 ["He_Kelly_Manela_Factors：intermediary_capital_ratio、intermediary_capital_risk_factor、intermediary_value_weighted_investment_return、intermediary_leverage_ratio_squared（月/季）","NVIX：新闻隐含波动率总指数及战争、政府、金融中介、股市等分项"],
 ["检验中介资本风险能否解释股票、债券、期权、CDS、商品、外汇收益","用 NVIX 研究灾难风险和战争对收益的影响"],
 name="He-Kelly-Manela intermediary factor and NVIX (Asaf Manela)",what="Primary dealer capital ratio and intermediary risk factor, and NVIX, a news-implied volatility index built from WSJ front pages.",
 files=["He_Kelly_Manela_Factors: intermediary_capital_ratio, intermediary_capital_risk_factor, value-weighted investment return, leverage ratio squared","NVIX total and category indices (war, government, intermediation, stock markets)"],
 uses=["Test intermediary pricing across stocks, bonds, options, CDS, commodities and FX","Study disaster risk and wars with NVIX"],
 ids="Time series; merge on month/quarter.",ver="Ongoing updates.",cov="Intermediary from 1970; NVIX from 1890",freq="Monthly/quarterly",fmt="CSV",cite="Cite the source papers.")
c("osbap",
 ["清洗后的 TRACE 公司债月度收益（含应计利息、违约处理）","债券特征：评级、期限、久期、信用利差、规模","公司债因子与已发表因子的复制结果","Python 清洗代码"],
 ["免费做公司债横截面研究（TRACE 原始数据需订阅）","股债联合定价、债券动量与反转"],
 name="Open Source Bond Asset Pricing",what="Cleaned TRACE corporate bond returns, characteristics and factors, with cleaning code.",
 files=["Cleaned monthly TRACE bond returns (accrued interest, defaults handled)","Bond characteristics: rating, maturity, duration, spread, size","Bond factors and replications of published factors","Python cleaning code"],
 uses=["Corporate bond cross-section research without a TRACE subscription","Joint stock-bond pricing, bond momentum and reversal"],
 ids="Bonds keyed by 9-digit CUSIP; link to stocks via issuer CUSIP or the WRDS bond link.",ver="Released by version.",cov="From 2002",freq="Monthly",fmt="CSV",cite="Replication package also on Mendeley Data (n66rp59tr7).")
c("gsw",
 ["feds200628.csv：SVENY01–SVENY30（零息收益率）、SVENF（远期）、SVENPY（平价收益率）、BETA0–3、TAU1–2（Svensson 参数）","TIPS 实际收益率曲线（feds200805）"],
 ["计算债券超额收益、期限溢价","货币政策公告日的利率事件研究","用 SVENY10−SVENY02 等构造期限利差"],
 name="Fed Gürkaynak-Sack-Wright Treasury yield curve",what="Daily fitted zero-coupon, forward and par Treasury yields (1–30 years).",
 files=["feds200628.csv: SVENY01–30 (zero yields), SVENF (forwards), SVENPY (par yields), BETA0–3, TAU1–2","TIPS real yield curve (feds200805)"],
 uses=["Compute bond excess returns and term premia","Event studies of rates around FOMC announcements","Build term spreads"],
 ids="Time series; merge on date.",ver="Updated daily; parameters occasionally revised.",cov="1961–present",freq="Daily",fmt="CSV/XLS",cite="")
c("liuwu",["1–360 个月零息收益率（非参数核方法）","月末与日度版本"],["作为 Fama-Bliss（CRSP 订阅）的免费替代算债券收益","短端和长端拟合误差更小，适合期限结构模型"],
 name="Liu-Wu Treasury yield curve",what="Nonparametric kernel-smoothed zero-coupon yields with smaller fitting errors at the short and long ends.",files=["Zero yields for maturities 1–360 months","Month-end and daily versions"],uses=["Free substitute for Fama-Bliss (CRSP)","Term structure modelling"],
 ids="Time series.",ver="Updated irregularly.",cov="1961–present",freq="Monthly/daily",fmt="XLSX",cite="")
c("acm",["ACMTermPremium：ACMTP01–ACMTP10（期限溢价）、ACMY（拟合收益率）、ACMRNY（风险中性收益率）","纽约联储其他指标：CMDI 公司债市场压力、GSCPI 全球供应链压力"],["把长期利率分解为预期短期利率和期限溢价","研究量化宽松对期限溢价的影响"],
 name="NY Fed ACM term premia and other indicators",what="Adrian-Crump-Moench term premia and other NY Fed indicators.",files=["ACMTermPremium: ACMTP01–10, ACMY, ACMRNY","Other NY Fed series: Corporate Bond Market Distress Index, Global Supply Chain Pressure Index"],uses=["Decompose long yields into expected short rates and term premia","Study QE effects on term premia"],
 ids="Time series.",ver="Ongoing.",cov="1961–present",freq="Daily/monthly",fmt="XLSX/CSV",cite="")
c("ebp",["ebp_csv：date、gz_spread（GZ 信用利差）、ebp（超额债券溢价）、est_prob（12 个月衰退概率）"],["衡量信贷市场风险偏好，作金融状况状态变量","预测衰退和宏观活动"],
 name="Gilchrist-Zakrajšek excess bond premium (EBP)",what="The GZ credit spread and the excess bond premium net of default risk, updated by the Fed.",files=["ebp_csv: date, gz_spread, ebp, est_prob (12-month recession probability)"],uses=["Measure credit-market risk appetite","Forecast recessions"],
 ids="Time series; merge on month.",ver="Monthly; model re-estimation revises history.",cov="1973–present",freq="Monthly",fmt="CSV",cite="")
c("vix",["VIX_History.csv：DATE、OPEN、HIGH、LOW、CLOSE","VIX9D、VIX3M、VVIX、SKEW 等指数历史"],["恐慌与风险厌恶代理变量","计算方差风险溢价（与已实现波动率配合）"],
 name="Cboe VIX and volatility index history",what="Daily history of VIX and related volatility indices.",files=["VIX_History.csv: DATE, OPEN, HIGH, LOW, CLOSE","VIX9D, VIX3M, VVIX, SKEW histories"],uses=["Proxy for fear and risk aversion","Compute variance risk premia with realized volatility"],
 ids="Time series.",ver="Daily.",cov="1990–present",freq="Daily",fmt="CSV",cite="")
c("vrp",["VRP、隐含方差（VIX²）、已实现方差（5 分钟高频）"],["预测未来 1–3 个月股票收益","风险偏好代理"],
 name="Bollerslev-Tauchen-Zhou variance risk premium (Hao Zhou)",what="Variance risk premium = implied minus realized variance.",files=["VRP, implied variance (VIX²), realized variance (5-minute data)"],uses=["Forecast 1–3 month stock returns","Proxy for risk appetite"],
 ids="Time series.",ver="See the page.",cov="From 1990",freq="Monthly",fmt="XLSX",cite="Download items not verified.")
c("martin",["SVIX²（30/60/90/180/360 天期限）：股权溢价下界","个股预期收益相关数据（推测）"],["用期权得到前瞻性的市场预期收益","检验预期收益的时变性"],
 name="Ian Martin data (SVIX)",what="Option-implied lower bound on the equity premium (SVIX), and possibly stock-level expected returns.",files=["SVIX² at 30/60/90/180/360-day horizons","Stock-level expected return data (my guess)"],uses=["Forward-looking market expected returns from options","Test time variation in expected returns"],
 ids="Market-level by date; stock-level keys not verified.",ver="See the page.",cov="From 1996",freq="Daily/monthly",fmt="XLSX",cite="Contents are my guess; check.")
c("lm",
 ["Loughran-McDonald_MasterDictionary（每个词的 Negative、Positive、Uncertainty、Litigious、Strong_Modal、Weak_Modal、Constraining 标记）","LM_10X_Summaries：每份 10-K/10-Q 的 CIK、申报日、词数、各类情感词计数","Stage One 清洗后的 10-X 文本（按年打包）","Python 解析代码"],
 ["计算年报负面词比例，研究语调与股价反应","度量风险披露（不确定词、诉讼词）","把词典套到电话会、新闻、翻译后的中文年报上"],
 name="Loughran-McDonald dictionary and EDGAR text data (SRAF)",what="The finance-specific sentiment dictionary, cleaned 10-K/10-Q texts and summary statistics.",
 files=["MasterDictionary: Negative, Positive, Uncertainty, Litigious, Strong_Modal, Weak_Modal, Constraining flags per word","LM_10X_Summaries: CIK, filing date, word counts, sentiment counts per filing","Stage One cleaned 10-X texts (by year)","Python parsing code"],
 uses=["Tone of annual reports and stock reactions","Risk disclosure (uncertainty, litigious words)","Apply to calls, news or translated reports"],
 ids="Summaries keyed by CIK + filing date; link to GVKEY/PERMNO via WRDS or SEC CIK files.",ver="Dictionary released in yearly versions; cite the version.",cov="1993–present",freq="Per filing",fmt="CSV, TXT",cite="Free for academic use; commercial use needs a licence.")
c("bw",["SENT（原始情绪指数）与 SENT⊥（对宏观变量正交化）","六个代理：封闭式基金折价、NYSE 换手率、IPO 数量、IPO 首日收益、股票发行占比、股息溢价"],["研究高情绪期异象收益是否更强（Stambaugh-Yu-Yuan 2012 思路）","情绪与公司融资择时"],
 name="Baker-Wurgler investor sentiment index (Jeffrey Wurgler)",what="Principal-component sentiment index from six market-based proxies.",files=["SENT (raw) and SENT⊥ (orthogonalized to macro variables)","Six proxies: closed-end fund discount, turnover, IPO volume, IPO first-day returns, equity share, dividend premium"],uses=["Test whether anomalies are stronger after high sentiment","Sentiment and corporate financing timing"],
 ids="Time series.",ver="Ongoing; PCA is re-estimated as the sample grows.",cov="From 1965, ongoing",freq="Monthly/annual",fmt="XLSX",cite="")
c("hjtz",["S^PLS：偏最小二乘对齐情绪指数（月度）"],["比 BW 指数更强的市场收益预测变量","PLS 方法可迁移到 A 股构建情绪指数"],
 name="Huang-Jiang-Tu-Zhou aligned sentiment (Guofu Zhou)",what="Investor sentiment extracted from the BW proxies with partial least squares.",files=["S^PLS aligned sentiment index (monthly)"],uses=["Stronger market return predictor than BW","Apply PLS to build sentiment indices for other markets"],
 ids="Time series.",ver="See the page.",cov="From 1965",freq="Monthly",fmt="XLSX",cite="Link and files not verified.")
c("cookson",
 ["Firm-Day Attention and Sentiment（2012–2021）：Twitter、StockTwits、Seeking Alpha 的公司-日度关注度与情绪","Firm-Day Investor Disagreement（2010–2021）：社交媒体日度分歧","Echo Chambers（2013.1–2020.6）：信息孤岛与自评分歧","Partisan Investor Beliefs（2017–2020）：共和党投资者相对情绪","Text-Based Innovation（1990–2010）：10-K 创新指标与词表","美洲原住民保留地-县对照表与赌场/法院数据；两步匹配估计 R 代码"],
 ["分歧与交易量、收益的关系","社交媒体关注度能否预测盈余公告反应","用文本创新指标替代专利度量创新"],
 name="Tony Cookson social media investor data",what="Firm-day attention, sentiment and disagreement from social media, echo-chamber and partisan belief measures, and text-based innovation.",
 files=["Firm-Day Attention and Sentiment (2012–2021): Twitter, StockTwits, Seeking Alpha","Firm-Day Investor Disagreement (2010–2021)","Echo Chambers (Jan 2013–Jun 2020)","Partisan Investor Beliefs (2017–2020)","Text-Based Innovation (1990–2010): 10-K measures and word lists","Native American reservation crosswalks and casino/court data; two-step matching R code"],
 uses=["Disagreement, volume and returns","Does social media attention predict earnings reactions","Text-based innovation as an alternative to patents"],
 ids="Firm-day data keyed by ticker/PERMNO (check each file's notes).",ver="Fixed samples.",cov="Mostly 2010–2021",freq="Daily/annual",fmt="CSV",cite="The author notes the innovation word lists should be validated before use outside the original sample.")
c("frl",
 ["firmquarter 文件：gvkey、date、PRisk（政治风险）、NPRisk（非政治风险）、PSentiment、Risk、Sentiment","分主题政治风险：经济政策、环境、贸易、医疗、安全等","专题暴露：Covid exposure、Brexit exposure、全球危机、天气灾害","国家层面风险与情绪"],
 ["政治不确定性对投资、雇佣、游说的影响","用新冠/脱欧暴露做冲击研究","把关键词二元组方法迁移到其他主题（如 AI、关税）"],
 name="Firm-level Risk (Hassan-Hollander-van Lent-Tahoun)",what="Firm-quarter political risk, sentiment and topic exposures from earnings call transcripts.",
 files=["firmquarter files: gvkey, date, PRisk, NPRisk, PSentiment, Risk, Sentiment","Topic political risk: economic policy, environment, trade, health, security","Exposures: COVID, Brexit, global crises, weather disasters","Country-level risk and sentiment"],
 uses=["Political uncertainty and investment, hiring, lobbying","Shock studies with COVID or Brexit exposure","Apply the bigram method to new topics (AI, tariffs)"],
 ids="Keyed by gvkey and company name; merges directly with Compustat. Some versions have ISIN.",ver="Updated quarterly; record the version.",cov="2002–present",freq="Quarterly",fmt="CSV (free registration)",cite="Cite the source papers and follow the site's terms.")
c("bkmx",["180 个 WSJ 新闻主题的月度注意力占比（如 recession、Federal Reserve、oil）"],["用新闻主题预测宏观活动与股市收益","叙事经济学研究"],
 name="Structure of Economic News (Bybee-Kelly-Manela-Xiu)",what="Monthly attention to 180 news topics from a topic model of the WSJ.",files=["Monthly attention shares for 180 WSJ topics (recession, Federal Reserve, oil...)"],uses=["Forecast macro activity and returns with news topics","Narrative economics"],
 ids="Time series.",ver="Fixed sample (my guess).",cov="1984–2017 (my guess; see the site)",freq="Monthly",fmt="CSV",cite="")
c("kpss",["专利级：patnum、permno、issue_date、xi_nominal / xi_real（专利经济价值）、cites","公司-年汇总：专利价值总和、专利数"],["用市场价值度量公司创新（替代引用数）","技术冲击与资产定价、并购后的创新"],
 name="Kogan-Papanikolaou-Seru-Stoffman patent values",what="Economic value of patents from stock reactions on grant dates, linked to CRSP.",files=["Patent level: patnum, permno, issue_date, xi_nominal / xi_real, cites","Firm-year aggregates: total value, patent counts"],uses=["Measure innovation by market value instead of citations","Technology shocks and asset prices; innovation after M&A"],
 ids="Patent number and PERMNO; merges directly with CRSP.",ver="Extended to recent years; note the version.",cov="1926–present",freq="Patent / firm-year",fmt="CSV",cite="")
c("gtrends",["SVI 搜索量指数（0–100，相对值），可按地区、时间、类别导出"],["用 ticker 搜索量度量散户注意力（Da-Engelberg-Gao 2011）","构建 FEARS 情绪指数"],
 name="Google Trends",what="Search volume index by keyword, region and time.",files=["SVI (0–100, relative), exportable by region, period and category"],uses=["Retail attention from ticker searches","Build the FEARS sentiment index"],
 ids="Keyword x time; build your own keyword-to-firm map.",ver="Sampled index: each download differs, so archive raw downloads.",cov="2004–present",freq="Daily/weekly/monthly",fmt="CSV or pytrends",cite="Average several draws and record the date.")
c("sci",["user_loc、fr_loc、scaled_sci：地区对之间的好友连接强度（美国县、国家、NUTS3 等）"],["社会网络对投资、房价预期、贷款的影响","作为空间计量的权重矩阵"],
 name="Social Connectedness Index (Meta Data for Good)",what="Strength of Facebook friendship links between regions.",files=["user_loc, fr_loc, scaled_sci for county, country and NUTS3 pairs"],uses=["Social networks and investment, house price expectations, lending","Spatial weight matrices"],
 ids="Region codes (FIPS, ISO, NUTS).",ver="Several yearly versions.",cov="Cross-section (several versions)",freq="Cross-section",fmt="CSV",cite="Follow HDX/Meta terms.")
c("epu",["US_Policy_Uncertainty_Data（月度 EPU）与 All_Daily_Policy_Data（日度）","Categorical EPU：货币、财政、税收、医疗、国家安全、监管、贸易等分项","各国 EPU 与 Global EPU（GDP 加权）","中国：SCMP 版中国 EPU，以及 Davis-Liu-Sheng 大陆报纸 EPU","Equity Market Volatility Tracker、Trade Policy Uncertainty、Twitter 不确定性"],
 ["政策不确定性对投资、并购、IPO、现金持有的影响","用中国 EPU 研究 A 股公司金融","用分项 EPU 识别具体政策领域的冲击"],
 name="Economic Policy Uncertainty (incl. China EPU)",what="Newspaper-based policy uncertainty indices for the US, China and 20+ countries, with category, trade and market volatility trackers.",
 files=["US monthly EPU and daily EPU","Categorical EPU: monetary, fiscal, tax, health, security, regulation, trade","Country EPUs and GDP-weighted Global EPU","China: SCMP-based EPU and the Davis-Liu-Sheng mainland newspaper EPU","Equity Market Volatility tracker, Trade Policy Uncertainty, Twitter uncertainty"],
 uses=["Policy uncertainty and investment, M&A, IPOs, cash holdings","Chinese corporate finance with China EPU","Identify shocks by policy area"],
 ids="Time series by date and country.",ver="Monthly; history occasionally revised as newspaper archives change.",cov="US from 1900/1985; China from 1995/2000",freq="Daily/monthly",fmt="XLSX/CSV",cite="Cite the source papers and follow the site's terms.")
c("gpr",["data_gpr_export：GPR（总指数）、GPRT（威胁）、GPRA（行动）、GPRH（历史版 1900 起）","GPRC_xxx：44 个国家的国家层面 GPR","日度 GPR"],["地缘冲击对资本流动、投资、跨国股票收益的影响","构造公司层面地缘风险暴露（与 Beta 回归结合）"],
 name="Geopolitical Risk Index (Caldara-Iacoviello)",what="Newspaper-based geopolitical risk indices, with threats/acts components and country indices.",files=["GPR, GPRT (threats), GPRA (acts), GPRH (historical, from 1900)","GPRC_xxx for 44 countries","Daily GPR"],uses=["Geopolitical shocks and capital flows, investment, returns","Firm-level exposure via return betas"],
 ids="Time series by date and country.",ver="Monthly.",cov="1900–present (recent from 1985)",freq="Daily/monthly",fmt="XLS",cite="")
c("jln",["宏观不确定性 h=1/3/12（Macro）","金融不确定性（Financial）","实体不确定性（Real）"],["不确定性冲击的 VAR 分析","区分宏观与金融不确定性对资产价格的作用"],
 name="Jurado-Ludvigson-Ng macro and financial uncertainty",what="Model-based macro, financial and real uncertainty indices at 1, 3 and 12-month horizons.",files=["Macro uncertainty h=1/3/12","Financial uncertainty","Real uncertainty"],uses=["VAR analysis of uncertainty shocks","Separate macro and financial uncertainty effects"],
 ids="Time series.",ver="Updated yearly; estimation revises history.",cov="1960–present",freq="Monthly",fmt="XLSX",cite="")
c("wui",["WUI：143 国季度不确定性指数","World Trade Uncertainty（WTUI）、疫情不确定性（WPUI）"],["新兴市场覆盖好的跨国面板研究","比较国家层面不确定性与资本流动"],
 name="World Uncertainty Index",what="Country uncertainty indices from EIU country reports, with trade and pandemic components.",files=["WUI for 143 countries (quarterly)","World Trade Uncertainty, World Pandemic Uncertainty"],uses=["Cross-country panels with good emerging-market coverage","Uncertainty and capital flows"],
 ids="Country (ISO) x quarter.",ver="Quarterly.",cov="From 1952/1990",freq="Quarterly/monthly",fmt="XLSX",cite="")
c("berisk",["风险厌恶（risk aversion）指数","经济不确定性指数"],["区分风险偏好与风险数量","检验情绪与风险厌恶对收益的不同作用"],
 name="Bekaert-Engstrom-Xu risk aversion and uncertainty",what="Time-varying risk aversion and economic uncertainty indices.",files=["Risk aversion index","Economic uncertainty index"],uses=["Separate risk appetite from the quantity of risk","Compare sentiment and risk aversion effects"],
 ids="Time series.",ver="See the page.",cov="From 1986 (daily from the 1990s)",freq="Daily/monthly",fmt="CSV",cite="Link is my guess; check.")
c("vlab",["SRISK（资本缺口，十亿美元）、LRMES（长期边际预期损失）、杠杆","GARCH 族波动率预测、相关性","CRISK 气候系统性风险","覆盖全球金融机构，包括中国的银行与保险公司"],["银行系统性风险与监管研究","中国金融机构的 SRISK 时间序列"],
 name="NYU V-Lab (SRISK etc.)",what="Systemic risk (SRISK), volatility forecasts, correlations and climate risk for financial institutions worldwide.",files=["SRISK (capital shortfall), LRMES, leverage","GARCH-family volatility forecasts, correlations","CRISK climate systemic risk","Global coverage including Chinese banks and insurers"],uses=["Bank systemic risk and regulation","SRISK series for Chinese institutions"],
 ids="Institutions by ticker/name; build your own map.",ver="Daily; parameters re-estimated.",cov="From about 2000",freq="Daily/weekly",fmt="Web tables, CSV (free registration)",cite="")
c("hp",["TNIC-2/TNIC-3：公司对相似度（gvkey1、gvkey2、year、score）","TNIC HHI：文本行业集中度","FIC-300/400/500：固定文本行业分类","Product Market Fluidity：竞争威胁","Vertical network / 并购配对相似度等"],["用 TNIC 替代 SIC 定义同行，研究同行效应","用 Fluidity 度量产品市场竞争威胁","并购协同：收购方与目标的产品相似度"],
 name="Hoberg-Phillips Data Library (TNIC etc.)",what="Text-based industry classifications and firm-pair similarity from 10-K product descriptions, plus fluidity and other text measures.",files=["TNIC-2/TNIC-3 pairwise similarity (gvkey1, gvkey2, year, score)","TNIC HHI concentration","FIC-300/400/500 fixed industries","Product Market Fluidity","Vertical network and merger pair similarity"],uses=["Define peers with TNIC instead of SIC","Measure competitive threats with fluidity","Merger synergies via product similarity"],
 ids="gvkey pairs + year; merges directly with Compustat.",ver="Updated yearly; similarity thresholds differ by version.",cov="1988/1996–present",freq="Annual",fmt="TXT/CSV (with gvkey)",cite="Free for academic use; cite the papers.")
c("bushee",["iiclass.txt：mgrno（13F 机构编号）、year、type（TRA 短期型 / DED 专注型 / QIX 准指数型）","按法律类型的分类"],["短期机构持股与研发、盈余管理","准指数型机构与公司治理"],
 name="Bushee institutional investor classification",what="Classifies 13F institutions as transient, dedicated or quasi-indexer.",files=["iiclass.txt: mgrno, year, type (TRA / DED / QIX)","Legal-type classification"],uses=["Transient ownership and R&D or earnings management","Quasi-indexers and governance"],
 ids="13F manager number mgrno + year; merge with 13F holdings (Thomson/WRDS or SEC 13F files).",ver="Updated yearly (now to 2025).",cov="1981–2025",freq="Annual",fmt="TXT",cite="The page says tax-sensitive institution data will be updated later.")
c("ringgenberg",["SII 加总卖空指数（1973.1–2021.12）","Rapach-Ringgenberg-Zhou (2016) 数据与代码（Mac/Windows）","《Do Index Funds Monitor?》复制包（Harvard Dataverse）","《On Index Investing》复制包（Mendeley）","从 Compustat 取 10-K 公布日的 SAS 代码"],["用 SII 预测市场收益","指数基金与治理研究可直接复用复制包"],
 name="Matthew Ringgenberg data (short interest index etc.)",what="Aggregate short interest index and replication packages for index fund papers.",files=["SII aggregate short interest index (Jan 1973–Dec 2021)","Rapach-Ringgenberg-Zhou (2016) data and code","Do Index Funds Monitor? replication (Harvard Dataverse)","On Index Investing replication (Mendeley)","SAS code for 10-K filing dates from Compustat"],uses=["Forecast market returns with SII","Reuse replication packages for index fund and governance work"],
 ids="Time series.",ver="SII runs to Dec 2021.",cov="1973–2021",freq="Monthly",fmt="XLSX + code",cite="")
c("ritter",["Founding dates：IPO 公司成立年份（Field-Ritter）","Underwriter rankings：承销商声誉 1–9 分","IPO statistics：年度数量、首日收益、募资额、风投支持比例","国际 IPO 抑价表、SPAC 统计"],["IPO 研究控制公司年龄与承销商声誉","IPO 周期与市场状态"],
 name="Jay Ritter IPO data",what="IPO counts, first-day returns, founding dates, underwriter rankings and international underpricing.",files=["Founding dates (Field-Ritter)","Underwriter rankings (1–9)","IPO statistics: counts, first-day returns, proceeds, VC share","International underpricing, SPAC statistics"],uses=["Control for firm age and underwriter reputation","IPO cycles"],
 ids="IPO-level files keyed by company name/CUSIP/date (check files); rankings by underwriter name.",ver="Updated yearly.",cov="1975/1980–present",freq="Annual / per IPO",fmt="XLSX/PDF",cite="Cite the Ritter page and source papers.")
c("damodaran",["histimpl：历年隐含股权风险溢价","ctryprem：各国违约利差与国家风险溢价","betas、wacc、pedata、margin：按行业的贝塔、资本成本、市盈率、利润率（美国/欧洲/日本/新兴/中国）"],["估值与资本成本校准","跨国公司金融中的国家风险调整"],
 name="Damodaran Online",what="Industry cost of capital, betas, multiples and margins by region; implied equity risk premium history; country risk premia.",files=["histimpl: implied ERP by year","ctryprem: country default spreads and risk premia","betas, wacc, pedata, margin by industry (US, Europe, Japan, emerging, China)"],uses=["Calibrate valuation and cost of capital","Country risk adjustments"],
 ids="Industry level; build your own map to SIC/GICS.",ver="Updated each January; old versions in archives.",cov="Implied ERP from 1960; industry data yearly",freq="Annual",fmt="XLS",cite="Industry aggregates, not firm-level.")
c("cfo",["经济乐观指数、自身公司乐观度","预期资本支出、雇佣、收入、价格增长","预期股权溢价（Graham-Harvey 系列）"],["管理者预期与实际投资","调查预期与市场隐含预期的对比"],
 name="Duke/Richmond Fed CFO Survey",what="Quarterly survey of CFOs on optimism, investment, hiring, prices and expected returns.",files=["Economy and own-firm optimism","Expected capex, hiring, revenue and price growth","Expected equity premium (Graham-Harvey series)"],uses=["Manager expectations and investment","Survey vs market-implied expectations"],
 ids="Time series.",ver="Quarterly.",cov="From 1996 (current format from 2020)",freq="Quarterly",fmt="XLSX",cite="")
c("ccexpo",["cc_expo_ew：总体气候变化暴露","op_expo_ew / ph_expo_ew / rg_expo_ew：机会、物理、监管暴露","cc_risk_ew、cc_pos_ew、cc_neg_ew、cc_sent_ew：风险与情绪","isin、gvkey、sic、hqcountry：匹配字段"],["气候风险是否被定价","分别检验物理风险与转型（监管）风险","与 ESG 评级对比"],
 name="Firm-level Climate Change Exposure (OSF fd6jq)",what="Firm-level climate exposure, risk and sentiment from earnings calls, split into opportunity, physical and regulatory topics.",files=["cc_expo_ew: overall exposure","op_expo_ew / ph_expo_ew / rg_expo_ew: opportunity, physical, regulatory","cc_risk_ew, cc_pos_ew, cc_neg_ew, cc_sent_ew","isin, gvkey, sic, hqcountry for matching"],uses=["Is climate risk priced","Separate physical and transition risk","Compare with ESG ratings"],
 ids="ISIN and GVKEY; merges with Compustat/Worldscope.",ver="Several versions (legacy includes TF-IDF); record it.",cov="2001Q1–2020Q4 (extended in later versions)",freq="Firm-quarter/year",fmt="CSV",cite="Cite the paper and the OSF DOI 10.17605/OSF.IO/FD6JQ.")
c("crisk",["WSJ 气候新闻指数","CH 负面气候新闻指数"],["构建气候风险对冲组合","气候关注度时间序列"],
 name="Climate news hedging indices (Engle et al.)",what="WSJ climate news index and negative climate news index.",files=["WSJ climate news index","Negative climate news index"],uses=["Build climate hedge portfolios","Climate attention series"],
 ids="Time series.",ver="Fixed sample.",cov="1984–2017",freq="Monthly",fmt="XLSX",cite="Link and file location not verified.")
c("ffiec",["Call Report 批量文件：按 Schedule（RC 资产负债表、RI 损益表、RC-C 贷款、RC-E 存款）","典型字段：RCON2170 总资产、RCON2200 总存款、RIAD4340 净利润","FR Y-9C：银行控股公司合并报表"],["银行贷款供给、存款定价、风险承担","货币政策银行贷款渠道"],
 name="FFIEC Call Reports and FR Y-9C",what="Quarterly balance sheets and income statements for all US commercial banks and bank holding companies.",files=["Bulk files by schedule (RC, RI, RC-C loans, RC-E deposits)","Typical fields: RCON2170 total assets, RCON2200 deposits, RIAD4340 net income","FR Y-9C holding company reports"],uses=["Bank lending, deposit pricing, risk-taking","Bank lending channel of monetary policy"],
 ids="Banks by RSSD ID; link to holding companies and CRSP with the NY Fed CRSP-FRB link.",ver="Quarterly; field codes change over time (MDRM dictionary).",cov="2001–present in CDR bulk; earlier at Chicago Fed",freq="Quarterly",fmt="TXT/XBRL",cite="Raw formats are messy; reuse variable code from published papers.")
c("sod",["分行级：RSSDID、分行编号、DEPSUMBR（分行存款）、州/县 FIPS、经纬度"],["计算地区存款市场 HHI","银行地理暴露与存款竞争"],
 name="FDIC Summary of Deposits",what="Branch-level deposits and locations for all FDIC-insured institutions as of June 30 each year.",files=["Branch level: RSSDID, branch number, DEPSUMBR, state/county FIPS, coordinates"],uses=["Local deposit market HHI","Bank geographic exposure and deposit competition"],
 ids="RSSD ID + geography (FIPS).",ver="Yearly.",cov="1994–present",freq="Annual (branch)",fmt="CSV",cite="")
c("jst",["JSTdataset：rgdpmad、tloans（总贷款）、hpnom（名义房价）、eq_tr、housing_tr、bond_tr、bill_rate（各类资产总收益）、crisisJST（危机虚拟变量）等 50+ 变量"],["信贷繁荣能否预测金融危机","长期各类资产收益率比较（r 与 g）"],
 name="Jordà-Schularick-Taylor Macrohistory Database",what="50+ macro-financial variables for 18 advanced economies since 1870.",files=["JSTdataset: rgdpmad, tloans, hpnom, eq_tr, housing_tr, bond_tr, bill_rate, crisisJST and more"],uses=["Do credit booms predict crises","Long-run returns on all asset classes (r vs g)"],
 ids="Country (ISO) x year.",ver="Released by version (R6 etc.).",cov="1870–present",freq="Annual",fmt="XLSX/DTA",cite="")
c("rr",["银行危机、货币危机、通胀危机、主权内外债违约年份","BCDI 危机综合指数","公共债务/GDP 长序列"],["跨国危机事件研究","设定危机样本与对照期"],
 name="Reinhart-Rogoff financial crisis data",what="Dates of banking, currency, inflation and sovereign debt crises, and long public debt series.",files=["Banking, currency, inflation crises and sovereign default years","BCDI composite crisis index","Long public debt/GDP series"],uses=["Cross-country crisis event studies","Define crisis samples"],
 ids="Country x year.",ver="Updated irregularly.",cov="From 1800",freq="Annual",fmt="XLSX",cite="")
c("bvx",["银行股指数大跌（>30%）事件年份","叙事性银行危机年表、恐慌（panic）标记"],["不依赖叙事定义的银行危机识别","银行权益损失与之后的信贷收缩"],
 name="Baron-Verner-Xiong bank equity crashes",what="Bank equity crash events and a narrative chronology of banking crises.",files=["Years with bank equity declines over 30%","Narrative banking crisis chronology with panic flags"],uses=["Identify banking crises without narrative definitions","Bank equity losses and credit contraction"],
 ids="Country x year.",ver="Fixed sample.",cov="1870–2016",freq="Annual",fmt="XLSX",cite="Link is my guess at the author's page.")
c("fred",["常用序列：DGS10（10 年国债）、T10Y3M（期限利差）、BAA10Y（信用利差）、VIXCLS、NFCI（芝加哥联储金融状况）、STLFSI4（金融压力）、USREC（NBER 衰退）、CPIAUCSL、UNRATE","ALFRED：每个序列的历史 vintage"],["几乎所有宏观控制变量","用 ALFRED 做实时预测，避免前视偏差"],
 name="FRED / ALFRED (St. Louis Fed)",what="800k+ macro and financial time series; ALFRED keeps real-time vintages.",files=["Common series: DGS10, T10Y3M, BAA10Y, VIXCLS, NFCI, STLFSI4, USREC, CPIAUCSL, UNRATE","ALFRED: historical vintages for each series"],uses=["Almost every macro control","Real-time forecasting without look-ahead bias"],
 ids="Series ID x date.",ver="Revised in real time; use ALFRED for vintages.",cov="Varies by series",freq="Daily to annual",fmt="CSV/XLSX/API",cite="Free API key.")
c("phil",["SPF：名义 GDP、CPI、失业率等中位数预测与个体预测者数据","预测分歧（dispersion）","Livingston 调查","实时数据集（Real-Time Data Set）","ADS 商业状况指数（日度）"],["预期偏误与信息摩擦（Coibion-Gorodnichenko）","用分歧度量宏观不确定性"],
 name="Philadelphia Fed SPF, Livingston and real-time data",what="Professional forecaster surveys, real-time macro data and the ADS business conditions index.",files=["SPF median and individual forecasts (NGDP, CPI, unemployment...)","Forecast dispersion","Livingston Survey","Real-Time Data Set","ADS index (daily)"],uses=["Expectation errors and information frictions","Disagreement as uncertainty"],
 ids="Time series; SPF has forecaster IDs.",ver="Quarterly.",cov="From 1946/1968",freq="Quarterly/daily",fmt="XLSX",cite="")
c("umich",["ICS 消费者信心、ICC 现状、ICE 预期","PX1 一年通胀预期、PX5 五年通胀预期","受访者层面微观数据"],["家庭预期形成与经验效应（Malmendier-Nagel）","通胀预期与资产配置"],
 name="University of Michigan Surveys of Consumers",what="Consumer sentiment, inflation expectations and respondent-level microdata.",files=["ICS, ICC (current), ICE (expectations)","PX1 and PX5 inflation expectations","Respondent-level microdata"],uses=["Household expectation formation and experience effects","Inflation expectations and portfolio choice"],
 ids="Time series; microdata has respondent IDs.",ver="Monthly.",cov="From 1952/1978",freq="Monthly",fmt="CSV/XLSX",cite="")
c("edgar",["Financial Statement Data Sets：sub.txt、num.txt、tag.txt、pre.txt（XBRL 财务数据）","Form 13F Data Sets：INFOTABLE 持仓","Insider Transactions Data Sets：Form 3/4/5 交易","Fails-to-Deliver 未交割数据","全文检索与 10-K/8-K 原文"],["免费构建财务变量（替代部分 Compustat）","内部人交易与机构持股研究","年报文本分析语料"],
 name="SEC EDGAR and DERA datasets",what="Full filing texts plus structured XBRL financials, 13F holdings, insider transactions and fails-to-deliver.",files=["Financial Statement Data Sets: sub, num, tag, pre","Form 13F Data Sets: INFOTABLE holdings","Insider Transactions Data Sets: Forms 3/4/5","Fails-to-deliver data","Full-text search and filing texts"],uses=["Build financial variables for free","Insider trading and institutional holdings","Text corpora for annual reports"],
 ids="CIK; link via WRDS or SEC ticker-CIK files.",ver="Filings fixed; XBRL datasets released quarterly.",cov="1993/2009–present",freq="Quarterly/daily",fmt="TXT/JSON/TSV/API",cite="Put a contact email in the User-Agent and respect rate limits.")
c("bis",["LBS/CBS 跨境银行统计","信贷/GDP 缺口（credit-to-GDP gap）","住宅房价、有效汇率、央行政策利率","债务证券统计"],["跨国信贷周期与金融稳定","全球流动性与资本流动"],
 name="BIS statistics",what="Cross-border banking, credit gaps, property prices, exchange rates and policy rates.",files=["Locational/consolidated banking statistics","Credit-to-GDP gaps","Residential property prices, effective exchange rates, policy rates","Debt securities statistics"],uses=["Cross-country credit cycles and financial stability","Global liquidity and capital flows"],
 ids="Country x quarter/month.",ver="Ongoing.",cov="From the 1940s (varies)",freq="Quarterly/monthly",fmt="CSV/API",cite="")
c("gfdd",["私人信贷/GDP、股市市值/GDP、银行集中度、银行 Z-score、净息差等约 100 个指标"],["金融发展与经济增长的跨国研究","银行业稳定性比较"],
 name="World Bank Global Financial Development Database",what="Country indicators of financial depth, access, efficiency and stability.",files=["About 100 indicators: private credit/GDP, market cap/GDP, bank concentration, bank Z-score, net interest margin"],uses=["Finance and growth across countries","Banking stability comparisons"],
 ids="Country (ISO) x year.",ver="Yearly.",cov="1960–present",freq="Annual",fmt="XLSX",cite="")
c("cninfo",["年报、半年报、季报 PDF 原文","临时公告、问询函、回复函","公告元数据：证券代码、公告时间、公告类别"],["中文年报 MD&A 语调、可读性、风险披露","以公告时间做事件研究"],
 name="CNINFO (official A-share disclosure platform)",what="Full texts of all A-share listed company announcements.",files=["Annual, interim and quarterly report PDFs","Ad hoc announcements and inquiry letters","Announcement metadata: code, time, category"],uses=["Tone, readability and risk disclosure of Chinese reports","Event studies using announcement times"],
 ids="6-digit stock code + announcement date.",ver="Texts fixed.",cov="From about 2000",freq="Per filing",fmt="PDF/HTML",cite="Follow site terms and rate limits for large downloads.")
c("akshare",["stock_zh_a_hist：A 股日/周/月行情（前/后复权）","stock_financial_abstract：财务摘要","macro_china_*：中国宏观（GDP、CPI、社融等）","bond_zh_us_rate：中美国债收益率；基金、期货、可转债接口"],["A 股探索性研究和教学","快速获取宏观序列"],
 name="AKShare open-source financial data API",what="Python library that collects public A-share prices, financial summaries, macro, funds, futures and bonds.",files=["stock_zh_a_hist: daily/weekly/monthly prices (adjusted)","stock_financial_abstract: financial summaries","macro_china_*: GDP, CPI, social financing","bond_zh_us_rate; fund, futures, convertible bond APIs"],uses=["Exploratory A-share research and teaching","Quick macro series"],
 ids="6-digit stock code.",ver="APIs change with source websites; archive your data.",cov="Varies by API",freq="Daily/minute/quarterly",fmt="Python DataFrame",cite="Data come from third-party websites; check against CSMAR/Wind for published work.")
c("pboc",["国家统计局：GDP、CPI、工业增加值、分省数据","人民银行：社会融资规模存量/增量、M0/M1/M2、金融机构人民币信贷收支表、利率"],["中国宏观与地区控制变量","货币政策与信贷研究"],
 name="PBoC and National Bureau of Statistics data",what="Official Chinese macro, price, regional and monetary statistics.",files=["NBS: GDP, CPI, industrial output, provincial data","PBoC: total social financing, M0/M1/M2, credit balance sheet, interest rates"],uses=["Chinese macro and regional controls","Monetary policy and credit"],
 ids="Time series / province codes.",ver="Often revised (e.g. after censuses).",cov="From 1949/1990s",freq="Monthly/quarterly/annual",fmt="XLS/web",cite="")
c("atlchina",["实际 GDP 及支出分项、消费、投资、CPI、M2、7 天回购利率等季度序列"],["中国宏观 VAR、DSGE 校准","与国外文献可比的中国宏观数据"],
 name="Chang-Chen-Waggoner-Zha China macro data (Atlanta Fed)",what="Quarterly Chinese macro series rebuilt to standard definitions and kept up to date.",files=["Real GDP and expenditure components, consumption, investment, CPI, M2, 7-day repo"],uses=["China VARs and DSGE calibration","China data comparable with foreign studies"],
 ids="Time series; merge on quarter.",ver="Quarterly.",cov="From 1992",freq="Quarterly",fmt="XLSX",cite="")
c("chinabond",["中债国债收益率曲线关键期限（0–50 年）","政策性金融债、企业债、城投债收益率曲线"],["中国期限结构研究","信用利差（企业债−国债）"],
 name="ChinaBond yield curves",what="Public yield curves for Chinese government, policy bank, corporate and LGFV bonds.",files=["Government curve key tenors (0–50y)","Policy bank, corporate and LGFV curves"],uses=["Chinese term structure","Credit spreads"],
 ids="Time series.",ver="Daily.",cov="From 2002 (free history is limited; partly my guess)",freq="Daily",fmt="Web/XLSX export",cite="Free coverage is limited; check before using long samples.")
c("sse",["市场概况与成交统计","融资融券余额","指数行情；深交所对应栏目在 szse.cn"],["市场层面变量（换手率、融资余额）","核对第三方数据"],
 name="SSE and SZSE statistics",what="Exchange statistics on trading, margin financing and indices.",files=["Market overview and trading statistics","Margin financing balances","Index data; SZSE equivalents at szse.cn"],uses=["Market-level variables","Cross-check third-party data"],
 ids="Market/security code x date.",ver="Historical statistics rarely revised.",cov="From the 1990s",freq="Daily/monthly/annual",fmt="Web/XLS",cite="")
