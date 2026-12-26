"""Verify the single displayed sentence per case and optional original source spans."""
import argparse,hashlib,json,re
from pathlib import Path
from collections import Counter
from acquire import REPO,D,A,load,sha

def check_bank(skill):
    bank=(skill/'references/exemplar_bank.md').read_text(encoding='utf8')
    entries=load(skill/'references/evidence/provenance.json')
    cases=re.split('(?m)^### ',bank)[1:]
    assert len(cases)==len(entries)==138
    lengths=[]
    digests=set()
    for case,entry in zip(cases,entries):
        quotes=re.findall(r'(?m)^> (.+)$',case)
        assert case.count('**Before')==case.count('**After')==len(quotes)==1,entry['case_id']
        assert entry['case_id'] in case and 'https://arxiv.org/abs/'+entry['arxiv_id']+')' in case
        e=entry['excerpt']
        assert 0<=e['target_index']<len(entry['targets'])
        target=entry['targets'][e['target_index']]
        assert target['section'] in case and target['file']+' L'+str(target['line']) in case
        sentence=quotes[0].strip()
        assert e['sha256']==sha(sentence.encode()) and len(sentence)==e['length']
        assert 0<=e['offset'] and e['offset']+len(sentence)<=target['end']-target['start']
        assert 8<=len(sentence.split())==e['words']<=24
        assert sentence.endswith(('.','?','!')) and not re.search(r'[.!?]\s+[A-Z]',sentence)
        lengths.append(e['words'])
        digests.add(e['sha256'])
    assert len(digests)==138 and bank.count('\n> ')==138
    return lengths
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--sources',action='store_true',help='require exact TeX sources in the external cache')
    p.add_argument('--one',help='verify a single public arXiv ID')
    opts=p.parse_args()
    evidence=REPO/'skill/academic-writing-cv-robotics/references/evidence'
    check_bank(evidence.parent.parent)
    cases=load(evidence/'provenance.json')
    papers={q['paper']:q for q in cases}
    assert len(cases)==138 and len(papers)==120
    assert set(Counter(q['venue'] for q in papers.values()).values())=={8}
    assert sum(q['year']<=2022 for q in papers.values())==80
    assert len({x['case_id']for x in cases})==138
    assert len({x['arxiv_id'] for x in papers.values()})==120
    selection=A/'sample.json'
    if selection.is_file():
        assert {'P%03d'%q['id']:q['arxiv_id'] for q in load(selection)}=={k:q['arxiv_id'] for k,q in papers.items()}
    hits=0
    for case in cases:
        a=case['arxiv_id']
        assert re.fullmatch(r'\d{4}\.\d{4,5}',a) and papers[case['paper']]['arxiv_id']==a
        if opts.one and a!=opts.one:continue
        for j,target in enumerate(case['targets']):
            assert re.fullmatch(r'\d{4}\.tex',target['file'])
            assert re.fullmatch('[0-9a-f]{64}',target['sha256']) and 0<=int(target['start'])<int(target['end'])
            if opts.sources:
                b=(D/'phase1/sources'/a/target['file']).read_text(encoding='utf8',errors='replace')
                assert b.count('\n',0,target['start'])+1==target['line']
                assert sha(b[target['start']:target['end']].encode())==target['sha256'],(case['case_id'],a)
                e=case['excerpt']
                if j==e['target_index']:
                    span=' '.join(b[target['start']:target['end']].split())
                    sample=span[e['offset']:e['offset']+e['length']]
                    assert sha(sample.encode())==e['sha256'],case['case_id']
            hits+=1
    assert hits>0
    print(len(papers),'papers,',len(cases),'pairs,',hits,'verified text spans' if opts.sources else 'span locators checked (no original texts loaded)')
if __name__=='__main__':main()
