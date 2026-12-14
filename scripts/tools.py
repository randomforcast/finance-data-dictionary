#!/usr/bin/env python3
"""Curated list of free, general-purpose research code (the "Free code" tab).

Writes public/tools.json. Edit the entries here, not the JSON.
Every entry was opened in a browser on the date in "verified"; when you re-check
an entry, update that date. Only list code that is free to download and useful
beyond one paper (toolboxes, packages, code pages that cover a family of methods).
Single-paper replication packages belong in the journal replication archives, not here.

Run:  python3 scripts/tools.py
"""
import json, pathlib

V = "2026-12-14"

GROUPS = [
    ["ts", "时间序列与宏观金融（VAR、贝叶斯、状态空间）", "Time series and macro-finance (VARs, Bayesian, state space)"],
    ["vol", "波动率与金融计量", "Volatility and financial econometrics"],
    ["panel", "回归、固定效应、标准误与结果表格", "Regression, fixed effects, standard errors and tables"],
    ["causal", "因果推断（DiD、断点回归）", "Causal inference (DiD, regression discontinuity)"],
    ["ap", "资产定价：因子、异象与特征构造", "Asset pricing: factors, anomalies and characteristics"],
    ["ml", "机器学习与高维估计", "Machine learning and high-dimensional estimation"],
    ["hf", "高频数据与流动性", "High-frequency data and liquidity"],
    ["options", "期权与衍生品", "Options and derivatives"],
    ["corp", "公司金融、会计与事件研究", "Corporate finance, accounting and event studies"],
    ["china", "中国市场", "China"],
    ["text", "文本与披露数据处理", "Text and disclosure processing"],
    ["spatial", "空间计量", "Spatial econometrics"],
]

LANGS = ["MATLAB", "Python", "R", "Stata", "Julia", "GAUSS", "SAS"]

E = []
def add(**k):
    k.setdefault("verified", V)
    k.setdefault("data", [])
    k.setdefault("more", [])
    E.append(k)

# ---------------- time series / macro-finance ----------------
add(id="korobilis", group="ts", name="Dimitris Korobilis: econometric code",
    author="Dimitris Korobilis (University of Glasgow)",
    url="https://sites.google.com/site/dimitriskorobilis/matlab", lang=["MATLAB"],
    en=dict(
        what="MATLAB code for Bayesian time-series methods from his papers and monographs: Bayesian VARs (code for the Koop-Korobilis monograph on Bayesian multivariate time series), large time-varying-parameter VARs, Bayesian compressed VARs, panel VARs, TVP-FAVAR financial conditions index, dynamic model averaging, Bayesian shrinkage and variable selection, Bayesian quantile regression and quantile factor models.",
        uses=["Forecast macro or financial variables with many predictors using shrinkage priors or dynamic model averaging",
              "Estimate time-varying transmission of shocks with a TVP-VAR, or a financial conditions index with a TVP-FAVAR",
              "Start a Bayesian VAR from tested code instead of writing the Gibbs sampler yourself"],
        needs="MATLAB"),
    zh=dict(
        what="作者论文与专著配套的 MATLAB 代码，覆盖贝叶斯时间序列方法：贝叶斯 VAR（Koop-Korobilis 贝叶斯多元时间序列专著代码）、大型时变参数 VAR、贝叶斯压缩 VAR、面板 VAR、TVP-FAVAR 金融条件指数、动态模型平均（DMA）、贝叶斯收缩与变量选择、贝叶斯分位数回归和分位数因子模型。",
        uses=["变量很多时用收缩先验或动态模型平均预测宏观或金融变量",
              "用 TVP-VAR 估计时变的冲击传导，或用 TVP-FAVAR 构造金融条件指数",
              "做贝叶斯 VAR 时直接从经过检验的代码起步，不必自己写 Gibbs 抽样"],
        needs="MATLAB"))

add(id="jchan", group="ts", name="Joshua Chan: Bayesian VAR and state space code",
    author="Joshua C.C. Chan (Purdue University)",
    url="https://joshuachan.org/code.html", lang=["MATLAB", "Python"],
    en=dict(
        what="Toolkits and per-paper code for Bayesian VARs and state space models: bvar-toolkit (large Bayesian VARs, shrinkage priors, marginal likelihood estimators, with a Python version), statespace-toolkit (precision sampler, integrated likelihood), trend-cycle-toolkit, plus code for VARs with stochastic volatility, TVP-VARs, sign-restricted structural VARs, trend inflation and output gap models.",
        uses=["Estimate large Bayesian VARs with stochastic volatility for forecasting",
              "Compare models by marginal likelihood or DIC",
              "Learn the methods from the tutorials and how-to guides that turn model equations into code"],
        needs="MATLAB (bvar-toolkit also in Python)"),
    zh=dict(
        what="贝叶斯 VAR 与状态空间模型的工具包和论文代码：bvar-toolkit（大型贝叶斯 VAR、收缩先验、边际似然估计，另有 Python 版）、statespace-toolkit（precision sampler、积分似然）、trend-cycle-toolkit，以及带随机波动率的 VAR、TVP-VAR、符号约束结构 VAR、趋势通胀与产出缺口模型的代码。",
        uses=["用带随机波动率的大型贝叶斯 VAR 做预测",
              "用边际似然或 DIC 做模型比较",
              "按教程和 how-to 指南学习如何把模型方程写成代码"],
        needs="MATLAB（bvar-toolkit 有 Python 版）"))

add(id="vartoolbox", group="ts", name="VAR Toolbox (Cesa-Bianchi)",
    author="Ambrogio Cesa-Bianchi",
    url="https://github.com/ambropo/VAR-Toolbox", lang=["MATLAB"],
    en=dict(
        what="MATLAB routines for VAR and local projection analysis. Identification by zero short-run and long-run restrictions, sign restrictions, narrative sign restrictions, external instruments (proxy SVAR), instruments plus signs, and exogenous variables. Computes impulse responses, variance decompositions and historical decompositions with bootstrap bands; local projections with OLS/IV and Newey-West. Comes with a VAR handbook PDF and a primer script.",
        uses=["Estimate the effect of monetary policy or credit shocks with a proxy SVAR using high-frequency surprises as instruments",
              "Compare VAR and local projection impulse responses",
              "Teach or learn structural VARs step by step with the handbook"],
        needs="MATLAB"),
    zh=dict(
        what="VAR 与局部投影（LP）分析的 MATLAB 程序。识别方式包括短期/长期零约束、符号约束、叙事符号约束、外部工具变量（proxy SVAR）、工具变量加符号约束、外生变量识别；可算脉冲响应、方差分解和历史分解并给出 bootstrap 区间；局部投影支持 OLS/IV 和 Newey-West。附 VAR 手册 PDF 和入门脚本。",
        uses=["用高频利率意外作工具变量，以 proxy SVAR 估计货币政策或信贷冲击的影响",
              "对比 VAR 与局部投影的脉冲响应",
              "用手册一步步学习或讲授结构 VAR"],
        needs="MATLAB"))

add(id="bear", group="ts", name="BEAR toolbox (European Central Bank)",
    author="European Central Bank",
    url="https://github.com/european-central-bank/BEAR-toolbox", lang=["MATLAB"],
    en=dict(
        what="The ECB's Bayesian Estimation, Analysis and Regression toolbox for (panel) Bayesian VARs used in forecasting and policy analysis. Current version BEARX adds a command-line interface and a graphical interface and keeps the original BEAR 5; ships tutorials, GUI examples, documentation PDFs and Excel/settings files that replicate results from the literature.",
        uses=["Run Minnesota, normal-Wishart and other Bayesian VAR priors through a GUI without coding",
              "Estimate panel BVARs for several countries (e.g. euro area members)",
              "Produce conditional forecasts and scenario analysis for policy questions"],
        needs="MATLAB"),
    zh=dict(
        what="欧洲央行的贝叶斯 VAR 工具箱（Bayesian Estimation, Analysis and Regression），支持面板贝叶斯 VAR，用于预测和政策分析。当前版本 BEARX 新增命令行和图形界面，同时保留原版 BEAR 5；附教程、GUI 示例、文档 PDF，以及复现文献结果的 Excel 和设置文件。",
        uses=["不写代码，通过图形界面估计 Minnesota、正态-Wishart 等先验的贝叶斯 VAR",
              "对多个国家（如欧元区成员国）估计面板 BVAR",
              "为政策问题做条件预测和情景分析"],
        needs="MATLAB"))

add(id="bvar_r", group="ts", name="BVAR (R package, hierarchical Bayesian VAR)",
    author="Nikolas Kuschnig and Lukas Vashold",
    url="https://cran.r-project.org/package=BVAR", lang=["R"],
    en=dict(
        what="R package on CRAN for hierarchical Bayesian VARs (Kuschnig and Vashold 2021, Journal of Statistical Software). Chooses the prior tightness from the data in the way of Giannone, Lenza and Primiceri (2015); computes and identifies impulse responses, forecasts, variance decompositions and scenarios. Includes FRED-MD and FRED-QD data. GPL-3.",
        uses=["Run a Giannone-Lenza-Primiceri style BVAR in R without MATLAB",
              "Forecast with a medium or large VAR on FRED-MD/FRED-QD"],
        needs="R"),
    zh=dict(
        what="CRAN 上的层级贝叶斯 VAR R 包（Kuschnig & Vashold 2021，Journal of Statistical Software）。按 Giannone、Lenza 和 Primiceri (2015) 的方法由数据决定先验松紧；可计算并识别脉冲响应、预测、方差分解和情景分析。内置 FRED-MD 和 FRED-QD 数据。GPL-3 许可。",
        uses=["不用 MATLAB，在 R 里做 Giannone-Lenza-Primiceri 式 BVAR",
              "用 FRED-MD/FRED-QD 估计中大型 VAR 并预测"],
        needs="R"),
    data=["fredmd"])

add(id="dynare", group="ts", name="Dynare",
    author="Dynare team (hosted by CEPREMAP)",
    url="https://www.dynare.org/", lang=["MATLAB", "Julia"],
    en=dict(
        what="Free, open-source (GPL v3+) software for solving, simulating and estimating DSGE, OLG and perfect-foresight models. You write the model equations almost as on paper; Dynare computes solutions, Bayesian or ML estimation, optimal policy, identification and sensitivity analysis. Runs on MATLAB, GNU Octave (free) and Julia. Active forum, summer school and annual conference.",
        uses=["Estimate a macro-finance DSGE model with financial frictions",
              "Simulate impulse responses of a calibrated model for a theory section",
              "Run without a MATLAB licence through GNU Octave"],
        needs="MATLAB or GNU Octave (free) or Julia"),
    zh=dict(
        what="免费开源（GPL v3 及以上）的 DSGE、OLG 和完全预期模型求解、模拟与估计软件。模型方程几乎按纸上的写法输入，Dynare 负责求解、贝叶斯或极大似然估计、最优政策、识别和敏感性分析。可在 MATLAB、GNU Octave（免费）和 Julia 上运行。有论坛、暑期学校和年会。",
        uses=["估计含金融摩擦的宏观金融 DSGE 模型",
              "为理论部分模拟校准模型的脉冲响应",
              "没有 MATLAB 授权时用 GNU Octave 运行"],
        needs="MATLAB、GNU Octave（免费）或 Julia"))

