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
import re, sys
sys.path.insert(0,'/tmp/teorie')
src=open('/tmp/teorie/build.py',encoding='utf-8').read()
pt=eval(src[src.index('pt = {')+5:src.index('\n}\n',src.index('pt = {'))+2])
full={}
TP=pathlib.Path('/tmp/teorie/parts')
for k in [f'sp{i:02d}' for i in range(1,15)]+[f'sv{i:02d}' for i in range(1,16)]+[f'vy{i}' for i in range(1,6)]:
    fs=sorted(TP.glob(k+'.html'))+sorted(TP.glob(k+'_img*.html'))
    h=''
    if k in pt: h+='<div class="ptase"><b>Na co se ptá (přednášky):</b> '+pt[k]+'</div>'
    for f in fs:
        x=f.read_text(encoding='utf-8')
        x=re.sub(r'</?section[^>]*>','',x); x=re.sub(r'<h3>.*?</h3>','',x,flags=re.S)
        def im(m):
            n=m.group(1)
            if n not in imgs:
                I=Image.open(f'/tmp/teorie/img/{n}').convert('L'); I.thumbnail((760,760)); bb=io.BytesIO(); I.save(bb,'JPEG',quality=62)
                imgs[n]='data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
            return '<img class="nacrt" alt="náčrt" data-img="'+n+'">'
        x=re.sub(r'<img[^>]*src="[^"]*/([^"/]+\.jpg)"[^>]*>',im,x)
        h+=x
    if h: full[k]=h
data = json.dumps({'karty': karty, 'kviz': kviz, 'img': imgs, 'full': full}, ensure_ascii=False).replace('</', '<\\/')
tpl = pathlib.Path('/tmp/app/template.html').read_text(encoding='utf-8')
out = tpl.replace('/*DATA*/null', data).replace('/*CHESSJS*/', pathlib.Path('/tmp/app/chess/chess.js').read_text(encoding='utf-8').replace('</','<\\/'))
pathlib.Path('/tmp/app/build/index.html').write_text(out, encoding='utf-8')
print(len(karty), len(kviz), len(imgs), len(out)//1024, 'KB')
