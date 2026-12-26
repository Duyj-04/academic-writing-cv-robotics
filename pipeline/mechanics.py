from prose import *
import statistics
def init():
    global nlp
    import en_core_web_sm
    nlp=en_core_web_sm.load(exclude=['ner'])
def voice(doc):
    root=next((t for t in doc if t.dep_=='ROOT'),None)
    if root is None:return 'other'
    children={t.dep_ for t in root.children}
    if children&{'auxpass','nsubjpass','csubjpass'}:return 'passive'
    if root.pos_=='VERB' and children&{'nsubj','csubj','expl'}:return 'active'
    return 'other'
def prepare(text):
    doc=nlp.make_doc(text)
    for i,t in enumerate(doc):t.is_sent_start=i==0
    return doc
def audit(a):
    z=gzload(disk('prose',a));result=[];strings=[]
    for k,b in enumerate(z['sections']):
        for i,p in enumerate(b['paragraphs']):
            for j,s in enumerate(sentences(p)):
                w=len(tokens(s))
                if not w:continue
                single=dict(block=k,para=i,sent=j,n=w)
                if len(s)>2000 or w>210:s='';single['skipped']=True
                result.append(single)
                strings.append(s or 'X')
    for item,doc in zip(result,nlp.pipe(map(prepare,strings),batch_size=96)):
        item['voice']=voice(doc) if item['n']>=3 else 'other'
        item['lex']=[[t.text.lower(),t.lemma_.lower(),t.pos_] for t in doc if t.is_alpha and t.text not in ('CITE','MATHVAR','ITEM','XREF','URL')]
    gzsave(disk('syntax',a),dict(id=a,sentences=result))
    return a
def run():
    rows=manifest()
    todo=[r['arxiv_id'] for r in rows if not disk('syntax',r['arxiv_id']).exists()]
    with ProcessPoolExecutor(max_workers=5,initializer=init) as pool:
        for i,a in enumerate(pool.map(audit,todo),1):
            if i%50==0:print(i,a,flush=True)
if __name__=='__main__':run()