add(id="hamilton", group="ts", name="James D. Hamilton: data and software",
    author="James D. Hamilton (UC San Diego)",
    url="https://econweb.ucsd.edu/~jhamilton/software.htm", lang=["MATLAB", "GAUSS"],
    en=dict(
        what="Free data and programs from Hamilton's work: Markov-switching models, Bayesian structural VARs with sign restrictions and prior information (Baumeister-Hamilton), his alternative to the Hodrick-Prescott filter, Kalman filter and smoother, affine term structure and commodity futures models, examples from the textbook Time Series Analysis, and oil-shock and federal funds rate studies.",
        uses=["Estimate regime-switching models of returns or business cycles",
              "Detrend a series with the Hamilton filter instead of the HP filter",
              "Identify structural VARs with Baumeister-Hamilton priors"],
        needs="MATLAB or GAUSS, depending on the program"),
    zh=dict(
        what="Hamilton 研究配套的免费数据与程序：马尔可夫区制转换模型、带符号约束和先验信息的贝叶斯结构 VAR（Baumeister-Hamilton）、替代 HP 滤波的 Hamilton 滤波、卡尔曼滤波与平滑、仿射期限结构与商品期货模型、教材《Time Series Analysis》的例子，以及石油冲击和联邦基金利率研究。",
        uses=["估计收益率或经济周期的区制转换模型",
              "用 Hamilton 滤波代替 HP 滤波去趋势",
              "用 Baumeister-Hamilton 先验识别结构 VAR"],
        needs="视程序而定：MATLAB 或 GAUSS"))

add(id="bhansen", group="ts", name="Bruce E. Hansen: programs and data",
    author="Bruce E. Hansen (University of Wisconsin-Madison)",
    url="https://users.ssc.wisc.edu/~behansen/progs/progs_subject.htm", lang=["GAUSS", "MATLAB", "R", "Stata"],
    en=dict(
        what="Programs organised by subject: threshold models (threshold regression, panel threshold, threshold autoregression and threshold cointegration, regression kink), structural change tests, unit roots, cointegration, GMM and empirical likelihood, Markov switching, ARCH, nonparametrics, model averaging and shrinkage. Many papers have GAUSS, MATLAB and R versions; the panel threshold model is also in Stata as xthreg.",
        uses=["Test whether a relationship changes above a threshold (e.g. leverage or firm size) with a panel threshold model",
              "Test for structural breaks in a return-predictability or factor-loading regression",
              "Get the original implementation of a test you cite"],
        needs="GAUSS, MATLAB, R or Stata, depending on the program"),
    zh=dict(
        what="按主题整理的程序：门槛模型（门槛回归、面板门槛、门槛自回归与门槛协整、回归拐点）、结构突变检验、单位根、协整、GMM 与经验似然、马尔可夫区制转换、ARCH、非参数、模型平均与收缩。许多论文同时提供 GAUSS、MATLAB 和 R 版本；面板门槛模型另有 Stata 命令 xthreg。",
        uses=["用面板门槛模型检验关系是否在某一门槛（如杠杆率、公司规模）上下发生变化",
              "检验收益可预测性或因子载荷回归中的结构突变",
              "拿到你所引用检验的原作者实现"],
        needs="视程序而定：GAUSS、MATLAB、R 或 Stata"))

# ---------------- volatility / financial econometrics ----------------
add(id="arch", group="vol", name="arch (Python)",
    author="Kevin Sheppard (University of Oxford)",
    url="https://github.com/bashtage/arch", lang=["Python"],
    en=dict(
        what="Python package for financial econometrics. Univariate volatility models (ARCH, GARCH, GJR/TARCH, EGARCH, APARCH, FIGARCH, HARCH, EWMA/RiskMetrics) with constant, AR, HAR and ARCH-in-mean mean equations and normal, Student t, skewed t and GED errors; VaR backtests; unit root and cointegration tests; bootstraps (stationary, circular block, moving block); multiple comparison tests (SPA, StepM, Model Confidence Set); long-run covariance estimation.",
        uses=["Fit GARCH-type models and forecast volatility or Value-at-Risk",
              "Compare many forecasting models with the Model Confidence Set or SPA test",
              "Bootstrap dependent time series for inference"],
        needs="Python 3 (pip install arch)"),
    zh=dict(
        what="金融计量 Python 包。单变量波动率模型（ARCH、GARCH、GJR/TARCH、EGARCH、APARCH、FIGARCH、HARCH、EWMA/RiskMetrics），均值方程可选常数、AR、HAR、ARCH-in-mean，误差分布可选正态、t、偏 t、GED；VaR 回测；单位根与协整检验；平稳/循环块/移动块 bootstrap；多重比较检验（SPA、StepM、Model Confidence Set）；长期协方差估计。",
        uses=["拟合 GARCH 类模型，预测波动率或 VaR",
              "用 Model Confidence Set 或 SPA 检验比较多个预测模型",
              "对有序列相关的时间序列做 bootstrap 推断"],
        needs="Python 3（pip install arch）"))

add(id="mfe", group="vol", name="MFE Toolbox (MATLAB)",
    author="Kevin Sheppard (University of Oxford)",
    url="https://github.com/bashtage/mfe-toolbox", lang=["MATLAB"],
    en=dict(
        what="MATLAB routines mainly for modelling financial time series: univariate GARCH and multivariate GARCH (BEKK, DCC, CCC, OGARCH/GOGARCH, RARCH, RiskMetrics), ARMA, realized volatility measures, bootstraps, unit root tests and density functions; many functions are also useful for macro time series and cross-sectional data. The MATLAB predecessor of the arch Python package; several other authors' code (e.g. Andrew Patton's) calls it.",
        uses=["Estimate multivariate GARCH (e.g. DCC, BEKK) for correlations between assets",
              "Run code from papers that depend on the MFE Toolbox"],
        needs="MATLAB"),
    zh=dict(
        what="主要用于金融时间序列建模的 MATLAB 程序集：单变量 GARCH 与多变量 GARCH（BEKK、DCC、CCC、OGARCH/GOGARCH、RARCH、RiskMetrics）、ARMA、已实现波动率、bootstrap、单位根检验、分布函数等；很多函数也适用于宏观时间序列和截面数据。它是 Python 包 arch 的 MATLAB 前身，其他作者（如 Andrew Patton）的代码也会调用它。",
        uses=["估计多变量 GARCH（如 DCC、BEKK）研究资产间相关性",
              "运行依赖 MFE Toolbox 的论文代码"],
        needs="MATLAB"))

add(id="rugarch", group="vol", name="rugarch (R)",
    author="Alexios Galanos",
    url="https://cran.r-project.org/package=rugarch", lang=["R"],
    en=dict(
        what="R package for univariate GARCH models: many GARCH variants with ARFIMA and in-mean terms and external regressors, with methods for fitting, forecasting, simulation, inference and plotting. Listed in CRAN's Finance and TimeSeries task views; the rmgarch package builds multivariate GARCH models on top of it. GPL-3.",
        uses=["Estimate and forecast volatility in R with a wide choice of GARCH specifications",
              "Rolling-window VaR forecasts and backtests"],
        needs="R"),
    zh=dict(
        what="单变量 GARCH 模型的 R 包：支持多种 GARCH 变体，可加 ARFIMA、in-mean 项和外生变量，提供拟合、预测、模拟、推断和作图方法。收录于 CRAN 的 Finance 和 TimeSeries 任务视图；rmgarch 包在其基础上实现多变量 GARCH。GPL-3 许可。",
        uses=["在 R 中用多种 GARCH 设定估计和预测波动率",
              "滚动窗口 VaR 预测与回测"],
        needs="R"))

add(id="patton", group="vol", name="Andrew Patton: MATLAB code",
    author="Andrew Patton (Duke University)",
    url="https://public.econ.duke.edu/~ap172/code.html", lang=["MATLAB"],
    en=dict(
        what="MATLAB code under a BSD licence: copula toolbox, Hansen (1994) skewed t distribution, Politis-White automatic block-length selection for the bootstrap, exceedance correlations, robust loss functions for comparing volatility forecasts (Patton 2011), monotonic relationship tests (Patton-Timmermann 2010 JFE), multi-horizon forecast bounds tests, factor copulas with GAS dynamics, and code for his Handbook of Economic Forecasting chapter. Most functions need LeSage's Econometrics Toolbox and Sheppard's MFE Toolbox installed.",
        uses=["Test whether expected returns rise monotonically across sorted portfolios (MR test)",
              "Model tail dependence between assets with copulas",
              "Pick the block length for a stationary bootstrap"],
        needs="MATLAB, plus LeSage's and Sheppard's toolboxes"),
    zh=dict(
        what="BSD 许可的 MATLAB 代码：copula 工具箱、Hansen (1994) 偏 t 分布、Politis-White 自动块长选择（bootstrap）、超越相关（exceedance correlation）、比较波动率预测的稳健损失函数（Patton 2011）、单调关系检验（Patton-Timmermann 2010 JFE）、多期预测界检验、带 GAS 动态的因子 copula，以及其 Handbook of Economic Forecasting 章节代码。多数函数需先安装 LeSage 计量工具箱和 Sheppard 的 MFE Toolbox。",
        uses=["检验排序组合的预期收益是否单调递增（MR 检验）",
              "用 copula 刻画资产间的尾部相依",
              "为平稳 bootstrap 选择块长"],
        needs="MATLAB，另需 LeSage 与 Sheppard 的工具箱"))

