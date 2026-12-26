"""Parse restricted, untrusted arXiv TeX without interpreting macros."""
from acquire import *
from collections import Counter
from difflib import SequenceMatcher
import unicodedata,posixpath
TAGS=dict(A='Abstract',I='Introduction',R='Related Work',M='Method',E='Experiments',L='Limitations/Discussion',C='Conclusion')
def norm(s):
    return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
def words(s): return re.findall(r"[A-Za-z]+(?:['-][a-zA-Z]+)*",s)
def scrub(s):
    s=re.sub(r'(?<!\\)((?:\\\\)*)%.*',r'\1',s)
    return re.sub(r'\\begin\{comment\}.*?\\end\{comment\}|\\iffalse\b.*?\\fi\b',lambda m:'\n'*m[0].count('\n'),s,flags=re.S)
def expand(files,nums,title):
    def score(name):
        s=files[name]
        tokens=set(words(title.lower()))
        hit=tokens.intersection(words(s[:18000].lower()))
        return (not Path(name).stem.lower().startswith(('bare','sample','template','supp')),len(hit),len(s))
    root=max([n for n,s in files.items() if re.search(r'\\documentclass\b',s)],key=score)
    used=[]; missing=[]
    def walk(n,stack):
        if n in stack or len(used)>300: raise ValueError('input recursion')
        used.append(n)
        for i,line in enumerate(files[n].split('\n'),1):
            k=0
            for m in re.finditer(r'\\(?:input|include)\b\s*(?:\{([^}]+)\}|([^\s{}]+))',line):
                yield nums[n],i,line[k:m.start()]
                path=(m[1] or m[2]).strip()
                if not path.endswith('.tex'): path+='.tex'
                for base in [root,n,'']:
                    sub=posixpath.normpath(posixpath.join(posixpath.dirname(base),path))
                    if sub in files:
                        yield from walk(sub,stack+[n]); break
                else: missing.append(path)
                k=m.end()
            yield nums[n],i,line[k:]
    lines=list(walk(root,[]))
    return root,used,missing,lines
def plain(s):
    s=re.sub(r'\\(?:bl)?footnote(?:\[[^]]*\])?\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}', ' ',s)
    s=re.sub(r'(?m)^\s*\\(?:newlength|newcounter|renewenvironment|renewcommand|let\\|fontsize|setlength|oldthebibliography).*$', ' ',s)
    s=re.sub(r'\\begin\{(figure\*?|table\*?|tabular\*?|equation\*?|align\*?|algorithm\*?|gather\*?|multline\*?|IEEEkeywords|keywords|abstractdummy|displaymath|eqnarray\*?)\}.*?\\end\{\1\}', ' ',s, flags=re.S)
    s=re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)|\$\$.*?\$\$|(?<!\\)\$.*?(?<!\\)\$', ' ',s,flags=re.S)
    s=re.sub(r'\\(?:end|begin|label|[Cc]ite\w*|[Cc]?[a-z]*ref|url|vspace|hspace|includegraphics|subsection|subsubsection|paragraph|bibliographystyle|color|input|index)\*?\s*(?:\[[^]]*\]\s*)*\{(?:[^{}]|\{[^{}]*\})*\}', ' ',s)
    s=re.sub(r'\\[a-zA-Z@]+\*?|\\[^A-Za-z]|[{}~&]',' ',s)
    return '\n\n'.join(' '.join(p.split()) for p in re.split(r'\n\s*\n',s) if p.strip())
