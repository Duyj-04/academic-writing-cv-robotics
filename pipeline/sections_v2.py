from parse import *
from bs4 import BeautifulSoup
from parse import expand as pilot_expand
def expand(files,nums,title):
    main={k:v for k,v in files.items() if not re.search(r'(^|/)(old[._-]?files|old|obsolete|previous|backup[s]?|archive|drafts?)/',k,re.I)}
    if not any(re.search(r'\\documentclass\b',s) for s in main.values()):main=files
    return pilot_expand(main,nums,title)
SIGNALS={
 'limitations':r'\blimitations?\b','failure_cases':r'\bfailure (?:cases?|modes?|analysis)\b',
 'discussion':r'\bdiscussions?\b','broader_impact':r'\b(?:broader|societal|social) impacts?\b',
 'ethics':r'\bethic(?:s|al)\b','problem_formulation':r'\bproblem (?:formulation|setting|setup|definition|statement)\b',
 'notation':r'\bnotations?\b','preliminaries':r'\bpreliminar(?:y|ies)\b'}
END=r'^(?:(?:neurips |paper )*(?:paper )?checklist|(?:broader |societal |social )?impacts? statement|statement of (?:broader impact|reproducibility)|reproducibility statement|acknowledg\w*|references|bibliography|appendi(?:x|ces)|supplement(?:ary)?(?: material)?|declaration of|funding|conflict of interest|author contributions|ethics statement|data availability)\b'
END=END[:-3]+r'|dataset access|data access|availability of data|funding acknowledg\w*|declarations|competing interests)\b'
def normalize(h):
    return ' '.join(re.sub(r'\\(?:textbf|textit|large|small|bf|bfseries|emph|normalfont|centering|sc|color\{[^}]*\})\b|[{}~:.,*-]',' ',h.lower()).split())
def cat(h):
    if re.search(END,h):return 'X'
    if re.search('conclu|closing remarks',h):return 'C'
    if re.search(r'\b(?:limitations?|failure cases?|discussion)\b',h) and not re.search(r'result|experiment|evaluation',h):return 'L'
    if re.search('^introduct|^motivation and introduction',h):return 'I'
    if re.search('related work|prior work|literature review|previous work|related studies|related research',h):return 'R'
    if re.search(r'experiment|evaluat|results?|ablation|benchmark|validation|simulation|real world test|empirical|implementation and testing',h) and not re.search('theoretic|preliminary|formulation',h):return 'E'
    return 'M'
def segment(events,tex):
    blocks=[]; flags={k:[] for k in SIGNALS}; headings=[];stop=None;active=None;buf=[];stack={}
    def close():
        if active:
            s='\n'.join(buf).strip()
            if tex:active['tex']=s
            active['text']=plain(s) if tex else s
            active['words']=len(words(active['text']))
            blocks.append(active)
        buf.clear()
    for at,level,h in events:
        if level=='text':
            if active:buf.append(h)
            continue
        if level=='endA':
            close();active=None;continue
        if level not in ('A',) and not active and not blocks:continue
        nh=normalize(h)
        tag=level if level in ('A','X') else cat(nh)
        item=dict(at=at,level=level,heading=h)
        if tag=='X':
            close();active=None;stop=item;break
        headings.append(item)
        for k,rx in SIGNALS.items():
            if re.search(rx,nh):flags[k].append(item)
        if isinstance(level,int):
            stack={k:v for k,v in stack.items() if k<level}
            if level>1 and tag!='L':
                tag=stack.get(max(stack,default=0),'M')
            stack[level]=tag
            if level>1 and active and active['tag']==tag:continue
        close();active=dict(tag=tag,**item)
    close()
    return dict(blocks=blocks,stop=stop,headings=headings,signals={k:dict(present=bool(v),positions=v) for k,v in flags.items()})
token=re.compile(r'\\(?:(begin\s*\{abstract\}|end\s*\{abstract\}|appendix\b|appendices\b|maketitlesupplementary\b|bibliography(?:style)?\b|printbibliography\b|begin\{(?:thebibliography|ack|acknowledg\w*|impactstatement|checklist)\}|end\{document\}|(?:PAR|textbf|textit)\{(?i:acknowledg\w*|impact statement|reproducibility statement|checklist)[.:]?\})|(section|subsection|subsubsection|paragraph)\*?\s*(?:\[[^]]*\])?\s*\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\})')
token=re.compile(token.pattern.replace('printbibliography',r'acknowledg(?:e?ments?)?\b|printbibliography'))
token=re.compile(token.pattern.replace('PAR|textbf|textit','PAR|textbf|textit|myparagraph|noindent|textsc|paragraphhead|subsubsubsection|smallskip').replace('thebibliography|ack|','thebibliography|appendices|appendix|acks?|'))
def joined(lines):
    i=0
    while i<len(lines):
        n,k,s=lines[i];i+=1
        if re.search(r'\\(?:section|subsection|subsubsection|paragraph)\*?\s*(?:\[[^]]*\])?\s*\{',s):
            x=s[s.rfind('\\'):]
            while x.count('{')>x.count('}') and i<len(lines) and n==lines[i][0] and lines[i][1]-k<=6 and len(x)<400:
                s+=' '+lines[i][2];x+=' '+lines[i][2];i+=1
        yield n,k,s