# ---------------- panel / FE / SE ----------------
add(id="linearmodels", group="panel", name="linearmodels (Python)",
    author="Kevin Sheppard (University of Oxford)",
    url="https://github.com/bashtage/linearmodels", lang=["Python"],
    en=dict(
        what="Python package that adds what statsmodels lacks: panel models (fixed effects up to two-way, random effects, first difference, between, pooled, Fama-MacBeth) with clustered standard errors; absorbing least squares for high-dimensional effects; IV estimators (2SLS, LIML, GMM, JIVE) with first-stage tests; factor asset pricing models (two- and three-step, time-series, GMM); system estimators (SUR, 3SLS, system GMM).",
        uses=["Run Fama-MacBeth regressions or two-way fixed effects with clustered errors in Python",
              "Test a factor model on test portfolios by GMM",
              "Estimate IV regressions with weak-instrument diagnostics"],
        needs="Python 3 (pip install linearmodels)"),
    zh=dict(
        what="补充 statsmodels 缺失功能的 Python 包：面板模型（最多双向固定效应、随机效应、一阶差分、组间、混合 OLS、Fama-MacBeth）并支持聚类标准误；吸收高维效应的 Absorbing LS；工具变量估计（2SLS、LIML、GMM、JIVE）及第一阶段检验；因子资产定价模型（两步/三步、时间序列、GMM）；系统估计（SUR、3SLS、系统 GMM）。",
        uses=["在 Python 中做 Fama-MacBeth 回归或带聚类标准误的双向固定效应",
              "用 GMM 在测试组合上检验因子模型",
              "估计工具变量回归并做弱工具诊断"],
        needs="Python 3（pip install linearmodels）"))

add(id="fixest", group="panel", name="fixest (R)",
    author="Laurent Bergé",
    url="https://github.com/lrberge/fixest", lang=["R"],
    en=dict(
        what="Fast R package for estimations with many fixed effects: OLS, IV, GLM (e.g. Poisson), maximum likelihood and difference-in-differences (including Sun-Abraham event studies), with several built-in variance estimators (clustered, two-way clustered, Newey-West, Driscoll-Kraay), multiple estimations in one call, panel lags/leads, LaTeX tables and coefficient/event-study plots. The stata2r site maps Stata commands to fixest.",
        uses=["Regress firm outcomes on treatment with firm and year-by-industry fixed effects on millions of rows",
              "Produce event-study plots and publication tables directly",
              "Move from Stata reghdfe to R"],
        needs="R"),
    zh=dict(
        what="高效的多固定效应估计 R 包：OLS、IV、GLM（如 Poisson）、极大似然和双重差分（含 Sun-Abraham 事件研究），内置多种方差估计（聚类、双向聚类、Newey-West、Driscoll-Kraay），一次调用跑多个模型，面板滞后/超前，直接输出 LaTeX 表格和系数/事件研究图。stata2r 网站有 Stata 命令到 fixest 的对照。",
        uses=["在百万行数据上做带公司和行业×年份固定效应的回归",
              "直接输出事件研究图和论文表格",
              "从 Stata 的 reghdfe 迁移到 R"],
        needs="R"))

add(id="pyfixest", group="panel", name="PyFixest (Python)",
    author="PyFixest developers (py-econometrics)",
    url="https://github.com/py-econometrics/pyfixest", lang=["Python"],
    en=dict(
        what="Python package for fast regressions with high-dimensional fixed effects that follows fixest syntax and defaults: OLS, WLS, IV and GLMs (Poisson, logit, probit) with fixed effects; quantile regression; DiD estimators (TWFE, did2s, local projections, Sun-Abraham); Gelbach decomposition; robust, clustered and HAC errors; wild cluster bootstrap; randomization inference and multiple-testing corrections.",
        uses=["Run reghdfe/fixest-style regressions in a Python pipeline",
              "Wild cluster bootstrap when there are few clusters",
              "Staggered DiD event studies in Python"],
        needs="Python 3 (pip install pyfixest)"),
    zh=dict(
        what="沿用 fixest 语法和默认设置的 Python 高维固定效应回归包：带固定效应的 OLS、WLS、IV 和 GLM（Poisson、logit、probit）；分位数回归；双重差分估计（TWFE、did2s、局部投影、Sun-Abraham）；Gelbach 分解；稳健、聚类和 HAC 标准误；wild cluster bootstrap；随机化推断和多重检验校正。",
        uses=["在 Python 流程中做 reghdfe/fixest 式回归",
              "聚类数少时用 wild cluster bootstrap",
              "在 Python 中做交错 DiD 事件研究"],
        needs="Python 3（pip install pyfixest）"))

add(id="reghdfe", group="panel", name="reghdfe (Stata)",
    author="Sergio Correia",
    url="https://github.com/sergiocorreia/reghdfe", lang=["Stata"],
    en=dict(
        what="Stata command for linear, IV and GMM regressions with any number of fixed effects, the standard tool in empirical corporate finance. Supports multi-way clustering, individual fixed effects (group/indiv options), experimental Driscoll-Kraay errors; companion commands ivreghdfe and ppmlhdfe (Poisson with fixed effects). Install from SSC or GitHub.",
        uses=["Firm-year panels with firm, year and industry-by-year fixed effects",
              "Poisson regressions with fixed effects (ppmlhdfe) when the outcome has zeros or is log-like",
              "Director- or manager-level fixed effects with the individual FE options"],
        needs="Stata (ssc install reghdfe)"),
    zh=dict(
        what="支持任意多组固定效应的线性、IV 和 GMM 回归 Stata 命令，是实证公司金融的标准工具。支持多维聚类、个体固定效应（group/indiv 选项）、实验性的 Driscoll-Kraay 标准误；配套命令 ivreghdfe 和 ppmlhdfe（带固定效应的 Poisson）。可从 SSC 或 GitHub 安装。",
        uses=["带公司、年份及行业×年份固定效应的公司-年度面板回归",
              "因变量有零值或适合对数时，用 ppmlhdfe 做带固定效应的 Poisson 回归",
              "用个体固定效应选项估计董事或高管固定效应"],
        needs="Stata（ssc install reghdfe）"))

add(id="petersen", group="panel", name="Petersen: standard errors in finance panel data (programming advice and test data)",
    author="Mitchell A. Petersen (Northwestern Kellogg)",
    url="https://www.kellogg.northwestern.edu/faculty/petersen/htm/papers/se/se_programming.htm", lang=["Stata", "R", "SAS"],
    en=dict(
        what="Companion page to Petersen (2009 RFS) on standard errors in finance panels. Stata (and SAS) instructions for White, one-way and two-way clustered (firm and time) standard errors, Fama-MacBeth and Newey-West, plus a test data set with the standard errors each method should produce, so you can check your own code. Links to R code by another researcher.",
        uses=["Check that your clustering code reproduces the published numbers on the test data",
              "Decide between firm-clustered, time-clustered, two-way clustered and Fama-MacBeth errors"],
        needs="Stata or SAS (R via linked page)"),
    zh=dict(
        what="Petersen (2009 RFS) 金融面板标准误论文的配套页面。给出 Stata（及 SAS）写法：White、单维和双维（公司和时间）聚类标准误、Fama-MacBeth、Newey-West，并提供测试数据集及各方法应得到的标准误，可用来核对自己的代码。页面还链接了其他学者写的 R 代码。",
        uses=["在测试数据上核对自己的聚类代码是否得到与公布结果相同的数字",
              "在公司聚类、时间聚类、双维聚类和 Fama-MacBeth 之间做选择"],
        needs="Stata 或 SAS（R 见页面链接）"))

add(id="boottest", group="panel", name="boottest (Stata, wild bootstrap)",
    author="David Roodman",
    url="https://github.com/droodman/boottest", lang=["Stata"],
    en=dict(
        what="Stata module for fast wild bootstrap inference after OLS, IV, fixed effects and other estimators, including the wild cluster bootstrap and the wild restricted efficient bootstrap for IV. Releases on GitHub are usually also posted on SSC.",
        uses=["Reliable p-values when you cluster by state, country or industry and have few clusters",
              "Weak-instrument-robust inference in IV regressions"],
        needs="Stata (ssc install boottest)"),
    zh=dict(
        what="OLS、IV、固定效应等估计之后进行快速 wild bootstrap 推断的 Stata 模块，包括 wild cluster bootstrap 和用于 IV 的 wild restricted efficient bootstrap。GitHub 上发布的版本通常同步到 SSC。",
        uses=["按州、国家或行业聚类而聚类数很少时得到可靠的 p 值",
              "IV 回归中对弱工具稳健的推断"],
        needs="Stata（ssc install boottest）"))

# ---------------- causal inference ----------------
add(id="did_cs", group="causal", name="did (R): Callaway and Sant'Anna DiD",
    author="Brantly Callaway and Pedro H.C. Sant'Anna",
    url="https://github.com/bcallaway11/did", lang=["R"],
    en=dict(
        what="R package implementing Callaway and Sant'Anna (2021, Journal of Econometrics) difference-in-differences with multiple periods and staggered treatment timing. Estimates group-time average treatment effects, allows heterogeneous and dynamic effects and parallel trends conditional on covariates, and aggregates them into overall effects or event-study estimates.",
        uses=["Estimate the effect of staggered regulation (e.g. state laws adopted in different years) on firms",
              "Replace a two-way fixed effects event study whose weights may be negative"],
        needs="R (Stata version: csdid)"),
    zh=dict(
        what="实现 Callaway 和 Sant'Anna (2021, Journal of Econometrics) 多期、交错处理时点双重差分的 R 包。估计分组-时间平均处理效应，允许效应异质和动态、允许在控制协变量后平行趋势成立，并可汇总为总体效应或事件研究估计。",
        uses=["估计各州不同年份陆续实施的法规对公司的影响",
              "替代权重可能为负的双向固定效应事件研究"],
        needs="R（Stata 版：csdid）"))

add(id="did_naqvi", group="causal", name="Difference-in-differences software guide (Asjad Naqvi)",
    author="Asjad Naqvi",
    url="https://asjadnaqvi.github.io/DiD/", lang=["Stata", "R", "Python", "Julia"],
    en=dict(
        what="Regularly updated index of modern DiD packages in Stata, R, Python and Julia (Callaway-Sant'Anna, Sun-Abraham, de Chaisemartin-D'Haultfoeuille, Borusyak-Jaravel-Spiess, synthetic DiD, Bacon decomposition and others) with short implementation examples in Stata and R, plus readings, books, videos and workshops. Last checked date is shown on the page.",
        uses=["Find which package implements a given new DiD estimator in your language",
              "Copy a minimal working example before running it on your own panel"],
        needs="Any of Stata, R, Python, Julia"),
    zh=dict(
        what="定期更新的新型双重差分软件索引，覆盖 Stata、R、Python 和 Julia（Callaway-Sant'Anna、Sun-Abraham、de Chaisemartin-D'Haultfoeuille、Borusyak-Jaravel-Spiess、合成 DiD、Bacon 分解等），附 Stata 和 R 的简短实现示例，以及阅读材料、书、视频和工作坊。页面标有最近检查日期。",
        uses=["查某个新 DiD 估计量在你用的语言里由哪个包实现",
              "先抄一个最小可运行示例，再用到自己的面板上"],
        needs="Stata、R、Python、Julia 任一"))

