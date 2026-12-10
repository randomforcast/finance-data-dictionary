import json
E=[]
def a(id,name,cat,mkt,prov,url,what,cov,freq,fmt,papers,usage,cite="",snip="",check="已核实链接",tags=""):
    E.append(dict(id=id,name=name,cat=cat,mkt=mkt,prov=prov,url=url,what=what,cov=cov,freq=freq,fmt=fmt,papers=papers,usage=usage,cite=cite,snip=snip,check=check,tags=tags))

# ---------- 因子与资产定价
a("french","Kenneth R. French Data Library","factor","美国/全球","Kenneth French (Dartmouth Tuck)","https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html",
 "Fama-French 三因子、五因子、动量、短期/长期反转因子；按规模、B/M、盈利、投资、动量等双重/单重排序的组合收益；5/10/12/17/30/38/48/49 行业组合与行业定义（SIC 映射）；发达市场及区域（北美、欧洲、日本、亚太）因子；NYSE 分位点。",
 "美国 1926 年至今；国际 1990 年至今","日/周/月/年","CSV、TXT（zip 打包）",
 "Fama & French (1993 JFE)；Fama & French (2015 JFE)；Carhart (1997 JF)",
 "资产定价检验的基准：计算 alpha、因子暴露、构建基准组合；行业定义可直接用于控制行业固定效应；NYSE 断点可用于自己复制排序组合，保证与文献可比。",
 "引用 Fama & French 原文；数据由 CRSP/Compustat 构建，随时间会因数据修订小幅变化，建议注明下载日期。",
 "Python: import pandas_datareader.data as web\nff = web.DataReader('F-F_Research_Data_5_Factors_2x3', 'famafrench', start='1963')[0]\nR: install.packages('frenchdata'); frenchdata::download_french_data('Fama/French 5 Factors (2x3)')",
 tags="FF3 FF5 动量 行业组合 alpha 基准")
a("stambaugh","Robert Stambaugh 数据页（流动性、错误定价、中国因子）","factor","美国/中国","Robert Stambaugh (Wharton)","https://finance.wharton.upenn.edu/~stambaug/",
 "Pástor-Stambaugh 流动性因子（总流动性水平、创新、可交易因子）；Stambaugh-Yuan 错误定价因子 MGMT/PERF（M-4 模型）；Liu-Stambaugh-Yuan 中国 CH-3/CH-4 因子；投资者情绪相关数据（推测，需在页面核对具体文件）。",
 "流动性因子 1962 年至今；中国因子 2000 年前后起","月","XLS/TXT","Pástor & Stambaugh (2003 JPE)；Stambaugh & Yuan (2017 RFS)；Liu, Stambaugh & Yuan (2019 JFE)",
 "流动性风险定价、对冲基金/共同基金流动性暴露；M-4 作为 FF5 的替代基准；研究 A 股时 CH-3 是比直接套用 FF3 更合适的基准（剔除壳价值污染的小盘股）。",
 "本环境无法直接打开该页，文件清单来自公开资料，使用前请到页面核对。",check="链接可用性待核实",tags="流动性 PS 错误定价 M4 CH3 A股")
a("globalq","Global-q：q 因子与 q5 模型","factor","美国/全球","Kewei Hou, Chen Xue, Lu Zhang","https://global-q.org/index.html#/",
 "q 因子（市场、规模、投资、ROE）与 q5（加预期增长因子）；Hou-Xue-Zhang 复制的 150+ 个异象的十分位组合收益（testing portfolios）。",
 "1967 年至今","日/周/月/季/年","CSV","Hou, Xue & Zhang (2015 RFS)；Hou, Mo, Xue & Zhang (2021 RoF)；Hou, Xue & Zhang (2020 RFS, Replicating Anomalies)",
 "作为 FF5 之外的竞争性基准做稳健性检验；异象组合可作为新因子模型的测试资产。","引用对应论文；网站要求注明来源。",tags="q因子 q5 投资因子 ROE 异象复制")
a("aqr","AQR Datasets","factor","全球","AQR Capital Management","https://www.aqr.com/Insights/Datasets",
 "QMJ（质量）、BAB（低贝塔）、HML Devil、时序动量（TSMOM）、跨资产 Value & Momentum Everywhere、Century of Factor Premia、信用风险溢价等因子，覆盖 20+ 国家股票及股指、债券、外汇、商品。",
 "多数始于 1920s–1980s，持续更新","日/月","XLSX","Frazzini & Pedersen (2014 JFE)；Asness, Frazzini & Pedersen (2019 RAS)；Asness & Frazzini (2013 JPM)；Moskowitz, Ooi & Pedersen (2012 JFE)；Asness, Moskowitz & Pedersen (2013 JF)",
 "多资产、多国因子检验；BAB/QMJ 作为控制因子；时序动量在 CTA/管理期货研究中作基准。","需免费注册邮箱；数据为业界构建，注明版本日期。",tags="QMJ BAB 质量 时序动量 跨资产 国际")
a("jkp","JKP Global Factor Data","factor","全球（93 国）","Theis Jensen, Bryan Kelly, Lasse Pedersen","https://jkpfactors.com/",
 "153 个特征因子收益、按 13 个主题聚类的主题因子，覆盖 93 个国家/地区；可按地区、加权方式、断点方法下载。特征层面的原始数据需通过 WRDS（订阅），但因子收益本身免费。",
 "美国 1926 年起，国际 1986 年前后起","日/月","CSV","Jensen, Kelly & Pedersen (2023 JF), Is There a Replication Crisis in Finance?",
 "国际市场异象检验；新因子与 153 个已有因子的冗余度比较；机器学习资产定价的标准因子集。","引用 JKP (2023)。",check="链接可用性待核实",tags="全球因子 复制 主题因子 机器学习")
a("osap","Open Source Asset Pricing","anomaly","美国","Andrew Chen, Tom Zimmermann","https://www.openassetpricing.com/",
 "200+ 个横截面收益预测信号（异象）的公司-月度信号值与多空组合收益，附全部 SAS/Stata/Python 构建代码；区分已发表显著、不显著等类别。",
 "1926 年至今（因信号而异）","月","CSV、Parquet；Python 包","Chen & Zimmermann (2022 Critical Finance Review), Open Source Cross-Sectional Asset Pricing",
 "直接取用异象组合作为测试资产或控制；公司层面信号可做为机器学习特征；代码可迁移到其他市场（如 A 股）复制异象。","引用 Chen & Zimmermann (2022)；需要 CRSP 的变量以代码形式提供，部分公司层面数据需 WRDS 账户。",
 "Python: pip install openassetpricing\nfrom openassetpricing import OpenAP\nopenap = OpenAP()\ndf = openap.dl_port('op', 'pandas')  # 原论文组合收益",tags="异象 信号 复制 代码 机器学习")
a("dhs","Daniel-Hirshleifer-Sun 行为因子（FIN、PEAD）","factor","美国","Kent Daniel, David Hirshleifer, Lin Sun","https://sites.google.com/view/linsunhome",
 "短期行为因子 PEAD（盈余公告后漂移）与长期行为因子 FIN（融资因子），构成三因子行为模型。",
 "1972 年起，持续更新","日/月","CSV/XLSX","Daniel, Hirshleifer & Sun (2020 RFS), Short- and Long-Horizon Behavioral Factors",
 "作为行为金融视角的基准模型；检验新异象能否被投资者有限注意/过度自信解释。","链接为作者主页推测地址，下载入口请核实。",check="链接待核实（推测地址）",tags="行为金融 PEAD FIN 有限注意")
