COUNTRY=[("US","美国","United States"),("CN","中国","China"),("JP","日本","Japan"),("UK","英国","United Kingdom"),("EU","欧元区","Euro area"),("DE","德国","Germany"),("FR","法国","France"),("IN","印度","India"),("CA","加拿大","Canada"),("HK","香港","Hong Kong"),("KR","韩国","Korea"),("AU","澳大利亚","Australia"),("CH","瑞士","Switzerland"),("BR","巴西","Brazil"),("GL","全球/多国","Global / multi-country")]
MAP={"美国":"US","中国":"CN","全球":"GL","欧元区":"EU","日本":"JP","英国":"UK","德国":"DE","法国":"FR","印度":"IN","加拿大":"CA","香港":"HK","韩国":"KR","澳大利亚":"AU","瑞士":"CH","巴西":"BR","国际":"GL","发达国家":"GL"}
TOP10=["US","CN","JP","UK","EU","DE","FR","IN","CA","HK","KR","AU"]
CO={"french":["US","GL","JP","EU","UK","CA","AU","HK"],"jkp":["GL"]+TOP10+["CH","BR"],"epu":["US","CN","JP","UK","DE","FR","IN","CA","HK","KR","AU","BR","EU","GL"],
 "jst":["US","JP","UK","DE","FR","CA","AU","CH","GL"],"akshare":["CN","HK","US"],"aqr":["US","GL","JP","UK","EU"],"gpr":["GL","US","CN","JP","UK","IN","KR","BR"],
 "wui":["GL"]+TOP10,"bis":["GL"]+TOP10,"imf":["GL"]+TOP10,"rr":["GL","US","UK","JP","IN","BR","CN"],"ritter":["US","GL"],"damodaran":["US","GL","JP","EU","IN","CN"],
 "ccexpo":["GL","US","UK","JP","DE","FR","CA","AU"],"vlab":["GL","US","EU","CN","JP","UK"],"jk":["US","EU"],"stambaugh":["US","CN"],"globalq":["US"],
 "irr":["GL"]+TOP10,"kaopen":["GL"]+TOP10,"gmd":["GL"]+TOP10,"pwt":["GL"]+TOP10,"ewn":["GL"]+TOP10,"oecdai":["GL","US","CN","UK","JP","DE","FR","KR"],"aiindex":["GL","US","CN"],
 "epoch":["GL","US","CN"],"anthropic_ei":["GL","US"],"ecbdata":["EU","DE","FR"],"eurostat":["EU","DE","FR"],"bundesbank":["DE","EU"],"bdf":["FR","EU"],"coinmetrics":["GL"],"gdelt":["GL"],"frl":["US","GL"],"gtrends":["GL"]+TOP10,"sci":["GL","US"],"fred":["US","GL"],"ici":["US","GL"],"cepu_hl":["CN"],"gfdd":["GL"]+TOP10,"finbert":["GL","US"],"wdi":["GL"]+TOP10,"wgi":["GL"]+TOP10,"findex":["GL"]+TOP10,"wid":["GL"]+TOP10,"maddison":["GL"]+TOP10,"owid":["GL"]+TOP10,"vdem":["GL"]+TOP10,"oecd":["GL"]+TOP10,"comtrade":["GL"]+TOP10,"unctad":["GL"]+TOP10,"gcp":["GL"]+TOP10,"climatewatch":["GL"]+TOP10,"ndgain":["GL"]+TOP10,"emdat":["GL"]+TOP10,"gleif":["GL"]+TOP10,"openfigi":["GL"]+TOP10,"opensanctions":["GL"]+TOP10,"defillama":["GL"]+TOP10,"wikiviews":["GL"]+TOP10,"enterprise":["GL","IN","CN","BR"],"eba":["EU","DE","FR"],"ecbspf":["EU"],"esma":["EU","DE","FR"],"vilkov":["US","GL"],"jkshocks":["EU"],"dallashp":["GL","US","UK","JP","DE","FR","CA","AU","KR","CH"],"icap":["GL","EU","CN","US","KR"],"carbonpricing":["GL"]+TOP10,"ngfs":["GL"]+TOP10,"measuringworth":["US","UK","GL"],"wfe":["GL"]+TOP10,"sbti":["GL"]+TOP10,"gscpi":["GL","US","CN","EU"],"rstar":["US","EU","CA"],"twitterfin":["US","GL"],"fingpt":["GL","CN","US"],"pixiu":["GL","US"],"tatqa":["GL"],"wms":["GL","US","UK","DE","FR","JP","IN","CN","BR","CA","AU"]}
