#!/usr/bin/env python3
"""Offline TeX comparison. Exit 0 PASS, 1 structural failure, 2 mandatory review."""
import argparse, json, re, shutil, subprocess, sys, os, tempfile
from pathlib import Path
from difflib import SequenceMatcher
from bisect import bisect_right
from collections import Counter,defaultdict
WORDS=re.compile(r"[a-zA-Z]+(?:[-'][a-zA-Z]+)*")
LEX=Path(__file__).resolve().parents[1]/'references'/'tiers.json'
MATH=set('math displaymath equation align aligned alignat alignedat gather gathered multline split flalign eqnarray array matrix pmatrix bmatrix Bmatrix vmatrix Vmatrix smallmatrix cases dcases numcases subnumcases IEEEeqnarray mathpar dmath'.split())
ALIGN=MATH|set('tabular tabularx longtable tabulary tblr longtblr tabbing'.split())
PATHS=set('input include includegraphics includepdf includeonly subfile import subimport bibliography bibliographystyle addbibresource graphicspath lstinputlisting externaldocument'.split())
DEFS=re.compile(r'\\(?:newcommand|renewcommand|providecommand|DeclareRobustCommand|DeclareMathOperator|def|gdef|edef|xdef|NewDocumentCommand|RenewDocumentCommand)\*?\s*\{?\\([a-zA-Z@]+)\}?')
TOK=re.compile(r'\\(?:begin|end)\s*\{[^{}\n]+\}|\\[A-Za-z@]+\*?|\\[^\n]|\$\$|[\\{}$\[\]_&#，。；、？！：（）【】]')
def group(s,i,o='{',c='}'):
    while i<len(s) and s[i].isspace():i+=1
    if i>=len(s) or s[i]!=o:return None
    start=i+1;i=start;depth=1;brace=0
    while i<len(s):
        t=s[i]
        if t=='\\':i+=2;continue
        if o=='[':brace+=int(t=='{')-int(t=='}')
        if not brace:
            depth+=int(t==o)-int(t==c)
            if not depth:return s[start:i],start,i+1
        i+=1
def arguments(s,i):
    opt=[]
    while True:
        p=group(s,i,'[',']')
        if not p:break
        opt.append(p[0]);i=p[2]
    return tuple(opt),group(s,i),i
def blank(s):return re.sub(r'[^\n]',' ',s)
def kind(n):
    if n in PATHS:return 'PATH'
    if n=='label':return 'LABEL'
    if re.fullmatch(r'(?:\w*cite\w*)',n,re.I):return 'CITATION'
    if re.fullmatch(r'\w*ref|\w*refrange|newreferencetoappendix',n,re.I):return 'REFERENCE'
    if n in ('usepackage','RequirePackage','documentclass','url','path','href','hypersetup','newenvironment','renewenvironment'):return 'CONFIG'
    return ''