a("bali","Turan Bali 数据页","factor","美国","Turan Bali (Georgetown)","https://sites.google.com/a/georgetown.edu/turan-bali/data-working-papers",
 "公司债风险因子（BBW）、CATFIN 系统性风险指标、左尾动量因子 LTM、彩票需求因子 FMAX、后悔因子 FREG、宏观风险（不确定性）指数，以及基于风险中性偏度的期权组合超额收益；附 BBW 因子与 UNC-beta 代码。",
 "因数据集而异","月","XLSX/TXT + 代码","Bai, Bali & Wen (2019 JFE)；Allen, Bali & Tang (2012 RFS)；Bali et al. (2017 JFQA; 2020 JFE; 2014 JFE)；Bali & Murray (2013 JFQA)",
 "公司债横截面定价的基准因子；CATFIN 可做系统性风险控制变量；FMAX 用于彩票偏好研究；宏观不确定性指数可用于对冲基金/共同基金暴露分析。","引用对应论文；BBW 因子的复现争议见 Dickerson, Mueller & Robotti (2023)。",tags="公司债 系统性风险 彩票 MAX 期权")
a("kozak","Serhiy Kozak 异象组合数据","anomaly","美国","Serhiy Kozak","https://www.serhiykozak.com/data",
 "约 50 个异象及特征排序组合（含 WRDS 衍生的管理组合收益），用于 SDF 收缩估计。",
 "1960s 起","日/月","CSV","Kozak, Nagel & Santosh (2020 JFE), Shrinking the Cross-Section",
 "高维 SDF 估计、因子模型比较的测试资产。","具体文件清单待核实。",check="链接待核实",tags="SDF 收缩 测试资产")
a("xiu","Dacheng Xiu 数据页（Gu-Kelly-Xiu 特征等）","anomaly","美国","Dacheng Xiu (Chicago Booth)","https://dachxiu.chicagobooth.edu/",
 "Gu-Kelly-Xiu 机器学习资产定价所用的 94 个股票特征（据公开资料，基于 Green-Hand-Zhang 构建）及宏观预测变量；其他论文的复制数据。",
 "1957 年起（推测）","月","CSV","Gu, Kelly & Xiu (2020 RFS), Empirical Asset Pricing via Machine Learning",
 "机器学习收益预测的标准特征集；可作为课程与方法论文的基准数据。","可下载内容与授权需在页面核实（部分可能需要 CRSP 识别码匹配）。",check="链接与内容待核实",tags="机器学习 特征 收益预测")
a("goyal","Amit Goyal 数据页（Welch-Goyal 预测变量）","anomaly","美国","Amit Goyal (Lausanne)","https://sites.google.com/view/agoyal145",
 "股权溢价预测变量：股息价格比、盈利价格比、账面市值比、净发行、长期收益率、违约利差、通胀、股票方差等，持续更新至近年；另有其他论文数据。",
 "1871 年起（月度 1926 年起）","月/季/年","XLSX","Welch & Goyal (2008 RFS)；Goyal, Welch & Zafirov (2024 RFS)",
 "时序收益可预测性研究的标准数据；样本外 R² 检验；也常作宏观控制变量。","引用 Welch & Goyal (2008)。",check="链接待核实（推测地址）",tags="收益预测 股息率 样本外 宏观")
a("shiller","Robert Shiller 在线数据","macro","美国","Robert Shiller (Yale)","http://www.econ.yale.edu/~shiller/data.htm",
 "S&P 综合指数价格、股息、盈利、CPI、长期利率、CAPE（周期调整市盈率）；美国房价指数；投资者信心指数（网页另有链接）。",
 "1871 年至今","月","XLS","Shiller (1981 AER)；Campbell & Shiller (1988, 1998)",
 "长期估值与收益预测；泡沫研究；CAPE 作为估值状态变量。","引用 Shiller 数据页。",tags="CAPE 估值 长历史 房价")
a("lettau","Martin Lettau 数据（cay）","macro","美国","Martin Lettau (Berkeley)","https://sites.google.com/view/martinlettau/data",
 "消费-财富比 cay 及其更新版本，另有其他论文数据。","1952 年起","季","XLSX/CSV","Lettau & Ludvigson (2001 JF), Consumption, Aggregate Wealth, and Expected Stock Returns",
 "收益预测变量；条件资产定价模型中的状态变量。","",check="链接待核实（推测地址）",tags="cay 消费 条件CAPM")
a("hkm","He-Kelly-Manela 中介资本因子与 NVIX（Asaf Manela 数据页）","factor","美国","Asaf Manela","https://asafmanela.github.io/data",
 "一级交易商（primary dealer）资本比率与中介资本风险因子；NVIX 新闻隐含波动率指数（基于 WSJ 头版文本）；其他文本数据。",
 "中介资本 1970 年起；NVIX 1890 年起","月/季","CSV","He, Kelly & Manela (2017 JFE)；Manela & Moreira (2017 JFE)",
 "中介资产定价、跨资产类别检验；NVIX 用于灾难风险、长历史不确定性研究。","引用对应论文。",tags="中介资产定价 NVIX 新闻 灾难风险")
# ---------- 债券 利率 期权
a("osbap","Open Source Bond Asset Pricing","bond","美国","Alexander Dickerson, Philippe Mueller, Cesare Robotti 等","https://openbondassetpricing.com/",
 "基于 TRACE 清洗的公司债月度收益、特征与因子；附数据清洗代码；对已发表债券因子的复现检验。",
 "2002 年起","月","CSV","Dickerson, Mueller & Robotti (2023 JFE), Priced Risk in Corporate Bonds",
 "公司债横截面研究的免费替代（TRACE 原始数据需订阅）；股票-债券联合定价。","复制包另见 Mendeley Data（n66rp59tr7）。",check="链接待核实",tags="公司债 TRACE 债券因子")
a("gsw","美联储 Gürkaynak-Sack-Wright 国债收益率曲线","bond","美国","Federal Reserve Board","https://www.federalreserve.gov/data/nominal-yield-curve.htm",
 "Svensson 参数拟合的零息收益率、远期利率、平价收益率（1–30 年）；另有 TIPS 实际收益率曲线页面。",
 "1961 年至今","日","CSV/XLS","Gürkaynak, Sack & Wright (2007 JME)",
 "期限结构、债券超额收益、货币政策事件研究的标准利率数据。","",tags="收益率曲线 国债 期限结构")
a("liuwu","Liu-Wu 国债收益率曲线","bond","美国","Yan Liu, Jing Cynthia Wu","https://sites.google.com/view/jingcynthiawu/yield-data",
 "非参数核方法构建的零息收益率曲线，短端和长端拟合误差更小。","1961 年至今","月/日","XLSX",
 "Liu & Wu (2021 JFE), Reconstructing the Yield Curve","作为 GSW / Fama-Bliss（CRSP 订阅）的免费替代。","",check="链接待核实",tags="收益率曲线 零息")