def countries(e):
    if e['id'] in CO: return CO[e['id']]
    out=[]
    for k,v in MAP.items():
        if k in e['mkt'][0] and v not in out: out.append(v)
    import re
    if re.search(r'\d+\+?\s*(国|经济体)',e['mkt'][0]) and 'GL' not in out: out.append('GL')
    return out or ["GL"]
# influence + usability, 0-10 (default 6; official portals 7)
S={10:"french osap fred edgar jkp globalq shiller goyal",9:"aqr stambaugh lm epu gsw hp kpss ritter damodaran ebp jst bw imf bis scf cninfo",
   8:"dhs hkm vix acm liuwu osbap bushee ffiec sod pwt gmd ecbdata boj boe z1 hmda fomc bswanson jk umich phil gpr jln akshare chinabond pboc aioe gptsgpts phrasebank finbert anthropic_ei edinet cot kaopen irr ewn rr ccexpo ringgenberg sce",
   8.5:"kentdaniel jkshocks congresstext rstar wuxia h41 npw gscpi wdi fredmd sec13f h15 tic maddison wid findex ramey nfci ustyield bea bls",5:"robintrack violation ceodismissal opensecrets midas censtatd kosis mospi abs apra finqa oecdai aiindex manelalab epoch"}
SC={i:s for s,ids in S.items() for i in ids.split()}
OFF={"official"}
TEACH=set("kentdaniel h41 landregistry wdi h15 ustyield owid baostock fredmd maddison french shiller fred goyal damodaran aqr osap gsw edgar scf lm akshare phrasebank finqa pwt jst globalq cninfo boe ecbdata".split())
PIT={"wdi":["rev"],"vdem":["rev"],"maddison":["rev"],"emdat":["back"],"fredmd":["rev"],"nfci":["rev"],"ofrfsi":["rev"],"edgarlogs":["def"],"bea":["rev"],"bls":["rev"],"baostock":["rev"],"gleif":["surv"],"french":["rev"],"jkp":["rev"],"osap":["def"],"goyal":["look","rev"],"fred":["rev"],"shiller":["rev"],"bw":["look"],"lm":["def"],"hp":["look"],"ccexpo":["def"],
 "finbert":["look"],"zillow":["rev"],"hmda":["def"],"umich":["def"],"ici":["rev"],"coinmetrics":["surv"],"companieshouse":["surv"],"robintrack":["surv"],"gdelt":["def"],
 "z1":["rev"],"phil":["rev"],"ons":["rev"],"estat":["rev"],"boj":["rev"],"abs":["rev"],"epu":["rev"],"ritter":["back"],"damodaran":["surv"],"edgarcorpus":["surv"],"aipd":["def"],"anthropic_ei":["def"],"epoch":["back"],"dhs":["rev"],"globalq":["rev"],"stambaugh":["rev"]}
