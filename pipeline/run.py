"""Offline release checks by default. Full reconstruction requires explicit opt-in."""
import argparse,subprocess,sys
from pathlib import Path
here=Path(__file__).resolve().parent
def stage(file,*opts):
    subprocess.run([sys.executable,'-B','-X','utf8',str(file),*opts],check=True)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fetch',action='store_true')
    p.add_argument('--local-files',type=Path)
    opts=p.parse_args()
    stage(here/'check_release.py')
    if opts.fetch or opts.local_files:
        stage(here/'rebuild.py',*sys.argv[1:])
        stage(here/'analyze_corpus.py')
        stage(here/'select_sample.py')
        stage(here/'check_readings.py','--sources')
    else:stage(here/'check_readings.py')
    stage(here.parent/'skill/academic-writing-cv-robotics/scripts/test_latex_safety.py')
if __name__=='__main__':main()
