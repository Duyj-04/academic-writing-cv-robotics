from prose import *
import numpy as np
import statistics as st
from itertools import chain
from pathlib import Path
S_NAMES=dict(A='Abstract',I='Introduction',R='Related Work',M='Method/Formulation',E='Experiments',L='Limitations/Discussion',C='Conclusion')
def ratio(n,d):return round(n/d,7) if d else None
def pct(n,d):return round(n/d*100,4) if d else None
def describe(lst):
    x=[i for i in lst if i is not None and np.isfinite(i)]
    if not x:return dict(n=0,median=None,q1=None,q3=None,iqr=None,mean=None)
    q1,m,q3=np.quantile(x,[.25,.5,.75])
    return dict(n=len(x),median=round(float(m),5),q1=round(float(q1),5),q3=round(float(q3),5),iqr=round(float(q3-q1),5),mean=round(float(np.mean(x)),5))
def slices(rows):
    yield 'all',rows
    for dim in ('domain','venue_type','era','venue','source_format'):
        for val in sorted(set(r[dim] for r in rows)):yield dim+'/'+val,[r for r in rows if r[dim]==val]
def contribution(ps):
    s=' '.join(ps)
    cue=r'\b(?:our (?:main |key |major |primary )?contributions?|(?:main |key |primary |major )?contributions? (?:of|are|can|include|is|lie)|we (?:make|offer|contribute|summarize) (?:the |our |several )?(?:following|main|key|three|two|four|five)|our work (?:makes|contributes)|we make \w+ contributions?)\b'
    m=list(re.finditer(cue,s,re.I))
    m=[x for x in m if x.start()>=len(s)*.35]
    if not m:return 'unresolved',None
    tail=s[m[0].start():]
    n=len(re.findall(r'\bITEM\b',tail))
    if n>=2:return 'list',n
    ns=re.findall(r'(?:\((?:[1-9]|i{1,3}|iv|v)\)|\b(?:first(?:ly)?|second(?:ly)?|third(?:ly)?|fourth(?:ly)?|finally)\b)',tail,re.I)
    return 'prose',len(ns) if 2<=len(ns)<=8 else None
HEDGE=r'\b(?:may|might|could|suggest(?:s|ed|ing)?|appear(?:s|ed)?|likely|possibly|potentially|typically|approximately|mitigat(?:e|es|ed|ing)|under mild assumptions|to some extent|in part)\b'
STRONG=r'\b(?:significantly|dramatically|substantially|remarkabl[ey]|remarkably|dramatic|prove(?:s|d|n)?|undoubtedly|clearly|unprecedented|superior|exceptional|outstanding|obviously)\b'
def signals(d):
    hs=[(h['heading'],h['at']) for h in d['headings']]
    checks={'limitations':r'\blimitations?\b','failure_cases':r'\bfailure[\s-]+cases?\b','problem_formulation':r'\bproblem[\s-]+formulation\b',**{k:v for k,v in SIGNALS.items() if k not in ('limitations','failure_cases','problem_formulation')}}
    result={k:[at for h,at in hs if re.search(rx,normalize(h),re.I)] for k,rx in checks.items()}
    result['limitations_or_failure']=sorted(set(result['limitations']+result['failure_cases']))
    for k in ('failure_cases','problem_formulation'):result[k+'_broad']=[x['at'] for x in d['signals'][k]['positions']]
    return result
def measure(r):
    a=r['arxiv_id'];z=gzload(disk('prose',a));sy=gzload(disk('syntax',a))['sentences']
    d=load(P/'records'/(a+'.json'))
    by=defaultdict(list);par=defaultdict(list);counts=defaultdict(Counter);cites=defaultdict(list)
    for i,b in enumerate(z['sections']):
        tag=b['tag'];par[tag].extend(b['paragraphs']);cites[tag].extend(b['cites'])
    for item in sy:
        tag=z['sections'][item['block']]['tag'];by[tag].append(item)
    out={}
    for k in [*S_NAMES,'all']:
        ps=par[k] if k!='all' else list(chain.from_iterable(par.values()))
        if not ps:continue
        text=' '.join(ps)
        items=by[k] if k!='all' else sy
        cs=cites[k] if k!='all' else list(chain.from_iterable(cites.values()))
        plist=[len(tokens(p)) for p in ps if tokens(p)]
        sizes=[s['n'] for s in items if s['n']>=3]
        vv=Counter(s['voice'] for s in items if s['n']>=3)
        variation=defaultdict(list)
        for s in items:
            if s['n']>=3:variation[s['block'],s['para']].append(s['n'])
        cv=[st.pstdev(ns)/st.mean(ns) for ns in variation.values() if len(ns)>=3] if r['source_format']!='pdf' else []
        wc=sum(plist)
        if not wc:continue
        co={key:len(re.findall(rx,text,re.I)) for key,rx in [('we',r'\bwe\b'),('our',r'\bour\b'),('hedging',HEDGE),('strong',STRONG)]}
        out[k]=dict(words=wc,n_sentence=len(sizes),sentence_median=st.median(sizes) if sizes else None,sizes=sizes,
                    para_lens=plist if r['source_format']!='pdf' else [],burstiness=cv,active=vv['active'],passive=vv['passive'],other=vv['other'],
                    cites=len(cs),keys=sum(cs),grouped=sum(x>=2 for x in cs),cites100=100*len(cs)/wc,keys100=100*sum(cs)/wc,
                    **co,math=text.count('MATHVAR'),bad_length=sum(1 for it in items if it.get('skipped')))
    assert 'all' in out and out['all']['words']==sum(b['words'] for k,b in out.items() if k!='all')
    form,n=contribution(par['I']) if r['source_format']!='pdf' else ('unresolved',None)
    return {**{k:r[k] for k in ['arxiv_id','domain','venue_type','venue','year','era','source_format']},'sections':out,'captions':z['captions'],'signals':signals(d),'contribution':form,'items':n}
