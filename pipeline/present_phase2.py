from measures import *
import html
G=load(A/'metrics_summary.json')
L=load(A/'lexical_drift_report.json')
T=load(A/'latex_conventions.json')
g=G['groups'];allg=g['all'];fmt=G['format_checks']
KEYS=['domain/Robotics','domain/CV','domain/ML-Vision-Embodied','venue_type/journal','venue_type/conference','era/2019-2022','era/2023-2026']
NAMES=['机器人','CV','ML 视觉与具身','期刊','会议','2019–2022','2023–2026']
secs=['摘要','引言','相关工作','方法与建模','实验','局限与讨论','结论']
METS={**{k+'_words':name+'词数' for k,name in zip(S_NAMES,secs)},'sentence_median':'每篇句长中位数','I_keys100':'引言引用密度','R_keys100':'相关工作引用密度','M_keys100':'方法引用密度'}
RATES={'fig._short':'Fig. 在 Fig. / Figure 中','sec._short':'Sec. 在 Sec. / Section 中','tab._short':'Tab. 在 Tab. / Table 中','fig_nbsp':'图引用使用 ~','sec_nbsp':'节引用使用 ~','tab_nbsp':'表引用使用 ~','ref_nbsp':'所有识别的 ref 类命令前 ~','cite_nbsp':'文献命令前 ~','cite':'cite','citep':'citep','citet':'citet','eqref_docs':'含 eqref 的论文','appendix_docs':'指向附录的论文（代理）','inline_share':'行内公式比例','display_period':'行间公式末句点','display_comma':'行间公式末逗号','display_other':'行间公式末其他或无','paragraph_period':'paragraph 标题末句点','paragraph_colon':'paragraph 标题末冒号','booktabs_docs':'导言显式加载 booktabs','table_trio':'实验表三条线宏齐全','numeric_textbf':'实验表加粗数字','numeric_underline':'实验表下划线数字','declared_best_bold':'表注明示最佳为粗体','declared_best_underline':'表注明示最佳为下划线'}
def n(x):return f'{x:,.1f}'.removesuffix('.0') if x is not None else '—'
def p(x):return f'{x:.1f}%' if x is not None else '—'
def q(x):return '<0.001' if x<.001 else f'{x:.3f}'
def table(header,rows):
    return '\n'.join('| '+' | '.join(map(str,x))+' |' for x in [header,['---']+['---:']*(len(header)-1),*rows])
def metric(d):return n(d['words']['median'])+' / '+p(d['share_pct']['median'])
def mini(d):return f"{n(d['median'])} [{n(d['q1'])}, {n(d['q3'])}]"
def style_table(data,limit):
    return table(['排名','词项','类型','早期 ppm','近年 ppm','早期 DF','近年 DF','对数优势比','Z','校正后 q'],[[i,x['term'],x['kind'],n(z['early_ppm']),n(z['late_ppm']),p(z['early_df_pct']),p(z['late_df_pct']),f"{z['log_odds']:.3f}",f"{z['z']:.2f}",q(z['doc_bh_q'])] for i,x in enumerate(data[:limit],1) for z in [x['all']]])
