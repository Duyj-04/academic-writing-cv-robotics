"""Local analysis paths and bounded text-only TeX archive reader."""
import csv, hashlib, io, json, os, re, tarfile, time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urlsplit
from http.client import HTTPException
from html import unescape

HERE=Path(__file__).resolve().parent
REPO=HERE.parent
ROOT=Path(os.environ.get('ACW_HOME',str(REPO.parent/(REPO.name+'-local')))).expanduser().resolve()
if ROOT.is_relative_to(REPO): raise RuntimeError('ACW_HOME must be outside the repository')
ROOT=ROOT/'outputs'
D=ROOT/'data'
A=ROOT/'analysis'
M=1024**2
def save(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    t=p.with_suffix(p.suffix+'.part')
    t.write_text(json.dumps(x,ensure_ascii=False,indent=1),encoding='utf8')
    t.replace(p)
def load(p):
    return json.loads(p.read_text(encoding='utf8'))
def delay(i,value):
    try: n=float(value)
    except (ValueError,TypeError):
        try: n=parsedate_to_datetime(value).timestamp()-time.time()
        except (ValueError,TypeError,AttributeError): n=0
    return max(2**(i+1),n)
def sha(b): return hashlib.sha256(b).hexdigest()
def unpack(b):
    keep={}; entries=[]; total=retained=0
    with tarfile.open(fileobj=io.BytesIO(b),mode='r|*') as ar:
        for m in ar:
            total+=m.size
            if total>300*M or len(entries)>=4000: raise ValueError('tar cap')
            name=str(PurePosixPath(m.name))
            entry=dict(name=name,size=m.size,keep=False,regular=m.isfile())
            entries.append(entry)
            if not m.isfile() or not name.lower().endswith(('.tex','.bib')): continue
            if '..' in name.split('/') or name.startswith('/') or '\\' in name or ':' in name or m.size>5*M: continue
            raw=ar.extractfile(m).read()
            if any(c<32 and c not in (9,10,12,13) for c in raw) or raw.startswith((b'%PDF',b'PK\x03\x04')): continue
            try: raw.decode('utf8')
            except UnicodeDecodeError:
                if sum(c>=128 for c in raw)>len(raw)*.04: continue
            retained+=m.size
            if retained>16*M or name in keep: raise ValueError('text cap/duplicate')
            keep[name]=raw
            entry.update(keep=True,sha256=sha(raw),file=f'{len(keep):04d}'+Path(name).suffix.lower())
    if not any(n.lower().endswith('.tex') for n in keep): raise ValueError('no TeX')
    return entries,keep
