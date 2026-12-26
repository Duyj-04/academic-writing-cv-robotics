# 机器人与计算机视觉英文学术写作 Skill

> 我已经彻底解决了机器人与 CV 顶会论文写作。<br>
> 一个无 AI 味的新时代即将到来。<br>
> 而且我已经开源了。

面向计算机视觉、机器人和具身智能研究者，这套写作 Skill 从真实论文中提炼写法，帮你组织论证，并用本地检查器找出润色时误改的 LaTeX 命令。可在 Codex、Claude Code 和其他支持 Skills 的智能体中使用。

[English](README.md) · [快速上手](#快速上手) · [138 组改写对照](skill/academic-writing-cv-robotics/references/exemplar_bank.md) · [研究报告](analysis/audit_report.md) · [复现指南](pipeline/README.md)

## 两个例子，看懂它怎么改

下面的初稿是为对比而写的，**改后**引自论文原文。

### 说方法不够快，究竟慢在哪里？

**初稿**　Our approach still needs substantial optimization to be practical.

**改后**　“Also, currently iNeRF takes around 20 seconds to run 100 optimization steps, which prevents it from being practical for real-time use.”

[**iNeRF**，IROS 2021，局限与未来工作](https://arxiv.org/abs/2012.05877) 把“还需优化”说得很具体。100 步优化要花约 20 秒，读者自己就能判断能否实时运行。如果你的实验还没测耗时，Skill 会标出缺口，等你补上实测值。

### 写相关工作，怎样自然地引出自己的方法？

**初稿**　Existing methods have many limitations, so we propose a better solution.

**改后**　“In our approach a full explicit 3D reconstruction is not required.”

[**Contact-GraspNet**，ICRA 2021，相关工作](https://arxiv.org/abs/2103.14127) 先讲单视角重建的歧义和多视角采集的代价，接着用一句话点明自己的方法省去了哪一步。读者看得见区别，也就不需要作者笼统地说“我们更好”。

## 引用键没变，引用命令却被改了

Skill 要求智能体每次修改 TeX 后都运行检查器，对照原稿和修订稿。在仓库根目录运行 `python pipeline/demo.py`，可以看到下面这段由真实 JSON 报告提取的终端输出。

~~~text
- We follow prior work~\citep{smith2024}.
+ We delve into prior work~\cite{smith2024}.
[ERROR] revised.tex:1 CITATION lost ('citep', (), 'smith2024')
[ERROR] revised.tex:1 CITATION added ('cite', (), 'smith2024')
[WARN-Tier1] revised.tex:1 STYLE delve
FAIL (checker exit 1)
~~~

引用键没变，命令从 `\citep` 换成 `\cite`，检查就会失败。新增的 *delve* 则单独提示复核，方便你判断这个词是否必要。

## 快速上手

从仓库根目录执行下面一行命令，约 30 秒就能装好。

~~~sh
mkdir -p ~/.agents/skills && cp -Ri skill/academic-writing-cv-robotics ~/.agents/skills/
~~~

[Codex](https://developers.openai.com/codex/skills/) 可使用 `~/.agents/skills/`，也可以只装到论文项目的 `.agents/skills/`。如果你的客户端读取 `~/.codex/skills/`，就把命令里的目标路径换成它。[Claude Code](https://code.claude.com/docs/en/skills) 对应的路径是 `~/.claude/skills/` 或项目内的 `.claude/skills/`。选一处安装即可。

**可以直接这样用**　“请用 academic-writing-cv-robotics 改写我的 Related Work，按共同假设归类已有方法。保留每个引用键和引用宏，最后给我看修改差异和安全检查结果。”

检查器只用 Python 标准库，**Python 3.6 及以上**即可离线运行。建议使用仍在维护的版本。运行自测需要 Python 3.7 及以上。

~~~sh
cd skill/academic-writing-cv-robotics
python scripts/check_latex_safety.py original.tex revised.tex --mode clean
python scripts/check_latex_safety.py original.tex revised.tex --mode revision
python scripts/test_latex_safety.py
~~~

普通润色选 `clean`，需要用作者已有的高亮宏标出改动时选 `revision`。看到 **0 PASS** 就可以审阅改动，**1 FAIL** 表示结构或工具报错，**2 REVIEW** 表示有措辞需要复核。

八套模板各注入六类问题，**48 次全部拦截**。[查看测试详情](analysis/audit_report.md)

| IEEEtran | sagej | CVPR | ICCV | ECCV | NeurIPS | ICML | ICLR |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 |

## 从 1,323 篇论文里看到了什么？

我们分析了 **15 个顶会和顶刊**（T-RO、IJRR、RA-L、ICRA、IROS、RSS、CoRL、TPAMI、IJCV、CVPR、ICCV、ECCV、NeurIPS、ICML、ICLR）的英文全文，其中 **978 篇**有原始 TeX，并选出 **120 篇**精读关键段落。[各刊会写作参考](skill/academic-writing-cv-robotics/references/venue_profiles.md)列出了不同章节的篇幅分布。

| 方向 | 篇数 | 正文词数 | 方法词数 | 实验词数 | 每句词数 |
|---|---:|---:|---:|---:|---:|
| 机器人 | 516 | 4,371 | 1,656.5 | 1,287.5 | 19 |
| 计算机视觉 | 505 | 4,324 | 1,526 | 1,402 | 18 |
| 视觉与具身机器学习 | 302 | 3,980.5 | 1,365 | 1,206 | 19 |

表中词数均为中位数。三个方向的句长中位数只差一个词，段落内部却有明显的长短变化，句长变异系数中位数约为 **0.34**。结论可以短，解释它在什么条件下成立的那句话可以长一些。

### 有些词越来越常见，值得多看一眼

![四个词在两个时期的每百万词出现次数，分别为 underscore、intricate、pivotal 和 delve](assets/lexical_drift.svg)

[四级文体提示](skill/academic-writing-cv-robotics/references/anti_ai_style_guide.md)会提醒你复核 *underscore*，检查 *significant* 有没有证据支撑，考虑把 *utilize* 换成更直接的词。像 *demonstrate* 和 *introduce* 这样的常用词，只有在同段反复堆叠时才会提醒。

### 改 LaTeX 之前，先读导言区

![三类常用引用宏中，NeurIPS 样本的 cite 占 87.1%，ICLR 样本的 citep 占 81.8%](assets/citation_macros.svg)

即使同为机器学习顶会，最常用的引用命令也不同。[源码修改协议](skill/academic-writing-cv-robotics/references/latex_editing_protocol.md)要求优先沿用作者的写法。

## 使用边界

- 词频能反映不同时期的写作差异，不能判断某位作者是否用过 AI。
- 篇幅参考受样本和稿件格式影响，投稿时以目标刊会的最新要求为准。
- 静态检查能发现常见误改，技术结论仍需人工核对，论文也要实际编译。

原创代码与文档采用 [MIT 许可](LICENSE)。[论文清单](data/corpus_manifest.csv)只含元数据，案例库保留带出处和点评的短引。仓库不分发论文全文、源码包或 PDF。