add(id="rdpackages", group="causal", name="RD Packages (rdrobust and companions)",
    author="Matias D. Cattaneo, Rocío Titiunik and coauthors",
    url="https://rdpackages.github.io/", lang=["Python", "R", "Stata"],
    en=dict(
        what="Maintained software for regression discontinuity designs, each in Python, R and Stata: rdrobust (local polynomial estimation, robust bias-corrected inference, RD plots), rddensity (manipulation test at the cutoff), rdlocrand (local randomization), rdpower (power and sample size), rdhte (heterogeneous effects), rd2d (geographic/boundary designs), rdmulti (multiple cutoffs or scores). Replication files and references on the site.",
        uses=["Close-vote shareholder proposals, index inclusion cutoffs or credit-score thresholds",
              "Test for manipulation of the running variable before trusting an RD estimate"],
        needs="Python, R or Stata"),
    zh=dict(
        what="持续维护的断点回归软件，每个都有 Python、R 和 Stata 版本：rdrobust（局部多项式估计、稳健偏差校正推断、RD 图）、rddensity（断点处操纵检验）、rdlocrand（局部随机化）、rdpower（功效与样本量）、rdhte（异质效应）、rd2d（地理/边界断点）、rdmulti（多断点或多分配变量）。网站有复现文件和参考文献。",
        uses=["股东提案险胜/险败、指数纳入门槛、信用评分门槛等设计",
              "在相信 RD 估计之前检验分配变量是否被操纵"],
        needs="Python、R 或 Stata"))

add(id="binsreg", group="causal", name="binsreg (binscatter with valid inference)",
    author="Matias D. Cattaneo, Richard K. Crump, Max H. Farrell and Yingjie Feng",
    url="https://github.com/nppackages/binsreg", lang=["Python", "R", "Stata"],
    en=dict(
        what="Binscatter estimation, inference and plots in Python, R and Stata: binsreg (least squares), binsqreg (quantile), binsglm (GLM), binslogit/binsprobit (Stata), binstest (tests of parametric form and shape such as monotonicity), binspwc (pairwise group comparisons) and binsregselect (data-driven choice of the number of bins).",
        uses=["Draw a binned scatter of returns on a characteristic with confidence bands",
              "Test whether a relationship is linear or monotone instead of eyeballing a binscatter"],
        needs="Python, R or Stata"),
    zh=dict(
        what="分箱散点图（binscatter）的估计、推断和作图工具，提供 Python、R 和 Stata 版本：binsreg（最小二乘）、binsqreg（分位数）、binsglm（广义线性）、binslogit/binsprobit（Stata）、binstest（检验线性、单调性等函数形式）、binspwc（组间两两比较）、binsregselect（由数据选择分箱数）。",
        uses=["画收益对某个特征的分箱散点图并附置信带",
              "检验关系是否线性或单调，而不是只看分箱散点图"],
        needs="Python、R 或 Stata"))

# ---------------- asset pricing ----------------
add(id="osap_code", group="ap", name="Open Source Asset Pricing: signal and portfolio code",
    author="Andrew Y. Chen and Tom Zimmermann",
    url="https://github.com/OpenSourceAP/CrossSection", lang=["Python", "R"],
    en=dict(
        what="Code behind Chen and Zimmermann (2022, Critical Finance Review). Signals/pyCode downloads data from WRDS and elsewhere and builds about 200 stock-level cross-sectional predictors in Python; Portfolios/Code (R) turns signals into sorted portfolios and long-short returns. Each signal is documented against its original paper.",
        uses=["See exactly how a published anomaly is constructed before you build a new one",
              "Rebuild signals on your own WRDS sample or with a different filter",
              "Use the ready-made data (linked entry) when you do not need to rerun the code"],
        needs="Python and R; WRDS subscription (CRSP, Compustat, IBES) to rerun"),
    zh=dict(
        what="Chen 和 Zimmermann (2022, Critical Finance Review) 的代码。Signals/pyCode 从 WRDS 等来源下载数据，用 Python 构造约 200 个股票层面截面预测变量；Portfolios/Code（R）把信号做成排序组合和多空收益。每个信号都对照原始论文写了说明。",
        uses=["自己构造新异象之前，先看已发表异象具体怎么构造",
              "在自己的 WRDS 样本或不同筛选条件下重建信号",
              "不需要重跑代码时，直接用现成数据（见关联条目）"],
        needs="Python 和 R；重跑需要 WRDS 订阅（CRSP、Compustat、IBES）"),
    data=["osap"])

add(id="jkp_code", group="ap", name="JKP global factor data code (jkp-data)",
    author="Theis Ingerslev Jensen, Bryan Kelly and Lasse Heje Pedersen",
    url="https://github.com/bkelly-lab/jkp-data", lang=["Python"],
    en=dict(
        what="Python code that builds the global data set of stock returns, firm characteristics (about 150) and long-short factor returns from Jensen, Kelly and Pedersen (2023, Journal of Finance) 'Is There a Replication Crisis in Finance?'. Replaces the older SAS code in bkelly-lab/ReplicationCrisis, which is no longer maintained. Without WRDS, use the precomputed factors (linked entry).",
        uses=["Build characteristics and factors for markets outside the US with one consistent definition",
              "Change a characteristic definition or breakpoint and rebuild the factors"],
        needs="Python; WRDS subscription (CRSP, Compustat, IBES)"),
    zh=dict(
        what="构建 Jensen、Kelly 和 Pedersen (2023, Journal of Finance)《Is There a Replication Crisis in Finance?》全球股票收益、公司特征（约 150 个）和多空因子收益数据的 Python 代码。取代已停止维护的 bkelly-lab/ReplicationCrisis 旧版 SAS 代码。没有 WRDS 时可直接用预先算好的因子（见关联条目）。",
        uses=["用统一定义为美国以外市场构造公司特征和因子",
              "修改某个特征定义或分位点后重建因子"],
        needs="Python；WRDS 订阅（CRSP、Compustat、IBES）"),
    data=["jkp"])

add(id="assaying", group="ap", name="Assaying Anomalies toolkit (Novy-Marx and Velikov)",
    author="Robert Novy-Marx and Mihail Velikov",
    url="https://github.com/velikov-mihail/AssayingAnomalies", lang=["Python"],
    en=dict(
        what="Python package that tests whether a new cross-sectional return predictor is really new, following Novy-Marx and Velikov 'Assaying Anomalies'. Give it a stock-month signal and it runs portfolio sorts, factor-model alphas, trading-cost-adjusted performance, Fama-MacBeth regressions and comparisons with about 160 published anomalies, then writes a LaTeX/PDF report. Its building blocks (univariate and bivariate sorts, factor regressions, Fama-MacBeth, trading costs) can be used on their own.",
        uses=["Produce the standard battery of anomaly tests that referees ask for",
              "Check whether a new signal survives trading costs and known anomalies"],
        needs="Python; WRDS subscription (CRSP, Compustat). Without WRDS only a synthetic demo database"),
    zh=dict(
        what="检验新截面收益预测变量是否真的“新”的 Python 包，基于 Novy-Marx 和 Velikov 的《Assaying Anomalies》。输入股票-月度信号，自动做组合排序、因子模型 alpha、扣除交易成本后的表现、Fama-MacBeth 回归，并与约 160 个已发表异象比较，最后生成 LaTeX/PDF 报告。其中的模块（单/双变量排序、因子回归、Fama-MacBeth、交易成本）也可单独使用。",
        uses=["一次跑完审稿人常要求的异象检验",
              "检查新信号在扣除交易成本、控制已知异象后是否仍然有效"],
        needs="Python；WRDS 订阅（CRSP、Compustat）。没有 WRDS 只能建合成演示库"),
    data=["osap"])

add(id="ipca", group="ml", name="IPCA: Instrumented Principal Components Analysis",
    author="Bryan Kelly's lab (Kelly, Pruitt and Su)",
    url="https://github.com/bkelly-lab/ipca", lang=["Python"],
    en=dict(
        what="Python implementation of Instrumented PCA (Kelly, Pruitt and Su), a latent factor model whose loadings are linear in observable characteristics. Takes an entity-time panel of characteristics and returns, estimates the characteristic-to-loading map (Gamma) and the latent factors. Installable with pip.",
        uses=["Estimate a characteristic-based latent factor model of the cross-section of returns",
              "Compare IPCA factors with Fama-French or q-factors in out-of-sample tests"],
        needs="Python (pip install ipca)"),
    zh=dict(
        what="Instrumented PCA（Kelly、Pruitt 和 Su）的 Python 实现：一种因子载荷是可观测特征线性函数的潜在因子模型。输入个体-时间面板的特征和收益，估计特征到载荷的映射（Gamma）和潜在因子。可用 pip 安装。",
        uses=["估计基于公司特征的截面收益潜在因子模型",
              "在样本外检验中把 IPCA 因子与 Fama-French 或 q 因子比较"],
        needs="Python（pip install ipca）"))

add(id="equitychars", group="ap", name="EquityCharacteristics: firm characteristics toolkit",
    author="Xin He and Guanhao Feng (City University of Hong Kong)",
    url="https://feng-cityuhk.github.io/EquityCharacteristics/", lang=["Python", "SAS"],
    en=dict(
        what="Python (and SAS) toolkit that computes about 60 stock characteristics at the firm and portfolio level from CRSP, Compustat and IBES: annual, quarterly and monthly accounting characteristics, rolling CAPM beta, residual variance, illiquidity, max daily return, turnover and volume volatility, bid-ask spread, zero-trade days, SUE, analyst revisions and earnings-announcement returns, with imputation and rank standardisation. A China A-share version is listed separately.",
        uses=["Build a characteristics panel for machine-learning return prediction",
              "Check how a standard characteristic is defined before coding your own"],
        needs="Python or SAS; WRDS (CRSP, Compustat, IBES)"),
    zh=dict(
        what="用 CRSP、Compustat 和 IBES 计算约 60 个股票特征（公司层面和组合层面）的 Python（另有 SAS）工具包：年度/季度/月度会计特征、滚动 CAPM beta、残差方差、非流动性、最大日收益、换手率和成交额波动、买卖价差、零交易天数、SUE、分析师预测修正和盈余公告收益，并做缺失值填补和排序标准化。中国 A 股版本另列一条。",
        uses=["为机器学习收益预测构建特征面板",
              "自己写代码前，先看标准特征是怎么定义的"],
        needs="Python 或 SAS；WRDS（CRSP、Compustat、IBES）"))

