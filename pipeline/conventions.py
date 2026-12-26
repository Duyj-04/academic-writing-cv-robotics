from measures import *
FAMILIES={'IEEE':['T-RO','IJRR','RA-L','ICRA','IROS','TPAMI'],'CV':['CVPR','ICCV','ECCV'],'ML':['NeurIPS','ICML','ICLR'],'other':['RSS','CoRL','IJCV']}
def family(r):return next(k for k,v in FAMILIES.items() if r['venue'] in v)
REF=r'\\([a-zA-Z]*[rR]ef|newreferencetoappendix|maintoappref)\*?\s*\{([^{}]+)\}'
FORMS={'fig':r'(Fig\.|Figure|Figs\.|Figures)','sec':r'(Sec\.|Section|Secs\.|Sections)','tab':r'(Tab\.|Table|Tabs\.|Tables)','app':r'(App\.|Appendix|Appendices)','eq':r'(Eq\.|Equation|Eqs\.|Equations)'}
def terminal(x):
    s=re.sub(r'\\(?:label|tag|nonumber|notag|qedhere|vspace|hspace|quad|qquad|end)\*?(?:\{[^{}]*\})?|\\[!;,: ]|\\\\(?:\[[^]]*\])?', '',x).rstrip()
    s=re.sub(r'\\(?:text|mbox)\{([.,;:])\}\s*$',r'\1',s)
    return {'.':'period',',':'comma',';':'semicolon',':':'colon'}.get(s[-1:],'other')
def counttex(r):
    a=r['arxiv_id'];assert r['source_format']=='tex'
    raw=load(P/'records'/(a+'.json'));files={};nums={}
    for z in raw['entries']:
        if z['keep'] and z['file'].endswith('.tex'):
            b=(S/a/z['file']).read_bytes();assert sha(b)==z['sha256']
            files[z['name']]=scrub(b.decode('utf8','replace').replace('\r\n','\n').replace('\r','\n'))
            nums[z['name']]=int(z['file'][:4])
    root,used,missing,lines=expand(files,nums,r['title'])
    assert root==raw['root'] and not missing
    pre='\n'.join(s for n,i,s in lines).split(r'\begin{document}',1)[0]
    cls=re.search(r'\\documentclass\s*(?:\[[^]]*\])?\s*\{([^}]+)\}',pre)
    docclass=cls[1].split('/')[-1] if cls else 'unknown'
    packages=sorted(set(re.findall(r'\\(?:usepackage|RequirePackage)(?:\[[^]]*\])?\{[^}]*?\b((?:neurips|nips|icml|iclr|cvpr|iccv|eccv)[\w-]*)',pre,re.I)))
    counts=Counter()
    blocks=raw['blocks']
    s='\n'.join(b['tex'] for b in blocks)
    titles=[x['heading'] for x in raw['headings'] if x['level']==4]
    for t in titles:counts['paragraph_'+terminal(t)]+=1
    counts['paragraph_n']=len(titles)
    for m in re.finditer(CITERX,s):
        k=m[1]
        counts['cite_all']+=1;counts['citation_'+k]+=1
        if k.lower() in ('cite','citep','citet'):counts['core_'+k.lower()]+=1
        if s[:m.start()].rstrip().endswith('~'):counts['cite_tilde']+=1
    for m in re.finditer(REF,s):
        k=m[1]
        before=s[max(0,m.start()-35):m.start()]
        counts['refs']+=1;counts['ref_'+k]+=1
        if before.rstrip().endswith('~'):counts['ref_tilde']+=1
        if re.search('appendix|appendices|app\\.',before[-14:],re.I) or re.search(r'^(?:app|appendix|supp|suppl)(?:[.:\-_]|$)',m[2],re.I) or 'app' in k.lower():
            counts['appendix_proxy']+=1
        if k!='ref':continue
        for typ,rx in FORMS.items():
            h=re.search(r'\b'+rx+r'([~\s]*)$',before,re.I)
            if h:
                form=h[1].lower()
                counts[typ+'_explicit']+=1
                if '~' in h[2]:counts[typ+'_tilde']+=1
                if form in ('fig.','figure','sec.','section','tab.','table','eq.','equation','app.','appendix'):
                    counts[form+'_n']+=1
                    if '~' in h[2]:counts[form+'_tilde']+=1
                break
    stripped=re.sub(FLOAT,' ',s)
    for m in re.finditer(DISPLAY,stripped):
        body=mathbody(m)
        counts['display']+=1;counts['display_'+terminal(body)]+=1
    counts['inline']=sum(1 for m in re.finditer(INLINE,re.sub(DISPLAY,' ',stripped)))
    for name in ['eg','ie','etal']:
        hits=list(re.finditer(r'\\'+name+r'\b',s))
        counts[name+'_uses']=len(hits)
        counts[name+'_slashspace']=sum(s[m.end():m.end()+2]=='\\ ' for m in hits)
        defs=list(commands(pre,r'\\(?:(?:re)?newcommand|providecommand|def)\*?\s*\{?\\'+name+r'\b\}?\s*\{'))
        if defs:
            counts[name+'_defined']=1
            if re.search(r'\\(?:emph|textit|itshape|it|em)\b',defs[-1][1]):counts[name+'_italic_def']=1
    counts['booktabs_pkg']=int(bool(re.search(r'\\usepackage(?:\[[^]]*\])?\{[^}]*\bbooktabs\b',pre)))
    for block in blocks:
        for m in re.finditer(FLOAT,block['tex']):
            if 'table' not in m[1]:continue
            t=m[2];counts['tables_all']+=1
            if block['tag']!='E':continue
            counts['exp_tables']+=1
            captions=' '.join(arg for _,arg,_ in commands(t,CAP))
            desc=' '.join(re.sub(r'\\(?:textbf|underline|emph|textit|color|small|footnotesize)\b|[{}]',' ',captions.lower()).split())
            for word,label in [(r'bold(?:face|ed)?','bold'),(r'underlin(?:e|ed|ing)','underline')]:
                # Narrow direct statements only. Do not infer rank from decimal magnitude.
                best=r'(?<!second )(?<!second-)\bbest(?: performing)?(?: (?:scores?|methods?|results?|values?|numbers?|performance|entries|accuracy|ones?))?'
                if re.search(best+r' (?:is |are |in |shown |marked |highlighted |indicated |using |with |denoted |by |reported |the |typeset |written |printed |presented |as |set )*\b'+word+r'\b',desc) or re.search(r'\b'+word+r'(?: font| text| numbers?)? (?:marks?|indicates?|denotes?|shows?|highlights?|represents?) (?:the )?'+best+r'\b',desc):
                    counts['declared_best_'+label]+=1
            t=subcommands(t,CAP,lambda a:' ')
            for macro in ['toprule','midrule','bottomrule','textbf','underline','best','second','mathbf','bfseries','cellcolor','hline','cmidrule']:
                hits=len(re.findall(r'\\'+macro+r'\b',t))
                counts['table_'+macro+'_uses']+=hits
                if hits:counts['table_'+macro]+=1
            if all(re.search(r'\\'+k+r'\b',t) for k in ['toprule','midrule','bottomrule']):counts['table_trio']+=1
            for macro,word in [('textbf',r'bold(?:face|ed)?'),('underline',r'underlin\w*')]:
                if any(re.search(r'\d',arg) for _,arg,_ in commands(t,r'\\'+macro+r'\s*\{')):counts['numeric_'+macro]+=1
                if re.search(r'\bbest\b',captions,re.I) and re.search(r'\b'+word+r'\b',captions,re.I):counts['caption_best_and_'+macro]+=1
    return dict(arxiv_id=a,venue=r['venue'],family=family(r),root=root,docclass=docclass,packages=packages,counts=dict(counts))
