---
name: academic-writing-cv-robotics
description: "Draft, restructure, critique or edit English robotics, computer vision and ML vision or embodied AI papers. Use for paper sections, equations, reviewer revisions, citation-preserving direct .tex or local Overleaf edits, and traceable academic style checks. 适用于机器人、计算机视觉、具身智能英文学术写作与 LaTeX 源码润色、降重和修稿。"
---

# English research writing

Use the user's requested language for discussion. Write manuscript text in English unless instructed otherwise. Preserve the project's review and approval steps. If the user asks for advice only, leave files unchanged.

## Route the task

- Draft, outline, or reorganize prose with **A**. For a structural rewrite touching TeX, also execute **B**.
- For edits to a TeX file, project directory, Overleaf export, or pasted source, always use **B**. Work locally. Do not publish or synchronize a remote project without authorization.
- For critique only, apply the relevant reviewer questions and give the smallest evidence-backed corrections.

## A · Draft or restructure

1. **Show the skeleton before prose.** State target venue, domain, venue type and relevant median [Q1, Q3] from [profiles](references/venue_profiles.md). Give a notation table with symbol, meaning, shape, frame, units and first use. Map each figure or table to a question and the claim it supports. Give exactly one topic sentence for each planned paragraph. Mark unknowns. Omit irrelevant fields with a reason. Continue unless the project requires approval.
2. **Write section by section.** Use the [section playbooks](references/section_playbooks.md) and [notation and captions](references/notation_and_captions.md). Introduce the reason for each construction before its equation. Bind each claim to a derivation, result, comparison or explicit assumption in the same sentence or the adjacent one. Keep experimental conditions, negative results and uncertainty visible.
3. **Audit.** Use [reviewer checks](references/reviewer_audit_checklist.md) and the [four tiers](references/anti_ai_style_guide.md). Preserve natural sentence variation. Report unresolved evidence gaps separately.

## B · Edit TeX directly

1. Read the complete target files, controlling preamble, input chain, custom commands and project instructions. Follow the [editing protocol](references/latex_editing_protocol.md). Copy untouched originals to a separate snapshot before editing. Preserve user changes.
2. Default to clean in-place edits for authorized file changes. For revision tracking, wrap only changed prose with the author's existing markup. For pasted text prepare two temporary files and return the checked source.
3. You must run scripts/check_latex_safety.py after every .tex edit using this skill directory as the working directory, or its absolute script path.

~~~text
python -X utf8 scripts/check_latex_safety.py BEFORE AFTER --mode clean
python -X utf8 scripts/check_latex_safety.py BEFORE AFTER --mode revision
~~~

4. Resolve errors and review every Tier 1 occurrence. Deliver changes only after a final PASS with exit 0. Inspect Tier 2–4 findings and the actual diff, then run required project checks. Summarize changes, assumptions, checks performed and remaining risks. If blocked, preserve the original and state the exact failure.

## Non-negotiable limits

Never invent evidence, references, author intent, experiments or venue rules. Never change a protected key, citation command, path, formula, index, sign, number or evidence scope silently. Flag inconsistent notation and contradictory results. Do not turn statistical drift into authorship detection or a blanket ban. For an annotated example, open only the relevant P number in the [exemplar bank](references/exemplar_bank.md). Learn the rhetorical move and write original prose from the user's evidence.

## Evidence lookup only

For an audit, query the relevant entry in [metrics](references/evidence/metrics_summary.json), [drift](references/evidence/lexical_drift_report.json), [TeX counts](references/evidence/latex_conventions.json) or [source locators](references/evidence/provenance.json). Reserve references/evidence/ exclusively for human audit and provenance checks. During ordinary writing or LaTeX editing, never bulk-load these files. 常规写作和 LaTeX 改稿时禁止全量加载 references/evidence/，该目录仅供人工审计与溯源核验。 An experimental table alone cannot establish the method, mechanism, or training protocol.
