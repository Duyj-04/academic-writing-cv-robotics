"""Phase 2: recover English prose with explicit grammatical proxies."""
from sections_v2 import *
import gzip,sys,os,collections,math
from concurrent.futures import ProcessPoolExecutor
from collections import defaultdict
P=D/'phase1';E=A/'phase2';S=P/'sources';W=ROOT.parent/'work'/'phase2'
MATRIX=['Robotics','CV','ML-Vision-Embodied']
def manifest():
    gate=load(A/'phase1/gate.json')
    assert gate['passed'] and gate['verified_sources']==1323
    for file,digest in gate['hashes'].items():assert sha((P/file).read_bytes())==digest
    rows=list(csv.DictReader((P/'corpus_manifest.csv').open(encoding='utf-8-sig')))
    assert len(rows)==len(set(r['arxiv_id'] for r in rows))==1323 and Counter(r['source_format'] for r in rows)==dict(tex=978,html=325,pdf=20)
    assert Counter(r['domain'] for r in rows)==dict(zip(MATRIX,[516,505,302]))
    return rows
def disk(kind,a):return W/kind/(a+'.json.gz')
def gzsave(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix('.part')
    tmp.write_bytes(gzip.compress(json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode(),compresslevel=2,mtime=0))
    tmp.replace(p)
def gzload(p):return json.loads(gzip.decompress(p.read_bytes()))
def braces(s,start):
    depth=0
    for m in re.finditer(r'(?<!\\)[{}]',s[start:start+15000]):
        depth+=1 if m[0]=='{' else -1
        if depth==0:return s[start+1:start+m.start()],start+m.end()
    return '',start
def commands(s,rx):
    until=-1
    for m in re.finditer(rx,s):
        if m.start()<until:continue
        arg,end=braces(s,m.end()-1)
        if end>m.end()-1:
            yield m,arg,end
            until=end
def subcommands(s,rx,fn):
    k=0;text=[]
    for m,arg,end in commands(s,rx):
        text.extend([s[k:m.start()],fn(arg)]);k=end
    return ''.join(text)+s[k:]
CITERX=r'\\((?:[cC]ite(?:alp|alt|author|yearpar|year|num|t|p|online)?|parencite|textcite|autocite|citeA|citetext|cites|citeN|citeasnoun|citeNP|citetalias|citepalias))(\*?)\s*(?:\[[^]]*\]\s*){0,2}\{([^{}]*)\}'
FLOAT=r'\\begin\s*\{(figure\*?|table\*?|wrapfigure|wraptable|sidewaysfigure\*?|sidewaystable\*?|algorithm\w*\*?|lstlisting|verbatim|tikzpicture|tabularx?\*?|longtable|teaserfigure)\}([\s\S]*?)\\end\s*\{\1\}'
CAP=r'\\caption\*?\s*(?:\[[^]]*\]\s*)?\{'
DISPLAY=r'\\begin\s*\{((?:equation|alignat|align|flalign|gather|eqnarray|multline|displaymath|mathpar|dmath)\*?)\}([\s\S]*?)\\end\s*\{\1\}|\\\[([\s\S]*?)\\\]|(?<!\\)\$\$([\s\S]*?)(?<!\\)\$\$'
INLINE=r'(?<!\\)\$(?!\$)([^$]{1,4000}?)(?<!\\)\$|\\\(([\s\S]{1,4000}?)\\\)|\\begin\{math\}([\s\S]*?)\\end\{math\}'
def mathbody(m):return next((x for x in m.groups()[1 if m.re.pattern==DISPLAY else 0:] if x is not None),'')
def formula(m):
    t=mathbody(m).strip()
    return ' MATHVAR'+(t[-1] if t.endswith(('.',',',';')) else '')+' '
def texclean(s):
    s=re.sub(FLOAT,' ',s)
    s=subcommands(s,r'\\(?:footnote|footnotetext|blfootnote|thanks|url|path|label|index|includegraphics|(?:sub)*section|paragraph|subparagraph|caption|todo|vspace|hspace|setlength|addtolength|color|nocite|input|include|citecomment|marginpar)\*?\s*(?:\[[^]]*\]\s*)?\{',lambda arg:' ')
    s=re.sub(DISPLAY,formula,s)
    s=re.sub(INLINE,formula,s)
    s=re.sub(CITERX,lambda m:' CITENUM'+str(max(1,len([v for v in m[3].split(',') if v.strip()])))+' ',s)
    s=re.sub(r'\\(?:ref|eqref|autoref|cref|Cref|pageref|[fF]igref|[sS]ecref|[tT]abref|[eE]qref|prettyref|nameref|vref|subref|crefrange)\*?\s*\{[^{}]*\}',' XREF ',s)
    s=re.sub(r'\\(?:begin|end)\s*\{[^{}]*\}(?:\[[^]]*\])?',r' ',s)
    s=re.sub(r'\\item\b(?:\[[^]]+\])?',r'\n\n ITEM ',s)
    s=re.sub(r'\\(?:eg|Eg|ie|Ie|etal|etc|cf|vs)\b\.?',lambda m:{'eg':'e.g.','ie':'i.e.','etal':'et al.','etc':'etc.','cf':'cf.','vs':'vs.'}[m[0].lower().strip('\\.')],s)
    s=re.sub(r'\\par\b','\n\n',s)
    s=re.sub(r'\\(?:href|textcolor|colorbox|textcolor)\s*\{[^{}]*\}', '',s)
    s=re.sub(r"\\[a-zA-Z@]+\*?(?:\[[^]]*\])?|\\.|[{}~&$#]"," ",s)
    return s
ABBR=r'(?i)\b(?:(?:figs?|tabs?|secs?|eqs?|algs?|vs|cf|nos?|refs?|dr|mr|mrs|prof|dept|approx|resp|vol|pp|ch|def|thm|supp|appx|incl|wrt|st|e\.g|i\.e|a\.k\.a|i\.i\.d|w\.r\.t|u\.s|u\.k|et\s+al)\.)'
WORDS=re.compile(r"\b[A-Za-z]+(?:[-'’][A-Za-z]+)*\b")
def tokens(s):return [w for w in WORDS.findall(s) if w not in ('MATHVAR','CITE','XREF','ITEM','URL')]
def sentences(s):
    def mask(m):return m[0].replace('.','∯')
    s=re.sub(ABBR,mask,s)
    s=re.sub(r'(?<=\d)\.(?=\d)|\b(?:[A-Z]\.){2,}|(?<!\w)[A-Z]\.(?=\s+[A-Z][a-z])',mask,s)
    s=re.sub(r'\.(?=\s*(?:CITE\b\s*)+[.,])','∯',s)
    return [x.strip().replace('∯','.') for x in re.split(r'(?<=[.?!])\s+(?=[A-Z0-9“"\[(])|(?<=[.?!]["”])\s+',s) if x.strip()]
def citecode(k):return ' CITENUM'+str(k)+' '
def cites_in_text(s):
    s=re.sub(r'\[(\d{1,3}(?:\s*[-–,;]\s*\d{1,3})*)\]',lambda m:citecode(len(re.findall(r'\d+',m[1]))),s)
    s=re.sub(r'\((?:[A-Z][A-Za-z\-]+(?:\s+(?:et al\.|and [A-Z]\w+))?,?\s+(?:19|20)\d\d[a-z]?(?:;\s*)?)+\)',lambda m:citecode(len(re.findall(r'\d{4}',m[0]))),s)
    return s
def normalize_text(s):
    s=unicodedata.normalize('NFKC',s).replace('~',' ').replace('‐','-').replace('−','-').replace('\u00ad','')
    s=re.sub(r'https?://\S+|www\.\S+',' URL ',s)
    s=cites_in_text(s)
    s=re.sub(r'[ \t]+([.,;:?!])',r'\1',s)
    return re.sub(r'[ \t]+',' ',s)
def pack(s):
    s=normalize_text(s)
    groups=[]
    def group(m):
        groups.append(sum(map(int,re.findall(r'\d+',m[0]))))
        return ' CITE '
    s=re.sub(r'CITENUM\d+(?:[ \t\n,;]*CITENUM\d+)*',group,s)
    ps=[]
    for p in re.split(r'\n\s*\n',s):
        p=' '.join(p.split())
        if p: ps.append(re.sub(' +([.,;:?!])',r'\1',p))
    return ps,groups
def pdfclean(s):
    s=re.sub(r'(?<=[a-z])-\n(?=[a-z])','',s)
    s=re.sub(r'\b([A-Za-z])\s*(?:[=∈∼≤≥×±]|->|:=)\s*[a-zA-Z0-9.{}(),±\-]+|[a-zA-Z][₀-₉ᵢⱼₖ]+|[α-ωΑ-Ω](?:[0-9a-z])?', ' MATHVAR ',s)
    return re.sub(r'(?<=[.?!])\n(?=[A-Z])','\n\n',s)
def htmldoc(raw):
    soup=BeautifulSoup(raw,'lxml');a=soup.select_one('article') or soup
    for el in a.select('nav,footer,script,style,.ltx_note,.ltx_biblist,.ltx_page_header'):el.decompose()
    for c in a.select('cite,.ltx_cite'):
        if not c.parent:continue
        keys={x.get('href','') for x in c.select('a[href]') if 'bib' in x.get('href','')}
        n=max(len(keys),len(re.findall(r'\b(?:19|20)\d\d[a-z]?\b',c.get_text(' '))),1)
        c.replace_with(citecode(n))
    for z in a.select('math'):
        if z.parent:z.replace_with(' MATHVAR'+('.' if z.get('alttext','').strip().endswith('.') else '')+' ')
    for z in a.select('a[href*="#bib"]'):
        if z.parent:z.replace_with(citecode(1))
    for z in a.select('a.ltx_ref'):
        if z.parent and z.get('href','').startswith('#'):z.replace_with(' XREF ')
    for li in a.select('li.ltx_item'):
        p=li.find('p')
        if p:p.insert(0,' ITEM ')
    caps=[]
    for fig in a.select('figure'):
        if fig.find_parent('figure') or 'ltx_algorithm' in fig.get('class',[]):continue
        cap=fig.find('figcaption',recursive=False)
        if cap:
            typ='T' if ('ltx_table' in fig.get('class',[]) or re.match(r'(?i)table',cap.get_text(strip=True))) else 'F'
            for t in cap.select('.ltx_tag'):t.decompose()
            p=soup.new_tag('p')
            p.string=' CAP'+typ+'START '+cap.get_text(' ',strip=True)+' CAPEND '
            fig.replace_with(p)
    for z in a.select('figure,table'):z.decompose()
    ab=a.select_one('.ltx_abstract')
    events=[('abstract','A','Abstract'),('abstract','text',re.sub('^Abstract','',ab.get_text(' ',strip=True),flags=re.I)),('abstract','endA','')]
    ab.decompose()
    for i,z in enumerate(a.select('h2,h3,h4,h5,h6,p'),1):
        at=z.get('id') or z.parent.get('id') or 'node'+str(i)
        if z.name=='p':
            events.append((at,'text',z.get_text(' ',strip=True)+'\n'));continue
        for t in z.select('.ltx_tag'):t.decompose()
        events.append((at,'X' if 'ltx_appendix' in z.parent.get('class',[]) else min(4,int(z.name[1])-1),z.get_text(' ',strip=True)))
    events.append(('end','X','end article'))
    return segment(events,False)
def single(pair):
    r,d=pair;a=r['arxiv_id'];fmt=r['source_format'];folder=S/a
    if fmt=='html':
        b=gzip.decompress((folder/'article.html.gz').read_bytes());assert sha(b)==r['source_sha256']
        h=htmldoc(b)
        assert [(x['tag'],x['at']) for x in h['blocks'][:len(d['blocks'])]]==[(x['tag'],x['at']) for x in d['blocks']],a
        body=h['blocks'][:len(d['blocks'])]
    else:body=d['blocks']
    sections=[];caps=[]
    for i,x in enumerate(body):
        tag=x['tag']
        if fmt=='tex':
            raw=x['tex']
            for m in re.finditer(FLOAT,raw):
                if 'figure' in m[1] or 'table' in m[1]:
                    for _,arg,_ in commands(m[2],CAP):caps.append(('F' if 'figure' in m[1] else 'T',texclean(arg)))
            for m,arg,_ in commands(raw,r'\\captionof\*?\s*\{(figure|table)\}\s*(?:\[[^]]*\])?\s*\{'):
                caps.append(('F' if m[1]=='figure' else 'T',texclean(arg)))
            prose=texclean(raw)
        elif fmt=='html':
            prose=x['text']
            caps.extend(re.findall(r'CAP([FT])START\s*(.*?)\s*CAPEND',prose,re.S))
            prose=re.sub(r'CAP[FT]START.*?CAPEND',' ',prose,flags=re.S)
        else:
            prose=pdfclean(x['text'])
            for m in re.finditer(r'(?mi)^(Fig(?:ure)?\.?|Table)\s+[0-9IVXL]+[.: ]+([^\n]{10,})',x['text']):caps.append((m[1][0].upper(),m[2]))
        if d.get('export_cut') and i==d['export_cut']['block']:
            prose=re.split(r'(?im)^\s*(?:acknowledg(?:e?ments?)|(?:broader |societal )?impact statements?|reproducibility statement|(?:neurips )?(?:paper )?checklist)\b',prose)[0]
        ps,c=pack(prose)
        sections.append(dict(tag=tag,at=x['at'],paragraphs=ps,cites=c))
    captions=[]
    for typ,s in caps:
        ps,_=pack(s)
        p=' '.join(ps)
        if tokens(p):captions.append([typ,len(tokens(p)),sum(len(tokens(t))>=3 for t in sentences(p))])
    doc=dict(id=a,sections=sections,captions=captions)
    gzsave(disk('prose',a),doc)
    return a
def cases():
    s='See Fig. 2, Tab. 3, Sec. 4.3, Eq. 1, Alg. 2, Smith et al. (2017), e.g. MATHVAR, i.e. X, x vs. Y, cf. Ref. 3, No. 7 at 0.25 m. We proceed.'
    assert len(sentences(s))==2,sentences(s)
    t,c=pack(texclean(r'We set $x_i$ and \(y\) as in~\citep[see][p. 3]{X,Y}. They hold~\cite{z}.'))
    assert c==[2,1] and t[0].count('MATHVAR')==2 and t[0].count('CITE')==2 and len(sentences(t[0]))==2,(t,c)
    assert tokens('MATHVAR CITE XREF')==[]
def main():
    cases()
    rows=manifest()
    with (P/'sections.jsonl').open(encoding='utf8') as f:
        pairs=[(r,json.loads(line)) for r,line in zip(rows,f) if not disk('prose',r['arxiv_id']).exists()]
    assert all(r['arxiv_id']==d['arxiv_id'] for r,d in pairs)
    with ProcessPoolExecutor(max_workers=5) as ex:
        for i,a in enumerate(ex.map(single,pairs),1):
            if i%100==0:print(i,a,flush=True)
    print('prose',len(rows))
if __name__=='__main__':main()
