"""Differentiated-task worksheets: four 10-question pages (Group A Reteach, ELL, Group B Practice, Group C Challenge)
made from a lesson's existing hand-made worksheet in source/worksheets/. Each lesson has its own data file here
(e.g. g9_4_4.py) that calls make(). Then run python3 source/build.py to make the pages and their QR codes.
The lesson deck gets a "Differentiated Task" slide with one QR code per group (see add_slide.py)."""
import re

SITE = 'https://aamermath-ai.github.io/ais-sat/worksheets/'


def make(repo, base_file, lesson, groups):
    """base_file: file name in source/worksheets/ to copy the look and question engine from.
    lesson: lesson title as written in the base page, e.g. '4.4 Linear Models and Point-Slope Form'.
    groups: list of dicts with file, id, key, label, short, sub, parts [(letter, name, intro)], Q (JS objects)."""
    base = open(f'{repo}/source/worksheets/{base_file}', encoding='utf-8').read()
    out = []
    for g in groups:
        w = base
        w = re.sub(r'<title>.*?</title>', f'<title>{lesson} – {g["label"]} – Omega Worksheets</title>', w, count=1)
        w = re.sub(r'<div class="kick">(.*?)</div>', lambda m: f'<div class="kick">{m.group(1)} · Differentiated task</div>', w, count=1)
        w = re.sub(r'<h1>.*?</h1>', f'<h1>{lesson} <span style="display:block;color:var(--red)">– {g["label"]}</span></h1>\n'
                   f'    <p class="mut" style="margin:0">{g["sub"]} 10 questions.</p>', w, count=1, flags=re.S)
        i = w.index('<section class="part">'); j = w.index('<section class="result"')
        secs = '\n  '.join(f'<section class="part"><h2>Part {k} · {name}</h2><p class="mut">{intro}</p><div id="{k}"></div></section>'
                           for k, name, intro in g['parts'])
        w = w[:i] + secs + '\n\n  ' + w[j:]
        a = w.index('const Q=['); b = w.index('\n];', a)
        w = w[:a] + 'const Q=[' + g['Q'].rstrip().rstrip(',') + w[b:]
        pm = '{' + ','.join(f"{k}:'{name}'" for k, name, _ in g['parts']) + '}'
        w = re.sub(r"const parts=\{[^}]*\};", 'const parts=' + pm + ';', w, count=1)
        w = re.sub(r"const KEY='[^']*'", f"const KEY='{g['key']}'", w, count=1)
        w = re.sub(r"window\.AISWS=\{id:'[^']*',title:'[^']*'", f"window.AISWS={{id:'{g['id']}',title:'{lesson} – {g['short']}'", w, count=1)
        w = w.replace(f"· {lesson} · ${{new Date()", f"· {lesson} – {g['short']} · ${{new Date()", 1)
        w = w.replace(f"– {lesson} – Score", f"– {lesson} ({g['short']}) – Score", 1)
        w = re.sub(r'Score 0 / \d+', 'Score 0 / 10', w)
        w = re.sub(r'<div class="big" id="big">0 / \d+</div>', '<div class="big" id="big">0 / 10</div>', w)
        w = w.replace("got>=tot-4?'Nearly there!':got>=5?", "got>=tot-3?'Nearly there!':got>=4?")
        for must in (g['key'], g['id'], g['label']):
            assert must in w, (g['file'], must)
        assert g['Q'].count("{p:'") == 10, (g['file'], 'needs 10 questions')
        open(f"{repo}/source/worksheets/{g['file']}.html", 'w', encoding='utf-8').write(w)
        out.append(g['file'])
        print('wrote', g['file'])
    return out


def add_to_catalog(repo, after_file, code, title, groups):
    """List the four pages in source/worksheets-catalog.js right after the lesson's main worksheet."""
    p = f'{repo}/source/worksheets-catalog.js'
    s = open(p, encoding='utf-8').read()
    anchor = f'file:"worksheets/{after_file}"}}'
    assert s.count(anchor) == 1, anchor
    add = ''
    for g in groups:
        if f'worksheets/{g["file"]}.html' in s:
            continue
        add += (f',\n        {{code:"{code}",ws:"{g["id"]}",title:"{title} – {g["label"]}",'
                f'sub:"Differentiated task · 10 questions with hints and worked steps",file:"worksheets/{g["file"]}.html"}}')
    open(p, 'w', encoding='utf-8').write(s.replace(anchor, anchor + add))
