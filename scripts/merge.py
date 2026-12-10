import json
old=json.load(open('/tmp/fd/site/data.json'))
exec(open('/tmp/fd/scripts/content.py').read())
exec(open('/tmp/fd/scripts/more.py').read())
n2=len(N)
exec(open('/tmp/fd/scripts/market.py').read())
n3=len(N)
exec(open('/tmp/fd/scripts/more2.py').read())
n4=len(N)
exec(open('/tmp/fd/scripts/more3.py').read())
B2={x['id'] for x in N[:n4]}; B3={x['id'] for x in N[n4:]}
exec(open('/tmp/fd/scripts/fix.py').read())
exec(open('/tmp/fd/scripts/meta.py').read())
VE=dict(l.rstrip('\n').split('=',1) for l in open('/tmp/fd/scripts/vars_en.txt',encoding='utf8'))
VE.update(VX)
MK={"美国":"US","美国/全球":"US/Global","美国/中国":"US/China","全球":"Global","全球（93 国）":"Global (93 countries)","全球（以美国为主）":"Global (mostly US)","全球（20+ 国）":"Global (20+ countries)","全球（143 国）":"Global (143 countries)","全球（34 国）":"Global (34 countries)","美国/国际":"US/International","18 个发达国家":"18 advanced economies","70 国":"70 countries","46 国":"46 countries","全球（214 经济体）":"Global (214 economies)","中国":"China","中国/全球":"China/Global","美国/欧元区":"US/Euro area","全球（183 国）":"Global (183 countries)","全球（240+ 经济体）":"Global (240+ economies)","全球（210+ 经济体）":"Global (210+ economies)","全球（180+ 国）":"Global (180+ countries)","全球（G10）":"Global (G10)","日本":"Japan","英国":"UK","欧元区":"Euro area","德国":"Germany","法国":"France","印度":"India","加拿大":"Canada","香港":"Hong Kong","韩国":"Korea","澳大利亚":"Australia","瑞士":"Switzerland","巴西":"Brazil"}
def chk(c): return {"已核实链接":"Link verified","链接待核实":"Link not yet verified"}.get(c, "Not fully verified" if "推测" in c or "内容" in c else "Link not yet verified")
drop={"openicpsr","dataverse","mendeley","jfrep"}
E=[]
for e in old['entries']:
    if e['id'] in drop: continue
    fz,uz,en=C[e['id']]
    zh=dict(name=e['name'],what=e['what'],files=fz,uses=uz,cov=e['cov'],freq=e['freq'],fmt=e['fmt'],ids=e['ids'],ver=e['ver'],cite=e['cite'])
    E.append(dict(id=e['id'],cat=e['cat'],url=e['url'],prov=e['prov'],papers=e['papers'],snip=e['snip'],mkt=[e['mkt'],MK[e['mkt']]],check=[e['check'],chk(e['check'])],vars=[[v,VE[v]] for v in e['vars']],zh=zh,en=en))
K=["name","what","files","uses","cov","freq","fmt","ids","ver","cite"]
for x in N:
    E.append(dict(id=x['id'],cat=x['cat'],url=x['url'],prov="",papers=x['papers'],snip="",mkt=[x['mkt'],MK.get(x['mkt'],x['mkt'])],check=[x['check'],chk(x['check'])],vars=[[v,VE[v]] for v in x['vars']],zh=dict(zip(K,x['zh'])),en=dict(zip(K,x['en']))))
for e in E:
    e['en'].setdefault('cite','')
    if e['check'][0]=="已核实链接" and e['id'] in ("chinabond",): pass
