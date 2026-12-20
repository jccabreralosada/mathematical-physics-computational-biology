"""Bootstrap checks; scientific/editorial validation expands with real content."""
import json
import re
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
PAGES = ('index','about','curriculum','study-guide','bibliography','glossary','template-preview')
GOV = ('project_instructions','technical_architecture','academic_standard','bibliography_protocol','assessment_protocol','development_workflow','curriculum','content_development_roadmap')
BASE = '/mathematical-physics-computational-biology/'
DENY = re.compile(r'(^|/)(\.env(?:\..*)?|events|assessments|evidence|snapshots|catalog|\.git|\.ssh)(/|$)|\.(pdf|zip|pem|key|docx|pptx)$',re.I)
SECRET = re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}')
def require(ok, msg):
    if not ok: raise ValueError(msg)
def source():
    data=json.loads((ROOT/'modules/manifest.json').read_text())
    modules=data['modules']
    expected=[f'M{i:02}' for i in range(1,21)]+[f'A{i:02}' for i in range(1,16)]+[f'B{i:02}' for i in range(1,6)]
    require(data['curriculum_version']=='3.1','curriculum version')
    require([m['id'] for m in modules]==expected,'module IDs')
    require(all(type(m['hours']) is int and m['hours']>0 and m['title'] and m['status']=='planned' for m in modules),'pilot manifest')
    require(sum(m['hours'] for m in modules)==2975,'total hours')
    table=(ROOT/'curriculum.qmd').read_text()
    for m in modules:
        require(f"| {m['id']} | {m['title']} | {m['hours']} | Planificado |" in table,'curriculum table mismatch: '+m['id'])
    for name in GOV: require((ROOT/f'docs/governance/{name}.md').is_file(),'missing governance '+name)
    for name in PAGES: require((ROOT/f'{name}.qmd').is_file(),'missing page '+name)
    for name in ('module','unit','lesson','lab'):
        require((ROOT/f'templates/{name}.qmd').is_file(),'missing template '+name)
    for name in ('module','lesson'):
        require(json.loads((ROOT/f'schemas/{name}.schema.json').read_text())['type']=='object','invalid schema '+name)
    lesson=(ROOT/'templates/lesson.qmd').read_text()
    for i in range(1,16): require(f'### {i}.' in lesson,'missing lesson section '+str(i))
    require('<details>' in lesson and '<summary>' in lesson,'missing practice solution')
    print('40 planned modules; 2975 hours; 8 governance documents; 7 pages')
def safety():
    for p in ROOT.rglob('*'):
        rel=p.relative_to(ROOT).as_posix()
        if rel.split('/')[0] in ('.git','_site','.quarto','__pycache__') or '__pycache__' in p.parts: continue
        require(not DENY.search(rel),'prohibited path: '+rel)
        if p.is_file():
            require(p.stat().st_size<10*1024*1024,'oversize source: '+rel)
            if p.suffix in ('.md','.qmd','.json','.yml','.yaml','.css'):
                s=p.read_text()
                require(not SECRET.search(s),'possible secret: '+rel)
                require(not re.search(r'libfile_[a-f0-9]{20,}|/workspace/scratch/|/mnt/data/|chat_files/',s),'private locator: '+rel)
    print('Source safety checks passed')
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]
    def handle_starttag(self, tag, attrs):
        for k,v in attrs:
            if k in ('href','src') and v: self.links.append(v)
def output():
    site=ROOT/'_site'
    require(site.is_dir(),'missing render')
    for name in PAGES: require((site/f'{name}.html').is_file(),'missing rendered page '+name)
    files=[p for p in site.rglob('*') if p.is_file()]
    total=sum(p.stat().st_size for p in files)
    require(total<=750*1024**2,'site exceeds 750 MiB')
    if total>500*1024**2: print('WARNING: >500 MiB')
    for p in files:
        rel=p.relative_to(site).as_posix()
        require(not DENY.search(rel) and not p.is_symlink(),'forbidden output: '+rel)
        require(rel.split('/')[0] in ('site_libs','assets') or rel in {f'{n}.html' for n in PAGES}|{'search.json','sitemap.xml','robots.txt','.nojekyll'},'unexpected output: '+rel)
        if p.suffix=='.html':
            parser=Links(); parser.feed(p.read_text())
            for link in parser.links:
                u=urlsplit(link)
                if u.scheme or u.netloc or not u.path: continue
                path=unquote(u.path)
                target=site/path[len(BASE):] if path.startswith(BASE) else (site/path.lstrip('/') if path.startswith('/') else p.parent/path)
                require(target.resolve().is_relative_to(site.resolve()),f'outside site: {link}')
                require(target.exists(),f'broken local reference {rel}: {link}')
    print(f'{len(files)} generated files, {total} bytes; local paths valid')
if __name__=='__main__':
    {'source':source,'safety':safety,'output':output}[sys.argv[1]]()
