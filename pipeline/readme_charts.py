"""Deterministic, self-contained README SVGs. Only the two public summary files are read."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
INK, MUTED, TEAL, BLUE, AMBER = '#142f3b', '#465d6b', '#08766a', '#325eb0', '#e3a64e'


def summary(name):
    return json.loads((ROOT / 'analysis' / name).read_text(encoding='utf-8'))


def box(x, y, w, h, color, r=0):
    return f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" rx="{r}" fill="{color}"/>'


def text(x, y, s, size=20, color=INK, weight=500, anchor='start'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')


def svg(name, height, title, description, content):
    data = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="940" height="{height}" viewBox="0 0 940 {height}" role="img">',
        f'<title>{escape(title)}</title>', f'<desc>{escape(description)}</desc>',
        box(1, 1, 938, height-2, '#f4f8f9', 16),
        '<g font-family="Arial, Helvetica, sans-serif">', *content, '</g>', '</svg>'
    ]
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / (name + '.svg')).write_bytes(('\n'.join(data) + '\n').encode())


def macros():
    data = summary('latex_conventions.json')['venues']
    out = [text(30, 39, 'Citation commands', 24, weight=700)]
    keys = ['cite', 'citep', 'citet']
    colors = [TEAL, BLUE, AMBER]
    for x, key, color in zip([546, 674, 806], keys, colors):
        out += [box(x, 23, 16, 16, color, 3), text(x+24, 39, '\\'+key, 19)]
    for j, v in enumerate(['NeurIPS', 'ICML', 'ICLR']):
        y = 75 + 72*j
        out.extend([text(30, y+24, v, 23, weight=700), text(30, y+46, f"n = {data[v]['n']} papers", 15, MUTED)])
        x = 200
        for key, color in zip(keys, colors):
            ratio = data[v]['rates'][key]['pct']
            length = ratio*7
            out.append(box(x, y, length, 46, color))
            if length>68:
                out.append(text(round(x+length/2, 1), y+30, f'{ratio:.1f}%', 20, '#fff', 700, 'middle'))
            x += length
    out.append(text(30, 305, 'Share of the three commands in TeX source, by occurrence. Small segments are unlabeled.', 17, MUTED))
    svg('citation_macros', 328, 'Citation commands by venue',
        'NeurIPS favors cite, ICML uses a mix, and ICLR favors citep.', out)


def drift():
    items = {x['term']:x['all'] for x in summary('lexical_drift_report.json')['style']}
    out = [text(30, 40, 'Word frequency', 24, weight=700),
           text(30, 66, 'Occurrences per million alphabetic tokens', 17, MUTED)]
    for x, label, color in [(528,'2019–2022',BLUE), (719,'2023–2026',TEAL)]:
        out.extend([box(x, 26, 16, 16, color, 3), text(x+24,42,label,19)])
    for i, term in enumerate(['underscore', 'intricate', 'pivotal', 'delve']):
        y=100+58*i
        s=items[term]
        old,new=s['early_ppm'],s['late_ppm']
        out.extend([text(30,y+20,term,21,weight=600),
                    box(201,y-3,old*7.4,12,BLUE,2),box(201,y+14,new*7.4,12,TEAL,2),
                    text(213+round(old*7.4),y+8,f'{old:.2f}',16,BLUE),
                    text(213+round(new*7.4),y+26,f'{new:.2f}',16,TEAL),
                    text(901,y+21,f'{new/old:.2f}×',23,INK,700,'end')])
    out.append(text(30,340,'Ratios use unrounded rates. A low starting frequency can produce a large ratio.',17,MUTED))
    svg('lexical_drift',364,'Word frequencies in two publication periods',
        'The four terms rose in all three domains. The unit is occurrences per million alphabetic tokens.',out)


if __name__=='__main__':
    macros()
    drift()
