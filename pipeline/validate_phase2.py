"""Cross-check materialized outputs against paper-level counts."""
from measures import *
from conventions import FAMILIES
from scipy.stats import t as tdist
def audit():
    cases()
    rows=manifest()
    g=load(A/'metrics_summary.json');L=load(A/'lexical_drift_report.json');T=load(A/'latex_conventions.json')
    articles=list(csv.DictReader((E/'paper_metrics.csv').open(encoding='utf-8-sig')))
    assert [r['arxiv_id'] for r in rows]==[x['arxiv_id'] for x in articles]
    src=load(E/'tex_per_paper.json');expected={r['arxiv_id'] for r in rows if r['source_format']=='tex'}
    assert len(src)==len(expected)==978 and expected=={r['arxiv_id'] for r in src}
    for k,venues in FAMILIES.items():
        q=T['families'][k]
        raw=[x for x in src if x['venue'] in venues]
        assert len(raw)==q['n']
        assert all(r['family']==k for r in raw)
        for name,number in q['total'].items():assert sum(r['counts'].get(name,0) for r in raw)==number
        for name,rat in q['rates'].items():
            assert (rat['n']<=rat['denominator'] and pct(rat['n'],rat['denominator'])==rat['pct']), (k,name)
    for key,sub in slices(articles):
        group=g['groups'][key]
        assert group['n']==len(sub)
        for tag in [*S_NAMES,'all']:
            ss=group['sections'][tag]
            sample=[x for x in sub if x[tag+'_words']]
            assert ss['papers']==len(sample)
            assert ss['words']['median']==st.median(int(x[tag+'_words']) for x in sample)
            assert ss['share_pct']['median']==round(st.median(100*int(x[tag+'_words'])/int(x['all_words']) for x in sample),5)
            assert ss['voice']['active']==sum(int(x[tag+'_active']) for x in sample)
            assert ss['voice']['passive']==sum(int(x[tag+'_passive']) for x in sample)
            assert ss['citations']['keys']==sum(int(x[tag+'_keys']) for x in sample)
            assert ss['citations']['grouped']==sum(int(x[tag+'_grouped']) for x in sample)
        for tag,v in group['explicit'].items():assert v['n']==sum(int(r[tag])>0 for r in sub)
    docs=gzload(E/'document_lexicon.json.gz')
    assert len(docs)==len(rows) and all(d['id']==r['arxiv_id'] for r,d in zip(rows,docs))
    lex={}
    for dom in ['all',*MATRIX]:
        for early in [True,False]:
            part=[d for r,d in zip(rows,docs) if (dom=='all' or r['domain']==dom) and (int(r['year'])<=2022)==early]
            totals=Counter();df=Counter()
            for d in part:
                totals.update(d['counts']);df.update(d['counts'].keys())
            lex[dom,early]=(totals,df,sum(d['units']['words'] for d in part),len(part))
    for r in L['style']+L['technical']+L['base_verbs']+L['base_links']:
        k=r['kind']+'|'+r['term']
        for dom in ['all',*MATRIX]:
            x,dx,u,na=lex[dom,True];y,dy,v,nb=lex[dom,False]
            m=r[dom]
            assert [x[k],y[k],dx[k],dy[k]]==[m[z] for z in ('early_count','late_count','early_docs','late_docs')]
            assert math.isclose(m['late_df_pct'],100*dy[k]/nb)
            prior=1000*(x[k]+y[k]+.5)/(u+v+1)
            odds=(y[k]+prior)*(u+1000-prior-x[k])/((x[k]+prior)*(v+1000-prior-y[k]))
            zz=math.log(odds)/math.sqrt(1/(x[k]+prior)+1/(y[k]+prior))
            assert abs(zz-m['z'])<1e-7
    assert all(x['all']['z']>=y['all']['z'] for x,y in zip(L['style'],L['style'][1:]))
    assert all(all(x[k]['early_df_pct']<x[k]['late_df_pct'] and x[k]['late_df_pct']>=3 and x[k]['early_ppm']<x[k]['late_ppm'] for k in MATRIX) for x in L['style'])
    checks=g['format_checks']
    assert sum(v['p'] is not None for v in checks['within'])==162
    assert min(x['bh_q'] for x in checks['within']+checks['pooled']+checks['coverage'] if x['bh_q'] is not None)>.05
    assert {x['metric'] for x in checks['pooled'] if x['tost_bh_q']>=.05}=={'M_words','L_words','C_words'}
    targets=[A/n for n in ['metrics_summary.json','lexical_drift_report.json','latex_conventions.json']]+[E/n for n in ['report.md','review.html','paper_metrics.csv','document_lexicon.json.gz','tex_per_paper.json','style_drift.csv','technical_drift.csv','voice_check.csv']]
    for f in targets:assert f.stat().st_size>0
    out=dict(passed=True,papers=len(articles),tex_papers=len(src),strata=len(g['groups']),style=len(L['style']),technical=len(L['technical']),files={p.name:sha(p.read_bytes()) for p in targets})
    save(E/'validation.json',out)
    print({k:v for k,v in out.items() if k!='files'})
if __name__=='__main__':audit()
