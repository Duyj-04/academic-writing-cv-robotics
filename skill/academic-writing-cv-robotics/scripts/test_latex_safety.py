"""Run command-line integration tests on local excerpts and controlled fault injections."""
from pathlib import Path
import sys,tempfile,subprocess,json,argparse,re
H=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--report',type=Path)
    p.add_argument('--smoke',action='store_true')
    args=p.parse_args()
    fixtures=json.loads((H/'fixtures.json').read_text(encoding='utf8'));tests=[]
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        def case(name,x,y,expect=0,code=None,options=()):
            a=root/'old.tex';b=root/'new.tex'
            if isinstance(x,dict):
                a=root/('old'+str(len(tests)));b=root/('new'+str(len(tests)))
                for d,z in [(a,x),(b,y)]:
                    d.mkdir()
                    for f,s in z.items():(d/f).write_text(s,encoding='utf8')
            else:
                a.write_text(x,encoding='utf8');b.write_text(y,encoding='utf8')
            r=subprocess.run([sys.executable,'-X','utf8',str(H/'check_latex_safety.py'),str(a),str(b),*options],capture_output=True,timeout=90)
            try:j=json.loads(r.stdout)
            except ValueError:raise RuntimeError(r.stderr.decode('utf8','replace')[:300])
            found=j['findings']
            ok=r.returncode==expect and j['exit_code']==expect and (code is None or any(code in (m['code'],m['level']) for m in found))
            if name.endswith('/valid'):
                profile=next(iter(j['profile'].values()))['after']
                ok=bool(ok and profile['documentclass'] and set(profile['citation_macros'])>={'cite','citep','citet'} and {'rev','vect'}<=set(profile['macros']) and profile['booktabs']['toprule']==1)
            if expect==2:ok=ok and any(m['line']==y[:y.index('delve')].count('\n')+1 for m in found if m['level']=='[WARN-Tier1]')
            tests.append(dict(case=name,expected=expect,actual=r.returncode,passed=ok,findings=found,compile=j.get('compile_check')))
            if not ok:print(name,expect,r.returncode,found[:3])
        for fixture in fixtures:
            label=fixture['name']+'/'
            parts=fixture['parts']
            src={x['role']:x['raw'] for x in parts}
            origin=src['edit'];edit=fixture['edit']
            pre='\n'.join(x['raw'] for x in parts if x['role']=='preamble')
            case(label+'literal_excerpt',pre+'\n'+origin,pre+'\n'+edit)
            # Assembled test frame. Every borrowed literal has its own source locator.
            base='\n'.join([pre,r'\usepackage{booktabs,xcolor}',r'\newcommand{\rev}[1]{\textcolor{blue}{#1}}',r'\def\vect#1{\mathbf{#1}}',r'\begin{document}',origin,
                src['cite']+' '+src['citep']+' '+src['citet']+' '+src['eqref'],r'\begin{equation} x_i = y^2. \label{'+src['eqref'].split('{',1)[1]+r' \end{equation}',r'\begin{tabular}{lc}\toprule A & B \\ \midrule 1 & 2\\ \bottomrule\end{tabular}',r'\end{document}'])
            case(label+'valid',base,base.replace(origin,edit))
            case(label+'revision',base,base.replace(origin,r'\rev{'+edit+'}'),options=['--mode','revision'])
            case(label+'delete_cite',base,base.replace(src['cite'],''),1,'CITATION')
            case(label+'macro_change',base,base.replace(r'\citep{',r'\cite{'),1,'CITATION')
            case(label+'underscore',base,base.replace(origin,edit+' model_name'),1,'RAW_UNDERSCORE')
            case(label+'environment',base,base.replace(r'\end{equation}',''),1,'ENV_BALANCE')
            case(label+'tier1',base,base.replace(origin,'We delve into the details.'),2,'[WARN-Tier1]')
            case(label+'eqref',base,base.replace(src['eqref'],r'\eqref{eq:bogus}'),1,'REFERENCE')
        for x,y,code in [
            (r'\citet{k}',r'\citep{k}','CITATION'),(r'\citep*[see][p. 2]{a,b}',r'\citep*[see][p. 2]{a,c}','CITATION'),
            (r'\citep{k} \citep{k}',r'\citep{k}','CITATION'),(r'\Cref{app:a,b}',r'\Cref{app:a,c}','REFERENCE'),
            (r'\label{x}',r'\label{y}','LABEL'),(r'\includegraphics[width=\linewidth]{f_1.png}',r'\includegraphics[width=\linewidth]{f_2.png}','PATH'),
            (r'\input{sec_a}',r'\input{sec_b}','PATH'),(r'\input sec_a',r'\input sec_b','PATH'),
            (r'$x_i$',r'$x_j$','MATH'),(r'\[a\]',r'\[a','MATH_BALANCE'),(r'\(x\)',r'\(y\)','MATH'),
            (r'\begin{align}x_i&=y\\a&=b\end{align}',r'\begin{align}x_i&=y\\a&=c\end{align}','MATH'),
            ('abc','abc [x','BRACKET_BALANCE'),('abc','abc {x','BRACKET_BALANCE'),('abc','abc $x','MATH_BALANCE'),('abc','abc & def','RAW_AMPERSAND'),
            ('abc','abc 50% of tests','RAW_PERCENT'),('abc','abc #1','RAW_HASH'),('abc','abc。','CJK_PUNCT'),('abc','abc\\','DANGLING_BACKSLASH'),
            (r'\toprule X',r'X','BOOKTABS'),(r'\def\abc{foo}',r'\def\abc{bar}','DEFINITION'),
            (r'\begin{a}\begin{b}\end{b}\end{a}',r'\begin{a}\begin{b}\end{a}\end{b}','ENV_BALANCE')]:
            case('guard/'+code+str(len(tests)),x,y,1,code)
        safe=r'A\_B \& C \#1 50\%. % fixed anchor'+'\n'+r'\verb|x_y| $\alpha_i$'
        case('escaped',safe,safe+' and a test.')
        case('no_new_warning','We delve here.','We delve here. Extra text.')
        case('tier2','Test.','A significant gain.',0,'[INFO-Tier2]')
        case('tier3','Test.','We utilize it.',0,'[INFO-Tier3]')
        case('tier4','Test.','We assess it. We assess it. We assess it again.',0,'[INFO-Tier4]')
        case('tier4_once','Test.','We demonstrate this.')
        assert not tests[-1]['findings']
        case('reviewed','Test.','We delve into it.',0,'[WARN-Tier1]',['--accept-tier1','delve'])
        rev=['--mode','revision'];head='\\usepackage{xcolor}\n\\begin{document}\n';tail='\n\\end{document}'
        case('revision_blue',head+'Test.'+tail,head+r'\textcolor{blue}{We test \emph{it}.}'+tail,options=rev)
        case('revision_unwrapped',head+'Test.'+tail,head+'We test it.'+tail,1,'UNTRACKED',rev)
        case('revision_undefined','Test.',r'\rev{We test.}',1,'REVISION_UNDEFINED',rev)
        case('revision_cite',head+r'See \citep{x}.'+tail,head+r'\textcolor{blue}{See \citet{x}.}'+tail,1,'CITATION',rev)
        case('revision_unclosed',head+'Test.'+tail,head+r'\textcolor{blue}{Test.'+tail,1,'BRACKET_BALANCE',rev)
        project={'main.tex':r'\documentclass{article}\begin{document}\input{app}\ref{app:x}\end{document}','app.tex':r'\appendix\section{More}\label{app:x}'}
        case('appendix_link',project,dict(project,**{'app.tex':r'\appendix\section{More}'}),1,'NEW_UNRESOLVED_REF')
        case('removed_file',project,{'main.tex':project['main.tex']},1,'FILE_SET')
        if args.smoke:
            x='\\documentclass{article}\n\\begin{document}\nWe test the model.\n\\end{document}\n'
            case('optional_tool',x,x.replace('test','compare'),options=['--compile-check'])
    result=dict(total=len(tests),passed=sum(t['passed'] for t in tests),cases=tests)
    print(result['passed'],'/',result['total'])
    if args.report:args.report.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    return int(result['passed']!=result['total'])
if __name__=='__main__':sys.exit(main())
