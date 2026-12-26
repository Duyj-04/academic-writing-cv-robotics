# LaTeX 源码编辑协议

## 编辑前

1. 明确交付范围。直接编辑是有编辑授权时的默认方式。仅讨论或评审时不写文件。粘贴片段分别存入两个临时文件。Overleaf 导出按本地项目处理，不自行推送。
2. 先读控制文件、导言区、所有涉及的子文件与宏定义。绘制 input/include 关系，记下文档类、模板选项、宏包、参考文献系统、条件编译分支、缩写、数学、颜色和附录宏。对含多个示例稿或历史版本的归档按真实主文件定位。
3. 在项目之外保存逐字原稿快照。保留编码、BOM、换行符和一句一行习惯。不要把工作区已有改动当作本次修改。编辑后以快照比较，严禁拿同一内容的两个路径冒充改前改后。
4. 建保护清单。记录标签、命令与键的绑定和次数、引用的论断、路径、数学片段、数字与单位、表格排名和脚注。正文目标与附录目标都须核查。发现符号冲突只列旧位置、冲突及修正建议。

## 清稿和修订

- **Clean in-place**　只改授权的英文自然语言。先在候选副本完成检查，再将最小差异应用于目标文件并对最终落盘内容复验。原有高亮、注释和未涉及的空白不动。
- **Revision track**　复用既有 \rev{...}、\textcolor{blue}{...} 或已声明的单参数宏。包裹改变的句子或短语，不跨环境、分栏、段落或数学定界符。保护命令及其参数作为一个整体，能从高亮中排除的复杂命令放在外部。不要自行加包或改导言。无可用高亮宏时保留候选副本并标明缺少的定义。原版和修订版都保留，避免嵌套修订宏，latexdiff 结果需要项目实测。
- 所有引用命令保留原名、大小写、星号、可选参数、键和重复次数。不得把 \citep 换成 \cite 或 \citet。复查引文仍跟随原断言。禁止改动 \label、\ref、\eqref、\cref、\Cref、附录目标、\includegraphics、\input、\include、参考文献路径。
- 不改变量、上下标、矩阵、数学内部空白或标点，不重排公式。先判断句子是否结束，再检查已有标点，若须动公式列为建议。转义 %, _, &, # 时区分注释、宏参数、数学、对齐列和正文。禁止批量重排作者的断行、连字符和注释锚点。

## 必跑检查

以下均以 Skill 根目录为基准，Python 3 标准库，无需 NLP 环境。复制整个包以保留 references/tiers.json。优先比较两棵具有相同相对路径的项目快照，再单独检查每个目标。目录模式扫描目录内所有 .tex，不跟随文件符号链接。只包含实际工程，勿混入旧稿、生成稿或无关模板。

~~~text
python -X utf8 scripts/check_latex_safety.py old.tex revised.tex --mode clean
python -X utf8 scripts/check_latex_safety.py old.tex revised.tex --mode revision --preamble snapshot/main.tex --revision-macro revised
python -X utf8 scripts/check_latex_safety.py snapshot candidate --mode revision --main main.tex --compile-check
python -X utf8 scripts/test_latex_safety.py
~~~

--revision-macro 传不含反斜杠的命令名。--preamble 从原控制文件读取上下文定义，不负责展开输入链。外部校验只在已确认可信的本地项目上启用。--compile-check 优先运行 ChkTeX 静态冒烟检查；缺失时才尝试禁用 shell escape 的 pdflatex 或 latexmk。不要在未受信任的论文源码上启用它。通过 ChkTeX 不等于编译成功。项目需要实际编译时，另按项目指定的引擎、文献和交叉引用流程编译并读取最终日志。

| 结果 | 退出码 | 动作 |
|---|---:|---|
| [ERROR] / FAIL | 1 | 修复违规、核对原稿与行号、重新执行。不得绕过 |
| [WARN-Tier1] / REVIEW | 2 | 暂停交付。改写后重跑；若必须保留，逐处核对并记理由，再以 --accept-tier1 词元重新校验 |
| [INFO-Tier2] | 0* | 人工核查基线、证据、统计意义、边界 |
| [INFO-Tier3] | 0* | 检查能否平实化且不改变技术含义 |
| [INFO-Tier4] | 0* | 只检查同段堆叠，通常保留 |
| PASS | 0 | 复核实际 diff、未解析引用、格式与用户约定后交付 |

* 同时出现结构错误或未处理的一级告警时，退出码以更高优先级为准。--accept-tier1 在该次运行中接受这一词元的所有命中，报告仍保留原警告，不允许整表放行。未改变的外部引用可能只在 unresolved_existing 中列出，必须据项目主文件和文献库核实。脚本保护引用守恒，不能自动确认 BibTeX 数据库里原有键的真实性。

## 模板适配与实证口径

| 组 | TeX 论文 | Fig. 占比 | Sec. 占比 | 文献前 ~ | 数字加粗的实验表 |
|---|---:|---:|---:|---:|---:|
| IEEE 统计组 | 366 | 66.0% | 36.7% | 53.2% | 55.2% |
| CV 会议 | 244 | 47.5% | 52.8% | 66.8% | 67.5% |
| ML 三会 | 244 | 33.9% | 39.2% | 66.8% | 58.6% |

来源为 latex_conventions.json 的 families。缩写比例仅比较接单数显式 ref 的两种拼写。文献前 ~ 按命令计。加粗数字不是最优值的证明。其他 124 篇为 RSS、CoRL、IJCV。启用 booktabs 时保留已有 \toprule、\midrule、\bottomrule、\cmidrule，禁止据此给未加载包的项目加宏。

- IEEEtran / ieeeconf：保留期刊、会议、compsoc 等选项和原文的 \IEEEPARstart、\IEEEeqnarray 及图表前缀。
- IJRR：统计时与 IEEE 同组，实际按 sagej 或真实文档类和选项处理，保留 natbib、声明、资助及 SAGE 文献样式。不可改造成 IEEE 格式。
- CVPR / ICCV：先辨认 article 加样式包或独立文档类，保留 review、final、编号、匿名和补充材料开关。ECCV 常见 llncs，保留 runningheads、\titlerunning 等。保留 \eg、\ie、\etal 和标点联动，不擅自补双句点。
- ML：按实际年份宏包和作者习惯处理，保留 checklist、impact、ethics、复现声明与附录。NeurIPS 的 \citep 在三大 cite 宏中的比例为 11.6%（82 篇），ICML 为 33.8%（76 篇），ICLR 为 81.8%（86 篇）。这只是命令分布。正文引用与附录包装宏保持原样，尤其检查匿名版和终稿的条件分支。

## 静态检查边界

脚本不执行宏展开，无法完整判断 catcode、动态路径、所有自定义命令、跨文件环境、区间混合括号或复杂条件分支。改动纯注释也会保守报错。既有数学异写、路径实际存在性、参考文献相关性、数字含义、同名宏参数、单纯删除文字、换行与高亮是否精准仍需看 diff。目录模式对每个文件独立检查，正文和附录的新增悬空引用另做集合比对。不要通过删除校验项、修改基线或忽略返回码消除误报。