a("acm","纽约联储 ACM 期限溢价等","bond","美国","Federal Reserve Bank of New York","https://www.newyorkfed.org/research/data_indicators/term-premia-tabs",
 "Adrian-Crump-Moench 期限溢价（1–10 年）；纽约联储还提供公司债市场压力指数（CMDI）、全球供应链压力指数（GSCPI）、SOFR 等。",
 "1961 年至今","日/月","XLSX/CSV","Adrian, Crump & Moench (2013 JFE)","利率期限溢价分解、货币政策传导研究。","",check="链接待核实",tags="期限溢价 纽约联储")
a("ebp","Gilchrist-Zakrajšek 超额债券溢价（EBP）","bond","美国","Federal Reserve Board（FEDS Notes 更新）","https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html",
 "GZ 信用利差及去除违约风险后的超额债券溢价，持续由美联储更新。","1973 年至今","月","CSV",
 "Gilchrist & Zakrajšek (2012 AER), Credit Spreads and Business Cycle Fluctuations","金融摩擦、信贷周期、衰退预测的状态变量。","",tags="信用利差 EBP 金融状况")
a("vix","CBOE VIX 及波动率指数历史","bond","美国","Cboe","https://www.cboe.com/tradable_products/vix/vix_historical_data/",
 "VIX、VIX9D、VVIX、SKEW 等指数日度历史。","1990 年至今","日","CSV","Whaley (2000)；Bekaert & Hoerova (2014 JoE)","风险厌恶、恐慌指标；与方差风险溢价分解结合。","",check="链接待核实",tags="VIX 波动率 SKEW")
a("vrp","Bollerslev-Tauchen-Zhou 方差风险溢价（Hao Zhou 主页）","bond","美国","Hao Zhou","https://sites.google.com/site/haozhouspersonalhomepage/",
 "方差风险溢价 VRP = 隐含方差 − 已实现方差。","1990 年起","月","XLSX","Bollerslev, Tauchen & Zhou (2009 RFS)","短期股票收益预测变量；风险偏好代理。","具体下载项待核实。",check="链接与内容待核实",tags="方差风险溢价 VRP")
a("martin","Ian Martin 数据（SVIX 等）","bond","美国","Ian Martin (LSE)","https://personal.lse.ac.uk/martiniw/",
 "基于期权的股权溢价下界（SVIX）及个股预期收益相关数据（据其论文；文件以页面为准）。","1996 年起","日/月","XLSX",
 "Martin (2017 QJE)；Martin & Wagner (2019 JF)","前瞻性预期收益度量；替代基于历史均值的预期收益。","内容为推测，需核实。",check="链接与内容待核实",tags="SVIX 期权 预期收益")
# ---------- 文本 情绪
a("lm","Loughran-McDonald 金融词典与 EDGAR 文本数据（SRAF）","text","美国","Tim Loughran, Bill McDonald (Notre Dame)","https://sraf.nd.edu/",
 "金融情感词典（负面、正面、不确定、诉讼、强/弱情态等）；10-K/10-Q 清洗后的文本与摘要统计（词数、情感词计数、可读性等）；EDGAR 文件下载与解析代码。",
 "1993 年至今","年/文件级","CSV、TXT","Loughran & McDonald (2011 JF), When Is a Liability Not a Liability?",
 "任何财务文本（年报、电话会、新闻、甚至中文翻译后的语料）的情感度量；作为基准词典与机器学习方法对比。","学术免费，商业需授权。",
 "Python: pip install pysentiment2\nimport pysentiment2 as ps\nlm = ps.LM(); lm.get_score(lm.tokenize(text))",tags="词典 情感 10-K 文本分析")
a("bw","Baker-Wurgler 投资者情绪指数（Jeffrey Wurgler 主页）","text","美国","Jeffrey Wurgler (NYU Stern)","https://pages.stern.nyu.edu/~jwurgler/",
 "基于封闭式基金折价、IPO 数量与首日收益、股票发行占比、股息溢价等代理的主成分情绪指数（原始与正交化版本）。",
 "1965 年起，持续更新","月/年","XLSX","Baker & Wurgler (2006 JF; 2007 JEP)","情绪与横截面收益、错误定价、公司融资择时研究；常作控制或交互项。","",tags="投资者情绪 BW 指数")
a("hjtz","Huang-Jiang-Tu-Zhou 对齐情绪指数（Guofu Zhou 主页）","text","美国","Guofu Zhou (WashU Olin)","https://apps.olin.wustl.edu/faculty/zhou/",
 "用偏最小二乘从 BW 代理中提取的对齐投资者情绪指数；周国富主页还提供其他预测研究数据。","1965 年起","月","XLSX",
 "Huang, Jiang, Tu & Zhou (2015 RFS), Investor Sentiment Aligned","改进的情绪预测变量；PLS 方法可迁移到其他市场构建情绪。","链接与可下载文件待核实。",check="链接待核实",tags="情绪 PLS 收益预测")
a("cookson","Tony Cookson 社交媒体投资者数据","text","美国","J. Anthony Cookson (Colorado)","https://tonycookson.com/",
 "公司-日度注意力与情绪（Twitter、StockTwits、Seeking Alpha，2012–2021）；公司-日度投资者分歧（2010–2021）；回声室（信息孤岛）指标（2013–2020）；党派投资者情绪（2017–2020）；10-K 文本创新指标与创新词表（1990–2010）；美洲原住民保留地相关数据与匹配估计代码。",
 "2010–2021 为主","日/年","CSV","Cookson & Niessner (2020 JF)；Cookson, Engelberg & Mullins (2023 RFS)；Cookson, Lu, Mullins & Niessner (2024 JFE)；Bellstam, Bhagat & Cookson (2021 MS)",
 "注意力、分歧与交易量/收益关系；社交媒体信息传播；文本创新指标可作为专利之外的创新度量。","作者提示：创新词表用于原样本外语料前需先验证。",tags="社交媒体 StockTwits 分歧 注意力 创新")
a("frl","Firm-level Risk（Hassan-Hollander-van Lent-Tahoun）","text","全球（以美国为主）","Tarek Hassan, Stephan Hollander, Laurence van Lent, Ahmed Tahoun 等","https://www.firmlevelrisk.com/",
 "基于财报电话会文本的公司-季度政治风险、政治情绪及分主题风险；新冠、英国脱欧、全球危机、天气灾害等专题暴露指标；国家层面风险指标。",
 "2002 年至今","季","CSV（需免费注册）","Hassan, Hollander, van Lent & Tahoun (2019 QJE)；Hassan et al. (2024 RFS, Brexit/COVID 等)",
 "政治不确定性对投资、雇佣、游说的影响；把专题暴露用于事件冲击研究；方法（关键词二元组+风险同义词）可迁移到其他主题。","引用对应论文；遵守网站使用条款。",tags="政治风险 电话会 文本 新冠 脱欧")
a("bkmx","Structure of Economic News（Bybee-Kelly-Manela-Xiu）","text","美国","Leland Bybee, Bryan Kelly, Asaf Manela, Dacheng Xiu","https://www.structureofnews.com/",
 "WSJ 文章主题模型得到的 180 个新闻主题注意力时间序列。","1984–2017（推测，以网站为准）","月","CSV",
 "Bybee, Kelly, Manela & Xiu (2024 JF), Business News and Business Cycles","新闻主题作为宏观状态变量；叙事经济学；收益与宏观预测。","",check="链接待核实",tags="新闻 主题模型 叙事")
