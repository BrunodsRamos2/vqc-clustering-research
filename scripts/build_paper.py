"""Compile the multi-file article in isolation, then atomically publish outputs."""
from pathlib import Path
import subprocess,shutil,os,tempfile
ROOT=Path(__file__).resolve().parents[1];paper=ROOT/'paper';env=os.environ.copy();env['PATH']='/Library/TeX/texbin:'+env['PATH']
with tempfile.TemporaryDirectory(prefix='uqkl-paper-') as temp:
    build=Path(temp)/'paper'
    shutil.copytree(paper,build)
    for command in [['pdflatex','-halt-on-error','-interaction=nonstopmode','elsarticle-template-num.tex'],['bibtex','elsarticle-template-num'],['pdflatex','-halt-on-error','-interaction=nonstopmode','elsarticle-template-num.tex'],['pdflatex','-halt-on-error','-interaction=nonstopmode','elsarticle-template-num.tex']]:
        p=subprocess.run(command,cwd=build,env=env,capture_output=True,text=True)
        if p.returncode:print(p.stdout[-7000:]);print(p.stderr);raise SystemExit(p.returncode)
    for suffix in ['pdf','aux','bbl','blg','log']:
        source=build/f'elsarticle-template-num.{suffix}'
        target=paper/source.name;pending=paper/(source.name+'.pending')
        shutil.copy2(source,pending);pending.replace(target)
print(paper/'elsarticle-template-num.pdf')