FA={"sec13f":["Thomson 13F","Thomson 13F"],"nport":["CRSP 共同基金持仓","CRSP mutual fund holdings"],"baostock":["Wind/CSMAR 行情与财务","Wind/CSMAR prices and financials"],"redfin":["CoreLogic/ATTOM 房价","CoreLogic/ATTOM house prices"],"openfigi":["Bloomberg/Refinitiv 代码映射","Bloomberg/Refinitiv identifier mapping"],"gleif":["Orbis/Capital IQ 公司层级","Orbis/Capital IQ corporate hierarchies"],"ustyield":["Bloomberg 国债收益率","Bloomberg Treasury yields"],"fanniemae":["商业抵押贷款数据（如 McDash）","commercial mortgage data (e.g. McDash)"],"tdauctions":["Bloomberg 拍卖数据","Bloomberg auction data"],"edgar":["Compustat","SEC 财报基本面","SEC fundamentals"],"french":["CRSP/Compustat 自建因子","CRSP/Compustat-built factors"],"osap":["CRSP/Compustat 自建异象","CRSP/Compustat-built anomalies"],"jkp":["Datastream/Compustat Global 因子","Datastream/Compustat Global factors"],
 "globalq":["自建 q 因子","self-built q-factors"],"fred":["Bloomberg/Datastream 宏观序列","Bloomberg/Datastream macro series"],"finra":["WRDS TRACE（汇总层面）","WRDS TRACE (aggregate level)"],"osbap":["TRACE/Mergent 债券收益","TRACE/Mergent bond returns"],
 "akshare":["Wind/CSMAR 行情","Wind/CSMAR market data"],"cninfo":["CSMAR/Wind 公告与财报","CSMAR/Wind filings"],"edinet":["Nikkei NEEDS/Compustat Global（日本）","Nikkei NEEDS/Compustat Global (Japan)"],
 "opendart":["FnGuide/TS2000（韩国）","FnGuide/TS2000 (Korea)"],"companieshouse":["Orbis/FAME 私营公司","Orbis/FAME private firms"],"ritter":["SDC IPO","SDC IPO data"],"bushee":["Thomson 13F 投资者分类","Thomson 13F investor types"],
 "ffiec":["WRDS 银行监管数据","WRDS Bank Regulatory"],"gsw":["Bloomberg 收益率曲线","Bloomberg yield curves"],"liuwu":["Bloomberg 收益率曲线","Bloomberg yield curves"],"martin":["OptionMetrics（隐含指标）","OptionMetrics (implied measures)"],
 "nse":["CMIE Prowess（行情部分）","CMIE Prowess (market data)"],"krx":["Datastream（韩国行情）","Datastream (Korea prices)"],"hkexnews":["Wind/Capital IQ 港股公告","Wind/Capital IQ HK filings"],"chinabond":["Wind 债券收益率","Wind bond yields"],
 "patentsview":["专利数据库（如 Derwent）","Patent databases (e.g. Derwent)"],"kpss":["专利价值数据（商业）","commercial patent value data"],"aipd":["商业 AI 专利分类","commercial AI patent tags"],"finbert":["商业情感 API","commercial sentiment APIs"],"lm":["商业文本情感数据","commercial text sentiment"],
 "jpx":["Nikkei NEEDS（投资者类别）","Nikkei NEEDS (investor flows)"],"sec13f":["Thomson 13F","Thomson 13F"],"coinmetrics":["Kaiko/CoinAPI 付费数据","Kaiko/CoinAPI paid data"]}
NONFIN=set("fec courtlistener eia tri congresstext cbp emdat ndgain vdem owid maddison medsl openfema gcp climatewatch wikiviews bls bea comtrade wdi wgi noaa ghgrp gdelt opensecrets patentsview pwt gtrends sci aioe gptsgpts epoch aiindex oecdai estat ons mospi abs kosis censtatd eurostat cfps chfs violation".split())
BATCH3=None  # set in merge
def apply_meta(E,batch3):
    for e in E:
        e['countries']=countries(e)
        e['score']=SC.get(e['id'],7 if e['cat']=="official" else 6)
        e['teach']=e['id'] in TEACH
        e['pit']=PIT.get(e['id'],[])
        if e['id'] in FA: e['freealt']=FA[e['id']][-2:] if len(FA[e['id']])==3 else FA[e['id']]
        e['nonfin']=e['id'] in NONFIN
        e['ai']=e['cat']=="ai" or e['id'] in ("finbert","phrasebank","manelalab","edgarcorpus","finqa")
        e['batch']=3 if e['id'] in batch3 else (2 if e.get('batch')==2 else 1)
PITS=[("surv","幸存者偏差","Survivorship bias","数据只包含仍然存在的公司/资产（例如只含在册公司、只含存活币种），直接回测会高估收益。","Only surviving firms or assets are kept (e.g. live companies only, surviving coins); naive backtests overstate returns."),
 ("look","前视偏差","Look-ahead bias","指标用到了当时还不可得的信息（全样本估计、财报披露时滞、用后期文本预训练的模型）。","The measure uses information not available at the time (full-sample estimation, reporting lags, models pre-trained on later text)."),
 ("back","回填偏差","Backfill bias","历史记录是后来补录的，入库时点晚于事件时点。","History was added later, so records enter the database after the events they describe."),
 ("rev","数据修订","Revisions","发布方会修订历史数值（宏观修订、因子重新计算），不同下载日期结果不同；保存下载日期或用 vintage 数据。","The provider revises history (macro revisions, factor recomputation); results depend on download date. Save the date or use vintages."),
 ("def","定义变化","Definition changes","变量定义、样本或方法在某个时点改变（如 HMDA 2018 年字段变化、词典更新）。","Variable definitions, samples or methods change at some point (e.g. HMDA fields in 2018, dictionary updates).")]