a("kpss","Kogan-Papanikolaou-Seru-Stoffman 专利价值数据","corp","美国","Noah Stoffman 等","https://github.com/KPSS2017/Technological-Innovation-Resource-Allocation-and-Growth-Extended-Data",
 "按专利授予日市场反应估计的专利经济价值、引用数；与 CRSP PERMNO 匹配，持续扩展更新。","1926 年至今","专利级/公司-年","CSV",
 "Kogan, Papanikolaou, Seru & Stoffman (2017 QJE), Technological Innovation, Resource Allocation, and Growth","公司创新度量（替代引用数）；技术冲击与资产定价；并购与创新。","",tags="专利 创新 KPSS")
a("gtrends","Google Trends","text","全球","Google","https://trends.google.com/",
 "关键词搜索量指数，可按国家/地区与时间筛选。","2004 年至今","日/周/月","CSV（网页导出）或 pytrends",
 "Da, Engelberg & Gao (2011 JF, In Search of Attention)；Da, Engelberg & Gao (2015 RFS, FEARS)","散户注意力代理；情绪（FEARS）构建；搜索量冲击事件研究。","抽样指数，每次下载会略有不同，需多次抽取平均并记录日期。",tags="注意力 搜索量 FEARS")
a("sci","Social Connectedness Index（Meta Data for Good）","text","全球","Meta / Bailey, Cao, Kuchler, Stroebel, Wong","https://data.humdata.org/dataset/social-connectedness-index",
 "地区之间（美国县、国家、欧洲 NUTS 等）的 Facebook 好友连接强度。","截面（多个版本）","截面","CSV",
 "Bailey, Cao, Kuchler, Stroebel & Wong (2018 JEP)；Kuchler, Li, Peng, Stroebel & Zhou (2022 MS)","社会网络与投资、房价预期、贷款、信息传播研究的空间权重。","遵守 HDX/Meta 使用条款。",check="链接待核实",tags="社交网络 空间 地理")
# ---------- 不确定性
a("epu","Economic Policy Uncertainty（含中国 EPU）","risk","全球（20+ 国）","Scott Baker, Nicholas Bloom, Steven Davis 等","https://www.policyuncertainty.com/",
 "基于报纸的经济政策不确定性指数（美国、中国、全球及 20 多个国家）；分类 EPU（财政、货币、贸易等）；股市波动追踪（EMV）；贸易政策不确定性；Twitter 不确定性；中国大陆报纸 EPU（Davis-Liu-Sheng）。",
 "美国 1900/1985 年起；中国 1995/2000 年起","日/月","XLSX/CSV","Baker, Bloom & Davis (2016 QJE)；Davis, Liu & Sheng (2019)；Baker, Bloom, Davis & Kost (2019, EMV)",
 "政策不确定性对投资、并购、IPO、现金持有等的影响；中国 EPU 可直接用于 A 股公司金融研究。","引用原论文；遵守网站注明的条款。",tags="EPU 不确定性 中国 政策")
a("gpr","Geopolitical Risk Index（Caldara-Iacoviello）","risk","全球","Dario Caldara, Matteo Iacoviello","https://www.matteoiacoviello.com/gpr.htm",
 "基于报纸的地缘政治风险指数（总指数、威胁/行动分项、国家层面）。","1900 年至今（近期 1985 年起）","日/月","XLS",
 "Caldara & Iacoviello (2022 AER), Measuring Geopolitical Risk","地缘冲击对资本流动、投资、跨国股票收益的影响。","",tags="地缘政治 GPR 风险")
a("jln","Jurado-Ludvigson-Ng 宏观与金融不确定性","risk","美国","Sydney Ludvigson (NYU)","https://www.sydneyludvigson.com/macro-and-financial-uncertainty-indexes",
 "宏观、金融、实体不确定性指数（1、3、12 个月预测期）。","1960 年至今","月","XLSX",
 "Jurado, Ludvigson & Ng (2015 AER)；Ludvigson, Ma & Ng (2021 AEJ: Macro)","比 VIX 更广义的宏观不确定性度量；不确定性冲击 VAR。","",tags="宏观不确定性 JLN")
a("wui","World Uncertainty Index","risk","全球（143 国）","Hites Ahir, Nicholas Bloom, Davide Furceri","https://worlduncertaintyindex.com/",
 "基于 EIU 国家报告文本的国家层面不确定性指数及贸易、疫情等分项。","1952/1990 年起","季/月","XLSX",
 "Ahir, Bloom & Furceri (2022 NBER WP)","跨国面板研究，新兴市场覆盖好。","",tags="跨国 不确定性")
a("berisk","Bekaert-Engstrom-Xu 风险厌恶与不确定性指数","risk","美国","Geert Bekaert, Eric Engstrom, Nancy Xu","https://www.nancyxu.net/risk-aversion-index",
 "时变风险厌恶（风险偏好）与经济不确定性指数。","1986 年起（日度 1990 年代起）","日/月","CSV",
 "Bekaert, Engstrom & Xu (2022 MS), The Time Variation in Risk Appetite and Uncertainty","区分风险偏好与风险数量的状态变量。","链接为推测地址，待核实。",check="链接待核实（推测地址）",tags="风险厌恶 风险偏好")
a("vlab","NYU V-Lab（SRISK 等）","risk","全球","Robert Engle (NYU Stern Volatility Institute)","https://vlab.stern.nyu.edu/",
 "SRISK 系统性风险、波动率模型（GARCH 族）预测、相关性、流动性、气候风险（CRISK）等，覆盖全球金融机构（含中国银行）。",
 "2000 年前后起","日/周","网页表格、CSV（免费注册）","Brownlees & Engle (2017 RFS, SRISK)；Acharya, Engle & Richardson (2012 AER)","银行业系统性风险、监管研究；中国金融机构 SRISK 可用于国内研究。","",check="链接待核实",tags="SRISK 系统性风险 波动率")
# ---------- 公司金融
a("hp","Hoberg-Phillips 数据库（TNIC 等）","corp","美国","Gerard Hoberg, Gordon Phillips","https://hobergphillips.tuck.dartmouth.edu/",
 "基于 10-K 产品描述文本的行业分类（TNIC、FIC）与公司间相似度；产品市场流动性（Fluidity）；并购配对相似度；竞争威胁等多项文本指标。",
 "1988/1996 年至今","年","TXT/CSV（含 gvkey）","Hoberg & Phillips (2010 RFS; 2016 JPE)；Hoberg, Phillips & Prabhala (2014 JF)",
 "替代 SIC 的动态行业定义；竞争、同行效应、并购协同研究；方法可迁移到中文年报构建 A 股文本行业。","学术免费，引用对应论文。",tags="行业分类 TNIC 文本 竞争 同行")
a("bushee","Bushee 机构投资者分类","inst","美国","Brian Bushee (Wharton)","https://accounting-faculty.wharton.upenn.edu/bushee/",
 "13F 机构投资者的三类划分：短期型（transient）、专注型（dedicated）、准指数型（quasi-indexer）；另有按法律类型的分类。",
 "1981–2025","年（机构-年）","TXT","Bushee (1998 TAR; 2001 CAR)",
 "区分机构持股类型对公司治理、盈余管理、研发投资的影响；需与 13F 持股（Thomson/WRDS 订阅或 SEC 13F 原始文件）合并。","网站提到税敏感机构数据将另行更新。",tags="机构投资者 13F 持股期限 治理")
