"""Exercise the installed-in-tree checker on invented input and print a compact view of its JSON."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

CHECK = Path(__file__).resolve().parents[1] / 'skill/academic-writing-cv-robotics/scripts/check_latex_safety.py'


def main():
    before = r'We follow prior work~\citep{smith2024}.'
    after = r'We delve into prior work~\cite{smith2024}.'
    with tempfile.TemporaryDirectory() as folder:
        a, b = (Path(folder) / name for name in ('original.tex', 'revised.tex'))
        a.write_text(before + '\n', encoding='utf-8')
        b.write_text(after + '\n', encoding='utf-8')
        result = subprocess.run([sys.executable, str(CHECK), str(a), str(b), '--mode', 'clean'],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        data = json.loads(result.stdout.decode('utf-8'))
    findings = data['findings']
    if (result.returncode != 1 or data['status'] != 'FAIL' or
            [f['code'] for f in findings] != ['CITATION', 'CITATION', 'STYLE'] or
            findings[-1]['level'] != '[WARN-Tier1]' or findings[-1]['detail']['term'] != 'delve'):
        raise RuntimeError('Unexpected demo result. Inspect the checker before publishing.')
    print('- ' + before)
    print('+ ' + after)
    for f in findings:
        d = f['detail']
        change = d['change'] + ' ' + d['identifier'] if f['code'] == 'CITATION' else d['term']
        print('{} {}:{} {} {}'.format(f['level'], f['file'], f['line'], f['code'], change))
    print('{} (checker exit {})'.format(data['status'], data['exit_code']))


if __name__ == '__main__':
    main()
