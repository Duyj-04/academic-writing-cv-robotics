"""Rebuild the fixed study cohort outside the Git tree. Never execute downloaded TeX."""
from sections_v2 import *
from urllib.parse import unquote
import argparse, gzip
P=D/'phase1'
LAST=0
def cohort():
    with (REPO/'data/corpus_manifest.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    for r in rows:
        r['arxiv_id']=unquote(r['arxiv_id'])
        if not re.fullmatch(r'\d{4}\.\d{4,5}',r['arxiv_id']):raise ValueError('Unexpected identifier')
        if r['source_endpoint'] not in {'tex':('src','e-print'),'pdf':('pdf',),'html':('html',)}[r['source_format']]:raise ValueError('Endpoint mismatch')
    if len(rows)!=1323 or len({r['arxiv_id'] for r in rows})!=1323:raise ValueError('Unexpected cohort')
    return rows
def download(r):
    global LAST
    url='https://arxiv.org/'+r['source_endpoint']+'/'+r['arxiv_id']
    for i in range(3):
        time.sleep(max(0,LAST+3.2-time.monotonic()))
        LAST=time.monotonic()
        try:
            with urlopen(Request(url,headers={'User-Agent':'AcademicWritingCVRobotics/1.0'}),timeout=60) as f:
                b=f.read(60*M+1)
                if len(b)>60*M:raise ValueError('download size limit')
                if f.status!=200:raise ValueError('unexpected response')
                return b
        except (OSError,HTTPException) as exc:
            if i==2 or getattr(exc,'code',0) not in (0,408,429,500,502,503,504):raise
            time.sleep(delay(i,exc.headers.get('Retry-After') if isinstance(exc,HTTPError) else None))
def clean_tail(doc):
    for i,b in enumerate(doc['blocks']):
        m=re.search(r'(?im)^[ \t]*(?:acknowledg(?:e?ments?)|(?:broader |societal )?impact statements?|reproducibility statement|(?:neurips )?(?:paper )?checklist)\b',b['text'])
        if m and (i==len(doc['blocks'])-1 or b['tag']=='C'):
            doc['export_cut']=dict(block=i,char=m.start(),marker=m[0],source='normalized_text')
            b['text']=b['text'][:m.start()].rstrip()
            b['words']=len(words(b['text']))
            doc['blocks']=doc['blocks'][:i+1]
            break
    return doc
def rebuild(r,raw):
    a=r['arxiv_id'];fmt=r['source_format'];out=P/'sources'/a
    if sha(raw)!=r['source_sha256']:raise ValueError('snapshot mismatch; request the exact source version or provide a matching cache')
    out.mkdir(parents=True,exist_ok=True)
    if fmt=='tex':
        doc,files=readtex(raw,r['title'])
        for e in doc['entries']:
            if e['keep']:(out/e['file']).write_bytes(files[e['name']])
    elif fmt=='html':
        doc=readhtml(raw)
        (out/'article.html.gz').write_bytes(gzip.compress(raw,mtime=0))
    else:
        doc,lines=readpdf(raw)
        save(out/'lines.json',lines)
        doc['lines_sha256']=sha((out/'lines.json').read_bytes())
    save(P/'records'/(a+'.json'),dict(document_sha256=r['source_sha256'],**doc))
def cached(r):
    a=r['arxiv_id'];p=P/'records'/(a+'.json');folder=P/'sources'/a
    if not p.exists():return False
    d=load(p)
    if d.get('document_sha256')!=r['source_sha256']:return False
    if r['source_format']=='tex':
        return all((folder/e['file']).is_file() and sha((folder/e['file']).read_bytes())==e['sha256'] for e in d['entries'] if e['keep'])
    if r['source_format']=='html':
        f=folder/'article.html.gz'
        return f.is_file() and sha(gzip.decompress(f.read_bytes()))==r['source_sha256']
    return (folder/'lines.json').is_file() and sha((folder/'lines.json').read_bytes())==d.get('lines_sha256')
def finalize(rows):
    p=P/'sections.jsonl';temp=p.with_suffix('.part')
    with temp.open('w',encoding='utf8') as f:
        for r in rows:
            a=r['arxiv_id']
            if not cached(r):raise ValueError('missing or altered local inputs for '+a)
            doc=clean_tail(load(P/'records'/(a+'.json')))
            counts=Counter()
            for b in doc['blocks']:counts[b['tag']]+=b['words']
            if sum(counts.values())!=int(r['word_count']) or sum(v>=25 for v in counts.values())!=int(r['sections_parsed']):
                raise ValueError('section mismatch '+a)
            print(json.dumps(dict(arxiv_id=a,**{k:doc.get(k) for k in ['blocks','signals','headings','stop','export_cut']}),ensure_ascii=False),file=f)
    temp.replace(p)
    with (P/'corpus_manifest.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    sums={k:sha((P/k).read_bytes()) for k in ('corpus_manifest.csv','sections.jsonl')}
    for r in rows:
        name='records/'+r['arxiv_id']+'.json'
        sums[name]=sha((P/name).read_bytes())
    save(A/'phase1/gate.json',dict(passed=True,verified_sources=len(rows),hashes=sums))
def main():
    opt=argparse.ArgumentParser(description=__doc__)
    opt.add_argument('--fetch',action='store_true',help='download the recorded format, subject to local rights and upstream limits')
    opt.add_argument('--limit',type=int,help='first N manifest rows for a smoke test')
    opt.add_argument('--readings',action='store_true',help='fetch only the 120 reading samples')
    opt.add_argument('--local-files',type=Path,help='external source archive directory with filenames equal to arXiv IDs')
    args=opt.parse_args()
    rows=cohort()
    if args.readings:
        idx=REPO/'skill/academic-writing-cv-robotics/references/evidence/provenance.json'
        ids={x['arxiv_id'] for x in load(idx)}
        rows=[r for r in rows if r['arxiv_id'] in ids]
    if args.limit is not None:
        if args.limit<1:opt.error('limit must be positive')
        rows=rows[:args.limit]
    if not args.fetch and not args.local_files:
        print('Dry run:',len(rows),'records. Explicitly choose --fetch or --local-files.');return
    failed=[]
    for i,r in enumerate(rows,1):
        a=r['arxiv_id']
        try:
            if not cached(r):
                file=args.local_files/a if args.local_files else None
                if file and file.is_file():b=file.read_bytes()
                elif args.fetch:b=download(r)
                else:raise FileNotFoundError(a)
                rebuild(r,b)
        except Exception as e:
            failed.append(dict(arxiv_id=a,reason=str(e)))
            print('Failed',a,type(e).__name__)
        if i%25==0:print(i,'/',len(rows),flush=True)
    save(A/'phase1/missing.json',failed)
    if failed:raise SystemExit('Unresolved inputs. Inspect the external cache and rerun to resume.')
    if len(rows)==1323:finalize(rows)
    else:print('Subset only. No full-cohort gate was created.')
    print('Verified',len(rows),'records')
if __name__=='__main__':main()
