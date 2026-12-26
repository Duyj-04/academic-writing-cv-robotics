"""Reproduce the fixed, purposefully selected reading cohort after analysis."""
from prose import *
from measures import signals
import hashlib
from acquire import REPO
VEN=['T-RO','IJRR','RA-L','ICRA','IROS','RSS','CoRL','TPAMI','IJCV','CVPR','ICCV','ECCV','NeurIPS','ICML','ICLR']
def sample():
    rows=manifest()
    chosen=[]
    for v in VEN:
        pool=[]
        for r in rows:
            if r['venue']!=v or r['source_format']!='tex':continue
            a=r['arxiv_id'];d=load(P/'records'/(a+'.json'))
            groups=Counter()
            for b in d['blocks']:groups[b['tag']]+=b['words']
            if any(groups[t]<n for t,n in zip('AIRME',[60,130,75,200,180])):continue
            x=signals(d)
            evidence=[k for k in ['limitations','failure_cases','problem_formulation'] if x[k]]
            related=' '.join(b['tex'] for b in d['blocks'] if b['tag']=='R')
            c=len([m for m in re.finditer(CITERX,related) if ',' in m[3]])
            caps=sum(n>1 for _,w,n in gzload(disk('prose',a))['captions'])
            strength=math.log1p(int(r['citations'] or 0))+.09*min(c,5)+.05*min(caps,6)+.12*int(groups['C']>50)
            early=int(r['year'])<=2022
            score=strength if early else strength+6*bool(evidence)+4*('failure_cases'in evidence)+2*('problem_formulation'in evidence)
            pool.append(dict(arxiv_id=a,venue=v,year=int(r['year']),domain=r['domain'],title=r['title'],citations=int(r['citations']) if r['citations'] else None,early=early,explicit=evidence,group_cites=c,captions=caps,score=round(score,5)))
        n=6 if v in ('T-RO','IJRR','RA-L','TPAMI','IJCV') else 5
        for flag,quota in [(True,n),(False,8-n)]:
            top=sorted((r for r in pool if r['early']==flag),key=lambda x:(-x['score'],x['arxiv_id']))[:quota]
            assert len(top)==quota
            for r in top:r['id']=len(chosen)+1;chosen.append(r)
    assert len(chosen)==120 and sum(r['early'] for r in chosen)==80
    return chosen

if __name__=='__main__':
    result=sample()
    expected=load(REPO/'skill/academic-writing-cv-robotics/references/evidence/provenance.json')
    id_map={x['paper']:x['arxiv_id'] for x in expected}
    for q in result:assert id_map['P%03d'%q['id']]==q['arxiv_id']
    save(A/'sample.json',result)
    print('Verified all 120 selections')
