"""Bootstrap checks; scientific/editorial validation expands with real content."""
import json
import re
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
try:
    from .navigation import expected as navigation_expected, catalog
except ImportError:
    from navigation import expected as navigation_expected, catalog

ROOT = Path(__file__).resolve().parents[1]
PAGES = ('index','about','curriculum','study-guide','bibliography','glossary','template-preview')
DEVELOPED = {m['id']:m for m in json.loads((ROOT/'modules/manifest.json').read_text())['modules'] if m['status']!='planned'}
PAGES += tuple(str(f.relative_to(ROOT).with_suffix('')) for mid in DEVELOPED for f in sorted((ROOT/'modules'/mid).rglob('*.qmd')))
DOWNLOADS = {f'labs/{mid}/{name}' for mid in DEVELOPED for name in (mid+'.ipynb','model.py','README.md')}
DOWNLOADS |= {f'labs/M06/{name}' for name in ('analysis.R','requirements.txt','report.qmd')}
DOWNLOADS.add('labs/M10/analysis.R')
DOWNLOADS.add('labs/M10/discovery_omics.py')
DOWNLOADS.add('labs/M07/discovery.py')
GOV = ('project_instructions','technical_architecture','academic_standard','bibliography_protocol','assessment_protocol','development_workflow','curriculum','content_development_roadmap')
BASE = '/mathematical-physics-computational-biology/'
DENY = re.compile(r'(^|/)(\.env(?:\..*)?|events|assessments|evidence|snapshots|catalog|\.git|\.ssh)(/|$)|\.(pdf|zip|pem|key|docx|pptx)$',re.I)
SECRET = re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}')
def require(ok, msg):
    if not ok: raise ValueError(msg)
def source():
    require(all(p.read_text()==content for p,content in navigation_expected().items()),'navigation out of date; run scripts/navigation.py')
    data=json.loads((ROOT/'modules/manifest.json').read_text())
    modules=data['modules']
    expected=[f'M{i:02}' for i in range(1,21)]+[f'A{i:02}' for i in range(1,16)]+[f'B{i:02}' for i in range(1,6)]
    require(data['curriculum_version']=='3.1','curriculum version')
    require([m['id'] for m in modules]==expected,'module IDs')
    require(all(type(m['hours']) is int and m['hours']>0 and m['title'] and m['status'] in ('in_review','planned') for m in modules),'pilot manifest')
    require(sum(m['hours'] for m in modules)==2975,'total hours')
    table=(ROOT/'curriculum.qmd').read_text()
    for m in modules:
        row = f"| {m['id']} | [{m['title']}](modules/{m['id']}/index.qmd) | {m['hours']} | En revisión |" if m["id"] in DEVELOPED else f"| {m['id']} | {m['title']} | {m['hours']} | Planificado |"
        require(row in table,'curriculum table mismatch: '+m['id'])
    for name in GOV: require((ROOT/f'docs/governance/{name}.md').is_file(),'missing governance '+name)
    for name in PAGES: require((ROOT/f'{name}.qmd').is_file(),'missing page '+name)
    for name in ('module','unit','lesson','lab'):
        require((ROOT/f'templates/{name}.qmd').is_file(),'missing template '+name)
    for name in ('module','lesson'):
        require(json.loads((ROOT/f'schemas/{name}.schema.json').read_text())['type']=='object','invalid schema '+name)
    lesson=(ROOT/'templates/lesson.qmd').read_text()
    for i in range(1,16): require(f'### {i}.' in lesson,'missing lesson section '+str(i))
    require('<details>' in lesson and '<summary>' in lesson,'missing practice solution')
    for mid,entry in DEVELOPED.items():
        module=json.loads((ROOT/f'modules/{mid}/module.json').read_text())
        mins=0; objectives=[]; ids=[]
        for f in sorted((ROOT/'modules'/mid).glob('U*/L*.qmd')):
            s=f.read_text(); header=s.split('---\n',2)[1]
            md={k:json.loads(v) for k,v in (line.split(': ',1) for line in header.splitlines())}
            ids.append(md['id']); mins+=md['study_minutes']; objectives.extend(o['id'] for o in md['objectives'])
            require(md['status']=='in_review' and len(md['objectives'])==3,'lesson metadata '+str(f))
            require(all(f'### {i}.' in s for i in range(1,16)) and '<details>' in s and '<summary>' in s,'lesson structure '+str(f))
            require(all((ROOT/a).is_file() for a in md['assets']),'missing assets')
            require(all('@'+key+',' in (ROOT/'references/references.bib').read_text() or '{'+key+',' in (ROOT/'references/references.bib').read_text() for key in md['sources']),'missing citation key')
        require(mins==entry['hours']*60 and len(ids)==sum(len(u['lesson_ids']) for u in module['units']) and len(set(objectives))==3*len(ids),mid+' workload/objectives')
        require(module['study_hours']==entry['hours'] and module['status']==entry['status'],mid+' manifest alignment')
        for u in module['units']:
            total=sum(json.loads(next(line.split(': ',1)[1] for line in (ROOT/'modules'/mid/u['id'].split('.')[-1]/(lid.split('.')[-1]+'.qmd')).read_text().split('---\n',2)[1].splitlines() if line.startswith('study_minutes: '))) for lid in u['lesson_ids'])
            require(total==60*u['hours'],u['id']+' workload')
        require(objectives==module['required_objectives'] and ids==[i for u in module['units'] for i in u['lesson_ids']],'module alignment')
        require(all(set(c['lesson_ids'])<=set(ids) for c in module['coverage']),'coverage')
    # Keep explicit public download allowlist independent of Quarto's resources.
    # Detect drift before the expensive site render; never auto-allow resources.
    configured = set(re.findall(r'^    - (labs/[^\s]+)$', (ROOT/'_quarto.yml').read_text(), re.M))
    require(configured == DOWNLOADS,
            f'download allowlist mismatch: missing={sorted(configured-DOWNLOADS)}, extra={sorted(DOWNLOADS-configured)}')
    require(all((ROOT/d).is_file() for d in DOWNLOADS),'downloads')
    print(f'40 modules; 2975 hours; {len(DEVELOPED)} in review; {40-len(DEVELOPED)} planned')