add(id="tidyfinance", group="ap", name="Tidy Finance (R and Python)",
    author="Christoph Scheuch, Stefan Voigt, Patrick Weiss and Christoph Frey",
    url="https://www.tidy-finance.org/", lang=["R", "Python"],
    en=dict(
        what="Free open-source book and companion packages (tidyfinance for R and Python) for reproducible empirical finance, with R and Python side by side in every chapter. Covers accessing and cleaning CRSP, Compustat and TRACE, beta estimation, univariate and bivariate portfolio sorts, replicating Fama-French factors, Fama-MacBeth regressions, fixed effects and clustered errors, difference-in-differences, factor selection with machine learning, option pricing and portfolio choice.",
        uses=["Learn a clean pipeline from raw WRDS data to portfolio sorts and factor tests",
              "Use it as course material for an empirical asset pricing class",
              "Download free data (e.g. Fama-French factors, stock prices) with the tidyfinance package"],
        needs="R or Python; WRDS for the CRSP/Compustat chapters"),
    zh=dict(
        what="免费开源的书和配套包（R 与 Python 的 tidyfinance），讲可复现的实证金融研究，每章 R 和 Python 并列。内容包括 CRSP、Compustat、TRACE 的获取与清洗，beta 估计，单/双变量组合排序，复制 Fama-French 因子，Fama-MacBeth 回归，固定效应与聚类标准误，双重差分，机器学习因子选择，期权定价和组合选择。",
        uses=["学习从原始 WRDS 数据到组合排序和因子检验的完整流程",
              "作为实证资产定价课程教材",
              "用 tidyfinance 包下载免费数据（如 Fama-French 因子、股价）"],
        needs="R 或 Python；CRSP/Compustat 章节需要 WRDS"),
    data=["french"], teach=True)

# ---------------- text ----------------
add(id="edgarcrawler", group="text", name="EDGAR-CRAWLER",
    author="Lefteris Loukas and coauthors",
    url="https://github.com/lefterisloukas/edgar-crawler", lang=["Python"],
    en=dict(
        what="Open-source Python toolkit that downloads SEC EDGAR filings for all US public companies (filter by year, quarter, filing type, company) and parses item sections of 10-K, 10-Q and 8-K filings (e.g. Item 1A risk factors, Item 7 MD&A) into clean JSON. Presented at WWW 2025; the EDGAR-CORPUS data set was built with it.",
        uses=["Extract risk-factor or MD&A text for textual analysis without writing a parser",
              "Build a firm-year text panel to merge with CRSP/Compustat by CIK"],
        needs="Python; free (respects SEC fair-access rules)"),
    zh=dict(
        what="开源 Python 工具包：下载所有美国上市公司的 SEC EDGAR 文件（可按年份、季度、文件类型、公司筛选），并把 10-K、10-Q、8-K 的各个 Item（如 Item 1A 风险因素、Item 7 MD&A）解析成干净的 JSON。发表于 WWW 2025；EDGAR-CORPUS 数据集就是用它构建的。",
        uses=["不必自己写解析器，直接提取风险因素或 MD&A 文本做文本分析",
              "构建公司-年度文本面板，用 CIK 与 CRSP/Compustat 合并"],
        needs="Python；免费（遵守 SEC 访问频率规定）"),
    data=["edgarcorpus", "edgar"])

# ---------------- spatial ----------------
add(id="lesage", group="spatial", name="Econometrics Toolbox and Spatial Econometrics Toolbox (LeSage)",
    author="James P. LeSage",
    url="https://www.spatial-econometrics.com/", lang=["MATLAB"],
    en=dict(
        what="Free MATLAB toolbox of over 350 functions with demos and a 350-page manual: least squares, 2SLS/3SLS/SUR, logit/probit/tobit and Bayesian versions, VAR/BVAR/ECM with forecasting, regime switching, cointegration tests, Gibbs sampling with MCMC diagnostics, and maximum likelihood and Bayesian spatial models (SAR, SEM, SDM); a separate spatial panel toolbox. Anyone may use it without attribution. Several other toolboxes (e.g. Patton's) depend on it.",
        uses=["Estimate spatial spillovers between regions, banks or firms (spatial autoregressive models)",
              "Spatial panel models for regional house prices or local lending"],
        needs="MATLAB"),
    zh=dict(
        what="免费的 MATLAB 工具箱，350 多个函数，附示例和 350 页手册：最小二乘、2SLS/3SLS/SUR、logit/probit/tobit 及其贝叶斯版本、VAR/BVAR/ECM 及预测、区制转换、协整检验、Gibbs 抽样与 MCMC 诊断，以及极大似然和贝叶斯空间模型（SAR、SEM、SDM）；另有空间面板工具箱。任何人都可使用，无需署名。其他工具箱（如 Patton 的代码）依赖它。",
        uses=["估计地区、银行或公司之间的空间溢出（空间自回归模型）",
              "用空间面板模型研究地区房价或地方信贷"],
        needs="MATLAB"))


# ---------------- added 2026-12-14 (second batch) ----------------
add(id="lpirfs", group="ts", name="lpirfs (R, local projections)",
    author="Philipp Adämmer",
    url="https://cran.r-project.org/package=lpirfs", lang=["R"],
    en=dict(
        what="R package on CRAN that estimates and plots impulse responses by local projections (Jordà 2005): linear and nonlinear (state-dependent) responses, explained in Adämmer (2019, R Journal).",
        uses=["Estimate the response of credit spreads or stock returns to a monetary policy shock horizon by horizon",
              "Compare responses in recessions and expansions with state-dependent local projections"],
        needs="R"),
    zh=dict(
        what="CRAN 上的局部投影（Jordà 2005）脉冲响应 R 包：估计并画出线性和非线性（状态依赖）脉冲响应，方法和用法见 Adämmer (2019, R Journal)。",
        uses=["逐期估计信用利差或股票收益对货币政策冲击的响应",
              "用状态依赖局部投影比较衰退期和扩张期的响应"],
        needs="R"))

add(id="quantecon", group="ts", name="QuantEcon lectures (Python)",
    author="Thomas J. Sargent and John Stachurski",
    url="https://python.quantecon.org/intro.html", lang=["Python"],
    en=dict(
        what="Free online lecture series with runnable Python code (CC BY-SA 4.0). The intermediate series has an 'Asset Pricing and Finance' part (finite-state asset pricing, consumption-based returns, estimating Euler equations by GMM, Arrow securities, heterogeneous beliefs and bubbles, affine models of asset prices, the recovery theorem), plus Markov chains and three lectures on the Kalman filter and VARs.",
        uses=["Learn to solve and simulate asset pricing models in code",
              "Teaching material for a macro-finance or computational methods course"],
        needs="Python"),
    zh=dict(
        what="免费在线讲义，附可运行的 Python 代码（CC BY-SA 4.0）。中级系列有“资产定价与金融”部分（有限状态资产定价、基于消费的收益、用 GMM 估计欧拉方程、Arrow 证券、异质信念与泡沫、仿射资产价格模型、恢复定理），另有马尔可夫链和三讲卡尔曼滤波与 VAR。",
        uses=["学习用代码求解和模拟资产定价模型",
              "作为宏观金融或计算方法课程的教材"],
        needs="Python"),
    teach=True)

add(id="highfrequency", group="hf", name="highfrequency (R)",
    author="Kris Boudt, Jonathan Cornelissen, Scott Payseur, Onno Kleen, Emil Sjoerup and others",
    url="https://cran.r-project.org/package=highfrequency", lang=["R"],
    en=dict(
        what="R package for high-frequency trade and quote data: managing, cleaning and matching trades and quotes; liquidity measures; realized volatility and covariance estimators with forecasting models (e.g. HAR); price jump tests; microstructure noise; intraday periodicity. Described in Boudt, Kleen and Sjoerup (2022, Journal of Statistical Software).",
        uses=["Compute daily realized variance from intraday prices and forecast it with HAR models",
              "Clean TAQ-style trades and quotes before computing liquidity measures"],
        needs="R; your own intraday data (e.g. TAQ via WRDS)"),
    zh=dict(
        what="处理高频成交和报价数据的 R 包：成交与报价的整理、清洗和匹配；流动性指标；已实现波动率和协方差估计及预测模型（如 HAR）；价格跳跃检验；微观结构噪声；日内周期性。见 Boudt、Kleen 和 Sjoerup (2022, Journal of Statistical Software)。",
        uses=["用日内价格计算每日已实现方差，并用 HAR 模型预测",
              "在计算流动性指标前清洗 TAQ 类成交与报价数据"],
        needs="R；自备日内数据（如通过 WRDS 获取的 TAQ）"))

add(id="holden_taq", group="hf", name="Holden and Jacobsen TAQ liquidity code (SAS)",
    author="Craig W. Holden and Stacey Jacobsen",
    url="https://host.kelley.iu.edu/cholden/index.htm", lang=["SAS"],
    en=dict(
        what="SAS code from Holden and Jacobsen (2014, Journal of Finance) for Daily TAQ and Monthly TAQ. It pulls TAQ data for the firms and dates you choose, cleans it, builds the complete official NBBO (Daily TAQ's NBBO file alone is incomplete), signs trades (Lee-Ready and other conventions) and computes quoted, effective and realized spreads and price impact. Runs in the WRDS Cloud or on a PC; updated for nanosecond timestamps; step-by-step instructions linked on the page.",
        uses=["Measure transaction costs and liquidity of US stocks at daily or monthly frequency",
              "Follow the literature's standard NBBO construction instead of writing your own"],
        needs="SAS; WRDS access to Daily or Monthly TAQ"),
    zh=dict(
        what="Holden 和 Jacobsen (2014, Journal of Finance) 针对 Daily TAQ 和 Monthly TAQ 的 SAS 代码。按你选定的公司和日期提取 TAQ 数据并清洗，构造完整的官方 NBBO（Daily TAQ 自带的 NBBO 文件本身不完整），对交易方向分类（Lee-Ready 等方法），计算报价价差、有效价差、实现价差和价格冲击。可在 WRDS Cloud 或本地运行；已适配纳秒时间戳；页面附分步说明。",
        uses=["按日或按月度量美国股票的交易成本和流动性",
              "采用文献通行的 NBBO 构造方法，而不是自己从头写"],
        needs="SAS；可访问 WRDS 上的 Daily 或 Monthly TAQ"))