a("ringgenberg","Matthew Ringgenberg 数据页（卖空指数等）","inst","美国","Matthew Ringgenberg (Utah)","https://sites.google.com/site/ringgenberghomepage/data",
 "加总卖空利率指数 SII（1973.1–2021.12）及其论文复制代码；《Do Index Funds Monitor?》《On Index Investing》复制包（Harvard Dataverse / Mendeley）；从 Compustat 取 10-K 公布日的 SAS 代码。",
 "1973–2021","月","XLSX + 代码","Rapach, Ringgenberg & Zhou (2016 JFE)；Heath et al. (2022 RFS)；Coles, Heath & Ringgenberg (2022 JFE)",
 "市场层面收益预测变量；指数基金对公司治理影响研究可直接复用复制包。","",tags="卖空 收益预测 指数基金")
a("ritter","Jay Ritter IPO 数据","corp","美国/国际","Jay Ritter (Florida)","https://site.warrington.ufl.edu/ritter/ipo-data/",
 "美国 IPO 数量、首日收益、长期表现、创始年份（Field-Ritter 成立年份数据）、承销商声誉排名、SPAC 统计、国际 IPO 抑价。",
 "1975/1980 年至今","年/IPO 级","XLSX/PDF","Loughran & Ritter (2004 FM)；Field & Karpoff；Loughran, Ritter & Rydqvist (1994 PBFJ)",
 "IPO 研究必备控制变量（承销商声誉、公司年龄）；IPO 周期与市场状态变量。","引用 Ritter 数据页及原论文。",tags="IPO 抑价 承销商 公司年龄")
a("damodaran","Damodaran Online","corp","全球","Aswath Damodaran (NYU Stern)","https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html",
 "按行业（美国、欧洲、日本、新兴市场、中国）的资本成本、贝塔、估值倍数、利润率、杠杆；历史隐含股权风险溢价；各国违约利差与国家风险溢价。",
 "隐含 ERP 1960 年起；行业数据年度更新","年","XLS","Damodaran 各年度数据说明","估值与资本成本校准；国家风险溢价可用于跨国公司金融研究。","数据为行业汇总，非公司级。",tags="股权风险溢价 资本成本 估值 国家风险")
a("cfo","Duke/Richmond Fed CFO Survey","corp","美国","Duke Fuqua, Richmond Fed, Atlanta Fed","https://www.richmondfed.org/research/national_economy/cfo_survey",
 "CFO 对经济乐观度、投资、雇佣、定价、预期收益的季度调查。","1996 年起（现形式 2020 年起）","季","XLSX",
 "Graham & Harvey (2001 JFE)；Ben-David, Graham & Harvey (2013 QJE)","管理者预期与投资决策；调查数据与市场数据对比。","",check="链接待核实",tags="调查 管理者预期")
# ---------- 气候 ESG
a("ccexpo","Firm-level Climate Change Exposure（OSF fd6jq）","esg","全球（34 国）","Zacharias Sautner, Laurence van Lent, Grigory Vilkov, Ruishen Zhang","https://osf.io/fd6jq/",
 "基于财报电话会文本的公司层面气候变化暴露、风险与情绪，分为总体、机会、物理、监管四个主题；附 ISIN、GVKEY、SIC、总部地点用于匹配。DOI: 10.17605/OSF.IO/FD6JQ。",
 "2001Q1–2020Q4（随版本更新）","公司-季/年","CSV","Sautner, van Lent, Vilkov & Zhang (2023 JF), Firm-Level Climate Change Exposure",
 "气候风险定价、绿色投资、监管冲击研究；四个主题可分别检验物理风险与转型风险；可与 ESG 评级对比。","引用原论文及 OSF DOI。",tags="气候 ESG 电话会 转型风险")
a("crisk","气候新闻对冲指数（Engle et al.）","esg","美国","Robert Engle, Stefano Giglio, Bryan Kelly, Heebum Lee, Johannes Stroebel","https://pages.stern.nyu.edu/~jstroebe/",
 "WSJ 气候新闻指数及负面气候新闻指数（Johannes Stroebel 主页提供数据链接，推测）。","1984–2017","月","XLSX",
 "Engle, Giglio, Kelly, Lee & Stroebel (2020 RFS), Hedging Climate Change News","构建气候风险对冲组合；气候关注度时间序列。","链接与文件位置待核实。",check="链接与内容待核实",tags="气候新闻 对冲")
# ---------- 银行
a("ffiec","FFIEC Call Reports 与 FR Y-9C","bank","美国","FFIEC / Federal Reserve","https://cdr.ffiec.gov/public/",
 "美国所有商业银行季度资产负债表和损益表（Call Report）；银行控股公司 FR Y-9C 可从美联储 NIC/Chicago Fed 获取。",
 "2001 年起（CDR 批量下载）；更早数据见 Chicago Fed","季","TXT/XBRL","Kashyap & Stein (2000 AER)；Drechsler, Savov & Schnabl (2017 QJE)","银行贷款、存款、风险承担研究的原始数据。","原始格式繁杂，建议参考已发表论文的变量构造代码。",check="链接待核实",tags="银行 Call Report Y-9C")
a("sod","FDIC Summary of Deposits","bank","美国","FDIC","https://www.fdic.gov/resources/data-tools",
 "每年 6 月 30 日所有 FDIC 投保机构的分支机构存款与地理坐标。","1994 年至今","年（分行级）","CSV",
 "Drechsler, Savov & Schnabl (2017 QJE, Deposits Channel)","银行市场集中度（HHI）、地理暴露、存款竞争研究。","",check="链接待核实",tags="存款 分行 HHI")
a("jst","Jordà-Schularick-Taylor 宏观历史数据库","macro","18 个发达国家","Òscar Jordà, Moritz Schularick, Alan Taylor","https://www.macrohistory.net/database/",
 "GDP、信贷、房价、股票与债券收益、金融危机日期等 50 余变量。","1870 年至今","年","XLSX/DTA",
 "Jordà, Schularick & Taylor (2017 NBER Macro Annual)；Jordà et al. (2019 QJE, Rate of Return on Everything)","长期资产收益、信贷繁荣与危机预测。","",tags="长历史 信贷 危机 资产收益")
a("rr","Reinhart-Rogoff 金融危机数据","macro","70 国","Carmen Reinhart","https://carmenreinhart.com/data/",
 "银行危机、货币危机、主权债务违约、通胀危机日期及公共债务长序列。","1800 年起","年","XLSX",
 "Reinhart & Rogoff (2009, This Time Is Different)","跨国危机研究；事件窗口设定。","",check="链接待核实",tags="金融危机 主权债务")
a("bvx","Baron-Verner-Xiong 银行股暴跌与危机数据","bank","46 国","Matthew Baron, Emil Verner, Wei Xiong","https://www.matthewbaron.net/",
 "银行股指数大幅下跌事件及叙事性银行危机年表。","1870–2016","年","XLSX",
 "Baron, Verner & Xiong (2021 QJE), Banking Crises Without Panics","银行危机定义的稳健性；银行权益损失与宏观后果。","链接为作者主页推测地址，待核实。",check="链接待核实（推测地址）",tags="银行危机 银行股")