def scan(raw,log,rev):
    starts=[0]+[m.end() for m in re.finditer('\n',raw)]
    line=lambda pos:bisect_right(starts,pos)
    errors=lambda pos,k,d:log('ERROR',k,line(pos),d)
    groups=defaultdict(list);defs=set();packs=[];cls=[];refs=set();labels=set();cites=Counter()
    def add(k,v,i):groups[k].append((v,line(i)))
    def inert(m):
        x=m[0]
        if x.startswith('%'):
            prior=raw[raw.rfind('\n',0,m.start())+1:m.start()]
            if prior.strip() and (re.search(r'\d\s*$',prior) or (re.search(r'\w$',prior) and x[1:].strip() and not re.search(r'\\[A-Za-z@]+$',prior))):
                errors(m.start(),'RAW_PERCENT','possible bare percentage or hidden text')
            add('COMMENT',x,m.start())
        elif x.startswith(('\\begin','\\verb')):add('VERBATIM',x,m.start())
        else:return x
        return blank(x)
    s=re.sub(r'\\begin\{(verbatim\*?|lstlisting|minted|comment)\}[\s\S]*?\\end\{\1\}|\\verb\*?([^\w\n ])([^\n]*?)\2|\\[\\%]|%[^\n]*',inert,raw)
    body=list(s);exempt=[]
    def hide(a,b):
        body[a:b]=blank(s[a:b]);exempt.append((a,b))
    begin=re.search(r'\\begin\s*\{document\}',s)
    if begin:
        add('PREAMBLE',s[:begin.start()],0);hide(0,begin.end())
    for m in DEFS.finditer(s):
        defs.add(m[1]);i=m.end()
        i+=re.match(r'(?:\s*#\d)*',s[i:]).end()
        opt,p,_=arguments(s,i)
        if p:
            add('DEFINITION',s[m.start():p[2]],m.start());hide(m.start(),p[2])
        else:errors(m.start(),'DEFINITION','cannot read macro '+m[1])
    for m in re.finditer(r'\\begin\{overpic\}',s):
        opt,p,_=arguments(s,m.end())
        if p:add('PATH',('overpic',opt,p[0]),m.start());hide(m.end(),p[2])
    for m in re.finditer(r'\\([A-Za-z@]+)(\*?)',s):
        name=m[1];k=kind(name)
        if not k:continue
        opt,p,i=arguments(s,m.end())
        if name=='hyperref' and opt:
            refs.add(opt[0]);add(k,('hyperref',opt[0]),m.start());hide(m.start(),i);continue
        if not p and name=='input':
            u=re.match(r'\s*([^\s{}]+)',s[i:])
            if u:p=(u[1],i+u.start(1),i+u.end())
        if not p:continue
        value,_,end=p
        if name.lower().endswith('refrange') or name in ('import','subimport'):
            extra=group(s,end)
            if extra:value+=','+extra[0];end=extra[2]
            else:errors(m.start(),'ARGUMENT',name)
        if name=='documentclass':cls.append(value)
        if name in ('usepackage','RequirePackage'):packs.extend(w.strip() for w in value.split(','))
        if k in ('CITATION','REFERENCE'):value=','.join(w.strip() for w in value.split(','))
        if k=='LABEL':labels.add(value)
        if k=='CITATION':cites[name+m[2]]+=1
        if k=='REFERENCE':refs.update(value.split(','))
        add(k,(name+m[2],opt,value),m.start());hide(m.start(),end)
    ranges=sorted(exempt);j=0;until=-1
    env=[];br=[];square=[];math=[];start=0
    def mode(opening,name,m):
        nonlocal start
        if opening:
            if not math:start=m.start()
            math.append((name,m.start()))
        elif not math or math[-1][0]!=name:errors(m.start(),'MATH_BALANCE','unexpected '+name)
        else:
            math.pop()
            if not math:
                add('MATH',s[start:m.end()],start);hide(start,m.end())
    for m in TOK.finditer(s):
        t=m[0];i=m.start()
        while j<len(ranges) and ranges[j][0]<=i:
            until=max(until,ranges[j][1]);j+=1
        if t.startswith(('\\begin','\\end')) and '{' in t:
            op=t.startswith('\\begin');name=t.split('{',1)[1][:-1]
            hide(i,m.end());add('ENV',('begin' if op else 'end',name),i)
            if op:env.append((name,i))
            elif not env or env[-1][0]!=name:errors(i,'ENV_BALANCE','unexpected end '+name)
            else:env.pop()
            if name.rstrip('*') in MATH:mode(op,name,m)
        elif t in ('\\(','\\['):mode(True,t,m)
        elif t in ('\\)','\\]'):mode(False,{'\\)':'\\(','\\]':'\\['}[t],m)
        elif t in ('$','$$'):mode(not math or math[-1][0]!=t,t,m)
        elif t=='\\':errors(i,'DANGLING_BACKSLASH','end of line')
        elif t.startswith('\\'):continue
        elif t in ('{','['):
            (br if t=='{' else square).append((t,i))
        elif t in ('}',']'):
            stack=br if t=='}' else square
            if not stack:errors(i,'BRACKET_BALANCE','unexpected '+t)
            else:stack.pop()
        elif i<until:continue
        elif t=='_' and not math:errors(i,'RAW_UNDERSCORE','escape _')
        elif t=='&' and not any(n.rstrip('*') in ALIGN for n,_ in env):errors(i,'RAW_AMPERSAND','escape &')
        elif t=='#':errors(i,'RAW_HASH','escape #')
        elif t in '，。；、？！：“”‘’（）【】':errors(i,'CJK_PUNCT',t)
    for name,pos in env:errors(pos,'ENV_BALANCE','missing end '+name)
    for name,pos in br+square:errors(pos,'BRACKET_BALANCE','unclosed '+name)
    for name,pos in math:errors(pos,'MATH_BALANCE','unclosed '+name)
    wrap=[]
    for m in re.finditer(r'\\(textcolor|'+re.escape(rev)+r')\b',s):
        if any(a<=m.start()<b for a,b in ranges):continue
        options,p,_=arguments(s,m.end());color=''
        if m[1]=='textcolor' and p:
            color=''.join(options)+p[0];hide(m.start(),p[2]);p=group(s,p[2])
        if not p or not p[0].strip():errors(m.start(),'REVISION_WRAPPER','missing highlighted text');continue
        wrap.append((m[1],color,p[1],p[2]-1))
    plain=re.sub(r'\\[A-Za-z@]+\*?|\\.',lambda m:blank(m[0]),''.join(body))
    profile=dict(documentclass=cls,packages=packs,macros=sorted(defs),citation_macros=dict(cites),booktabs=dict(package='booktabs' in packs,**{k:len(re.findall(r'\\'+k+r'\b',s)) for k in ['toprule','midrule','bottomrule','cmidrule']}))
    uses=Counter(m[1] for m in re.finditer(r'\\([A-Za-z@]+)',s))
    return dict(groups=groups,refs=refs,labels=labels,line=line,plain=plain,wrap=wrap,profile=profile,uses=uses)

