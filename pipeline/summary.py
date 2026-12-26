"""Regenerate the release chart using only the published aggregate JSON files."""
from pathlib import Path
from html import escape
import json
BASE=Path(__file__).resolve().parents[1]/'analysis'
def load(name):return json.loads((BASE/name).read_text(encoding='utf8'))
def main():
    groups=load('metrics_summary.json')['groups']
    style=load('lexical_drift_report.json')['style']
    tex=load('latex_conventions.json')['venues']
    parts=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Writing in CV and robotics</title>
<style>
body{background:#f6f7f2;color:#152f3a;font:16px/1.55 system-ui,sans-serif;font-variant-numeric:tabular-nums;margin:auto;max-width:1000px;padding:4vw}h1{font-size:clamp(26px,4vw,40px);line-height:1.15}section{padding:22px;margin:25px 0;background:#fff;border-top:3px solid #126960;overflow:auto}small,a{color:#136760}table{border-collapse:collapse;width:100%;white-space:nowrap}td,th{border-bottom:1px solid #d5dedc;text-align:right;padding:8px}td:first-child,th:first-child{text-align:left}i{display:inline-block;vertical-align:middle;height:10px;background:#1b7469;margin:0 8px}i.alt{background:#a1562e}p{color:#485d63}h2{margin:0}
</style><small>FULL-TEXT STUDY　 /　 2019–2026</small><h1>How do 1,323 papers spend their words?</h1><p>15 venues · 978 TeX manuscripts · 325 HTML records · 20 PDF fallbacks</p>
<section><h2>Method and experiment sections</h2><p>Median words per nonempty section. The two columns use the same scale.</p><table><tr><th>Group</th><th>Method</th><th>Experiments</th><th>Sentence length</th></tr>''']
    for key in ['domain/Robotics','domain/CV','domain/ML-Vision-Embodied','venue_type/journal','venue_type/conference']:
        sec=groups[key]['sections']
        parts.append('<tr><td>'+key.split('/')[1]+'</td>'+''.join(f'<td><i class="{c}" style="width:{v/13:.1f}px"></i>{v:g}</td>' for t,c in [('M',''),('E','alt')] for v in [sec[t]['words']['median']])+f'<td>{sec["all"]["sentence"]["median"]:g}</td></tr>')
    parts.append('</table></section><section><h2>Citation macros in ML</h2><p>Shares of three literal commands in original source files. Preserve the actual preamble.</p><table><tr><th>Venue</th><th>Papers</th><th>cite</th><th>citep</th><th>citet</th></tr>')
    for v in ('NeurIPS','ICML','ICLR'):
        d=tex[v]
        parts.append(f'<tr><td>{v}</td><td>{d["n"]}</td>'+''.join(f'<td>{d["rates"][k]["pct"]:.1f}%</td>' for k in ('cite','citep','citet'))+'</tr>')
    parts.append('</table></section><section><h2>30 rising style candidates</h2><p>Ranked by smoothed log-odds Z. Rates are occurrences per million alphabetic tokens. DF measures papers containing the term. This is an observational comparison.</p><table><tr><th>Term</th><th>2019–22</th><th>2023–26</th><th>Early DF</th><th>Recent DF</th><th>Z</th></tr>')
    for r in style[:30]:
        t=r['all']
        parts.append('<tr><td>'+escape(r['term'])+'</td>'+''.join(f'<td>{t[k]:.2f}{unit}</td>' for k,unit in [('early_ppm',''),('late_ppm',''),('early_df_pct','%'),('late_df_pct','%'),('z','')])+'</tr>')
    parts.append('</table></section><a href="audit_report.md">Audit report</a> · <a href="../README.md">Overview</a></html>')
    (BASE/'summary.html').write_bytes('\n'.join(parts).encode())
if __name__=='__main__':main()
