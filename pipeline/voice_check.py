from measures import *
import random
REF='AAAAAAAOOA'+'AAAAAOAAPO'+'AAAOAA AOPA'.replace(' ','')+'OAAPAAAOAA'+'OAAPAOAAAA'+'AAAOAAOAAA'
def check():
    rows=[]
    rng=random.Random(20261225)
    refs=REF
    assert len(refs)==60
    for idx,r in enumerate(rng.sample(manifest(),60),1):
        a=r['arxiv_id'];d=gzload(disk('prose',a));sy=gzload(disk('syntax',a))['sentences']
        u=rng.choice([t for t in sy if t['n']>=3])
        s=sentences(d['sections'][u['block']]['paragraphs'][u['para']])[u['sent']]
        rows.append(dict(index=idx,arxiv_id=a,block=u['block'],paragraph=u['para'],sentence=u['sent'],sha256=sha(s.encode()),independent=refs[idx-1],prediction=u['voice'][0].upper()))
    writecsv(E/'voice_check.csv',rows)
    return dict(seed=20261225,n=len(rows),matches=sum(r['independent']==r['prediction'] for r in rows),confusion=dict(Counter(r['independent']+'->'+r['prediction'] for r in rows)),labels='A active, P passive, O other. Two independent model reviewers each coded 30 separate sentences. No human labels.')
if __name__=='__main__':print(check())