add(id="ivreg2", group="panel", name="ivreg2 (Stata)",
    author="Christopher F. Baum, Mark E. Schaffer and Steven Stillman",
    url="https://ideas.repec.org/c/boc/bocode/s425401.html", lang=["Stata"],
    en=dict(
        what="Stata module for IV/2SLS, two-step GMM, continuously updated GMM and LIML/k-class estimation, with HAC, two-way clustered, Kiefer and Driscoll-Kraay standard errors. Reports Hansen J and Anderson-Rubin overidentification tests, C statistics for instrument exogeneity, Cragg-Donald and Kleibergen-Paap weak-instrument statistics, and tests of instrument redundancy.",
        uses=["Report the weak-instrument and overidentification statistics referees expect",
              "IV regressions with two-way clustered standard errors (ivreghdfe adds many fixed effects)"],
        needs="Stata (ssc install ivreg2)"),
    zh=dict(
        what="IV/2SLS、两步 GMM、连续更新 GMM 和 LIML/k-class 估计的 Stata 模块，支持 HAC、双维聚类、Kiefer 和 Driscoll-Kraay 标准误。报告 Hansen J 和 Anderson-Rubin 过度识别检验、工具变量外生性的 C 统计量、Cragg-Donald 和 Kleibergen-Paap 弱工具统计量，以及工具冗余检验。",
        uses=["报告审稿人常要求的弱工具和过度识别统计量",
              "带双维聚类标准误的 IV 回归（需要多组固定效应时用 ivreghdfe）"],
        needs="Stata（ssc install ivreg2）"))

add(id="xtscc", group="panel", name="xtscc (Stata, Driscoll-Kraay standard errors)",
    author="Daniel Hoechle",
    url="https://ideas.repec.org/c/boc/bocode/s456787.html", lang=["Stata"],
    en=dict(
        what="Stata module that computes Driscoll and Kraay (1998) standard errors, robust to heteroskedasticity, autocorrelation and cross-sectional dependence, for pooled OLS, pooled WLS and fixed-effects panel regressions. Described in Hoechle (2007, Stata Journal).",
        uses=["Panels where all firms are hit by common shocks (macro or market-wide), so errors are correlated across firms",
              "Robustness check next to firm- and time-clustered errors"],
        needs="Stata (ssc install xtscc)"),
    zh=dict(
        what="计算 Driscoll-Kraay (1998) 标准误的 Stata 模块，对异方差、自相关和截面相关都稳健，适用于混合 OLS、混合 WLS 和固定效应面板回归。见 Hoechle (2007, Stata Journal)。",
        uses=["所有公司都受共同冲击（宏观或全市场）影响、误差在公司间相关的面板",
              "与公司聚类、时间聚类标准误并列做稳健性检验"],
        needs="Stata（ssc install xtscc）"))

add(id="asreg", group="panel", name="asreg (Stata, rolling and Fama-MacBeth regressions)",
    author="Attaullah Shah",
    url="https://ideas.repec.org/c/boc/bocode/s458339.html", lang=["Stata"],
    en=dict(
        what="Stata module for rolling or recursive window regressions, by-group (cross-sectional) regressions and two-step Fama-MacBeth regressions. Much faster than looping or Stata's rolling prefix; saves coefficients, standard errors, R-squared, fitted values and residuals.",
        uses=["Estimate rolling 60-month CAPM betas for every stock",
              "Run Fama-MacBeth regressions with Newey-West standard errors in Stata"],
        needs="Stata (ssc install asreg)"),
    zh=dict(
        what="做滚动或递归窗口回归、分组（截面）回归和两步 Fama-MacBeth 回归的 Stata 模块。比循环或 Stata 自带的 rolling 快得多；可保存系数、标准误、R²、拟合值和残差。",
        uses=["为每只股票估计滚动 60 个月的 CAPM beta",
              "在 Stata 中做带 Newey-West 标准误的 Fama-MacBeth 回归"],
        needs="Stata（ssc install asreg）"))

add(id="estout", group="panel", name="estout / esttab (Stata regression tables)",
    author="Ben Jann",
    url="https://repec.sowi.unibe.ch/stata/estout/", lang=["Stata"],
    en=dict(
        what="Stata package that turns stored estimation results from one or several models into publication-style regression tables for LaTeX, HTML, spreadsheets or word processors. Commands: esttab (quick tables), estout, eststo (store results) and estadd (add statistics such as fixed-effect indicators or means).",
        uses=["Export a multi-column regression table straight to LaTeX",
              "Add rows such as 'Firm FE: Yes' or the mean of the dependent variable"],
        needs="Stata (ssc install estout)"),
    zh=dict(
        what="把一个或多个模型的估计结果整理成论文格式回归表的 Stata 包，可输出到 LaTeX、HTML、电子表格或文字处理软件。命令包括 esttab（快速出表）、estout、eststo（保存结果）和 estadd（加入固定效应标识、均值等统计量）。",
        uses=["把多列回归表直接导出成 LaTeX",
              "加入“公司固定效应：是”或因变量均值等行"],
        needs="Stata（ssc install estout）"))

add(id="rwolf", group="causal", name="rwolf (Stata, Romano-Wolf multiple testing)",
    author="Damian Clarke",
    url="https://ideas.repec.org/c/boc/bocode/s458276.html", lang=["Stata"],
    en=dict(
        what="Stata module that computes Romano-Wolf stepdown adjusted p-values for multiple hypothesis testing, using studentized bootstrap replications. Described in Clarke, Romano and Wolf (2020, Stata Journal).",
        uses=["Adjust p-values when one treatment is tested on many outcomes",
              "Show a result is not an artefact of testing many specifications"],
        needs="Stata (ssc install rwolf)"),
    zh=dict(
        what="计算 Romano-Wolf 逐步调整 p 值的 Stata 模块，用学生化 bootstrap 做多重假设检验校正。见 Clarke、Romano 和 Wolf (2020, Stata Journal)。",
        uses=["同一处理变量检验多个结果变量时调整 p 值",
              "说明结果不是多次尝试设定碰出来的"],
        needs="Stata（ssc install rwolf）"))

add(id="doubleml", group="ml", name="DoubleML (Python and R)",
    author="Philipp Bach, Victor Chernozhukov, Malte Kurz, Martin Spindler, Sven Klaassen and others",
    url="https://github.com/DoubleML/doubleml-for-py", lang=["Python", "R"],
    en=dict(
        what="Implementation of double/debiased machine learning (Chernozhukov et al. 2018) built on scikit-learn (Python) and mlr3 (R): partially linear regression, partially linear IV, interactive regression and interactive IV models, with cross-fitting and valid inference on the treatment effect while controls enter through any ML learner. BSD-3 licence.",
        uses=["Estimate a treatment effect with many controls (e.g. firm characteristics) without picking a functional form",
              "Robustness check for a regression with high-dimensional controls"],
        needs="Python (pip install doubleml) or R"),
    zh=dict(
        what="双重/去偏机器学习（Chernozhukov 等 2018）的实现，Python 版基于 scikit-learn，R 版基于 mlr3：部分线性回归、部分线性 IV、交互回归和交互 IV 模型，用交叉拟合，在控制变量用任意机器学习方法处理的同时对处理效应做有效推断。BSD-3 许可。",
        uses=["控制变量很多（如大量公司特征）时估计处理效应，不必指定函数形式",
              "为含高维控制变量的回归做稳健性检验"],
        needs="Python（pip install doubleml）或 R"))

add(id="covshrink", group="ml", name="covShrinkage (Ledoit-Wolf covariance shrinkage)",
    author="Olivier Ledoit and Michael Wolf",
    url="https://github.com/oledoit/covShrinkage", lang=["MATLAB"],
    en=dict(
        what="Reference code for shrinkage estimation of large covariance matrices. Linear shrinkage toward five targets (cov1Para, cov2Para, covCor constant correlation, covDiag, covMarket one-factor) and nonlinear shrinkage (LIS, QIS, GIS). MATLAB in the repository, with R and Python versions credited in its notice. MIT licence.",
        uses=["Estimate the covariance matrix of hundreds of stocks for minimum-variance portfolios",
              "Stabilise covariance estimates when the number of assets is close to the number of periods"],
        needs="MATLAB (R and Python versions also available)"),
    zh=dict(
        what="大型协方差矩阵收缩估计的原作者代码。线性收缩可选五种目标（cov1Para、cov2Para、covCor 常相关、covDiag、covMarket 单因子），非线性收缩有 LIS、QIS、GIS。仓库中为 MATLAB 版，版权说明中另注明有 R 和 Python 版本。MIT 许可。",
        uses=["为最小方差组合估计数百只股票的协方差矩阵",
              "资产数量接近样本期数时稳定协方差估计"],
        needs="MATLAB（另有 R 和 Python 版本）"))

add(id="quantlib", group="options", name="QuantLib",
    author="QuantLib developers",
    url="https://www.quantlib.org/", lang=["Python", "R"],
    en=dict(
        what="Free, open-source C++ library for quantitative finance (modified BSD licence) with bindings for Python, R, C# and Java: pricing engines for options and other derivatives, yield-curve construction, day-count and calendar conventions, interest-rate and volatility models.",
        uses=["Price options and compute Greeks or implied volatilities with standard models",
              "Build discount curves with correct market conventions for bond or swap valuation"],
        needs="Python (pip install QuantLib), R or C++"),
    zh=dict(
        what="免费开源的 C++ 量化金融库（修改版 BSD 许可），有 Python、R、C#、Java 接口：期权等衍生品定价引擎、收益率曲线构建、计息天数和交易日历惯例、利率与波动率模型。",
        uses=["用标准模型给期权定价，计算希腊字母或隐含波动率",
              "按正确的市场惯例构建贴现曲线，为债券或互换估值"],
        needs="Python（pip install QuantLib）、R 或 C++"))

add(id="qmoms", group="options", name="qmoms: option-implied moments (Python)",
    author="Grigory Vilkov",
    url="https://github.com/vilkovgr/qmoms", lang=["Python"],
    en=dict(
        what="Python package that computes option-implied moments and measures from implied volatility surfaces: model-free implied variance (BKM and Britten-Jones-Neuberger), implied skewness and kurtosis, corridor VIX, up and down semivariances, tail loss and tail jump measures, tail slopes, and generalized lower bounds on expected returns. Cites Bakshi-Kapadia-Madan (2003), Martin (2017) and related papers.",
        uses=["Build firm-level implied variance and skewness from OptionMetrics-style surfaces",
              "Compute VIX-style or lower-bound expected return measures for a cross-section of stocks"],
        needs="Python (pip install qmoms); implied volatility surface data (e.g. OptionMetrics via WRDS)"),
    zh=dict(
        what="从隐含波动率曲面计算期权隐含矩和相关指标的 Python 包：无模型隐含方差（BKM 与 Britten-Jones-Neuberger）、隐含偏度和峰度、走廊 VIX、上/下半方差、尾部损失和尾部跳跃指标、尾部斜率，以及预期收益的广义下界。引用 Bakshi-Kapadia-Madan (2003)、Martin (2017) 等文献。",
        uses=["用 OptionMetrics 类曲面数据构造个股隐含方差和偏度",
              "为一批股票计算 VIX 类指标或预期收益下界"],
        needs="Python（pip install qmoms）；隐含波动率曲面数据（如 WRDS 上的 OptionMetrics）"))

