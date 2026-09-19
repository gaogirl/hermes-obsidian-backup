from pathlib import Path
import re, hashlib, json
root = Path('.')
managed = []
for d in ['entities', 'concepts', 'comparisons', 'queries', '知识']:
    p = root / d
    if p.exists():
        managed += sorted(p.glob('*.md'))
idx = (root / 'index.md').read_text(encoding='utf-8')
backslash = chr(92)
broken, malformed = [], []
inbound = {p: 0 for p in managed}
for p in managed:
    text = p.read_text(encoding='utf-8')
    for raw in re.findall(r'\[\[([^\]\n|#]+)', text):
        target = raw.strip().replace(backslash, '/')
        if '`' in target:
            malformed.append((p.as_posix(), target))
            continue
        candidates = []
        if '/' in target:
            candidates += [root / (target + '.md'), root / target]
        else:
            candidates += [root / (target + '.md')] + [q for q in managed if q.stem == target]
        hit = next((q for q in candidates if q.exists() and q.suffix == '.md'), None)
        if hit in inbound:
            inbound[hit] += 1
        elif hit is None and target not in ['笔记名称', 'index', '首页', '创建链接']:
            broken.append((p.as_posix(), target))
missing_fm, invalid_tags, low, contested, long, sha = [], [], [], [], [], []
allowed = set('ai llm machine-learning model architecture training inference tool programming automation work method learning health life resource comparison summary research'.split())
for p in managed:
    text = p.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        missing_fm.append((p.as_posix(), 'no frontmatter'))
        continue
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        missing_fm.append((p.as_posix(), 'malformed'))
        continue
    fm = m.group(1)
    fields = {k: re.search(r'^' + re.escape(k) + r':\s*(.*?)$', fm, re.M) for k in ['title', 'created', 'updated', 'type', 'tags', 'sources']}
    miss = [k for k, v in fields.items() if not v]
    if miss:
        missing_fm.append((p.as_posix(), 'missing ' + ','.join(miss)))
    mt = fields['tags']
    if mt:
        tags = re.findall(r'[A-Za-z][A-Za-z0-9-]*', mt.group(1))
        bad = [t for t in tags if t not in allowed]
        if bad:
            invalid_tags.append((p.as_posix(), bad))
    if re.search(r'^confidence:\s*low\s*$', fm, re.M): low.append(p.as_posix())
    if re.search(r'^contested:\s*true\s*$', fm, re.M) or re.search(r'^contradictions:', fm, re.M): contested.append(p.as_posix())
    if len(text.splitlines()) > 200: long.append((p.as_posix(), len(text.splitlines())))
rawdir = root / 'raw'
if rawdir.exists():
    for p in sorted(rawdir.rglob('*.md')):
        text = p.read_text(encoding='utf-8')
        m = re.match(r'^---\n(.*?)\n---\n(.*)$', text, re.S)
        if m:
            declared = re.search(r'^sha256:\s*([0-9a-fA-F]+)', m.group(1), re.M)
            if declared:
                actual = hashlib.sha256(m.group(2).encode('utf-8')).hexdigest()
                if actual.lower() != declared.group(1).lower(): sha.append(p.as_posix())
indexed = set()
for s in re.findall(r'\[\[([^\]\n|#]+)', idx):
    t = s.strip().replace(backslash, '/')
    for p in managed:
        rel = p.relative_to(root).as_posix()
        if t in (rel, rel[:-3], p.stem): indexed.add(p)
not_indexed = [p.as_posix() for p in managed if p not in indexed]
print(json.dumps({'managed_count': len(managed), 'indexed_resolved': len(indexed), 'not_indexed': not_indexed, 'broken': broken, 'malformed_examples': malformed, 'orphans': [p.as_posix() for p,n in inbound.items() if n == 0], 'missing_fm': missing_fm, 'invalid_tags': invalid_tags, 'low_count': len(low), 'low': low, 'contested': contested, 'long': long, 'sha_count': len(sha), 'sha': sha}, ensure_ascii=False, indent=2))