def lexicon():
    data=json.loads(LEX.read_text(encoding='utf8'))
    lex={}
    for item in data['entries']:
        for form in item['forms']:lex[form]=(item['tier'],item['term'])
    return lex
def style(old,new,log,args):
    lex=lexicon()
    def tokenize(x):return [(m[0].lower(),m.start()) for m in WORDS.finditer(x['plain'])]
    x,y=map(tokenize,(old,new));novel=set()
    match=SequenceMatcher(None,[z[0] for z in x],[z[0] for z in y],autojunk=False)
    for action,_,__,a,b in match.get_opcodes():
        if action in ('insert','replace'):novel.update(range(a,b))
    if args.mode=='revision':
        miss=next((i for i in sorted(novel) if not any(a<=y[i][1]<b for _,_,a,b in new['wrap'])),None)
        if miss is not None:log('ERROR','UNTRACKED',new['line'](y[miss][1]),'new words outside highlight')
        if old['plain']!=new['plain'] and not new['wrap']:log('ERROR','REVISION_WRAPPER',1,'no highlight')
    def hits(obj,words):
        data=obj['plain'];breaks=[m.end() for m in re.finditer(r'\n[ \t]*\n+',data)]
        counts=Counter();marks=[]
        for i,(w,pos) in enumerate(words):
            for width in (4,3,2,1):
                if i+width>len(words):continue
                phrase=' '.join(t for t,_ in words[i:i+width])
                if phrase not in lex:continue
                if width>1 and not re.fullmatch(r'[a-zA-Z \t\n]+',data[pos:words[i+width-1][1]]):continue
                tier,key=lex[phrase];p=bisect_right(breaks,pos)
                counts[key,p]+=1;marks.append((tier,key,p,i,pos,width))
                break
        return counts,marks
    orig,_=hits(old,x);counts,marks=hits(new,y)
    grouped=defaultdict(list)
    for tier,key,p,i,pos,w in marks:
        if not any(k in novel for k in range(i,i+w)):continue
        if tier==4 and (counts[key,p]<3 or counts[key,p]<=orig[key,p]):continue
        grouped[tier,key,p].append(new['line'](pos))
    for (tier,key,p),lines in grouped.items():
        level={1:'WARN-Tier1',2:'INFO-Tier2',3:'INFO-Tier3',4:'INFO-Tier4'}[tier]
        log(level,'STYLE',lines[0],dict(term=key,lines=sorted(set(lines)),new_occurrences=len(lines),paragraph_total=counts[key,p],accepted=key in args.accept_tier1))
def compare(old,new,log,args,declared):
    for macro in sorted(declared-{args.revision_macro,'textcolor'}):
        if old['uses'][macro]!=new['uses'][macro]:log('ERROR','MACRO_USE',1,macro)
    for k in sorted(set(old['groups'])|set(new['groups'])):
        a=old['groups'][k];b=new['groups'][k]
        before=Counter(x for x,_ in a);after=Counter(x for x,_ in b)
        for delta,locs,side in [(before-after,a,'before'),(after-before,b,'after')]:
            for key,n in delta.items():
                ln=next(i for v,i in locs if v==key)
                log('ERROR',k,ln,dict(side=side,change='lost' if side=='before' else 'added',count=n,identifier=str(key)[:180] if k in ['LABEL','PATH','REFERENCE','CITATION','ENV'] else k))
        if k in ('ENV','MATH') and before==after and [x for x,_ in a]!=[x for x,_ in b]:log('ERROR',k+'_ORDER',1,'changed order')
    def sig(x):return Counter((n,c) for n,c,_,_ in x['wrap'])
    if sig(old)-sig(new):log('ERROR','REVISION_WRAPPER',1,'removed or changed existing highlighter')
    added=sig(new)-sig(old)
    if args.mode=='clean' and added:log('ERROR','REVISION_WRAPPER',1,'new revision markup in clean mode')
    for name,color in added:
        if name=='textcolor':
            if color!='blue' and (name,color) not in sig(old):log('ERROR','REVISION_COLOR',1,'unexpected color '+color)
            if not ({'xcolor','color','textcolor'}&declared or sig(old)[name,color]):log('ERROR','REVISION_UNDEFINED',1,name)
        elif name not in declared and not sig(old)[name,color]:log('ERROR','REVISION_UNDEFINED',1,name)
    if old['profile']['booktabs']!=new['profile']['booktabs']:log('ERROR','BOOKTABS',1,'rules changed')
    style(old,new,log,args)
