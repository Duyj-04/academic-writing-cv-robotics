"""Paper-level independent-sample checks, aggregated within-venue × era contrasts."""
from measures import *
from scipy.stats import t, mannwhitneyu,false_discovery_control,fisher_exact
METRICS={**{tag+'_words':(tag,'words') for tag in S_NAMES},'sentence_median':('all','sentence_median'),**{tag+'_keys100':(tag,'keys100') for tag in 'IRM'}}
def data(rr,k,s):
    vals=[r['sections'][k][s] for r in rr if k in r['sections'] and r['sections'][k][s] is not None]
    return np.array(vals,float)
def adjust(rows):
    keep=[r for r in rows if r.get('p') is not None]
    for r,q in zip(keep,false_discovery_control([x['p'] for x in keep])):r['bh_q']=float(q)
def test(rr):
    venues=sorted(set(r['venue'] for r in rr))
    d={(v,f):[r for r in rr if r['venue']==v and r['source_format']==f] for v in venues for f in ('tex','html')}
    alltests=[];pooled=[];presence=[]
    for key,(k,s) in METRICS.items():
        parts=[]
        for v in venues:
            a,b=d[v,'tex'],d[v,'html']
            x,y=data(a,k,s),data(b,k,s)
            if s=='words':
                fp=fisher_exact([[len(x),len(a)-len(x)],[len(y),len(b)-len(y)]])[1]
                presence.append(dict(venue=v,tag=k,tex_pct=pct(len(x),len(a)),html_pct=pct(len(y),len(b)),p=float(fp),bh_q=None))
            valid=min(len(x),len(y))>=5
            p=mannwhitneyu(x,y,alternative='two-sided',method='asymptotic').pvalue if valid else None
            alltests.append(dict(metric=key,venue=v,n_tex=len(x),n_html=len(y),tex_median=float(np.median(x)) if len(x) else None,html_median=float(np.median(y)) if len(y) else None,p=float(p) if valid else None,bh_q=None))
            for era in ('2019-2022','2023-2026'):
                xx,yy=[data([r for r in z if r['era']==era],k,s) for z in (a,b)]
                if min(len(xx),len(yy))>=2:parts.append((xx,yy))
        h=np.array([len(x)*len(y)/(len(x)+len(y)) for x,y in parts]);h/=h.sum()
        base=sum(z*x.mean() for z,(x,y) in zip(h,parts));target=sum(z*y.mean() for z,(x,y) in zip(h,parts))
        components=[(z*z*np.var(smp,ddof=1)/len(smp),len(smp)-1) for z,pair in zip(h,parts) for smp in pair]
        se2=sum(u for u,df in components);se=math.sqrt(se2)
        df=se2**2/sum(u**2/f for u,f in components)
        diff=target-base;prob=t.sf(abs(diff/se),df)*2
        low,high=diff+np.array([-1,1])*t.ppf(.975,df)*se
        # Against a relative margin test Y-(1±m)X, including variance of X.
        margin=.10 if s=='words' else .15 if s=='keys100' else 1.
        probs=[]
        for sign in [-1,1]:
            f=1.+sign*margin if s!='sentence_median' else 1.
            delta=target-f*base-(sign*margin if s=='sentence_median' else 0)
            pieces=[(u*(f*f if i%2==0 else 1),q) for i,(u,q) in enumerate(components)]
            v2=sum(u for u,q in pieces)
            deg=v2**2/sum(u*u/q for u,q in pieces)
            probs.append(float(t.cdf(sign*delta/math.sqrt(v2),deg)))
        pooled.append(dict(metric=key,overlap_strata=len(parts),n_tex=sum(len(x) for x,y in parts),n_html=sum(len(y) for x,y in parts),tex_mean=float(base),html_mean=float(target),diff=float(diff),relative_pct=float(diff/base*100),ci95=[float(low),float(high)],p=float(prob),bh_q=None,margin=margin,tost_p=max(probs)))
    adjust(alltests);adjust(pooled);adjust(presence)
    for r,q in zip(pooled,false_discovery_control([x['tost_p'] for x in pooled])):r['tost_bh_q']=float(q)
    writecsv(E/'format_by_venue.csv',alltests);writecsv(E/'format_adjusted.csv',pooled);writecsv(E/'format_presence.csv',presence)
    return dict(test='TeX vs HTML, per-paper section counts, per-paper median sentence length and citation targets per 100 words. Unpaired. Within venue two-sided U test n>=5/arm, BH. Pooled venue x era strata n>=2/arm, overlap weights n1*n2/(n1+n2), Welch Satterthwaite CIs, two one-sided equivalence tests (TOST). Separate BH families for location, presence and equivalence.',sizes={'tex':978,'html':325},within=alltests,coverage=presence,pooled=pooled)
if __name__=='__main__':
    rr=gzload(E/'paper_metrics.json.gz')
    res=test(rr);save(E/'format.json',res)
    print([(name,len(res[name]),sum(r['bh_q']!=None for r in res[name]),sum(r['bh_q']!=None and r['bh_q']<.05 for r in res[name])) for name in ['within','coverage','pooled']])
    for r in res['pooled']:print(r['metric'],*[round(r[k],4) for k in ('tex_mean','html_mean','relative_pct','bh_q','tost_bh_q')])
    print([r for r in res['within'] if r['bh_q']!=None and r['bh_q']<.05])