def safety():
    for p in ROOT.rglob('*'):
        rel=p.relative_to(ROOT).as_posix()
        if rel.split('/')[0] in ('.git','_site','.quarto','__pycache__') or '__pycache__' in p.parts: continue
        require(not DENY.search(rel),'prohibited path: '+rel)
        if p.is_file():
            require(p.stat().st_size<10*1024*1024,'oversize source: '+rel)
            if p.suffix in ('.md','.qmd','.json','.yml','.yaml','.css','.ipynb'):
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
class RenderedMath(HTMLParser):
    """Detect literal math delimiters in compiled prose, not code or MathJax inputs."""
    VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
    SKIP = frozenset(("pre", "code", "script", "style", "textarea", "math", "svg"))
    def __init__(self):
        super().__init__()
        self.stack = []
        self.issues = []
    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        attrs = dict(attrs)
        ignore = tag in self.SKIP or "math" in attrs.get("class", "").split()
        self.stack.append((tag, ignore))
    def handle_startendtag(self, tag, attrs):
        pass
    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
    def handle_data(self, data):
        if any(tag == "main" for tag, _ in self.stack) and not any(skip for _, skip in self.stack):
            if "$" in data:
                self.issues.append((self.getpos()[0], data.strip()[:200]))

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
        require(rel.split('/')[0] in ('site_libs','assets') or rel in {f'{n}.html' for n in PAGES}|{'search.json','sitemap.xml','robots.txt','.nojekyll'}|DOWNLOADS,'unexpected output: '+rel)
        if p.suffix=='.html':
            html=p.read_text()
            parser=Links(); parser.feed(html)
            if rel in {f'{n}.html' for n in PAGES}:
                math=RenderedMath(); math.feed(html)
                require(not math.issues, f'Literal math delimiters in compiled prose {rel}: {math.issues}')
            for link in parser.links:
                u=urlsplit(link)
                if u.scheme or u.netloc or not u.path: continue
                path=unquote(u.path)
                target=site/path[len(BASE):] if path.startswith(BASE) else (site/path.lstrip('/') if path.startswith('/') else p.parent/path)
                require(target.resolve().is_relative_to(site.resolve()),f'outside site: {link}')
                require(target.exists(),f'broken local reference {rel}: {link}')
    _,sequence=catalog()
    for i,(path, label, parent) in enumerate(sequence):
        page=site/Path(path).with_suffix('.html')
        html=page.read_text()
        require('class="study-navigation"' in html,'missing study navigation: '+path)
        require('quarto-sidebar' in html,'missing sidebar: '+path)
        require('## Material de estudio' not in html,'unrendered heading: '+path)
        if re.search(r'/U\d+/L\d+\.qmd$',path):
            require(len(re.findall(r'id="refs"',html))==1,'missing or duplicate bibliography: '+path)
            require(html.index('id="refs"')<html.index('class="study-navigation"'),'bibliography must precede navigation: '+path)
            require(len(re.findall(r'<h[2-6][^>]*>\s*Referencias\s*(?:</h|<a)',html))<=1,'duplicate references heading: '+path)
    for mid in DEVELOPED: require(re.search(r'<h[2-6][^>]*>\s*Material de estudio',(site/f'modules/{mid}/index.html').read_text()),'material heading not rendered: '+mid)
    print(f'{len(files)} generated files, {total} bytes; local paths and study navigation valid')
if __name__=='__main__':
    {'source':source,'safety':safety,'output':output}[sys.argv[1]]()
