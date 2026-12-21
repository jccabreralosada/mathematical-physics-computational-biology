"""Generate the sidebar and study sequence from curriculum manifests (stdlib only)."""
import argparse
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- study-navigation:start -->'
CRUMB_START = '<!-- study-location:start -->'
CRUMB_END = '<!-- study-location:end -->'
END = '<!-- study-navigation:end -->'
SIDE_START = '  # study-sidebar:start'
SIDE_END = '  # study-sidebar:end'
GROUPS = {'M': 'Formación base (M01–M20)', 'A': 'Formación científica avanzada (A01–A15)', 'B': 'Formación biomédica e inmunología (B01–B05)'}
RESOURCES = [('lab.qmd','Laboratorio y proyecto'),('review.qmd','Repaso y formulario'),('resources.qmd','Bibliografía y recursos')]
GLOBAL = [('index.qmd','Inicio'),('curriculum.qmd','Programa completo'),('study-guide.qmd','Guía de estudio'),('bibliography.qmd','Bibliografía general'),('glossary.qmd','Glosario general'),('about.qmd','Acerca del programa'),('template-preview.qmd','Plantilla académica')]

def title(path):
    content = (ROOT/path).read_text()
    return json.loads(re.search(r'^title: (".*")$', content, re.M).group(1))

def catalog():
    manifest = json.loads((ROOT/'modules/manifest.json').read_text())
    groups = {k: [] for k in GROUPS}
    sequence = []
    for m in manifest['modules']:
        mid = m['id']
        if m['status'] == 'planned':
            continue
        base = 'modules/'+mid+'/'
        module = json.loads((ROOT/base/'module.json').read_text())
        children = [(base+'index.qmd', 'Índice del módulo')]
        sequence.append((base+'index.qmd', mid+' · '+m['title'], None))
        for u in module['units']:
            uid = u['id'].split('.')[-1]
            unit = base+uid+'/'
            unititems = [(unit+'index.qmd', 'Índice de la unidad')]
            sequence.append((unit+'index.qmd', uid+' · '+u['title'], base+'index.qmd'))
            for lid in u['lesson_ids']:
                short = lid.split('.')[-1]
                path = unit+short+'.qmd'
                label = short+' · '+title(path)
                unititems.append((path,label))
                sequence.append((path,label,unit+'index.qmd'))
            children.append((None,uid+' · '+u['title'],unititems))
        for filename, label in RESOURCES:
            path = base+filename
            if (ROOT/path).exists():
                children.append((path,label))
                sequence.append((path,label,base+'index.qmd'))
        groups[mid[0]].append((None,mid+' · '+m['title'],children))
    return groups,sequence

def sidebar(groups):
    out = [SIDE_START,'  sidebar:', '    style: docked','    background: "#f6f9f9"','    foreground: "#173d4b"','    collapse-level: 1','    pinned: true','    search: true','    contents:']
    def item(entry, depth):
        p,label,*children = entry
        pre=' '*depth
        label=json.dumps(label, ensure_ascii=False)
        if p is None:
            out.extend([pre+'- section: '+label,pre+'  contents:'])
            for child in children[0]: item(child,depth+4)
        else:
            out.extend([pre+'- text: '+label,pre+'  href: '+p])
    for x in GLOBAL[:3]: item(x,6)
    study=[]
    for k,label in GROUPS.items():
        if groups[k]:
            study.append((None,label,groups[k]))
        else:
            study.append(('curriculum.qmd#bloque-'+k.lower(),label+' · planificado'))
    item((None,'Módulos de estudio',study),6)
    for x in GLOBAL[3:]: item(x,6)
    out += [SIDE_END,'  bread-crumbs: false','  page-navigation: false']
    return '\n'.join(out)

def footer(sequence, index):
    path,label,parent = sequence[index]
    def link(target,text):
        rel=os.path.relpath(target,Path(path).parent)
        return f'[{text}]({rel})'
    before=link(sequence[index-1][0], '← Anterior: '+sequence[index-1][1]) if index else link('curriculum.qmd','← Programa completo')
    after=link(sequence[index+1][0], 'Siguiente: '+sequence[index+1][1]+' →') if index+1<len(sequence) else link('curriculum.qmd','Consultar el programa completo →')
    mid=link(parent or 'curriculum.qmd','Volver al índice de la unidad' if '/U' in (parent or '') else 'Volver al índice del módulo' if parent else 'Programa completo')
    return f'{START}\n\n::: {{.study-navigation}}\n{before}\n\n{after}\n\n{mid}\n:::\n\n{END}\n'

def expected():
    groups, sequence = catalog()
    config=(ROOT/'_quarto.yml').read_text()
    if SIDE_START in config:
        config=re.sub(re.escape(SIDE_START)+r'.*?  page-navigation: false', sidebar(groups),config,flags=re.S)
    else:
        config=re.sub(r'  navbar:\n.*?(?=  search: true\n)',sidebar(groups)+'\n',config,flags=re.S)
    files={ROOT/'_quarto.yml':config}
    for i,(path,label,parent) in enumerate(sequence):
        p=ROOT/path
        s=p.read_text()
        s=re.sub(re.escape(START)+r'.*?'+re.escape(END)+r'\n?', '',s,flags=re.S).rstrip()
        s=re.sub(re.escape(CRUMB_START)+r'.*?'+re.escape(CRUMB_END)+r'\n?', '',s,flags=re.S)
        parts=Path(path).parts
        def crumb(target,label):
            return f'[{label}]({os.path.relpath(target,Path(path).parent)})'
        links=[crumb('index.qmd','Inicio'),crumb('curriculum.qmd','Programa')]
        mid=parts[1]
        if path!=f'modules/{mid}/index.qmd':
            links.append(crumb(f'modules/{mid}/index.qmd',mid))
        if len(parts)==4 and parts[-1]!='index.qmd':
            links.append(crumb(f'modules/{mid}/{parts[2]}/index.qmd',parts[2]))
        links.append(parts[2] if len(parts)==4 and parts[-1]=='index.qmd' else parts[-1].removesuffix('.qmd') if len(parts)==4 else mid if parts[-1]=='index.qmd' else label)
        header, meta, body=s.split('---\n',2)
        location=CRUMB_START+'\n\n::: {.study-location}\n'+' › '.join(links)+'\n:::\n\n'+CRUMB_END+'\n\n'
        s=header+'---\n'+meta+'---\n\n'+location+body.lstrip()
        files[p]=s.rstrip()+'\n\n'+footer(sequence,i)
    return files

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');args=ap.parse_args()
    bad=[]
    for p,content in expected().items():
        if p.read_text()!=content:
            if args.check: bad.append(str(p.relative_to(ROOT)))
            else: p.write_text(content)
    if bad: raise SystemExit('Regenerate navigation: '+', '.join(bad))
    print('Navigation checked' if args.check else 'Navigation generated')

if __name__=='__main__': main()