def baseline(items):return '、'.join(f"{x['term']}（{p(x['all']['early_df_pct'])}）" for x in items[:25])
def report():
    lines=[]
    def add(*args):lines.extend(args)
    tot=allg['sections']['all'];st=L['style']
    add('# 机器人、视觉与具身学术英语 · 阶段 2 量化报告',
    f"**{allg['n']:,} 篇全文 · 15 个刊会 · {tot['total_words']:,} 个正文英文词 · {tot['sentence']['n']:,} 个分析句**",
    '本次分析只描述样本中观察到的写法。2019–2022 为早期基线，2023–2026 为近年样本。没有作者写作工具记录，不能估计 LLM 使用关联强度、判定单篇来源或给出禁用词。',
    '[筛选和对照数据](review.html) · [论文级指标](paper_metrics.csv)',
    '## 1　篇幅和结构',
    '每格为章节词数中位数 / 章节占该篇正文比例的中位数。含摘要，不含参考文献、附录，尽量剔除浮动体。分母限实际切出的非空章节。各项中位数不能相加，不应把未单列章节计成零词。',
    table(['章节']+NAMES,[[sn]+[metric(g[key]['sections'][tag]) for key in KEYS]for tag,sn in zip(S_NAMES,secs)]+[['全文']+[n(g[key]['sections']['all']['words']['median']) for key in KEYS]]),
    '期刊样本的方法与实验各自比会议长约千词和七百词。组间学科与刊会构成不同，差异不能单独归因于出版类型。方法类合并问题定义、理论分析和系统设计，也容纳未被其他规则识别的技术章节。',
    '### 章节离散程度',
    '中位数后方为第一、第三四分位数。各切片 IQR、均值、份额四分位数与缺失率见 metrics_summary.json。',
    table(['章节','全体有该章的论文数']+NAMES[:5],[[sn,allg['sections'][tag]['papers']]+[mini(g[key]['sections'][tag]['words']) for key in KEYS[:5]] for tag,sn in zip(S_NAMES,secs)]),
    '### 标题显式出现率',
    '包括正文的 section、subsection、subsubsection 和 paragraph 等结构标题，按论文去重。合并标题也计入信号。如 Discussion and Conclusion，可在结构词数归入结论时保留 Discussion 标记。',
    table(['标题信号']+NAMES,[[name]+[p(g[key]['explicit'][tag]['pct']) for key in KEYS]for tag,name in [('limitations','Limitations'),('failure_cases','Failure Cases'),('limitations_or_failure','二者至少一种'),('problem_formulation','Problem Formulation'),('discussion','Discussion'),('broader_impact','Broader Impact 等'),('ethics','Ethics 等'),('notation','Notation'),('preliminaries','Preliminaries'),('failure_cases_broad','失败宽口径'),('problem_formulation_broad','问题定义宽口径')]]),
    '严格口径匹配指定词及其单复数和连字符变体。失败宽口径另含 Failure Modes 和 Failure Analysis，问题定义宽口径另含 Problem Setup、Setting、Definition、Statement。标题缺失不能推断作者未讨论该问题。',
    '### 引言贡献的写法',
    table(['分组','列表','段落','无法区分','列表内三项 / 所有列表'],[[name,z['list']['n'],z['prose']['n'],z['unresolved']['n'],f"{z['list']['items'].get('3',0)} / {z['list']['n']}"] for name,key in zip(NAMES+['全部'],KEYS+['all']) for z in [g[key]['contribution']]]),
    '提示语需出现在引言后 65% 内，之后至少两个列表项记为列表。仅有提示语而无明确列表结构记为段落。无提示语、非典型宏和 PDF 归入无法区分。逐项数量为启发式估计。')
    add('## 2　句子、段落和证据组织',
    '句长取正文中至少 3 个英文词的句子。语态按主句判定，主动比例以主动和被动之和为分母。覆盖率以所有分析句为分母。节奏指标为至少三句的段落内句长总体标准差除以均值，再取中位数。PDF 段界不可靠，段落和图表统计只用 TeX、HTML。',
    table(['样本','句长 [Q1, Q3]','主动','被动','可判定','平均段长','节奏 CV','we / 千词','our / 千词','限定 / 千词','强断言 / 千词'],[[name,mini(s['sentence']),p(s['voice']['active_pct']),p(s['voice']['passive_pct']),p(s['voice']['coverage_pct']),n(s['paragraph']['mean']),f"{s['paragraph_length_cv']['median']:.3f}",*[f"{s['per1000'][k]:.2f}" for k in ('we','our','hedging','strong')]] for name,key in zip(NAMES+['全部'],KEYS+['all']) for s in [g[key]['sections']['all']]]),
    f"全体主句中有 {tot['voice']['active']:,} 句主动、{tot['voice']['passive']:,} 句被动、{tot['voice']['unclassified']:,} 句未判定。去掉 20 篇 PDF 后可判定句的主动占比为 {p(G['no_pdf']['all']['sections']['all']['voice']['active_pct'])}。从随机选取的 60 篇论文各抽一句，独立模型与解析器一致 {G['voice_check']['matches']} 句，仅 4 句独立标为被动。该抽查不能确立被动句的总体识别率。[逐句编号与判定](voice_check.csv)",
    '限定词和强断言用两组显式词表计数，包括 suggests、under mild assumptions、significantly、proves 等。数学证明中的 proves 与夸张修辞不可混同。两组匹配规则见主 JSON。',
    '### 引用与图表',
    '引用密度是每百英文词显式引用目标数。群组比例是含至少两个目标的引文簇数除以全部簇数，连续并列宏合并。群组引用只能反映引用组织形式，不能据此判断作者是否完成了批判性归纳。图注和表注以多句作为自洽性的初筛代理。',
    table(['分组','引言','相关工作','方法','相关群组比例','图注词数 [Q1, Q3]','多句图注','表注词数 [Q1, Q3]','多句表注'],[[name,*[f"{x['sections'][t]['citations']['keys_per100']:.2f}" for t in 'IRM'],p(x['sections']['R']['citations']['grouped_pct']),mini(f['words']),p(f['multi_sentence_pct']),mini(t['words']),p(t['multi_sentence_pct'])]for name,key in zip(NAMES+['全部'],KEYS+['all'])for x in [g[key]]for f,t in [(x['captions']['F'],x['captions']['T'])]]),
    '图注与表注从源码浮动体、captionof 和 HTML 顶层图表提取，排除可识别的算法浮动体。未展开自定义图组、表格和缩写宏。图注多句只表示切出至少两个各含三个英文词的句子。')
    add('## 3　跨年代词汇变化',
    f"从版本化词表和搭配清单检验 {L['screened']:,} 个有观测的特征。{len(st)} 项进入文体复核库，{len(L['technical'])} 项进入技术与主题榜。名次按全体 Z 排序。它衡量变化相对估计噪声的大小，与增长倍数的顺序不同。",
    '### A　文体与修辞候选前 35',
    '动词、形容词和副词按词性及词元计，link 只算句首表达。ppm 是每百万个纯字母句法词元出现次数，DF 是至少出现一次的论文比例。每桶均须满足词频上升、DF 上升及近期 DF 至少 3%。任一近年论文的占比不得超过该词近年总次数的 15%。同时要求汇总 Z ≥ 1.96、论文级双侧 Welch 检验的 BH 校正 q < 0.05、在刊会与格式重叠层内加权后的增量为正。排除技术词及已识别的歧义项，不把简单搭配重复计入词榜。',
    style_table(st,35),
    '一个实际例子是 demonstrate。它在早期已经常见，频率上升无法说明它在具体句子中多余。对于 enhance、superior 或 significant，复核时优先检查对象、比较基准、条件和数据是否齐全。',
    '### 关注词的入选与排除',
    table(['表达','统计方式','早期论文数','近期论文数','近期 DF','Z','文体榜名次'],[[x['term'],x['kind'],x['all']['early_docs'],x['all']['late_docs'],p(x['all']['late_df_pct']),f"{x['all']['z']:.2f}",next((i for i,y in enumerate(st,1) if (x['term'],x['kind'])==(y['term'],y['kind'])),'未入选')]for x in L['watch']if x['kind']!='transition']),
    'realm 和 tapestry 按名词观察，按本次类别限制不进榜。prompt、embody、pose、guide 等有明显领域义项，排除出文体候选。delve 等低基数词的倍数很容易受早期分母影响。文体榜只是供复核的有限词表，技术含义仍可能随上下文变化。',
    '### B　技术与主题变化',
    '已单独归档。下表按 Z 排序，要求近期 DF 至少 3%、Z 为正。技术词不必在三个领域同步增长，q 值供核查。技术搭配和词项可以重叠。',
    style_table(L['technical'],20),
    '### 早期常用表达',
    '下列括号内为 583 篇早期论文的 DF。每桶基线 DF 至少 5%，整体基线 DF 至少 10%，且 Z < 1.96，以排除强烈上升的候选。平实词库和句首衔接库分别按早期覆盖率排序。',
    '**动词**　'+baseline(L['base_verbs']),
    '**衔接与句首框架**　'+baseline(L['base_links']),
    '替换要保持论证强度。单纯交代工具时可优先检查 use，汇报观测时考虑 report 或 observe，描述量的上升或下降时写明 improve 或 reduce 的宾语。带因果、机制或可行性含义的 enable、facilitate 需先核对条件。以上是编辑建议，尚未验证替换后的语义或质量。',
    '[文体全榜](style_drift.csv) · [技术全榜](technical_drift.csv) · [句内搭配](constructions.csv) · [段首表达](period_transitions.csv) · [基线词库](baseline.csv) · [全部受检项](lexical_screen_all.csv)')
    add('## 4　TeX 原稿惯例',
    '978 篇全部单独计算。按指定刊会分组，IEEE 组含 IJRR，CV 会议组含 ECCV。RSS、CoRL、IJCV 的 124 篇计入全体及逐刊结果，另列为其他。组名不代表作者使用了同一文档类。例外可查 JSON 中的 docclasses 和 packages。',
    table(['计量项']+[f"{k} · {z['n']} 篇" for k,z in T['families'].items()],[[label]+[f"{p(y['pct'])} ({y['n']}/{y['denominator']})"for z in T['families'].values() for y in [z['rates'][k]]] for k,label in RATES.items()]),
    'Fig.、Sec.、Tab. 的比例只比较后接 ref 的单数显式缩写与全写。图、表、节的不换行空格分母另含复数。三种 cite 命令按出现次数比较，星号与首字母大小写归并。文献前 ~ 以识别的所有文献命令为分母。附录引用通过 Appendix 前缀、标签前缀或命名宏识别。公式标点取每个行间环境的源码末端，未将 align 每行单列，也未推断外置标点。强调宏只要参数中含数字就记一次该表，无法判断是否最佳。表注声明按窄句式识别，漏计并列和宏封装的表达。',
    '### ML 三会内部差异',
    table(['刊会','TeX 篇数','cite','citep','citet','附录引用论文占比'],[[v,x['n'],*[p(x['rates'][k]['pct'])for k in ['cite','citep','citet','appendix_docs']]]for v in T['family_map']['ML']for x in [T['venues'][v]]]),
    '单看 ML 汇总值会掩盖差异。引用宏是源码层面的写法，最终显示为数字或作者年份还受文档类、宏包与选项影响。分析未运行作者 TeX，也未展开全部自定义宏。',
    '### 缩写宏',
    table(['刊会组','宏','出现次数','直接定义中可见斜体','紧随反斜杠空格'],[[k,name,z['total'].get(name+'_uses',0),f"{m['n']}/{m['denominator']}",z['total'].get(name+'_slashspace',0)]for k,z in T['families'].items()for name in ['eg','ie','etal']for m in [z['rates'][name+'_italic']]]),
    '可见定义限作者导言中的直接定义。缺失 sty、cls 或宏嵌套均可能导致低估。[逐篇源码计数](tex_per_paper.json)')
    add('## 5　TeX 与 HTML 格式校验',
    '比较 978 篇 TeX 与 325 篇 HTML，排除 PDF。它们是不同论文，检验中同时含有解析、选稿与真实篇幅差异。逐刊按论文做双侧 Mann–Whitney U 检验，每臂至少 5 篇。162 个可检验比较在 BH 校正后均未达 0.05。CoRL、ICLR 和 NeurIPS 的局限与讨论 HTML 样本分别仅 3、4、3 篇，未检验。另对 105 个逐刊章节检出率做 Fisher 精确检验，校正后无显著差异。',
    '分层表在刊会 × 年代内保留每种格式至少 2 篇的单元，按两臂样本量的重叠权重汇总论文均值。正差值表示 HTML 较高。等效界限由本次分析设定，词数 ±10%、句长 ±1 词、引用密度 ±15%。每一类检验单独做 BH 校正，等效结论使用两单侧检验（TOST）。',
    table(['项目','TeX / HTML 篇数','TeX 均值','HTML 均值','差值 [95% CI]','相对差','差异 q','等效 q','判定'],[[METS[x['metric']],f"{x['n_tex']}/{x['n_html']}",f"{x['tex_mean']:.2f}",f"{x['html_mean']:.2f}",f"{x['diff']:+.2f} [{x['ci95'][0]:+.2f}, {x['ci95'][1]:+.2f}]",f"{x['relative_pct']:+.2f}%",q(x['bh_q']),q(x['tost_bh_q']),'界内等效' if x['tost_bh_q']<.05 else '尚不确定'] for x in fmt['pooled']]),
    '方法、局限与讨论、结论的篇幅未证实等效。即使检验通过也只说明分组均值落在选定界限内。后续按刊会设定篇幅时，应保留来源格式切片和四分位区间。',
    '[逐刊比较](format_by_venue.csv) · [分层比较](format_adjusted.csv) · [检出率](format_presence.csv)',
    '## 6　计量与复核边界',
    f"正文用英文词串计数，保留词内连字符和撇号，不计数字、公式、引用和交叉引用占位符。分析输入共标记 {tot['math_placeholders']:,} 个 MATHVAR 和 {tot['citations']['clusters']:,} 个 CITE 引文簇。分句保护 Fig.、Tab.、Sec.、Eq.、Alg.、et al.、e.g.、i.e.、vs.、cf.、No.、Ref.、小数与章节编号。缩写恰在句尾仍可能漏切。超过 210 词或 2,000 字符的 {tot['syntax_length_excluded']} 个片段保留字数，语态不判定，词性统计跳过。",
    '词频以 spaCy 的纯字母词元为分母，和篇幅口径不同，连字符词可被拆分。词性与主句依存由 en_core_web_sm 3.8.0 估计。模型未专门用机器人论文校准。引用计数依据可见键、HTML 文献锚点和 PDF 文本模式，范围压缩、作者年份、用户自定义宏和残缺数学式可能带来误差。不同发表渠道的论文篇幅、引用与写作传统不可简单混用。',
    '词汇漂移采用两时期合并频率构建总质量 1,000 的经验 Dirichlet 先验，逐项与其余词做二分类近似。设早期和近年计数为 x、y，词元总数为 N₀、N₁，α = 1000(x+y+0.5)/(N₀+N₁+1)。',
    'δ = ln[(y+α)/(N₁+1000−y−α)] − ln[(x+α)/(N₀+1000−x−α)]。Z = δ / √[1/(y+α)+1/(x+α)]。与 [Monroe 等的加权对数优势比](https://languagelog.ldc.upenn.edu/myl/Monroe.pdf#page=14) 同类。按论文计算的 Welch 检验另行控制文档内重复。词项池、过滤阈值和交叉检查均为探索性分析选择，q 值不解决选词或年代混杂问题。未对单篇论文作写作来源判断。')
    (E/'report.md').write_text('\n\n'.join(lines)+'\n',encoding='utf8')
if __name__=='__main__':report()