def smoke(file):
    exe=shutil.which('chktex')
    with tempfile.TemporaryDirectory() as td:
        if exe:
            cmd=[exe,'-q','-I0','-n1','-n8','-n24',str(file.resolve())]
        else:
            exe=shutil.which('pdflatex') or shutil.which('latexmk')
            if not exe:return dict(ok=False,reason='chktex, pdflatex and latexmk unavailable')
            cmd=[exe]+(['-pdf'] if 'latexmk' in Path(exe).stem else [])+['-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-output-directory='+td,str(file.resolve())]
        result=subprocess.run(cmd,cwd=td if 'chktex' in exe.lower() else file.parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60,stdin=subprocess.DEVNULL,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        return dict(ok=result.returncode==0,tool=Path(exe).name,exit=result.returncode)
def read(p):return p.read_text(encoding='utf-8-sig')
def run(args):
    a,b=Path(args.original),Path(args.revised);issues=[];profiles={}
    def callback(file):
        def log(level,code,line,detail):issues.append(dict(level='['+level+']',file=file,line=line,code=code,detail=detail))
        return log
    if not a.exists() or not b.exists() or a.is_dir()!=b.is_dir():raise ValueError('supply two files or two project directories')
    if a.is_dir():
        def catalog(p):return {f.relative_to(p).as_posix():f for f in p.rglob('*.tex') if f.is_file() and not f.is_symlink()}
        old,new=catalog(a),catalog(b)
    else:old,new={b.name:a},{b.name:b}
    if not old or not new:raise ValueError('empty source set')
    pairs=[];declared=set();sets=[[set(),set()] for _ in range(2)]
    for file in sorted(set(old)|set(new)):
        cb=callback(file)
        if file not in old or file not in new:cb('ERROR','FILE_SET',1,'missing or new TeX file');continue
        x,y=read(old[file]),read(new[file])
        before=scan(x,lambda *a:None,args.revision_macro)
        after=scan(y,cb,args.revision_macro)
        profiles[file]=dict(before=before['profile'],after=after['profile'])
        declared.update(before['profile']['packages']+before['profile']['macros'])
        for i,obj in enumerate([before,after]):
            sets[i][0].update(obj['refs']);sets[i][1].update(obj['labels'])
        if x!=y:pairs.append((file,before,after))
    if args.preamble:
        p=scan(read(Path(args.preamble)),lambda *a:None,args.revision_macro)['profile']
        declared.update(p['packages']+p['macros']);profiles['_context']=p
    for file,before,after in pairs:compare(before,after,callback(file),args,declared)
    missing=[refs-labels for refs,labels in sets]
    for key in sorted(missing[1]-missing[0]):callback('project')('ERROR','NEW_UNRESOLVED_REF',1,key)
    comp=None
    if args.compile_check and not any(x['level']=='[ERROR]' for x in issues):
        file=b/args.main if b.is_dir() else b
        if not file.is_file():raise ValueError('compile target missing')
        comp=smoke(file)
        if not comp['ok']:callback(str(file))('ERROR','COMPILE',1,comp)
    err=any(x['level']=='[ERROR]' for x in issues)
    warn=any(x['level']=='[WARN-Tier1]' and not x['detail']['accepted'] for x in issues)
    status=1 if err else 2 if warn else 0
    return dict(status=['PASS','FAIL','REVIEW'][status],exit_code=status,mode=args.mode,changed_files=[x[0] for x in pairs],profile=profiles,findings=issues,compile_check=comp,unresolved_existing=sorted(missing[1]&missing[0])),status
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('original');p.add_argument('revised')
    p.add_argument('--mode',choices=['clean','revision'],default='clean')
    p.add_argument('--revision-macro',default='rev');p.add_argument('--preamble')
    p.add_argument('--compile-check',action='store_true');p.add_argument('--main',default='main.tex')
    p.add_argument('--accept-tier1',action='append',default=[],metavar='REVIEWED_TERM')
    args=p.parse_args()
    try:res,code=run(args)
    except Exception as exc:res=dict(status='FAIL',exit_code=1,findings=[dict(level='[ERROR]',code='INPUT_OR_TOOL',detail=str(exc))]);code=1
    print(json.dumps(res,ensure_ascii=True,indent=2));return code
if __name__=='__main__':sys.exit(main())
