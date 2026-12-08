#!/usr/bin/env python3
"""Builds index.json from articles/*.md (front matter). Runs in GitHub Actions on each upload."""
import json, glob, os, re, hashlib

def parse(text):
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n?(.*)$', text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ':' in line and not line.lstrip().startswith('#'):
            k, v = line.split(':', 1)
            meta[k.strip().lower()] = v.strip().strip('"').strip("'")
    return meta, m.group(2)

items = []
for path in sorted(glob.glob('articles/*.md') + glob.glob('articles/*.html')):
    name = os.path.basename(path)
    if name.startswith('_'):
        continue
    raw = open(path, encoding='utf-8').read()
    meta, body = parse(raw)
    stem = name.rsplit('.', 1)[0]
    words = len(re.findall(r'\S+', re.sub(r'<[^>]+>', ' ', body)))
    items.append({
        'id': stem,
        'file': 'articles/' + name,
        'title': meta.get('title') or stem,
        'english': meta.get('english', ''),
        'tagline': meta.get('tagline', ''),
        'category': meta.get('category', ''),
        'icon': meta.get('icon', 'article'),
        'cover': meta.get('cover', ''),
        'date': meta.get('date', ''),
        'seconds': int(meta['seconds']) if meta.get('seconds', '').isdigit() else max(30, round(words * 60 / 180)),
        'order': int(meta['order']) if meta.get('order', '').lstrip('-').isdigit() else 9999,
        'v': hashlib.sha1(raw.encode('utf-8')).hexdigest()[:10],
    })
# order: smallest 'order' first; the rest newest first (by date), then by file name
items.sort(key=lambda x: x['id'])
items.sort(key=lambda x: x['date'], reverse=True)
items.sort(key=lambda x: x['order'])
out = {'version': 1, 'articles': items}
new = json.dumps(out, ensure_ascii=False, indent=1) + '\n'
old = open('index.json', encoding='utf-8').read() if os.path.exists('index.json') else ''
if new != old:
    open('index.json', 'w', encoding='utf-8').write(new)
    print('index.json updated:', len(items), 'articles')
else:
    print('index.json unchanged')