FACTORS=[
 ("Fama-French 3","Mkt-RF, SMB, HML","按市值与账面市值比 2×3 分组，NYSE 断点","2x3 size and book-to-market sorts, NYSE breakpoints","美国 1926–；国际区域 1990–","US 1926–; international regions 1990–","日/周/月","D/W/M","french"),
 ("Fama-French 5 + Momentum","+ RMW, CMA; Mom (UMD)","加入盈利能力与投资因子；动量单独提供","Adds profitability and investment; momentum provided separately","美国 1963–（动量 1927–）","US 1963– (momentum 1927–)","日/周/月","D/W/M","french"),
 ("Hou-Xue-Zhang q / q5","R_MKT, R_ME, R_IA, R_ROE (+R_EG)","按市值、投资、ROE 2×3×3 分组，NYSE 断点","2x3x3 sorts on size, investment, ROE, NYSE breakpoints","美国 1967–","US 1967–","日/周/月/季/年","D/W/M/Q/A","globalq"),
 ("Stambaugh-Yuan M-4","MKT, SMB, MGMT, PERF","用 11 个异象聚类成两个错误定价因子","Two mispricing factors clustered from 11 anomalies","美国 1963–","US 1963–","日/月","D/M","stambaugh"),
 ("Daniel-Hirshleifer-Sun","MKT, FIN, PEAD","行为因子：长期融资异象与盈余公告漂移","Behavioural: long-horizon financing and post-earnings drift","美国 1972–","US 1972–","日/月","D/M","dhs"),
 ("AQR factors","BAB, QMJ, HML Devil","低风险、质量、及时更新价格的价值因子","Low risk, quality, value with timely prices","美国与国际","US and international","日/月","D/M","aqr"),
 ("Jensen-Kelly-Pedersen","153 factors / 13 themes","统一方法构造的全球特征因子","Global characteristic factors built with one method","93 国","93 countries","日/月","D/M","jkp"),
 ("Liu-Stambaugh-Yuan CH-3/CH-4","MKT, SMB, VMG (+PMO)","中国专用：剔除最小 30% 股票，价值用 E/P","China-specific: drop smallest 30%, value via E/P","中国 2000–","China 2000–","日/月","D/M","stambaugh")]
STARTER=[("资产定价","Asset pricing",["french","globalq","osap","jkp","goyal","gsw"]),("公司金融","Corporate finance",["edgar","kpss","hp","ritter","damodaran","ceodismissal"]),
 ("银行与中介","Banking",["ffiec","sod","fdicfail","ebp","hkm"]),("家庭金融与房地产","Household finance and housing",["scf","sce","hmda","zillow"]),
 ("文本与人工智能","Text and AI",["lm","finbert","edgarcorpus","phrasebank","manelalab","aioe"]),("宏观金融","Macro-finance",["fred","jst","gmd","epu","bswanson"]),
 ("中国市场","China",["cninfo","akshare","stambaugh","chinabond","cepu_hl","chfs"]),("国际金融","International finance",["imf","bis","pwt","kaopen","irr","ecbdata"]),("气候与 ESG","Climate and ESG",["ccexpo","noaa","ghgrp"])]
# verified on official sites 2026-12-10
DEADLINES=[("SFS Cavalcade North America 2027","2026-12-10","投稿截止（美东 23:59）","Submission deadline (11:59pm ET)","https://sfs.org/"),
 ("FMA Asia/Pacific Conference 2027","2027-01-29","投稿截止","Submission deadline","https://www.fma.org/"),
 ("FMA Applied Finance Conference 2027","2027-02-01","投稿截止","Submission deadline","https://www.fma.org/"),
 ("FMA European Conference 2027","2027-02-15","投稿截止","Submission deadline","https://www.fma.org/"),
 ("AFA Annual Meeting 2027","2027-01-03","会议 1 月 3–5 日，华盛顿（投稿已于 2026-03-15 截止）","Meeting Jan 3–5, Washington DC (submissions closed Mar 15, 2026)","https://afajof.org/annual-meeting/"),
 ("WFA 2027","2027-06-27","会议 6 月 27–30 日，Indian Wells（投稿已于 2026-11-18 截止）","Meeting Jun 27–30, Indian Wells (submissions closed Nov 18, 2026)","https://westernfinance.org/conference/"),
 ("China International Conference in Finance (CICF)","","官网尚未公布下一届日期","Next dates not yet posted on the official site","https://www.cicfconf.org/"),
 ("European Finance Association (EFA)","","请查看官网","See the official site","https://www.europeanfinanceassociation.org/")]
