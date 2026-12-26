from lexical import *
from scipy.stats import ttest_ind
def compute():
    rows=manifest()
    docs=[gzload(disk('lex',r['arxiv_id'])) for r in rows]
    counter=[x['counts'] for x in docs]
    features=sorted(set().union(*(x.keys() for x in counter)))
    v=np.array([[c.get(key,0) for key in features] for c in counter],dtype=np.int32)
    N=np.array([x['units']['words'] for x in docs],float)
    rid=np.arange(len(rows))
    new=np.array([x['era']=='2023-2026' for x in rows])
    strata=np.array([r['venue']+'_'+r['source_format'] for r in rows])
    topic=[x.split('|')[0].startswith('topic') for x in features]
    sets={'all':rid,**{d:np.array([i for i,r in enumerate(rows) if r['domain']==d]) for d in MATRIX}}
    def stats(k):
        m=sets[k];early=m[~new[m]];late=m[new[m]]
        l=v[early];r=v[late]
        x=l.sum(axis=0);y=r.sum(axis=0)
        n1=N[early].sum();n2=N[late].sum()
        # Informative prior mass 1000. Apply to each term vs its complement.
        a=1000*(x+y+.5)/(n1+n2+1)
        lor=np.log((y+a)/(n2+1000-y-a))-np.log((x+a)/(n1+1000-x-a))
        z=lor/np.sqrt(1/(y+a)+1/(x+a))
        return dict(early_count=x,late_count=y,early_ppm=1e6*x/n1,late_ppm=1e6*y/n2,early_docs=(l>0).sum(axis=0),late_docs=(r>0).sum(axis=0),
                    early_df_pct=100*(l>0).mean(axis=0),late_df_pct=100*(r>0).mean(axis=0),prior=a,log_odds=lor,z=z,
                    max_doc_pct=100*r.max(axis=0)/np.maximum(1,y))
    by={k:stats(k) for k in sets}
    a=by['all']
    rates=v/N[:,None]*1e6
    p=ttest_ind(rates[new],rates[~new],axis=0,equal_var=False).pvalue
    p=np.nan_to_num(p,nan=1)
    q=false_discovery_control(p)
    a.update(doc_welch_p=p,doc_bh_q=q)
    # Adjust for changing venue and source composition with common overlap weights.
    adj=np.zeros(v.shape[1]);weights=0
    for k in sorted(set(strata)):
        b=strata==k;oldmask=b&~new;latemask=b&new
        if min(oldmask.sum(),latemask.sum())<2:continue
        wt=oldmask.sum()*latemask.sum()/b.sum()
        weights+=wt;adj+=wt*(rates[latemask].mean(0)-rates[oldmask].mean(0))
    a['adjusted_delta_ppm']=adj/weights
    records=[]
    for i,key in enumerate(features):
        pos,term=key.split('|',1)
        rec=dict(term=term,kind=pos)
        for domain,s in by.items():
            rec[domain]={k:(int(x[i]) if x.dtype.kind in 'iu' else float(x[i])) for k,x in s.items()}
        rec['rise_in_all']=all(by[d]['late_ppm'][i]>by[d]['early_ppm'][i] for d in MATRIX)
        rec['df_ok']=bool(all(by[d]['late_df_pct'][i]>=3 for d in MATRIX) and a['late_df_pct'][i]>a['early_df_pct'][i] and a['max_doc_pct'][i]<=15)
        rec['df_rise_all']=all(by[d]['late_df_pct'][i]>by[d]['early_df_pct'][i] for d in MATRIX)
        records.append(rec)
    def order(rs):return sorted(rs,key=lambda x:-x['all']['z'])
    def unique(rs):
        seen=set();out=[]
        for q in rs:
            if q['term'] not in seen:
                out.append(q);seen.add(q['term'])
        return out
    # A phrase that is only a plain subject or a noun phrase should not trigger a warning.
    valid={'VERB','ADJ','ADV','link'}
    mixed=set('prompt embody guide stable unified answer key pose target control power scale model learn training sample focus capture label pretrain environment claim cost filter map scale robust combine state complex prior reference attention task influence motion prior generalize generalise link condition'.split())|TECH
    style=unique(order([x for x in records if x['kind'] in valid and x['term'] not in mixed and x['df_ok'] and x['df_rise_all'] and x['rise_in_all'] and x['all']['z']>=1.96 and x['all']['doc_bh_q']<.05 and x['all']['adjusted_delta_ppm']>0]))
    phrases=order([x for x in records if x['kind']=='phrase' and x['df_ok'] and x['rise_in_all']])
    writecsv(E/'constructions.csv',list(map(lambda x:dict(term=x['term'],**x['all']),phrases)))
    tech=order([x for x in records if x['kind'].startswith('topic') and x['all']['late_df_pct']>=3 and x['all']['z']>0])
    trans=order([x for x in records if x['kind']=='transition' and x['all']['late_docs']>=10])
    def baseline(kind):
        return sorted([x for x in records if x['kind']==kind and (kind!='VERB' or x['term'] in PLAIN.split()) and min(x[k]['early_df_pct'] for k in MATRIX)>=5 and x['all']['early_df_pct']>=10 and x['all']['z']<1.96],key=lambda x:-x['all']['early_df_pct'])
    def flat(x):
        return {'term':x['term'],'kind':x['kind'],**x['all'],**{d+'_'+k:x[d][k] for d in MATRIX for k in ['early_ppm','late_ppm','early_docs','late_docs','early_df_pct','late_df_pct','z']},**{k:x[k] for k in ['rise_in_all','df_ok','df_rise_all']}}
    for fname,items in [('style_drift',style),('technical_drift',tech),('period_transitions',trans),('lexical_screen_all',records),('baseline',baseline('VERB')+baseline('link'))]:
        writecsv(E/(fname+'.csv'),list(map(flat,items)))
    denoms={k:{label:dict(n=len(s),alpha_tokens=int(N[s].sum())) for label,s in [('early',m[~new[m]]),('late',m[new[m]])]} for k,m in sets.items()}
    save(A/'lexical_drift_report.json',dict(denominators=denoms,screened=len(records),
        method='Pooled informative Dirichlet log odds, 1000 prior mass. PPM per alphabetic syntax token. Z uses reciprocal smoothed counts. Welch on document rates, BH across all observed features. Stratified adjusted delta uses venue x format overlap weights.',
        filters='Style only. Each domain: PPM and DF both rise, recent DF >=3%. Single paper <=15% of recent counts. Pooled Z>=1.96, Welch BH q<0.05, adjusted difference positive. One entry per spelling. General verbs, adjectives, adverbs or sentence-initial links only. Mixed terms, topic expressions, free collocations and nouns ineligible.',
        mixed_excluded=sorted(mixed),style=style,technical=tech,constructions=phrases,base_verbs=baseline('VERB'),base_links=baseline('link'),paragraph_initial=trans,
        watch=[x for x in records if x['term'] in 'delve underscore leverage comprehensive intricate pivotal seamlessly notably foster realm tapestry furthermore'.split()]))
    gzsave(E/'document_lexicon.json.gz',docs)
    print('style',len(style),'tech',len(tech),'n',len(records),denoms)
    print(' '.join(f"{x['term']}:{x['all']['z']:.1f}" for x in style[:110]))
    print('technical',[(x['term'],round(x['all']['z'],1)) for x in tech[:15]])
    print('baseline',*[', '.join(x['term'] for x in baseline(k)[:25]) for k in ['VERB','link']])
if __name__=='__main__':compute()