# ---------- 宏观 官方
a("fred","FRED / ALFRED（圣路易斯联储）","official","美国/全球","Federal Reserve Bank of St. Louis","https://fred.stlouisfed.org/",
 "80 万+ 宏观金融时间序列：利率、信用利差、货币、就业、金融压力指数等；ALFRED 提供实时（vintage）数据。",
 "因序列而异","日至年","CSV/XLSX/API","—","几乎所有宏观控制变量的来源；ALFRED 用于避免前视偏差。","免费 API key。",
 "Python: from fredapi import Fred\nfred = Fred(api_key='你的key')\ns = fred.get_series('BAA10Y')\nStata: import fred BAA10Y, clear\nR: quantmod::getSymbols('BAA10Y', src='FRED')",tags="宏观 利率 API")
a("phil","费城联储 SPF、Livingston 与实时数据集","official","美国","Federal Reserve Bank of Philadelphia","https://www.philadelphiafed.org/surveys-and-data",
 "专业预测者调查（SPF）、Livingston 调查、实时宏观数据集、ADS 商业状况指数。","1946/1968 年起","季/日","XLSX",
 "Croushore & Stark (2001 JoE)；Coibion & Gorodnichenko (2015 AER)","宏观预期、预期偏误与信息摩擦研究。","",check="链接待核实",tags="预期 调查 实时数据")
a("umich","密歇根大学消费者调查","official","美国","University of Michigan","https://data.sca.isr.umich.edu/",
 "消费者信心、通胀预期、个人财务预期等指数与部分微观数据。","1952/1978 年起","月","CSV/XLSX","Malmendier & Nagel (2016 QJE)","家庭预期形成、经验效应研究。","",check="链接待核实",tags="消费者信心 通胀预期")
a("edgar","SEC EDGAR 与 DERA 数据集","official","美国","U.S. SEC","https://www.sec.gov/data-research",
 "全部公司申报文件全文（10-K、8-K、13F、Form 4 等）；XBRL 财务报表数据集；13F、N-PORT 基金持仓；内部人交易数据集；未交割（FTD）数据。",
 "1993/2009 年至今","季/日","TXT/JSON/TSV/API","Loughran & McDonald (2016 JAR survey)","免费构建财务、持股、内部人交易变量；文本分析语料的源头。","需在请求头注明联系邮箱，遵守访问频率限制。",
 "Python: pip install edgartools\nfrom edgar import Company, set_identity\nset_identity('Your Name you@example.com')\nCompany('AAPL').get_filings(form='10-K')",tags="EDGAR XBRL 13F 内部人 文本")
a("bis","BIS 统计数据","official","全球","Bank for International Settlements","https://data.bis.org/",
 "跨境银行业统计、债务证券、信贷缺口、房地产价格、有效汇率、央行政策利率。","1940s 起（因序列而异）","季/月","CSV/API","Borio & Drehmann (2009)","跨国信贷周期与资本流动研究。","",check="链接待核实",tags="跨境 信贷缺口 汇率")
a("gfdd","世界银行全球金融发展数据库（GFDD）","official","全球（214 经济体）","World Bank","https://www.worldbank.org/en/publication/gfdr/data/global-financial-development-database",
 "金融深度、可得性、效率、稳定性四个维度的国家层面指标；配合 Laeven-Valencia 系统性银行危机数据（IMF）使用。","1960 年至今","年","XLSX",
 "Čihák, Demirgüç-Kunt, Feyen & Levine (2012)","金融发展与增长的跨国研究。","",check="链接待核实",tags="金融发展 跨国")
# ---------- 中国
a("cninfo","巨潮资讯网（证监会指定披露平台）","china","中国","深圳证券信息有限公司","https://www.cninfo.com.cn/",
 "A 股上市公司全部公告原文（年报、季报、问询函、临时公告等）及部分结构化数据接口。","2000 年前后至今","文件级","PDF/HTML",
 "Jiang, Lee, Martin & Zhou 类文本研究的中文对应语料（推测性举例）","中文年报文本分析（MD&A 语调、可读性、风险披露）；事件研究的公告日期来源。","大规模抓取需遵守网站条款与频率限制。",check="链接待核实",tags="A股 公告 年报 文本")
a("akshare","AKShare 开源财经数据接口","china","中国/全球","AKShare 开源社区","https://akshare.akfamily.xyz/",
 "Python 开源库，聚合公开网站的 A 股行情、财务摘要、宏观、基金、期货、债券、可转债等数据。","因接口而异","日/分钟/季","Python DataFrame",
 "—","快速获取 A 股公开数据做探索性研究；正式论文建议与 CSMAR/Wind 等核对。","数据来自第三方网站，稳定性与准确性需自行验证（这一点比学术数据集弱）。",
 "Python: pip install akshare\nimport akshare as ak\ndf = ak.stock_zh_a_hist(symbol='600000', period='daily', adjust='qfq')",check="链接待核实",tags="A股 Python 开源 行情")
a("pboc","中国人民银行与国家统计局数据","china","中国","中国人民银行、国家统计局","https://data.stats.gov.cn/",
 "国家统计局国家数据（宏观、价格、工业、分省数据）；人民银行调查统计司的货币、社融、信贷收支、利率数据（pbc.gov.cn）。","1949/1990s 起","月/季/年","XLS/网页",
 "—","中国宏观与区域控制变量。","",check="链接待核实",tags="宏观 社融 统计局")
a("atlchina","Chang-Chen-Waggoner-Zha 中国宏观数据（亚特兰大联储）","china","中国","Federal Reserve Bank of Atlanta (CQER)","https://www.atlantafed.org/cqer/research/china-macroeconomy",
 "按西方宏观口径重构并持续更新的中国季度宏观序列（GDP 分项、投资、消费、价格、货币、利率等）。","1992 年起","季","XLSX",
 "Chang, Chen, Waggoner & Zha (2016 NBER Macro Annual), Trends and Cycles in China's Macroeconomy","中国宏观 VAR、DSGE 校准；比官方原始口径更易与国外文献对比。","",check="链接待核实",tags="中国宏观 季度")
# ---------- 复现仓库
a("openicpsr","AEA 复制包（openICPSR）","official","全球","American Economic Association","https://www.openicpsr.org/openicpsr/aea",
 "AER、AEJ 等期刊论文的数据与代码复制包，可按关键词检索。","2019 年起强制","—","多种","—","找到已发表论文的变量构造代码与清洗后数据，直接迁移或复现。","各包许可不同，部分原始数据为受限来源。",check="链接待核实",tags="复制包 代码")
a("dataverse","Harvard Dataverse（RFS、JFQA 等期刊复制包）","official","全球","Harvard IQSS","https://dataverse.harvard.edu/",
 "大量金融期刊（如 RFS、RCFS、RAPS）的复制数据与代码；也常是作者自托管数据的地方。","—","—","多种","—","搜索论文标题即可找到复制包。","",check="链接待核实",tags="复制包 RFS")
a("mendeley","Mendeley Data（JFE 复制包）","official","全球","Elsevier","https://data.mendeley.com/",
 "JFE 等 Elsevier 期刊的数据与代码复制包（如 Dickerson-Mueller-Robotti 债券数据 n66rp59tr7）。","—","—","多种","—","同上。","",tags="复制包 JFE")
a("jfrep","Journal of Finance 复制代码与数据","official","全球","American Finance Association / Wiley","https://afajof.org/",
 "JF 自 2016 年起要求公布代码，论文页面的 Supporting Information 中附复制代码（部分附数据）。","2016 年起","—","多种","—","获取顶刊论文的变量构造程序。","具体入口在每篇论文的 Wiley 页面。",check="链接待核实",tags="复制包 JF")