cats=[("factor","因子与资产定价","Factors and asset pricing"),("anomaly","异象、特征与收益预测","Anomalies and return prediction"),("bond","债券、利率与期权","Bonds, rates and options"),("text","文本、情绪与新闻","Text, sentiment and news"),("alt","另类数据与加密资产","Alternative data and crypto"),("risk","不确定性与风险指数","Uncertainty and risk indices"),("corp","公司金融、治理与创新","Corporate finance, governance, innovation"),("inst","机构投资者与市场结构","Institutions and market structure"),("household","家庭金融与房地产","Household finance and real estate"),("bank","银行与金融中介","Banks and intermediaries"),("mp","货币政策与央行","Monetary policy and central banks"),("esg","气候与 ESG","Climate and ESG"),("macro","宏观金融与国际金融","Macro and international finance"),("china","中国市场","China"),("official","官方数据平台","Official data platforms"),("ai","人工智能","Artificial intelligence")]
J=[
 ("Journal of Finance","2016 年起要求提交程序代码","Code required since 2016","论文 Wiley 页面的 Supporting Information","Supporting Information on each article's Wiley page","https://afajof.org/","在 Wiley Online Library 打开论文，点 Supporting Information，下载 Replication Code；通常含 SAS/Stata 变量构造程序，原始数据多为 WRDS，需自己取。","Open the article on Wiley Online Library and download the replication code under Supporting Information. Usually SAS/Stata variable construction code; raw WRDS data are not included."),
 ("Review of Financial Studies","数据编辑审核复制包（政策年份为推测）","Data editor checks packages (start year is my guess)","Harvard Dataverse 的 RFS 仓库","RFS Dataverse on Harvard Dataverse","https://dataverse.harvard.edu/dataverse/rfs","在 RFS Dataverse 按论文标题搜索；包里通常有 README、代码和不受限的数据（例如作者自建的文本指标）。","Search the RFS Dataverse by title; packages usually include a README, code and any unrestricted data such as hand-built text measures."),
 ("Journal of Financial Economics","鼓励/要求提交复制包","Replication packages encouraged/required","Mendeley Data","Mendeley Data","https://data.mendeley.com/","在 Mendeley Data 搜索论文标题或 'JFE'；例：Dickerson-Mueller-Robotti 公司债数据（n66rp59tr7）、Coles-Heath-Ringgenberg 指数投资数据。","Search Mendeley Data by title or 'JFE'; e.g. Dickerson-Mueller-Robotti bond data (n66rp59tr7) and Coles-Heath-Ringgenberg index investing data."),
 ("Journal of Financial and Quantitative Analysis","要求提交代码（推测）","Code required (my guess)","Harvard Dataverse / 论文补充材料","Harvard Dataverse / supplementary files","https://dataverse.harvard.edu/","在 Dataverse 搜索 'JFQA' 加论文标题。","Search Dataverse for 'JFQA' plus the title."),
 ("Management Science","2020 年起数据与代码披露政策","Data and code disclosure policy since 2020","INFORMS 论文页面的补充材料","Supplemental material on the INFORMS article page","https://pubsonline.informs.org/journal/mnsc","在论文页面找 Supplemental Material 或 Data and Code Disclosure；金融学部论文多附 Stata/Python 代码。","On the article page look for Supplemental Material or the Data and Code Disclosure; finance department papers often include Stata/Python code."),
 ("Review of Finance","要求提交代码（推测）","Code required (my guess)","OUP 论文补充材料","OUP supplementary data","https://academic.oup.com/rof","在 OUP 论文页面的 Supplementary data 下载。","Download from Supplementary data on the OUP article page."),
 ("Critical Finance Review","以复制和重复研究为特色","Focus on replication and re-examination","期刊网站与作者网站","Journal and author websites","https://cfr.pub/","CFR 的复制专刊常附完整数据，例如 Chen-Zimmermann 的 Open Source Asset Pricing。","CFR replication issues often come with full data, e.g. Chen-Zimmermann's Open Source Asset Pricing."),
 ("AEA 期刊（AER、AEJ 等）","2019 年起数据编辑强制审核","Data editor review since 2019","openICPSR 的 AEA 仓库","AEA repository on openICPSR","https://www.openicpsr.org/openicpsr/aea","在 openICPSR 搜索标题；README 按 AEA 模板写明每个数据的来源与获取方式，宏观金融论文常含完整数据。","Search openICPSR by title; READMEs follow the AEA template listing every data source, and macro-finance papers often include full data."),
 ("Quarterly Journal of Economics","要求提交复制包","Replication packages required","Harvard Dataverse 的 QJE 仓库","QJE Dataverse on Harvard Dataverse","https://dataverse.harvard.edu/dataverse/qje","例：Hassan 等政治风险、Baker-Bloom-Davis EPU 原文的复制材料。","E.g. replication files for Hassan et al. political risk and the original Baker-Bloom-Davis EPU."),
 ("Journal of Accounting Research","2015 年起数据与代码政策","Data and code policy since 2015","Chicago Booth 网站的 JAR 补充材料","JAR supplementary material on the Chicago Booth site","https://www.chicagobooth.edu/research/chookaszian/journal-of-accounting-research","在 JAR 网站的 Online Supplements 与 Datasheets 下找到每篇论文的数据说明与代码。","Find data sheets and code under Online Supplements on the JAR site."),
]
changes=[("2026-12-10","首版收录 66 条","First version with 66 entries",None),("2026-12-10","改为中英双语，每条加入具体文件/变量清单和研究用途","Bilingual; every entry now lists concrete files/variables and research uses",None),("2026-12-10","新增 42 条：家庭金融与房地产、货币政策、国际金融、市场结构、治理与监管、另类数据、中国微观调查等","Added 42 entries: household finance, monetary policy, international finance, market structure, governance, alternative data, Chinese surveys",None),("2026-12-10","Bushee 机构分类已更新至 2025","Bushee classification updated to 2025","bushee")]
apply(E)
for e in E: e['batch']=2 if e['id'] in B2 else 1
apply_meta(E,B3)
import re as _re
for e in E:
    c=e['en'].get('cov','')
    m=_re.search(r'(1[0-9]{3}|20[0-9]{2})',c)
    e['start']=int(m.group(1)) if m else (1 if 'year 1' in c.lower() else None)
    mc=_re.search(r'(\d+)(st|nd|rd|th) century',c)
    if e['start'] is None and mc: e['start']=(int(mc.group(1))-1)*100
