"""Offline entry point. Python 3.11. See README.md."""
from measures import *
from voice_check import check
from comparability import test
import argparse,subprocess
def stage(name):
    subprocess.run([sys.executable,'-X','utf8',str(HERE/name)],check=True)
def main():
    assert __debug__
    opts=argparse.ArgumentParser()
    opts.add_argument('--summarize',action='store_true',help='rebuild statistics from existing per-paper measures and syntax caches')
    opts.add_argument('--fresh',action='store_true',help='Require an empty phase 2 cache')
    args=opts.parse_args()
    manifest();cases()
    if args.fresh and any((W/k).exists() for k in ['prose','syntax','lex']):
        raise SystemExit('Use a new ACW_HOME directory for a fresh rebuild')
    if not args.summarize:
        for script in ('prose.py','mechanics.py','measures.py','lexical.py','drift.py','conventions.py'):stage(script)
    rows=gzload(E/'paper_metrics.json.gz')
    assert [r['arxiv_id'] for r in rows]==[r['arxiv_id'] for r in manifest()]
    g={k:summary(v) for k,v in slices(rows)}
    fmt=test(rows);save(E/'format.json',fmt)
    sensitivity={}
    for name,papers in slices(rows):
        if name=='all' or name.startswith(('domain/','era/','venue_type/')):
            sensitivity[name]=summary([x for x in papers if x['source_format']!='pdf'])
    assert len(rows)==g['all']['n']==1323
    z=load(A/'lexical_drift_report.json')
    assert not ({x['term'] for x in z['technical']}&{x['term'] for x in z['style']})
    assert all(x['rise_in_all'] and x['df_rise_all'] and x['df_ok'] and x['all']['doc_bh_q']<.05 for x in z['style'])
    assert load(A/'latex_conventions.json')['all']['n']==978
    info=dict(scope='Phase 1 accepted records, re-normalized with MATHVAR, CITE, XREF. Word counts exclude proxies. Section shares are medians per document conditional on nonempty sections. Pooled statistics are separate. Strict explicit flags plus phase 1 broad aliases. CV of sentence lengths within >=3-sentence paragraphs. Captions and paragraphs exclude PDF.',labels=S_NAMES,inputs=load(A/'phase1/gate.json')['hashes'],groups=g,no_pdf=sensitivity,format_checks=fmt,voice_check=check(),hedge_regex=HEDGE,strong_regex=STRONG)
    save(A/'metrics_summary.json',info)
    print('summary',g['all']['n'],g['all']['sections']['all']['total_words'])
    for name in ['present_phase2.py','viewer_phase2.py','validate_phase2.py']:stage(name)
if __name__=='__main__':main()