cats=[("factor","因子与资产定价"),("anomaly","异象、特征与收益预测"),("bond","债券、利率与期权"),("text","文本、情绪与另类数据"),("risk","不确定性与风险指数"),("corp","公司金融与创新"),("inst","机构投资者与市场结构"),("esg","气候与 ESG"),("bank","银行与金融中介"),("macro","宏观金融与长历史"),("china","中国市场"),("official","官方平台与复制包")]
json.dump({"updated":"2026-12-10","cats":cats,"entries":E},open("/tmp/fd/site/data.json","w"),ensure_ascii=False,indent=0)
print(len(E))

# ===== augment: identifiers, version notes, variables
P="PERMNO"; G="GVKEY"
X={
"french":("组合/因子层面，无公司标识；按日期（YYYYMM 或 YYYYMMDD）与你的面板合并。","每月更新且历史值会因 CRSP/Compustat 修订而变化，复制研究时请保存下载文件并记录日期。","市场超额收益 MKT-RF；SMB；HML；RMW；CMA；动量 UMD/MOM；无风险利率 RF；行业组合"),
"stambaugh":("因子层面，按月合并；CH-3 用于 A 股组合。","流动性因子会随样本期延长重新估计，旧版本数值会变。","流动性因子；错误定价因子 MGMT PERF；中国因子 CH-3"),
"globalq":("因子层面，按日期合并；异象组合按十分位编号。","网站会周期性更新并修订历史数据。","投资因子 I/A；盈利因子 ROE；预期增长 EG；异象组合"),
"aqr":("因子层面，按日期与国家合并。","每月更新；AQR 有时调整构建方法，注意版本说明。","BAB 低贝塔；QMJ 质量；HML Devil；时序动量 TSMOM；价值；动量"),
"jkp":("因子层面（国家×因子×日期）；特征层面需 WRDS 的 PERMNO/GVKEY。","按版本发布（有版本号），引用时注明版本。","153 个特征因子；主题因子"),
"osap":("公司信号以 PERMNO + yyyymm 为键，与 CRSP 直接合并；与 Compustat 需经 CCM 链接表。","按 release 版本发布（如 2024 版），请记录版本号。","异象信号；动量；应计；资产增长；盈余意外；200+ 预测变量"),
"dhs":("因子层面，按日期合并。","作者不定期更新。","PEAD 因子；FIN 融资因子"),
"bali":("因子层面，按月合并。","以页面文件日期为准。","公司债因子；CATFIN 系统性风险；MAX 彩票因子；左尾动量；宏观不确定性"),
"kozak":("组合层面，按日期合并。","以页面为准。","异象组合；SDF"),
"xiu":("特征数据以 PERMNO + 月为键（推测）。","固定样本，不随时间更新（推测）。","94 个股票特征；机器学习特征"),
"goyal":("时间序列，按年月合并。","每年更新，变量定义偶有调整，请保存版本。","股息价格比 D/P；盈利价格比 E/P；账面市值比；违约利差；期限利差；净发行；股票方差 SVAR"),
"shiller":("时间序列，按年月合并。","不定期更新，最近月份为估计值。","CAPE；股息；盈利；长期利率；房价指数"),
"lettau":("时间序列，按季度合并。","cay 会随新数据重估，历史值会变。","cay 消费财富比"),
"hkm":("时间序列，按月/季合并。","持续更新。","中介资本比率；中介资本风险因子；NVIX 新闻隐含波动率"),
"osbap":("债券以 CUSIP（9 位）为键；与股票合并需经 CUSIP→PERMNO（发行人 6 位 CUSIP）或 WRDS 债券链接表。","按版本发布。","公司债收益；债券因子；信用利差；债券动量"),
"gsw":("时间序列，按日合并。","每日更新，参数偶有修订。","零息收益率；远期利率；期限结构"),
"liuwu":("时间序列，按月合并。","不定期更新。","零息收益率"),
"acm":("时间序列，按日/月合并。","持续更新。","期限溢价；公司债市场压力 CMDI；GSCPI"),
"ebp":("时间序列，按月合并。","每月更新，模型重估会修订历史值。","超额债券溢价 EBP；GZ 利差；衰退概率"),
"vix":("时间序列，按日合并。","每日更新。","VIX；VVIX；SKEW"),
"vrp":("时间序列，按月合并。","以页面为准。","方差风险溢价 VRP；隐含方差；已实现方差"),
"martin":("市场层面按日期；个股层面若有则以 PERMNO 或 ticker 为键（待核实）。","以页面为准。","SVIX；预期收益；股权溢价下界"),
"lm":("10-K 摘要文件以 CIK + 申报日 为键，经 WRDS 或 SEC 的 CIK→GVKEY/PERMNO 链接合并。","词典按年份发布新版本（如 2023 版），请注明版本。","负面词比例；不确定词；诉讼词；可读性；文件长度；情感"),
"bw":("时间序列，按月/年合并。","持续更新，PCA 会因样本延长而重估。","投资者情绪；封闭式基金折价；IPO 首日收益"),
"hjtz":("时间序列，按月合并。","以页面为准。","对齐情绪 PLS"),
"cookson":("公司-日度数据以 ticker/PERMNO 为键（以文件说明为准）。","固定样本。","投资者分歧；注意力；社交媒体情绪；回声室；文本创新"),
"frl":("以 gvkey 与公司名为键，可直接与 Compustat 合并；部分版本含 ISIN。","季度更新，请记录版本。","政治风险 PRisk；政治情绪；新冠暴露；脱欧暴露；风险"),
"bkmx":("时间序列，按月合并。","固定样本（推测）。","新闻主题注意力；叙事"),
"kpss":("专利号与 PERMNO 为键，可直接与 CRSP 合并。","持续扩展到近年，注意版本。","专利价值；专利引用；创新"),
"gtrends":("关键词×时间；与公司合并需自建关键词（如 ticker/公司名）映射。","抽样指数，每次下载不同，必须存档原始下载。","搜索量；散户注意力；FEARS"),
"sci":("地区代码（FIPS 县码、ISO 国码、NUTS）。","有多个年份版本。","社会连接度"),
"epu":("时间序列，按日/月及国家合并。","每月更新，历史值偶有修订（报纸库变化）。","经济政策不确定性 EPU；中国 EPU；贸易政策不确定性；股市波动 EMV"),
"gpr":("时间序列，按日/月及国家合并。","每月更新。","地缘政治风险 GPR；地缘威胁；地缘行动"),
"jln":("时间序列，按月合并。","每年更新，估计会修订历史值。","宏观不确定性；金融不确定性；实体不确定性"),
"wui":("国家（ISO 码）× 季度。","季度更新。","世界不确定性指数 WUI；贸易不确定性"),
"berisk":("时间序列。","以页面为准。","风险厌恶；经济不确定性"),
"vlab":("金融机构以 ticker/名称为键，需自建映射。","每日更新，模型参数会重估。","SRISK 系统性风险；GARCH 波动率；CRISK 气候风险"),
"hp":("以 gvkey 对（gvkey1, gvkey2）+ 年为键，直接与 Compustat 合并。","每年更新，相似度阈值版本不同，请记录。","文本行业分类 TNIC；产品相似度；产品市场流动性 fluidity；竞争"),
"bushee":("以 13F 机构编号 mgrno + 年为键，与 Thomson/WRDS 13F 持仓合并。","每年更新（目前到 2025）。","机构类型；短期机构持股；准指数型持股"),
"ringgenberg":("时间序列，按月合并。","SII 更新至 2021.12。","卖空指数 SII；卖空"),
"ritter":("IPO 级数据以公司名/CUSIP/发行日为键（以文件为准）；承销商排名以承销商名为键。","每年更新。","IPO 首日收益；承销商声誉；公司成立年份"),
"damodaran":("行业层面，按行业名合并，需自建与 SIC/GICS 的映射。","每年 1 月更新，旧版本在 archives 页。","股权风险溢价 ERP；资本成本；行业贝塔；国家风险溢价"),
"cfo":("时间序列，按季度合并。","季度更新。","CFO 乐观度；预期投资；预期收益"),
"ccexpo":("ISIN 与 GVKEY，可与 Compustat/Worldscope 合并。","有多个版本（legacy 版含 TF-IDF），请记录版本。","气候变化暴露；物理风险；监管风险；机会暴露；气候情绪"),
"crisk":("时间序列，按月合并。","固定样本。","气候新闻指数"),
"ffiec":("银行以 RSSD ID 为键；与银行控股公司及 CRSP 合并用纽约联储 CRSP-FRB 链接表。","季度更新，表单字段代码随时间变化（MDRM 字典）。","银行贷款；存款；资本充足率；资产负债表"),
"sod":("分行以 RSSD ID + 地理（FIPS）为键。","每年更新。","分行存款；银行市场集中度 HHI"),
"jst":("国家（ISO）× 年。","按版本（Release 6 等）发布。","信贷/GDP；房价；股票收益；债券收益；危机虚拟变量"),
"rr":("国家 × 年。","不定期更新。","银行危机；货币危机；主权违约；公共债务"),
"bvx":("国家 × 年。","固定样本。","银行股暴跌；银行危机"),
"fred":("序列 ID × 日期。","实时修订，使用 ALFRED 取得当时可得的版本。","利率；信用利差 BAA-AAA；失业率；通胀；金融压力指数"),
"phil":("时间序列，SPF 有预测者个体编号。","季度更新。","通胀预期；GDP 预测；预测分歧"),
"umich":("时间序列；微观数据有受访者编号。","每月更新。","消费者信心；通胀预期"),
"edgar":("以 CIK 为键；经 WRDS 链接或 SEC 的 ticker-CIK 文件与其他数据合并。","原始文件不变，XBRL 数据集按季度发布。","财务报表 XBRL；13F 持仓；内部人交易 Form 4；未交割 FTD；年报文本"),
"bis":("国家 × 季度/月。","持续更新。","跨境信贷；信贷缺口；有效汇率；房价"),
"gfdd":("国家（ISO）× 年。","年度更新。","金融深度；私人信贷/GDP；银行集中度；Z-score"),
"cninfo":("以 6 位股票代码 + 公告日期 为键。","原文不变。","年报文本；公告日期；MD&A"),
"akshare":("以 6 位股票代码为键。","接口随源网站变化，代码可能失效，务必存档数据。","A 股行情；财务摘要；宏观"),
"pboc":("时间序列/省份代码。","数据常被修订（如 GDP 普查后）。","社会融资规模；M2；贷款；GDP；CPI"),
"atlchina":("时间序列，按季度合并。","季度更新。","中国 GDP；投资；消费；货币"),
"openicpsr":("取决于具体复制包。","复制包有版本号与 DOI。","复制包"),
"dataverse":("取决于具体复制包。","有 DOI 与版本号。","复制包"),
"mendeley":("取决于具体复制包。","有 DOI 与版本号。","复制包"),
"jfrep":("取决于具体论文。","—","复制包"),
}
for e in E:
    i,v,w=X[e["id"]]; e["ids"]=i; e["ver"]=v; e["vars"]=[s.strip() for s in w.split("；")]