add(id="gow_era", group="corp", name="Empirical Research in Accounting: Tools and Methods (R and Python)",
    author="Ian D. Gow and Tongqing Ding (Python edition with Martien Lubberink)",
    url="https://iangow.github.io/far_book/", lang=["R", "Python"],
    en=dict(
        what="Free online book (CRC Press 2024) with code for empirical accounting and corporate finance research: describing data, regression and causal inference basics, linking databases, financial statements, event studies, post-earnings-announcement drift, accruals and earnings management, natural experiments, IV, panel data, regression discontinuity, matching and prediction; appendices on SQL, PostgreSQL and parquet data repositories. R edition plus a Python (Polars) edition.",
        uses=["Learn how to link CRSP, Compustat and other databases correctly",
              "Replicate classic capital-markets studies (Ball and Brown, Beaver) as exercises",
              "Course material for a PhD empirical accounting or corporate finance class"],
        needs="R or Python; WRDS for many chapters"),
    zh=dict(
        what="免费在线书（CRC Press 2024），附实证会计与公司金融研究代码：描述数据、回归与因果推断基础、数据库链接、财务报表、事件研究、盈余公告后漂移、应计与盈余管理、自然实验、工具变量、面板数据、断点回归、匹配和预测；附录讲 SQL、PostgreSQL 和 parquet 数据仓库。有 R 版和 Python（Polars）版。",
        uses=["学习如何正确链接 CRSP、Compustat 等数据库",
              "把经典资本市场研究（Ball 和 Brown、Beaver）当练习复现",
              "博士实证会计或公司金融课程教材"],
        needs="R 或 Python；许多章节需要 WRDS"),
    teach=True)

add(id="eventstudy2", group="corp", name="eventstudy2 (Stata)",
    author="Thomas Kaspereit",
    url="https://ideas.repec.org/c/boc/bocode/s458086.html", lang=["Stata"],
    en=dict(
        what="Stata module for event studies with the models common in finance (raw returns, market model, multi-factor models, buy-and-hold abnormal returns), freely chosen estimation and event windows, cumulative and average abnormal returns over up to 10 windows, and a range of test statistics.",
        uses=["Measure the stock price reaction to announcements (M&A, earnings, regulation)",
              "Report parametric and nonparametric significance tests for CARs"],
        needs="Stata (ssc install eventstudy2); your own return data"),
    zh=dict(
        what="做事件研究的 Stata 模块：支持金融文献常用模型（原始收益、市场模型、多因子模型、买入持有异常收益），估计窗口和事件窗口可自由设定，可计算最多 10 个窗口的累计和平均异常收益，并提供多种检验统计量。",
        uses=["衡量公告（并购、盈余、监管）引起的股价反应",
              "报告 CAR 的参数和非参数显著性检验"],
        needs="Stata（ssc install eventstudy2）；自备收益率数据"))

add(id="edgartools", group="text", name="EdgarTools (Python)",
    author="Dwight Gunning and contributors",
    url="https://github.com/dgunning/edgartools", lang=["Python"],
    en=dict(
        what="MIT-licensed Python library for SEC EDGAR: typed objects for 20+ filing types (10-K, 10-Q, 8-K, proxy, S-1) with section extraction and text conversion, standardized XBRL financial statements and Company Facts, Form 4 insider trades, 13F holdings and full-text search. EDGAR requires you to set an identity (name and email) once.",
        uses=["Pull 10-K sections (risk factors, MD&A) for text analysis",
              "Get XBRL income statement and balance sheet items for firms without Compustat",
              "Build insider-trading or 13F holding panels"],
        needs="Python (pip install edgartools); free"),
    zh=dict(
        what="MIT 许可的 SEC EDGAR Python 库：为 20 多种文件（10-K、10-Q、8-K、委托书、S-1）提供结构化对象，可提取章节并转文本；标准化的 XBRL 财务报表和 Company Facts；Form 4 内部人交易；13F 持仓；全文检索。按 EDGAR 要求需先设置一次身份（姓名和邮箱）。",
        uses=["提取 10-K 章节（风险因素、MD&A）做文本分析",
              "没有 Compustat 时获取 XBRL 利润表和资产负债表项目",
              "构建内部人交易或 13F 持仓面板"],
        needs="Python（pip install edgartools）；免费"),
    data=["edgar", "sec13f"])

add(id="akshare_code", group="china", name="AKShare (Python)",
    author="AKFamily (open-source project)",
    url="https://github.com/akfamily/akshare", lang=["Python"],
    en=dict(
        what="MIT-licensed Python library with functions that download Chinese and other market data from public sources: A-share daily prices, indices, funds, ETFs, convertible bonds, futures from Chinese exchanges, US stocks and economic data. Function names change between versions (e.g. stock_zh_a_hist became stock_zh_a_hist_em), so pin the version you use.",
        uses=["Download A-share prices and fund data without a CSMAR or Wind licence",
              "Keep a replicable script that rebuilds a China sample"],
        needs="Python 3.11+ (pip install akshare)"),
    zh=dict(
        what="MIT 许可的 Python 库，提供从公开来源下载中国及其他市场数据的函数：A 股日线行情、指数、基金、ETF、可转债、国内交易所期货、美股以及经济数据。函数名会随版本变化（如 stock_zh_a_hist 改名为 stock_zh_a_hist_em），请固定所用版本。",
        uses=["没有 CSMAR 或 Wind 授权时下载 A 股行情和基金数据",
              "保存可复现的脚本，用来重建中国样本"],
        needs="Python 3.11+（pip install akshare）"),
    data=["akshare"])

add(id="china_chars", group="china", name="China A-share characteristics and sorted portfolios",
    author="Xin He and coauthors",
    url="https://github.com/Quantactix/ChinaAShareEquityCharacteristics", lang=["Python"],
    en=dict(
        what="Python code that computes about 100 stock characteristics and a return-characteristics panel for China A-shares from CSMAR tables (main.py builds characteristics, make_panel.py the panel), and makes univariate and bivariate sorted portfolios. A companion repository (China-A-Sort) produces value- and equal-weighted sorted portfolios and long-short factors. Raw data are not shared.",
        uses=["Build an A-share characteristics panel for anomaly or machine-learning studies",
              "Construct sorted portfolios and long-short factors for China"],
        needs="Python; CSMAR (or other A-share data) as input"),
    zh=dict(
        what="用 CSMAR 数据表为中国 A 股计算约 100 个股票特征和收益-特征面板的 Python 代码（main.py 计算特征，make_panel.py 生成面板），并做单变量和双变量排序组合。配套仓库 China-A-Sort 生成价值加权和等权排序组合及多空因子。仓库不提供原始数据。",
        uses=["为异象或机器学习研究构建 A 股特征面板",
              "构造中国市场的排序组合和多空因子"],
        needs="Python；输入数据需 CSMAR（或其他 A 股数据）"),
    more=[["China-A-Sort: sorted portfolios and factors (GitHub)", "China-A-Sort：排序组合与因子（GitHub）", "https://github.com/mlfina/China-A-Sort"],
          ["US version: EquityCharacteristics", "美股版本：EquityCharacteristics", "https://feng-cityuhk.github.io/EquityCharacteristics/"]])

add(id="spreg", group="spatial", name="spreg (PySAL, Python)",
    author="PySAL developers",
    url="https://pysal.org/spreg/", lang=["Python"],
    en=dict(
        what="Python package in the PySAL family for simultaneous autoregressive spatial regression: OLS, 2SLS and SLX with spatial diagnostics; spatial lag and spatial error models by ML, IV or GMM; regimes models; spatial SUR; spatial panel models (pooled, fixed and random effects); specification tests and specification search.",
        uses=["Spatial spillovers across regions, counties or bank branches in Python",
              "Test whether OLS residuals are spatially correlated before choosing a model"],
        needs="Python (pip install spreg)"),
    zh=dict(
        what="PySAL 系列中做联立自回归空间回归的 Python 包：带空间诊断的 OLS、2SLS 和 SLX；用 ML、IV 或 GMM 估计的空间滞后和空间误差模型；区制模型；空间 SUR；空间面板模型（混合、固定效应、随机效应）；设定检验和设定搜索。",
        uses=["在 Python 中研究地区、县或银行网点之间的空间溢出",
              "选模型前先检验 OLS 残差是否存在空间相关"],
        needs="Python（pip install spreg）"))



# ---------------- "What do you want to do?" ----------------
# Each task names 1-2 entries above and one short example. Python examples were run
# on simulated data on 2026-12-14; Stata and R examples follow each package's help file.
TASKS = []
def task(**k):
    TASKS.append(k)

task(id="fmb", zh="跑 Fama-MacBeth 回归", en="Run Fama-MacBeth regressions", tools=["linearmodels", "asreg"],
     ex=[["Python", """from linearmodels import FamaMacBeth
# df: index = (permno, date); columns ret, beta, size, bm
res = FamaMacBeth.from_formula("ret ~ 1 + beta + size + bm", data=df).fit(cov_type="kernel")  # Newey-West
print(res)"""],
         ["Stata", """xtset permno mdate
asreg ret beta size bm, fmb newey(4)"""]])

task(id="fe", zh="多组固定效应 + 聚类标准误", en="Fixed effects with clustered standard errors", tools=["reghdfe", "fixest"],
     ex=[["Stata", """reghdfe y x1 x2, absorb(firm year) vce(cluster firm year)"""],
         ["R", """library(fixest)
feols(y ~ x1 + x2 | firm + year, data = df, cluster = ~firm + year)"""]])

task(id="dk", zh="面板有截面相关：Driscoll-Kraay 标准误", en="Driscoll-Kraay standard errors (cross-sectional dependence)", tools=["xtscc", "fixest"],
     ex=[["Stata", """xtset firm year
xtscc y x1 x2, fe lag(3)"""],
         ["R", """feols(y ~ x1 + x2 | firm, data = df, panel.id = ~firm + year, vcov = "DK")"""]])

