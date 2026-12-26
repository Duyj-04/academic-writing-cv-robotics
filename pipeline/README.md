# Reproducing the public study

Run from the repository root. Use Python 3.11 without optimization. No dependency installation is needed for the skill checker, synthetic test suite, metadata checks, source-locator verification or aggregate chart. Use Python's -B switch to keep bytecode out of the release tree.

~~~sh
python -B pipeline/check_release.py
python -B pipeline/check_readings.py
python -B pipeline/summary.py
python -B skill/academic-writing-cv-robotics/scripts/test_latex_safety.py
~~~

The release scanner inspects the entire checkout other than Git internals. Run it in a clean checkout without local virtual environments. The first reading check verifies the index only. The source comparison below additionally hashes the original passages.

## 1 · Rebuild the frozen cohort

For one end-to-end run after installing dependencies, use `python -B pipeline/run.py --fetch` or `python -B pipeline/run.py --local-files ../authorized-snapshot`. It performs all four stages in sequence. Without options it only runs the offline release checks. Use a new ACW_HOME after changing inputs, source code or dependency versions. A subset download does not open the full-cohort gate.

The [manifest](../data/corpus_manifest.csv) is the sampling boundary. The historical selection used OpenAlex plus PMLR and ECVA records, normalized title matching and arXiv identifiers. Replaying the recorded cohort avoids silently substituting a different paper if discovery results change. No API credentials are needed. The original discovery queue, exclusions and raw downloads are not distributed.

The manifest contains one reversibly percent-escaped arXiv identifier to avoid a collision with a local privacy filter. In Python always apply urllib.parse.unquote to the arxiv_id column. The rebuild command does this for you. IDs, titles, DOI values when available, year, domain, venue, source format, endpoint, source hash, page count, section count, word count and citation snapshots are metadata. Empty citations mean unknown.

Create the environment **outside the checkout**. The dependency file installs the English spaCy model from its upstream release. Activate the virtual environment using your platform's usual command.

~~~sh
python -m venv ../acw-env
. ../acw-env/bin/activate
python -m pip install -r pipeline/requirements.txt
python -B pipeline/rebuild.py
python -B pipeline/rebuild.py --fetch --limit 1
~~~

On Windows PowerShell, activate with `..\acw-env\Scripts\Activate.ps1`. The default cache is a sibling directory with the repository name followed by -local. Set ACW_HOME to another dedicated **external** directory if needed. Use the same setting throughout a replay.

Only retrieve material you are entitled to use. Respect source licenses and [arXiv access guidance](https://info.arxiv.org/help/bulk_data.html). For a large replay prefer a permitted local mirror. Supply an external directory of exact response bytes named by the decoded IDs with no extension. Use one of the following commands.

~~~sh
python -B pipeline/rebuild.py --local-files ../authorized-snapshot
python -B pipeline/rebuild.py --fetch
~~~

The optional network mode uses one connection at a time, at least 3.2 seconds between requests and bounded retries. It resumes from cached successes. It fetches the historically selected format (TeX first in the original study, HTML or PDF on fallback). The bounded reader stores only text .tex/.bib members from source archives. HTML and PDF-derived text stay in the external cache. Never compile untrusted downloads.

The source SHA-256 covers the exact downloaded response. A newer preprint, changed HTML or repacked archive may fail the match even when the paper looks similar. Inspect outputs/analysis/phase1/missing.json under the external cache. Supply matching inputs if available. The full-cohort analysis refuses incomplete inputs. Matching source snapshots cannot be guaranteed from live endpoints.

## 2 · Recompute the writing measurements

~~~sh
python -B pipeline/analyze_corpus.py --fresh
~~~

Run only after the full cohort has been rebuilt. Use a new external cache for a clean run. For a stopped run with unchanged inputs, omit --fresh to reuse per-paper intermediates. The outputs go under the external cache's outputs/analysis directory. Published snapshots remain untouched. validate_phase2.py checks the published sample size, numerical relationships and original format-equivalence findings. Different dependency versions may change the outcome.

Alphabetic word counts exclude math, citation and reference placeholders. Syntax tagging retains placeholders. The drift denominator is alphabetic tokens after tokenization. Log odds use a pooled informative prior of mass 1,000. Group-level checks, paired terminology filters and adjusted document-rate tests are implemented in drift.py. The word lists are in lexical.py. TeX-specific statistics in conventions.py require the 978 original source records. The voice check contains historical model labels, not newly collected human ratings. The unpaired format tests do not isolate parser error.

## 3 · Reproduce sampling and verify the examples

~~~sh
python -B pipeline/select_sample.py
python -B pipeline/check_readings.py --sources
~~~

The sampler needs the full cohort and normalized prose from stage 2. To verify just the 120 readings without recomputing the full analysis, run `python -B pipeline/rebuild.py --fetch --readings` and then the source check. To check one downloaded reading, add `--one ARXIV_ID` to the source check.

The 138 pairs point to 161 spans because some comparisons combine several passages. The public index records original chapter, assigned file number, line, start/end offsets and digest. Offsets are zero-based Unicode character positions after universal newline normalization, with an exclusive end. The short quotes normalize whitespace for display. Reading judgments and constructed drafts are editorial annotations. Source matching verifies provenance, not the interpretations.

## 4 · Test the portable skill

Copy the entire directory containing [SKILL.md](../skill/academic-writing-cv-robotics/SKILL.md). For the release checks, run the no-dependency tests at the top of this guide. To request the optional ChkTeX or TeX tool smoke check, add --smoke to the test driver. Only run external tools on trusted input. Original full manuscripts are not needed to exercise the synthetic tests. The private manuscript checks and public synthetic checks are reported separately in the [audit](../analysis/audit_report.md).

The checker returns 0 for PASS, 1 for FAIL and 2 for REVIEW. The safety tests expect nonzero exits on deliberate corruptions. A passed suite does not imply that a particular paper builds.
