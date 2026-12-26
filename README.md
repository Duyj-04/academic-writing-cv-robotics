# Academic Writing for CV & Robotics

> I've completely solved CV & Robotics paper writing.<br>
> A new era—the zero-AI-slop era—is coming.<br>
> And I've already open-sourced it.

Draft and revise papers in computer vision, robotics and embodied ML with an evidence-based writing skill and a local LaTeX checker. Works with Codex, Claude Code and other agents that support Skills.

[简体中文](README_CN.md) · [Quick start](#quick-start) · [138 writing examples](skill/academic-writing-cv-robotics/references/exemplar_bank.md) · [Study report](analysis/audit_report.md) · [Reproduce](pipeline/README.md)

## See the difference

The drafts below were written for comparison. The **After** lines are sentences from the cited papers.

### How slow is too slow?

**Before:** Our approach still needs substantial optimization to be practical.

**After:** “Also, currently iNeRF takes around 20 seconds to run 100 optimization steps, which prevents it from being practical for real-time use.”

[**iNeRF** · IROS 2021 · Limitations and Future Work](https://arxiv.org/abs/2012.05877) ties a runtime to a workload and explains why it matters. If your notes lack a timing measurement, the skill flags the gap.

### Which assumption can you drop?

**Before:** Existing methods have many limitations, so we propose a better solution.

**After:** “In our approach a full explicit 3D reconstruction is not required.”

[**Contact-GraspNet** · ICRA 2021 · Related Work](https://arxiv.org/abs/2103.14127) first weighs single-view ambiguity against the cost of collecting more views. One sentence then names the precise requirement the authors remove.

## Catch a broken citation before it lands

The skill instructs your agent to compare the original and revised source after every TeX edit. Run `python pipeline/demo.py` from the repository root to see this compact view of its JSON output.

~~~text
- We follow prior work~\citep{smith2024}.
+ We delve into prior work~\cite{smith2024}.
[ERROR] revised.tex:1 CITATION lost ('citep', (), 'smith2024')
[ERROR] revised.tex:1 CITATION added ('cite', (), 'smith2024')
[WARN-Tier1] revised.tex:1 STYLE delve
FAIL (checker exit 1)
~~~

Changing the citation command fails the check even when the key stays the same. The word *delve* triggers a separate editorial review.

## Quick start

Copy the whole skill directory from the repository root. Installation takes about 30 seconds.

~~~sh
mkdir -p ~/.agents/skills && cp -Ri skill/academic-writing-cv-robotics ~/.agents/skills/
~~~

For [Codex](https://developers.openai.com/codex/skills/), use `~/.agents/skills/`, the paper project's `.agents/skills/`, or `~/.codex/skills/` on installations that read it. For [Claude Code](https://code.claude.com/docs/en/skills), use `~/.claude/skills/` or the project's `.claude/skills/`.

**Try it:** “Use academic-writing-cv-robotics to revise my Related Work section. Group methods by the assumptions they share. Keep every citation key and macro, then show me the diff and safety report.”

The checker runs offline on **Python 3.6+** with the standard library. Use a maintained Python release. The test runner needs 3.7+.

~~~sh
cd skill/academic-writing-cv-robotics
python scripts/check_latex_safety.py original.tex revised.tex --mode clean
python scripts/check_latex_safety.py original.tex revised.tex --mode revision
python scripts/test_latex_safety.py
~~~

Choose `clean` for ordinary edits or `revision` for the author's existing highlight macros. Exit **0 PASS** means inspect the diff, **1 FAIL** means fix a structural or tool error, and **2 REVIEW** means review flagged wording.

**48/48 test cases flagged** across eight template families. [Test details](analysis/audit_report.md)

| IEEEtran | sagej | CVPR | ICCV | ECCV | NeurIPS | ICML | ICLR |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 |

## What 1,323 papers taught us

We analyzed full papers from **15 venues** (T-RO, IJRR, RA-L, ICRA, IROS, RSS, CoRL, TPAMI, IJCV, CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR), including **978 TeX manuscripts**, and closely read key sections of **120 papers**. The [venue profiles](skill/academic-writing-cv-robotics/references/venue_profiles.md) turn those measurements into writing budgets.

| Domain | Papers | Main text | Methods | Experiments | Words per sentence |
|---|---:|---:|---:|---:|---:|
| Robotics | 516 | 4,371 | 1,656.5 | 1,287.5 | 19 |
| Computer vision | 505 | 4,324 | 1,526 | 1,402 | 18 |
| Vision and embodied ML | 302 | 3,980.5 | 1,365 | 1,206 | 19 |

Word counts are medians. Sentence lengths vary within paragraphs, with a median coefficient of variation of **0.34**. Keep the short finding and the longer sentence that explains when it holds.

### Which words are worth another look?

![Early and recent word frequencies per million tokens for underscore, intricate, pivotal and delve](assets/lexical_drift.svg)

The [four-tier guide](skill/academic-writing-cv-robotics/references/anti_ai_style_guide.md) flags *underscore* for review, asks for evidence behind *significant*, suggests plainer alternatives to *utilize* and leaves *demonstrate* and *introduce* alone unless repetition builds up.

### Read the preamble first

![NeurIPS uses cite for 87.1% of the three citation commands, while ICLR uses citep for 81.8%](assets/citation_macros.svg)

Even within ML, the most common command changes with the venue. The [editing protocol](skill/academic-writing-cv-robotics/references/latex_editing_protocol.md) preserves the author's choice.

## Honest boundaries

- Word frequencies describe publication periods. They cannot identify who used AI.
- Writing budgets depend on the sample and source format. Follow the venue's current rules.
- Static checks catch common breakage. Review the claims, inspect the diff and compile the paper.

[MIT license](LICENSE) for original code and documentation. The [manifest](data/corpus_manifest.csv) contains metadata only. Short attributed quotations appear alongside commentary. Full papers, source archives and PDFs stay outside this repository.