E.sort(key=lambda e:-e['score'])
changes.append(("2026-12-10","再新增 43 条（均已核实）：教授数据（Kent Daniel、Jarociński-Karadi、Gentzkow 国会文本等）、AI 金融基准数据集、美联储与监管数据、气候与碳价、英港日加中官方数据；加入年份索引与可折叠分类","Added 43 more verified entries: professor data (Kent Daniel, Jarociński-Karadi, Gentzkow congressional text…), AI finance benchmarks, Fed and regulatory data, climate and carbon prices, UK/HK/Japan/Canada/China official data; year index and collapsible categories",None))
changes.append(("2026-12-10","报告页上线：208 份近 1–5 年免费权威金融报告，链接均已核实，可按主题和国家筛选，并与所用数据集互相链接","Reports page live: 208 free, authoritative finance reports from the last 1–5 years, every link checked, filterable by topic and country and cross-linked to the datasets they use",None))
changes.append(("2026-12-10","再新增 70 条（均已核实）：世界银行与 OECD 等跨国数据、美国监管与统计机构、SEC 结构化数据集、气候与政治数据、中国调查与市场数据；总数 204","Added 70 more verified entries: World Bank/OECD cross-country data, US regulators and statistics agencies, SEC structured data sets, climate and political data, Chinese surveys and market data; 204 in total",None))
changes.append(("2026-12-10","逐条打开核实全部链接，删除 9 条无法核实的条目；新增十大市场官方数据与人工智能主题 40 条；加入国别筛选、影响力排序、教学/陷阱/免费替代标签","Opened and verified every link, dropped 9 unverifiable entries; added 40 entries for top-10 market official data and the AI topic; country filter, influence sort, teaching/pitfall/free-alternative tags",None))
json.dump({"updated":"2026-12-10","cats":cats,"entries":E,"journals":J,"changes":changes,"countries":COUNTRY,"pits":PITS,"factors":FACTORS,"starter":STARTER,"deadlines":DEADLINES},open('/home/user/site/data.json','w'),ensure_ascii=False)
print(len(E), {c[0]:sum(1 for e in E if e['cat']==c[0]) for c in cats})