def agg(rows):
    n=len(rows);cc=Counter();papers=Counter()
    for r in rows:
        cc.update(r['counts']);papers.update(k for k,v in r['counts'].items() if v)
    def share(k,den):return dict(n=cc[k],denominator=den,pct=pct(cc[k],den))
    rate={}
    for short,long in [('fig.','figure'),('sec.','section'),('tab.','table'),('eq.','equation'),('app.','appendix')]:
        den=cc[short+'_n']+cc[long+'_n']
        rate[short+'_short']=share(short+'_n',den)
        for f in [short,long]:rate[f+'_tilde']=share(f+'_tilde',cc[f+'_n'])
    for k in ['fig','sec','tab','eq','app']:rate[k+'_nbsp']=share(k+'_tilde',cc[k+'_explicit'])
    for k in ['cite','citep','citet']:rate[k]=share('core_'+k,sum(cc['core_'+t] for t in ['cite','citep','citet']))
    rate['cite_nbsp']=share('cite_tilde',cc['cite_all']);rate['ref_nbsp']=share('ref_tilde',cc['refs'])
    rate['inline_share']=share('inline',cc['inline']+cc['display'])
    rate['eqref_docs']=dict(n=papers['ref_eqref'],denominator=n,pct=pct(papers['ref_eqref'],n))
    rate['appendix_docs']=dict(n=papers['appendix_proxy'],denominator=n,pct=pct(papers['appendix_proxy'],n))
    rate['booktabs_docs']=share('booktabs_pkg',n)
    for k in ['display','paragraph']:
        for t in ['comma','period','semicolon','colon','other']:rate[k+'_'+t]=share(k+'_'+t,cc['display' if k=='display' else 'paragraph_n'])
    for k in ['table_trio','table_toprule','table_midrule','table_bottomrule','table_textbf','table_underline','numeric_textbf','numeric_underline','table_best','caption_best_and_textbf','caption_best_and_underline']:rate[k]=share(k,cc['exp_tables'])
    for k in ['eg','ie','etal']:
        rate[k+'_italic']=share(k+'_italic_def',cc[k+'_defined'])
        rate[k+'_slashspace']=share(k+'_slashspace',cc[k+'_uses'])
    for key in ('declared_best_bold','declared_best_underline'):rate[key]=share(key,cc['exp_tables'])
    return dict(n=n,docclasses=Counter(x['docclass'] for x in rows),packages=Counter(p for x in rows for p in x['packages']),total=cc,papers=papers,rates=rate)
def main():
    rows=[r for r in manifest() if r['source_format']=='tex']
    with ProcessPoolExecutor(4) as pool:items=list(pool.map(counttex,rows,chunksize=5))
    assert len(items)==978
    groups={k:agg([x for x in items if x['family']==k]) for k in FAMILIES}
    assert sum(g['n'] for g in groups.values())==978
    venues={k:agg([x for x in items if x['venue']==k]) for k in sorted({x['venue'] for x in items})}
    save(A/'latex_conventions.json',dict(scope='Phase 1 main-body TeX only. Literal macro tokens, no macro expansion. Template family is assigned by venue. Tables restricted to Experiments. Final punctuation per display environment.',family_map=FAMILIES,all=agg(items),families=groups,venues=venues))
    save(E/'tex_per_paper.json',items)
    print([(k,q['n'],q['total']['exp_tables'])for k,q in groups.items()])
if __name__=='__main__':main()
