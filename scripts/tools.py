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
    ["panel", "面板回归、固定效应与标准误", "Panel regression, fixed effects and standard errors"],
    ["causal", "因果推断（DiD、断点回归）", "Causal inference (DiD, regression discontinuity)"],
    ["ap", "资产定价：因子、异象与特征构造", "Asset pricing: factors, anomalies and characteristics"],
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

add(id="ipca", group="ap", name="IPCA: Instrumented Principal Components Analysis",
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

add(id="equitychars", group="ap", name="EquityCharacteristics: firm characteristics toolkit (US and China A-shares)",
    author="Xin He and Guanhao Feng (City University of Hong Kong)",
    url="https://feng-cityuhk.github.io/EquityCharacteristics/", lang=["Python", "SAS"],
    en=dict(
        what="Python (and SAS) toolkit that computes about 60 stock characteristics at the firm and portfolio level from CRSP, Compustat and IBES: annual, quarterly and monthly accounting characteristics, rolling CAPM beta, residual variance, illiquidity, max daily return, turnover and volume volatility, bid-ask spread, zero-trade days, SUE, analyst revisions and earnings-announcement returns, with imputation and rank standardisation. A companion repository computes about 100 characteristics and sorted portfolios for China A-shares from CSMAR.",
        uses=["Build a characteristics panel for machine-learning return prediction",
              "Compute the same characteristics for China A-shares as for US stocks"],
        needs="Python or SAS; WRDS (CRSP, Compustat, IBES) for the US, CSMAR for China"),
    zh=dict(
        what="用 CRSP、Compustat 和 IBES 计算约 60 个股票特征（公司层面和组合层面）的 Python（另有 SAS）工具包：年度/季度/月度会计特征、滚动 CAPM beta、残差方差、非流动性、最大日收益、换手率和成交额波动、买卖价差、零交易天数、SUE、分析师预测修正和盈余公告收益，并做缺失值填补和排序标准化。配套仓库用 CSMAR 为中国 A 股计算约 100 个特征和排序组合。",
        uses=["为机器学习收益预测构建特征面板",
              "对中国 A 股计算与美股同口径的特征"],
        needs="Python 或 SAS；美国需要 WRDS（CRSP、Compustat、IBES），中国需要 CSMAR"),
    more=[["China A-share characteristics (GitHub)", "中国 A 股特征代码（GitHub）", "https://github.com/Quantactix/ChinaAShareEquityCharacteristics"],
          ["China A-share sorted portfolios (GitHub)", "中国 A 股排序组合（GitHub）", "https://github.com/mlfina/China-A-Sort"]])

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
    out = {"updated": max(e["verified"] for e in E), "groups": GROUPS, "langs": LANGS, "entries": E}
    p = root / "public" / "tools.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {p} with {len(E)} entries")


if __name__ == "__main__":
    main()
