import json, base64, io, pathlib
from PIL import Image
C = pathlib.Path('/tmp/app/cards')
karty, kviz = [], []
for f in ['spodek','svrsek','vyhybky']:
    d = json.load(open(C/f'{f}.json', encoding='utf-8'))
    karty += d['karty']; kviz += d['kviz']
    kviz += json.load(open(C/f'{f}_tezke.json', encoding='utf-8'))
imgs = {}
for k in karty:
    n = k.get('img')
    if n and n not in imgs:
        im = Image.open(f'/tmp/teorie/img/{n}').convert('L')
        im.thumbnail((760, 760))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=62)
        imgs[n] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
data = json.dumps({'karty': karty, 'kviz': kviz, 'img': imgs}, ensure_ascii=False).replace('</', '<\\/')
tpl = pathlib.Path('/tmp/app/template.html').read_text(encoding='utf-8')
out = tpl.replace('/*DATA*/null', data).replace('/*CHESSJS*/', pathlib.Path('/tmp/app/chess/chess.js').read_text(encoding='utf-8').replace('</','<\\/'))
pathlib.Path('/tmp/app/build/index.html').write_text(out, encoding='utf-8')
print(len(karty), len(kviz), len(imgs), len(out)//1024, 'KB')
