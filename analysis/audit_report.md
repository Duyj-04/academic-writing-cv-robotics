# Evidence and release audit

The [metadata manifest](../data/corpus_manifest.csv) fixes the cohort. Historical study results and tests on the redistributable edition have different inputs. The public edition contains no raw papers, extracted section bodies or original test manuscripts.

## 1 · Cohort

The original queue contained 1,579 records. Acquisition and structure/topic checks retained 1,438 (91.07%). A further 115 were excluded. Final retention was 1,323/1,579 (83.79%). This includes topic filtering, so it is not a standalone parser success rate. All 1,323 retained records passed the original offline replay. The corpus comprises 978 TeX, 325 HTML and 20 PDF inputs. Citation counts are missing for 150 papers.

| Venue | 2019–22 | 2023–26 | Total | TeX |
|---|---:|---:|---:|---:|
| T-RO |34|45|79|58|
| IJRR |22|32|54|41|
| RA-L |40|54|94|71|
| ICRA |40|54|94|71|
| IROS |38|47|85|59|
| RSS |25|30|55|30|
| CoRL |25|30|55|41|
| TPAMI |39|49|88|66|
| IJCV |32|41|73|53|
| CVPR |61|78|139|103|
| ICCV |50|60|110|76|
| ECCV |43|52|95|65|
| NeurIPS |45|51|96|82|
| ICML |44|58|102|76|
| ICLR |45|59|104|86|
| **All** |**583**|**740**|**1,323**|**978**|

Three disjoint 25-paper checks were drawn from the first 200 records. Rounds one and two failed the gates. After parser changes, the third matched 192/192 abstract and top-level section starts and 24/25 body cutoffs. One PDF included acknowledgments. These are model-annotated checks of document boundaries. They do not establish accuracy for semantic section labels.

## 2 · Writing and markup

| Group | Median method words | Median experiment words | Limitations headings | Active voice* | Group citations in related work |
|---|---:|---:|---:|---:|---:|
| Robotics |1,656.5|1,287.5|25.8%|77.3%|34.0%|
| CV |1,526|1,402|17.0%|80.9%|32.7%|
| ML-Vision-Embodied |1,365|1,206|14.2%|84.8%|34.6%|
| Journal |2,237|1,907|21.1%|76.9%|28.7%|
| Conference |1,374|1,192|19.3%|82.4%|36.1%|

*Active voice uses classified main clauses. The classifier covered 79.0% of analysis sentences. Word counts condition on nonempty sections. Within-paragraph variation requires three sentences. PDF-derived paragraph and caption measurements are excluded. Of 162 eligible within-venue comparisons, none showed a difference after BH correction. Eight of 11 pooled comparisons supported the chosen equivalence margins. Method, limitations/discussion and conclusion lengths remain uncertain because these are unpaired samples. See [metrics](metrics_summary.json).

The [drift screen](lexical_drift_report.json) uses smoothed log odds, document-level Welch tests, BH correction and venue-by-format adjustment. Style candidates must rise in relative frequency and document frequency in all three domains, reach at least 3% recent document coverage in each, and have no one recent paper account for more than 15% of recent occurrences. The 154 candidates have editorial tiers 14 / 40 / 14 / 86. A separate 130 topic features are excluded. A time trend cannot establish authorship or the use of AI. See the [ranked editorial list](../skill/academic-writing-cv-robotics/references/anti_ai_style_guide.md).

The [TeX counts](latex_conventions.json) use only TeX manuscripts. Venue families are analytical groups. The 366-paper IEEE grouping includes IJRR by study design, even for sagej documents. CV conferences and ML conferences each have 244 source papers. RSS, CoRL and IJCV account for 124 more. Use the actual preamble before editing. Citation commands and rendered citation styles differ.

### Reading the charts

The four lexical ratios use unrounded occurrences per million alphabetic tokens. For *pivotal*, 95 recent occurrences and 8 early occurrences give a rate ratio of 9.64576. Dividing the two rounded rates (25.87 and 2.68) instead yields about 9.7×. The chart uses 9.65×. A small early count magnifies the ratio.

Citation percentages use the number of occurrences of the three listed commands, not the number of papers. The sample sizes are 82 NeurIPS, 76 ICML and 86 ICLR manuscripts. Regenerate the two self-contained vector graphics with `python -B pipeline/readme_charts.py`. After cloning, open `analysis/summary.html` locally for the extended table.

## 3 · Close readings and public evidence

Five journals contributed six early and two recent papers each. Ten conferences contributed five early and three recent papers each. Of the 80 early papers, 70 had citation snapshots. All 40 recent selections contained an explicit target heading. Sampling favored usable TeX and informative rhetorical structures.

The public [provenance index](../skill/academic-writing-cv-robotics/references/evidence/provenance.json) covers 120 paper-level pairs and 18 thematic ones. The latter include five citation pivots, four figures, four tables and five ML diagnostics. The 138 comparisons reference 161 source spans. The private study additionally annotated 21 abstract-move instances. The earlier public export left 128 entries with locators alone and only 10 with readable quotations. The [bank](../skill/academic-writing-cv-robotics/references/exemplar_bank.md) now pairs each constructed Before with one complete attributed After, 138 distinct sentences in total. Each quotation is 8–24 whitespace-delimited words, counting embedded TeX tokens. The 18 thematic entries each display a single sentence from the indexed evidence. Commentary can discuss adjacent passages. Each entry has a SHA-256 for the whitespace-normalized sentence and separate fingerprints for the original spans. No long paragraphs, full sections or source manuscripts are redistributed. See [verification instructions](../pipeline/README.md).

## 4 · Safety tests

The standalone checker uses [regular-expression match indexing](https://docs.python.org/3/library/re.html#re.Match.__getitem__), introduced in Python 3.6. On Windows the checker passed all 109 default cases under CPython 3.6.8, with a separate 3.11 test runner. CPython 3.5.4 failed on match indexing. The runner itself uses [capture_output](https://docs.python.org/3/library/subprocess.html#subprocess.run) from Python 3.7. Use a maintained interpreter for daily work. The research pipeline has its own pinned environment.

The [terminal demo](../pipeline/demo.py) generates synthetic inputs in a temporary directory. It reads the real JSON findings and prints the level, revised file, line, code and citation change or word. Its own exit code is zero when the expected rejection is reproduced. The checker returns 1 for this combined example and 2 for the word alone.

The original study used 110 integration cases including one optional ChkTeX smoke check, plus 24 full-file checks across eight families. All passed in the configured environment. The external smoke check initially failed without access to local TeX configuration. No full-paper compilation claim is made.

The public suite replaces manuscript text and keys with synthetic fixtures. The default 109 cases include 48 fault injections. Every family tests deleted citations, changed citation macros, raw underscores, unclosed environments, Tier 1 additions and equation-target changes. Structural failures return 1 and Tier 1 review returns 2. Reproduce the tests with the [bundled driver](../skill/academic-writing-cv-robotics/scripts/test_latex_safety.py). Inspect the actual diff, resolve pre-existing references and build trusted documents separately.

This public release preserves the frozen sample and analysis, not the historical discovery queue, unsuccessful downloads or private reviewer working files. No remote posting or paper redistribution is needed for the safety tests.
