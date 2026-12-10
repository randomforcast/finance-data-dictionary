# id, date, prov, countries, topics, datasets, score, freq, en_name, zh_name, en_what, zh_what, en_uses, zh_uses
R=[]
def E(*a): R.append(a)
# ---------- BIS ----------
E('bis-aer26','2026-06','BIS',['GL'],['macro','mp','digital','ai'],['bis'],10,'A',
 'BIS Annual Economic Report 2026','国际清算银行《2026年度经济报告》',
 'Three chapters: (I) "Progress and peril": how AI investment kept global growth up despite tariff shocks, plus fiscal and financial fragilities; (II) high public debt and shifting financial markets as a challenge for central banks; (III) "Anchoring trust in money": innovation beyond stablecoins.',
 '三章：第一章"进步与风险"，分析 AI 投资如何在关税冲击下支撑全球增长，以及财政和金融脆弱性；第二章讨论高公共债务与金融市场结构变化对央行的挑战；第三章"锚定货币信任"，讨论稳定币之外的数字货币创新。',
 ['Cite as the central-bank consensus view on AI-driven growth and debt risks in a literature review','Use the chapter charts (built on BIS statistics) as stylised facts for macro-finance papers'],
 ['在文献综述中引用作为央行界对 AI 增长与债务风险的共识观点','把章节图表（基于 BIS 统计）作为宏观金融论文的典型事实'])
E('bis-aer25','2025-06','BIS',['GL'],['macro','mp','digital'],['bis'],9,'A',
 'BIS Annual Economic Report 2025','国际清算银行《2025年度经济报告》',
 'Chapters on sustaining stability amid trade fragmentation, financial conditions in a changing global financial system (rise of non-banks, dollar funding), and the next-generation monetary system built on tokenised unified ledgers.',
 '包含贸易碎片化下维持稳定、全球金融体系变化中的金融条件（非银机构崛起、美元融资）、以及基于代币化统一账本的下一代货币体系三章。',
 ['Background for research on global financial conditions and NBFI growth','Policy framing for tokenisation and stablecoin papers'],
 ['研究全球金融条件与非银扩张的背景材料','代币化和稳定币研究的政策框架'])
E('bis-aer25-ch3','2025-06','BIS',['GL'],['digital'],[],8,'O',
 'AER 2025 Ch. III: The next-generation monetary and financial system','BIS 2025 年报第三章：下一代货币与金融体系',
 'Argues that stablecoins fail the tests of singleness, elasticity and integrity, and proposes tokenised platforms combining central bank reserves, commercial bank money and government bonds.',
 '论证稳定币在单一性、弹性和完整性三项检验上不合格，并提出由央行准备金、商业银行货币和国债组成的代币化平台方案。',
 ['Core reference for the stablecoin-vs-tokenised-deposit debate','Framework for evaluating payment innovations in theory papers'],
 ['稳定币与代币化存款之争的核心文献','理论论文中评估支付创新的分析框架'])
E('bis-aer24','2024-06','BIS',['GL'],['macro','mp','ai'],['bis'],9,'A',
 'BIS Annual Economic Report 2024','国际清算银行《2024年度经济报告》',
 'Assesses the last mile of disinflation, lessons from monetary policy since the pandemic, and (Ch. III) AI and the economy.',
 '评估通胀回落"最后一公里"、疫情以来货币政策的经验，以及第三章 AI 与经济。',
 ['Reference for post-pandemic inflation and policy-rate studies','Entry point to BIS thinking on AI'],
 ['疫情后通胀与利率政策研究的参考','了解 BIS 对 AI 观点的入口'])
E('bis-aer24-ai','2024-06','BIS',['GL'],['ai','mp'],[],9,'O',
 'AER 2024 Ch. III: Artificial intelligence and the economy: implications for central banks','BIS 2024 年报第三章：人工智能与经济——对央行的含义',
 'Long chapter on how AI and large language models affect productivity, labour, inflation and financial stability, and how central banks can use AI for statistics, supervision and payments oversight; calls for central bank data and AI cooperation.',
 '长篇章节，分析 AI 与大语言模型对生产率、劳动力、通胀和金融稳定的影响，以及央行如何在统计、监管和支付监督中使用 AI；呼吁央行在数据和 AI 上合作。',
 ['Widely cited overview for papers on AI and monetary policy','Source of use-case taxonomy for central-bank AI'],
 ['AI 与货币政策论文常引的综述','央行 AI 用例分类的来源'])