task(id="fewclust", zh="聚类数很少时的推断", en="Inference with few clusters", tools=["boottest", "pyfixest"],
     ex=[["Stata", """regress y treat x1, cluster(state)
boottest treat, reps(9999)"""]])

task(id="iv", zh="工具变量回归 + 弱工具检验", en="IV regression with weak-instrument tests", tools=["ivreg2", "linearmodels"],
     ex=[["Stata", """ivreg2 y x1 (x2 = z1 z2), cluster(firm) first"""],
         ["Python", """from linearmodels import IV2SLS
res = IV2SLS.from_formula("y ~ 1 + x1 + [x2 ~ z1 + z2]", df).fit(cov_type="clustered", clusters=df.firm)
print(res.first_stage)"""]])

task(id="tables", zh="把回归结果导出成论文表格", en="Export regression tables", tools=["estout", "fixest"],
     ex=[["Stata", """eststo clear
eststo: reghdfe y x1, absorb(firm year) vce(cluster firm)
eststo: reghdfe y x1 x2, absorb(firm year) vce(cluster firm)
esttab using table1.tex, se star(* 0.10 ** 0.05 *** 0.01) replace"""]])

task(id="sorts", zh="组合排序与多空组合", en="Portfolio sorts and long-short returns", tools=["tidyfinance", "assaying"],
     ex=[["Python", """import numpy as np, pandas as pd
# df: one row per stock-month; signal known at t, ret_fwd = return in t+1, me_lag = market cap at t
df["decile"] = df.groupby("date")["signal"].transform(lambda s: pd.qcut(s, 10, labels=False) + 1)
vw = df.groupby(["date", "decile"]).apply(lambda g: np.average(g["ret_fwd"], weights=g["me_lag"])).unstack()
long_short = vw[10] - vw[1]"""]])

task(id="rollbeta", zh="滚动窗口估计 beta", en="Rolling-window betas", tools=["asreg", "tidyfinance"],
     ex=[["Stata", """bys permno: asreg exret mktrf, window(mdate 60) min(36)"""]])

task(id="factortest", zh="检验因子模型（GRS / GMM）", en="Test a factor model (GRS-type / GMM)", tools=["linearmodels"],
     ex=[["Python", """from linearmodels.asset_pricing import TradedFactorModel
# portfolios: T x N excess returns; factors: T x K traded factors (e.g. Mkt-RF, SMB, HML)
res = TradedFactorModel(portfolios, factors).fit()
print(res.alphas, res.j_statistic)  # J test that all alphas are zero"""]])

task(id="anomaly", zh="检验一个新的收益预测信号", en="Test a new return predictor", tools=["assaying", "osap_code"])

task(id="event", zh="事件研究（CAR）", en="Event study (CARs)", tools=["eventstudy2", "gow_era"],
     ex=[["Python", """import numpy as np
# est: days -250..-30 before the event; win: days -1..+1 (columns ret, mkt)
slope, intercept = np.polyfit(est["mkt"], est["ret"], 1)    # market model
ar = win["ret"] - (intercept + slope * win["mkt"])          # abnormal returns
car = ar.sum()"""]])

task(id="did", zh="交错双重差分 / 事件研究图", en="Staggered difference-in-differences", tools=["did_cs", "did_naqvi"],
     ex=[["R", """library(did)
# first_treat = year a firm is first treated, 0 if never treated
out <- att_gt(yname = "y", tname = "year", idname = "firm_id", gname = "first_treat", data = df)
es <- aggte(out, type = "dynamic")
ggdid(es)"""]])

task(id="rd", zh="断点回归", en="Regression discontinuity", tools=["rdpackages"],
     ex=[["Stata", """rdrobust y x, c(0)
rddensity x, c(0)
rdplot y x, c(0)"""],
         ["Python", """from rdrobust import rdrobust
print(rdrobust(y=df["y"], x=df["x"], c=0))"""]])

task(id="binscatter", zh="分箱散点图并检验形状", en="Binscatter with valid inference", tools=["binsreg"],
     ex=[["Stata", """binsreg y x w1 w2
binstest y x w1 w2, testmodelpoly(1)"""]])

task(id="mtest", zh="多重检验校正", en="Correct for multiple testing", tools=["rwolf"],
     ex=[["Stata", """rwolf y1 y2 y3 y4, indepvar(treat) controls(x1 x2) reps(1000) seed(1)"""]])

task(id="dml", zh="高维控制变量下估计处理效应", en="Treatment effect with many controls (double ML)", tools=["doubleml"],
     ex=[["Python", """import doubleml as dml
from sklearn.ensemble import RandomForestRegressor
data = dml.DoubleMLData(df, y_col="y", d_cols="d", x_cols=controls)
plr = dml.DoubleMLPLR(data, ml_l=RandomForestRegressor(), ml_m=RandomForestRegressor())
print(plr.fit().summary)"""]])

task(id="garch", zh="估计 GARCH、预测波动率", en="Fit GARCH and forecast volatility", tools=["arch", "rugarch"],
     ex=[["Python", """from arch import arch_model
res = arch_model(100 * r, vol="GARCH", p=1, q=1, dist="t").fit(disp="off")  # r: daily returns
print(res.summary())
print(res.forecast(horizon=5).variance.iloc[-1])"""],
         ["R", """library(rugarch)
spec <- ugarchspec(variance.model = list(model = "sGARCH", garchOrder = c(1, 1)), distribution.model = "std")
fit <- ugarchfit(spec, data = r)
ugarchforecast(fit, n.ahead = 5)"""]])

task(id="rv", zh="用高频数据算已实现波动率", en="Realized volatility from intraday data", tools=["highfrequency"],
     ex=[["R", """library(highfrequency)
# daily realized variance from 5-minute returns (sampleTData ships with the package)
rv <- rRVar(sampleTData[, list(DT, PRICE)], alignBy = "minutes", alignPeriod = 5, makeReturns = TRUE)"""]])

task(id="spread", zh="用 TAQ 算价差和流动性", en="Spreads and liquidity from TAQ", tools=["holden_taq", "highfrequency"])

task(id="cov", zh="大规模协方差矩阵估计", en="Estimate a large covariance matrix", tools=["covshrink"],
     ex=[["MATLAB", """% Y: T x N matrix of returns (rows = dates)
Sigma_lin = covCor(Y);   % linear shrinkage to constant correlation
Sigma_nl  = QIS(Y);      % nonlinear (quadratic-inverse) shrinkage"""]])

task(id="option", zh="期权定价与隐含波动率", en="Price options and get implied volatility", tools=["quantlib", "qmoms"],
     ex=[["Python", """import QuantLib as ql
today = ql.Date(15, 1, 2026); ql.Settings.instance().evaluationDate = today
dc = ql.Actual365Fixed()
opt = ql.EuropeanOption(ql.PlainVanillaPayoff(ql.Option.Call, 100), ql.EuropeanExercise(ql.Date(15, 7, 2026)))
spot = ql.QuoteHandle(ql.SimpleQuote(100))
rf = ql.YieldTermStructureHandle(ql.FlatForward(today, 0.04, dc))
div = ql.YieldTermStructureHandle(ql.FlatForward(today, 0.01, dc))
vol = ql.BlackVolTermStructureHandle(ql.BlackConstantVol(today, ql.TARGET(), 0.20, dc))
process = ql.BlackScholesMertonProcess(spot, div, rf, vol)
opt.setPricingEngine(ql.AnalyticEuropeanEngine(process))
print(opt.NPV(), opt.delta(), opt.impliedVolatility(7.0, process))"""]])

task(id="bvar", zh="估计贝叶斯 VAR", en="Estimate a Bayesian VAR", tools=["bvar_r", "bear"],
     ex=[["R", """library(BVAR)
x <- fred_qd[, c("GDPC1", "CPIAUCSL", "FEDFUNDS")]
x <- fred_transform(x, codes = c(4, 4, 1))   # logs for GDP and CPI, level for the rate
run <- bvar(x, lags = 4)                     # hierarchical Minnesota prior
plot(irf(run))"""]])

task(id="lp", zh="局部投影 / 结构 VAR 脉冲响应", en="Impulse responses: local projections or SVAR", tools=["lpirfs", "vartoolbox"],
     ex=[["R", """library(lpirfs)
res <- lp_lin(endog_data = df, lags_endog_lin = 4, trend = 0, shock_type = 1, confint = 1.96, hor = 12)
plot(res)"""]])

task(id="dsge", zh="求解和估计 DSGE 模型", en="Solve and estimate a DSGE model", tools=["dynare", "quantecon"])

task(id="text10k", zh="批量下载 10-K 并提取章节", en="Download 10-Ks and extract sections", tools=["edgartools", "edgarcrawler"],
     ex=[["Python", """from edgar import Company, set_identity
set_identity("Your Name your.email@university.edu")   # required by SEC
tenk = Company("AAPL").get_filings(form="10-K").latest().obj()
text = tenk.risk_factors                              # Item 1A"""]])

task(id="china", zh="下载 A 股行情", en="Download China A-share prices", tools=["akshare_code", "china_chars"],
     ex=[["Python", """import akshare as ak
df = ak.stock_zh_a_hist_em(symbol="600519", period="daily", start_date="20200101", end_date="20241231", adjust="qfq")"""]])

task(id="threshold", zh="门槛效应 / 结构突变", en="Threshold effects and structural breaks", tools=["bhansen"])

task(id="spatial", zh="空间溢出（空间计量）", en="Spatial spillovers", tools=["spreg", "lesage"])


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    data = json.loads((root / "public" / "data.json").read_text())
    ids = {e["id"] for e in data["entries"]}
    gids = {g[0] for g in GROUPS}
    seen = set()
    for e in E:
        assert e["id"] not in seen, e["id"]; seen.add(e["id"])
        assert e["group"] in gids, e["id"]
        assert e["url"].startswith("https://"), e["id"]
        assert all(l in LANGS for l in e["lang"]), e["id"]
        for k in ("zh", "en"):
            assert e[k]["what"] and e[k]["uses"] and e[k]["needs"], (e["id"], k)
        bad = [d for d in e["data"] if d not in ids]
        assert not bad, (e["id"], bad)
    tids = set()
    for t in TASKS:
        assert t["id"] not in tids, t["id"]; tids.add(t["id"])
        assert t["tools"] and all(x in seen for x in t["tools"]), t["id"]
        for lang, code in t.get("ex", []):
            assert lang in LANGS, (t["id"], lang)
    out = {"updated": max(e["verified"] for e in E), "groups": GROUPS, "langs": LANGS, "tasks": TASKS, "entries": E}
    p = root / "public" / "tools.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {p} with {len(E)} entries and {len(TASKS)} tasks")


if __name__ == "__main__":
    main()