def summary(rr):
    n=len(rr);sections={}
    for tag in [*S_NAMES,'all']:
        pairs=[(r['sections'][tag],r['sections']['all']['words']) for r in rr if tag in r['sections']]
        vals=[x for x,tot in pairs]
        def total(k):return sum(x[k] for x in vals)
        def merged(k):return list(chain.from_iterable(x[k] for x in vals))
        true=sum(x['words'] for x in vals);sents=total('n_sentence');ac=total('active');pa=total('passive');grp=total('grouped');cite=total('cites')
        sections[tag]=dict(papers=len(vals),coverage_pct=pct(len(vals),n),words=describe(x['words'] for x in vals),
            share_pct=describe(100*x['words']/tot for x,tot in pairs),pooled_share_pct=pct(true,sum(r['sections']['all']['words'] for r in rr)),
            sentence=describe(merged('sizes')),paper_sentence_median=describe(x['sentence_median'] for x in vals),paragraph=describe(merged('para_lens')),paragraph_length_cv=describe(merged('burstiness')),
            voice=dict(active=ac,passive=pa,unclassified=total('other'),active_pct=pct(ac,ac+pa),passive_pct=pct(pa,ac+pa),coverage_pct=pct(ac+pa,sents),active_of_all_pct=pct(ac,sents)),
            per1000={k:ratio(1000*total(k),true) for k in ['we','our','hedging','strong']},
            citations=dict(clusters=cite,keys=total('keys'),grouped=grp,single=cite-grp,grouped_pct=pct(grp,cite),events_per100=ratio(100*cite,true),keys_per100=ratio(100*total('keys'),true),per_paper_events_per100=describe(x['cites100'] for x in vals),per_paper_keys_per100=describe(x['keys100'] for x in vals)),
            total_words=true,math_placeholders=total('math'),syntax_length_excluded=total('bad_length'))
    flags={k:dict(n=sum(bool(r['signals'][k]) for r in rr),pct=pct(sum(bool(r['signals'][k]) for r in rr),n)) for k in rr[0]['signals']}
    caps={}
    for t in ['F','T']:
        ls=[(wc,sc) for r in rr if r['source_format']!='pdf' for typ,wc,sc in r['captions'] if typ==t]
        caps[t]=dict(words=describe(x[0] for x in ls),multi_sentence_pct=pct(sum(x[1]>=2 for x in ls),len(ls)),paper_count=sum(any(z[0]==t for z in r['captions']) for r in rr if r['source_format']!='pdf'))
    contrib={k:dict(n=sum(r['contribution']==k for r in rr),items=dict(Counter(str(r['items'] or 'unknown') for r in rr if r['contribution']==k))) for k in ['list','prose','unresolved']}
    return dict(n=n,sections=sections,explicit=flags,captions=caps,contribution=contrib)
def writecsv(path,rows):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def tabular(rr):
    for r in rr:
        row={k:r[k] for k in ['arxiv_id','domain','venue','venue_type','year','era','source_format','contribution','items']}
        row.update({k:len(v) for k,v in r['signals'].items()})
        for t in [*S_NAMES,'all']:
            x=r['sections'].get(t,{})
            for k in ['words','sentence_median','active','passive','other','cites','keys','grouped','cites100','keys100','math']:
                row[t+'_'+k]=x.get(k)
        yield row
def build():
    rr=manifest();E.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(5) as ex:rows=list(ex.map(measure,rr,chunksize=8))
    gzsave(E/'paper_metrics.json.gz',rows)
    writecsv(E/'paper_metrics.csv',list(tabular(rows)))
    return rows
if __name__=='__main__':build()
