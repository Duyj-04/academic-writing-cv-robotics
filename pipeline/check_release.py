"""Fail closed on private text, unexpected data, large artifacts or a broken skill copy."""
import csv,hashlib,json,re,sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree as ET
from check_readings import check_bank
CHARTS={'assets/lexical_drift.svg','assets/citation_macros.svg'}
def check_chart(text):
    root=ET.fromstring(text)
    assert root.tag=='{http://www.w3.org/2000/svg}svg'
    allowed={'width','height','viewBox','role','x','y','fill','rx','font-family','font-size','font-weight','text-anchor'}
    for node in root.iter():
        assert node.tag in {'{http://www.w3.org/2000/svg}'+tag for tag in ('svg','rect','title','desc','text','g')}
        assert set(node.attrib)<=allowed and not any('url(' in value.lower() for value in node.attrib.values())
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skill/academic-writing-cv-robotics'
# Compose the literals so the scanner does not flag its own patterns.
reject=[
    r'(?i)\b[A-Z]:[\\/]',r'(?i)(?:/[U]sers/|/[h]ome/)[^/ \n]+/',
    '16'+'860','api'+'_key','mail'+'to:',
    r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
    r'(?:gh[pousr]_|github_pat_|sk-)[a-zA-Z0-9_-]{16,}',
    r'-----BEGIN [A-Z ]*PRIVATE KEY-----',r'AKIA[0-9A-Z]{16}',
    r'(?i)(?:password|access_token|client_secret)\s*[:=]\s*["\x27][^"\x27]{6,}'
]
def check():
    if not __debug__:raise RuntimeError('run without optimization')
    files=[];issues=[];total=0
    for p in ROOT.rglob('*'):
        rel=p.relative_to(ROOT)
        if '.git' in rel.parts:continue
        if p.is_symlink():issues.append((str(rel),'symlink'));continue
        if not p.is_file():continue
        files.append(p);total+=p.stat().st_size
        if (rel.as_posix() not in CHARTS and p.name not in ['.gitignore','LICENSE','.gitattributes'] and p.suffix.lower() not in {'.md','.py','.html','.json','.txt','.csv'}) or p.stat().st_size>=1024*1024:
            issues.append((str(rel),'file type or size'))
        if set(x.lower() for x in rel.parts)&{'raw','sources','records','downloads','cache','outputs','work','__pycache__'}:issues.append((str(rel),'private path'))
        try:text=p.read_text(encoding='utf-8-sig')
        except UnicodeError:issues.append((str(rel),'non-UTF8'));continue
        if '\0' in text:issues.append((str(rel),'binary'))
        if rel.as_posix() in CHARTS:check_chart(text)
        for i,rx in enumerate(reject):
            if re.search(rx,str(rel)+'\n'+text,re.I):issues.append((str(rel),'private pattern '+str(i)))
        if p.suffix=='.json':
            j=json.loads(text)
            if re.search(r'"(verbatim|full_text|abstract_text|blocks|paragraphs)"\s*:',text):issues.append((str(rel),'paper text field'))
        if p.suffix=='.md':
            for ref in re.findall(r'\]\(([^)\s]+)\)',text):
                if ref.startswith(('https://','http://','#')):continue
                dest=(p.parent/ref.split('#')[0]).resolve()
                if not dest.is_relative_to(ROOT) or not dest.is_file():issues.append((str(rel),'link '+ref))
    assert not issues,issues
    assert {x.relative_to(ROOT).as_posix() for x in files if x.is_relative_to(ROOT/'data')}=={'data/corpus_manifest.csv'}
    with (ROOT/'data/corpus_manifest.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
    assert set(rows[0])==set('arxiv_id title venue domain venue_type year era citations source_format word_count sections_parsed pages doi source_sha256 source_endpoint'.split())
    ids=[unquote(r['arxiv_id']) for r in rows]
    assert len(set(ids))==len(rows)==1323 and all(re.fullmatch(r'\d{4}\.\d{4,5}',a)for a in ids)
    assert Counter(r['source_format'] for r in rows)=={'tex':978,'html':325,'pdf':20}
    assert all(int(r['sections_parsed'])>=4 for r in rows)
    assert len({r['venue']for r in rows})==15
    for name in ['metrics_summary.json','lexical_drift_report.json','latex_conventions.json']:
        assert (ROOT/'analysis'/name).read_bytes()==(SKILL/'references/evidence'/name).read_bytes()
    quotes=check_bank(SKILL)
    for name in ('README.md','README_CN.md'):
        text=(ROOT/name).read_text(encoding='utf8')
        assert all(']('+path+')' in text for path in CHARTS)
        assert 'analysis/summary.html' not in text
        assert all((ROOT/path).is_file() for path in CHARTS)
    assert all(q.get('fixture')=='synthetic' for q in json.loads((SKILL/'scripts/fixtures.json').read_text(encoding='utf8')))
    main=(SKILL/'SKILL.md').read_text(encoding='utf8')
    assert main.startswith('---\nname: academic-writing-cv-robotics\n') and 'check_latex_safety.py' in main and 'never bulk-load' in main
    print(json.dumps(dict(files=len(files),bytes=total,largest=max(p.stat().st_size for p in files),papers=len(rows),short_quotes=len(quotes),private_matches=0,passed=True)))
if __name__=='__main__':check()