E('bis-aer23','2023-06','BIS',['GL'],['macro','mp','digital'],['bis'],8,'A',
 'BIS Annual Economic Report 2023','国际清算银行《2023年度经济报告》',
 'Covers the 2022-23 inflation surge, monetary-fiscal interaction, banking stress of March 2023, and a blueprint for the future monetary system (unified ledger).',
 '涵盖 2022-23 年通胀飙升、货币与财政互动、2023 年 3 月银行业动荡，以及未来货币体系（统一账本）蓝图。',
 ['Context for papers on SVB-era bank runs','Origin of the "unified ledger" concept'],
 ['研究硅谷银行时期挤兑的背景','"统一账本"概念的出处'])
E('bis-aer22','2022-06','BIS',['GL'],['macro','mp','digital'],['bis'],7,'A',
 'BIS Annual Economic Report 2022','国际清算银行《2022年度经济报告》',
 'Inflation regime shifts, the post-pandemic recovery, and the future monetary system with CBDCs at its core.',
 '通胀机制转变、疫情后复苏，以及以 CBDC 为核心的未来货币体系。',
 ['Reference for inflation regime-change literature','Early CBDC architecture framing'],
 ['通胀机制转换文献的参考','早期 CBDC 架构框架'])
E('bis-qr2612','2026-12','BIS',['GL','CN'],['macro','digital','ai','china'],['bis'],8,'Q',
 'BIS Quarterly Review, December 2026','国际清算银行《季度评论》2026年12月',
 'Market overview plus special features: remittances as macro stabilisers; a new global household survey on views of AI and stablecoins; central banks as buyers of last resort; foreign participation in the renminbi bond market.',
 '市场综述加专题：侨汇作为宏观稳定器；关于家庭如何看待 AI 和稳定币的全球新调查；央行作为最后买家；外资参与人民币债券市场。',
 ['Each special feature is a short, citable empirical study','Quarterly market overview is a good timeline source'],
 ['每篇专题都是可直接引用的短篇实证研究','季度市场综述适合整理时间线'])
E('bis-qr','2026-12','BIS',['GL'],['macro','bond','bank'],['bis'],8,'Q',
 'BIS Quarterly Review (series archive)','国际清算银行《季度评论》（全部期次）',
 'Archive of all issues since the 1990s; each issue has a market overview and 3-5 special features using BIS international banking, debt securities and derivatives statistics.',
 '自 1990 年代以来的全部期次；每期含市场综述和 3-5 篇专题，使用 BIS 国际银行、债券和衍生品统计。',
 ['Find short empirical pieces on cross-border banking and dollar funding','Track how BIS statistics are used analytically'],
 ['查找跨境银行与美元融资的短篇实证','了解 BIS 统计如何被用于分析'])
E('bis-qr-rmb','2026-12','BIS',['CN','GL'],['china','bond','macro'],['bis','chinabond'],8,'O',
 'Foreign participation in the renminbi bond market (BIS QR Dec 2026)','外资参与人民币债券市场（BIS 季评 2026年12月）',
 'Documents foreign issuance (Panda bonds) and foreign investment in onshore renminbi bonds, and what they reveal about the renminbi as an international funding and investment currency.',
 '记录境外发行（熊猫债）和外资投资境内人民币债券的情况，以及由此反映的人民币作为国际融资和投资货币的地位。',
 ['Benchmark facts for RMB internationalisation research','Pair with PBoC RMB Internationalization Report'],
 ['人民币国际化研究的基准事实','可与人民银行《人民币国际化报告》配合使用'])
E('bis-qr-hh','2026-12','BIS',['GL'],['ai','digital','household'],[],7,'O',
 "Households' views on digital innovation (BIS QR Dec 2026)",'家庭对数字创新的看法（BIS 季评 2026年12月）',
 'New global survey of households on how they perceive AI and stablecoins: expected economic effects, opportunities, risks and preferences for regulation.',
 '新的全球家庭调查：家庭如何看待 AI 和稳定币，包括预期经济影响、机会、风险和对监管的偏好。',
 ['Survey evidence on public attitudes to AI for household-finance papers','Motivation for papers on stablecoin adoption'],
 ['家庭金融论文中公众 AI 态度的调查证据','稳定币采用研究的动机材料'])