# extra China entries
a("chinabond","中债收益率曲线（中国债券信息网）","china","中国","中央国债登记结算公司","https://yield.chinabond.com.cn/",
 "国债、政策性金融债、企业债、城投债等收益率曲线的公开查询（关键期限）。","2002 年起（公开页面期限有限，完整历史需付费，部分为推测）","日","网页/XLSX 导出",
 "—","中国利率期限结构、信用利差的公开数据来源；做长样本前请确认免费可得范围。","免费范围有限，请核实。",check="链接与免费范围待核实")
E[-1].update(ids="时间序列，按日合并。",ver="每日更新。",vars=["中国国债收益率","信用利差","期限结构"])
a("sse","上交所、深交所统计数据","china","中国","上海证券交易所、深圳证券交易所","https://www.sse.com.cn/market/stockdata/statistic/",
 "市场概况、成交统计、融资融券、指数等交易所公开统计（深交所见 szse.cn 市场数据栏目）。","1990 年代起","日/月/年","网页/XLS",
 "—","A 股市场层面变量（换手、融资融券余额等）；校对第三方数据。","",check="链接待核实")
E[-1].update(ids="市场/证券代码 × 日期。",ver="历史统计一般不修订。",vars=["融资融券余额","成交额","换手率"])
# point China users to cross-listed items
CN_REL=["stambaugh","epu","vlab","damodaran"]

journals=[
 ("Journal of Finance","2016 年起要求提交代码","论文 Wiley 页面 Supporting Information；AFA 网站","https://afajof.org/"),
 ("Review of Financial Studies","2021 年前后起数据编辑审核（推测）","Harvard Dataverse（RFS Dataverse）","https://dataverse.harvard.edu/dataverse/rfs"),
 ("Journal of Financial Economics","鼓励/要求提交复制包","Mendeley Data","https://data.mendeley.com/"),
 ("Journal of Financial and Quantitative Analysis","要求提交代码（推测）","JFQA Dataverse / 论文补充材料","https://dataverse.harvard.edu/"),
 ("Review of Finance","要求提交代码（推测）","论文补充材料","https://academic.oup.com/rof"),
 ("Management Science","2020 年起数据与代码披露政策","INFORMS 期刊 GitHub / 补充材料","https://pubsonline.informs.org/journal/mnsc"),
 ("Critical Finance Review","强调复制与重复研究","作者网站 / 期刊页面","https://cfr.pub/"),
 ("American Economic Review 等 AEA 期刊","2019 年起数据编辑强制审核","openICPSR AEA 仓库","https://www.openicpsr.org/openicpsr/aea"),
 ("Quarterly Journal of Economics","要求提交复制包","Harvard Dataverse（QJE）","https://dataverse.harvard.edu/dataverse/qje"),
 ("Journal of Accounting Research","2015 年起数据与代码政策","Chicago Booth JAR 补充材料","https://www.chicagobooth.edu/research/chookaszian/journal-of-accounting-research"),
]
changes=[("2026-12-10","首版收录 66 条",None),("2026-12-10","加入 Cookson 社交媒体数据（2024 JFE 新数据）","cookson"),("2026-12-10","Bushee 机构分类已更新至 2025","bushee")]
json.dump({"updated":"2026-12-10","cats":cats,"entries":E,"journals":journals,"changes":changes},open("/tmp/fd/site/data.json","w"),ensure_ascii=False)
print(len(E))