def texevents(lines):
    for n,i,s in joined(lines):
        at=f'{n}:{i}';k=0
        for m in token.finditer(s):
            if k<m.start():yield at,'text',s[k:m.start()]
            cmd,kind,h=m.groups()
            if cmd:lv=('A' if cmd.startswith('begin') else 'endA') if 'abstract' in cmd else 'X'
            else:lv=['section','subsection','subsubsection','paragraph'].index(kind)+1
            yield at,lv,h or cmd
            k=m.end()
        if k<len(s) or not s:yield at,'text',s[k:]
def readtex(b,title):
    entries,raw=unpack(b)
    files={};nums={}
    for e in entries:
        if e['keep'] and e['file'].endswith('.tex'):
            name=e['name'];nums[name]=int(e['file'][:4])
            s=raw[name].decode('utf8','replace').replace('\r\n','\n').replace('\r','\n')
            files[name]=scrub(s)
    root,used,missing,lines=expand(files,nums,title)
    if missing:raise ValueError('unresolved input')
    d=segment(texevents(lines),True)
    return dict(d,root=root,root_file=nums[root],used=used,entries=entries),raw
def html_events(b):
    s=BeautifulSoup(b,'lxml')
    a=s.select_one('article') or s
    for z in a.select('nav, footer, figure, table, script, style, .ltx_note, .ltx_biblist, .ltx_page_header'):z.decompose()
    for z in a.select('math'):z.replace_with(' ')
    ab=a.select_one('.ltx_abstract')
    if not ab:raise ValueError('no HTML abstract')
    yield 'abstract','A','Abstract'
    yield 'abstract','text',re.sub('^Abstract','',ab.get_text(' ',strip=True),flags=re.I)
    yield 'abstract','endA',''
    ab.decompose()
    for i,z in enumerate(a.select('h2,h3,h4,h5,h6,p'),1):
        at=z.get('id') or z.parent.get('id') or 'node'+str(i)
        if z.name=='p':
            yield at,'text',z.get_text(' ',strip=True)+'\n';continue
        for tag in z.select('.ltx_tag'):tag.decompose()
        h=z.get_text(' ',strip=True)
        if 'ltx_appendix' in z.parent.get('class',[]): yield at,'X',h
        else:yield at,min(4,int(z.name[1])-1),h
    yield 'end','X','end article'
def readhtml(b):return segment(html_events(b),False)
def pdf_events(lines):
    for i,(pg,s,sz,bold) in enumerate(lines):
        at=f'{pg}:{i+1}';v=s.strip()
        if pg<3 and re.match(r'(?i)^abstract\b',v):
            yield at,'A','Abstract';yield at,'text',v[8:];continue
        m=re.match(r'^(\d+(?:\.\d+)*|[IVX]+|[A-Z])\.?\s+([A-Z][^\n]{2,92})$',v)
        if m and (bold or sz>10.4 or v.isupper()) and not v.endswith(('.',',')):
            yield at,1+m[1].count('.')+int(len(m[1])==1 and m[1] in 'ABCDEFGH'),m[2]
        elif len(v)<75 and (re.search(END,normalize(v)) or (bold and cat(normalize(v)) in 'ILCR' and len(v)<40)) and not v.endswith('.') and (bold or v.isupper() or len(v)<28):
            yield at,1,v
        else:yield at,'text',s
def readpdf(b):
    import pymupdf
    with pymupdf.open(stream=b,filetype='pdf') as f:
        if not 4<=len(f)<=200: raise ValueError('page count')
        lines=[]
        for pg,page in enumerate(f,1):
            for block in page.get_text('dict',flags=0)['blocks']:
                for line in block.get('lines',[]):
                    spans=line['spans']
                    if spans:
                        lines.append((pg,''.join(sp['text'] for sp in spans),round(spans[0]['size'],1),bool(spans[0]['flags']&16)))
        return dict(segment(pdf_events(lines),False),pdf_pages=len(f)),lines
