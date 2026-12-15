"""Složí data/*.json a template.html do index.html.

Předměty:
  zs2 – Železniční stavby II (spodek, svršek, výhybky); obrázky a celá vypracování
        velkých otázek jsou v data/zs2_obrazky_vypracovani.json (base64, vloženo do HTML)
  mk  – Městské komunikace; obrázky jsou soubory v data/mk_img/ (načítají se z webu),
        celá vypracování v data/mk_vypracovani.json
"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent
DATA = R / 'data'
def load(n): return json.loads((DATA / n).read_text(encoding='utf-8'))

def zs2():
    karty, kviz = [], []
    for f in ['spodek', 'svrsek', 'vyhybky']:
        d = load(f'{f}.json'); karty += d['karty']; kviz += d['kviz']
        kviz += load(f'{f}_tezke.json')
    x = load('zs2_obrazky_vypracovani.json')
    return {'karty': karty, 'kviz': kviz, 'img': x['img'], 'full': x['full']}

def mk():
    d = load('mk.json')
    img = {p.stem: f'data/mk_img/{p.name}' for p in sorted((DATA / 'mk_img').glob('*.jpg'))}
    for k in d['karty']:
        assert not k.get('img') or k['img'] in img, k['img']
    return {'karty': d['karty'], 'kviz': d['kviz'] + load('mk_tezke.json'), 'img': img, 'full': load('mk_vypracovani.json')}

ALL = {'zs2': zs2(), 'mk': mk()}
for s, d in ALL.items():
    ids = [k['id'] for k in d['karty']] + [q['id'] for q in d['kviz']]
    assert len(ids) == len(set(ids)), f'duplicitní id v {s}'
mkvid = json.loads((R / 'video' / 'mk_videa.json').read_text(encoding='utf-8')) if (R / 'video' / 'mk_videa.json').exists() else []
data = json.dumps(ALL, ensure_ascii=False).replace('</', '<\\/')
tpl = (R / 'template.html').read_text(encoding='utf-8')
out = (tpl.replace('/*DATA*/null', data)
          .replace('/*MKVID*/[]', json.dumps(mkvid, ensure_ascii=False))
          .replace('/*CHESSJS*/', (R / 'chess' / 'chess.js').read_text(encoding='utf-8').replace('</', '<\\/')))
(R / 'index.html').write_text(out, encoding='utf-8')
for s, d in ALL.items():
    print(s, len(d['karty']), 'karet', len(d['kviz']), 'kvíz', len(d['full']), 'velkých')
print(len(out) // 1024, 'KB')