E('bis-tri25','2025-09','BIS',['GL'],['macro','inst'],['bis'],9,'O',
 'Triennial Central Bank Survey of FX and OTC derivatives markets 2025','2025年三年期央行外汇与场外衍生品市场调查',
 'The 14th triennial survey (April 2025 data): global FX turnover by currency, counterparty, instrument and trading location, plus OTC interest-rate derivatives turnover; preliminary results Sept 2025 with full tables.',
 '第 14 次三年期调查（2025 年 4 月数据）：按币种、交易对手、工具和交易地点划分的全球外汇成交量，以及场外利率衍生品成交量；2025 年 9 月发布初步结果和完整表格。',
 ['Standard source for currency shares (USD, RMB) in FX turnover','Measure the size of FX swap and derivatives markets'],
 ['外汇成交中各币种（美元、人民币）份额的标准来源','测算外汇掉期和衍生品市场规模'])
E('bis-cbdc24','2024-06','BIS',['GL'],['digital','mp'],[],8,'O',
 'BIS Papers 147: Results of the 2023 BIS survey on CBDCs and crypto','BIS Papers 147：2023 年 BIS 央行数字货币与加密资产调查结果',
 'Survey of 86 central banks: 94% are exploring a CBDC; motivations, retail vs wholesale designs, timelines, and views on stablecoins and crypto.',
 '对 86 家央行的调查：94% 在研究 CBDC；动机、零售与批发设计、时间表，以及对稳定币和加密资产的看法。',
 ['Cross-country CBDC adoption data for empirical work','Cite for CBDC prevalence statistics'],
 ['跨国 CBDC 推进情况的实证数据','引用 CBDC 普及率统计'])
E('bis-fsi-ai','2024-12','BIS FSI',['GL'],['ai','reg'],[],8,'O',
 'FSI Insights 63: Regulating AI in the financial sector','FSI Insights 63：金融业人工智能监管——最新进展与主要挑战',
 'Reviews AI use in banking and insurance (operations, risk management, customer service) and compares how authorities regulate it: governance, model risk, explainability, data and third-party risks.',
 '回顾 AI 在银行和保险中的应用（运营、风控、客服），并比较各监管机构的做法：治理、模型风险、可解释性、数据和第三方风险。',
 ['Comparative table of AI rules for regulation papers','Background for law-and-finance research on AI'],
 ['监管研究中各国 AI 规则的比较表','AI 法与金融研究的背景'])
E('bis-bull-llm','2024-01','BIS',['GL'],['ai'],[],6,'O',
 'BIS Bulletin 83: Testing the cognitive limits of large language models','BIS Bulletin 83：测试大语言模型的认知极限',
 'Shows that LLMs solve a well-known logic puzzle when phrased as in training data but fail on slight variations, warning against using LLMs for tasks requiring rigorous reasoning in central banking.',
 '显示大语言模型能解出训练数据中的经典逻辑题，但对稍作改动的版本却失败，提醒央行在需要严谨推理的任务中谨慎使用 LLM。',
 ['Cite for limitations of LLMs in finance research designs','Motivation for robustness checks when using LLMs as annotators'],
 ['引用说明金融研究中 LLM 的局限','用 LLM 做标注时开展稳健性检验的依据'])
E('bcbs-digit','2024-05','BCBS',['GL'],['bank','reg','ai','digital'],[],7,'O',
 'BCBS: Digitalisation of finance','巴塞尔委员会：金融数字化',
 'Basel Committee report on how fintech, big tech, AI/ML, cloud and DLT change banks\' business models and risks, and implications for supervision.',
 '巴塞尔委员会报告，分析金融科技、大型科技公司、AI/机器学习、云和分布式账本如何改变银行商业模式和风险，以及对监管的影响。',
 ['Framework for bank digitalisation studies','Source of supervisory concerns to motivate hypotheses'],
 ['银行数字化研究的框架','用监管关切提出研究假设'])
E('bis-ai-gov','','BIS',['GL'],['ai','mp'],[],6,'O',
 'Governance of AI adoption in central banks','央行采用人工智能的治理',
 'Report of the BIS Consultative Group on Risk Management (Americas) on how central banks should govern AI: risk frameworks, roles, model validation and use-case inventories.',
 'BIS 美洲风险管理咨询小组报告，讨论央行应如何治理 AI：风险框架、职责分工、模型验证和用例清单。',
 ['Reference for organisational adoption of AI in public institutions','Checklist for AI governance variables'],
 ['公共机构 AI 采用研究的参考','AI 治理变量清单'])
E('bis-qr-hh-dummy','','',[],[],[],0,'O','','','','',[],[])
