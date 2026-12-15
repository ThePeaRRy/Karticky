import json, re, random, html, subprocess, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
W,Hh=960,540
BG=(46,58,67); INK=(238,240,240); MUT=(170,182,190); ACC=(214,55,43); CARD=(255,255,255); DARK=(22,25,27)
def font(n,s): return ImageFont.truetype(F+n,s)
def txt(a):
    a=re.sub(r'</t[dh]>\s*<t[dh][^>]*>',' | ',a); a=re.sub(r'</tr>','\n',a); a=re.sub(r'<ol>','\n',a)
    a=re.sub(r'<li>','\n• ',a); a=re.sub(r'<br\s*/?>','\n',a); a=re.sub(r'</?(ul|ol)>','\n',a)
    a=re.sub(r'<[^>]+>','',a); a=html.unescape(a)
    a=re.sub(r'\n\s*\n+','\n',a).strip()
    return a
def wrap(d,t,f,w):
    out=[]
    for para in t.split('\n'):
        line=''
        for word in para.split(' '):
            tt=(line+' '+word).strip()
            if d.textlength(tt,font=f)<=w: line=tt
            else:
                if line: out.append(line)
                line=word
        out.append(line)
    return out
def fit(d,t,name,w,h,smax,smin):
    for s in range(smax,smin-1,-2):
        f=font(name,s); L=wrap(d,t,f,w); lh=int(s*1.22)
        if len(L)*lh<=h: return f,L,lh
    f=font(name,smin); L=wrap(d,t,f,w); lh=int(smin*1.22); n=h//lh
    return f,L[:n-1]+[L[n-1][:60]+' …'],lh
def slide(k, answer, idx, tot, label):
    im=Image.new('RGB',(W,Hh),BG); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,8],fill=ACC)
    hf=font('Inter-SemiBold.otf',22)
    d.text((28,22),f"{label}  ·  {idx}/{tot}",font=hf,fill=MUT)
    if not answer:
        f,L,lh=fit(d,k['q'],'Inter-Bold.otf',W-56,Hh-140,58,30)
        y=70
        for l in L: d.text((28,y),l,font=f,fill=INK); y+=lh
        d.text((28,Hh-50),'odpověď za chvíli…',font=hf,fill=MUT)
    else:
        f,L,lh=fit(d,k['q'],'Inter-Bold.otf',W-56,110,30,22)
        y=60
        for l in L: d.text((28,y),l,font=f,fill=MUT); y+=lh
        y+=8
        d.rounded_rectangle([16,y,W-16,Hh-16],radius=16,fill=CARD)
        f,L,lh=fit(d,txt(k['a']),'Inter-Regular.otf',W-80,Hh-y-40,40,20)
        yy=y+14
        for l in L: d.text((40,yy),l,font=f,fill=DARK); yy+=lh
    return im
def main():
    # python3 tools/video_gen.py [zs2|mk]  -> video/*.mp4 (ffmpeg + PIL, font Inter)
    R=pathlib.Path(__file__).resolve().parent.parent; D=R/'data'
    subj=sys.argv[1] if len(sys.argv)>1 else 'zs2'
    if subj=='mk':
        data=json.load(open(D/'mk.json',encoding='utf-8'))['karty']
        names={'usporadani':'Uspořádání','navrh':'Návrhové prvky','krizovatky':'Křižovatky','chodci':'Chodci a BBÚ','parkovani':'Parkování','zklidneni':'Zklidnění a další'}
        pre='karticky_mk_'
    else:
        data=[]
        for f in ['spodek','svrsek','vyhybky']: data+=json.load(open(D/f'{f}.json',encoding='utf-8'))['karty']
        names={'spodek':'Spodek','svrsek':'Svršek','vyhybky':'Výhybky','vstupni':'Vstupní otázky'}
        pre='karticky_'
    QS,AS=6,9
    out=R/'video'; tmp=pathlib.Path('/tmp/vid'); tmp.mkdir(exist_ok=True)
    meta=[]
    for okr,lab in names.items():
        K=[k for k in data if k['okruh']==okr and not k['id'].endswith('-00') and 'osnova' not in k['q'].lower()]
        random.seed(7); random.shuffle(K)
        fr=tmp/f'fr_{subj}_{okr}'; fr.mkdir(exist_ok=True)
        lst=[]
        for i,k in enumerate(K,1):
            a=fr/f'{i:03d}a.png'; b=fr/f'{i:03d}b.png'
            slide(k,False,i,len(K),lab).save(a); slide(k,True,i,len(K),lab).save(b)
            lst+= [f"file '{a}'\nduration {QS}", f"file '{b}'\nduration {AS}"]
        lst.append(f"file '{b}'")
        (fr/'list.txt').write_text('\n'.join(lst))
        mp4=out/f'{pre}{okr}.mp4'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',str(fr/'list.txt'),'-vf','fps=5,format=yuv420p','-c:v','libx264','-preset','veryfast','-tune','stillimage','-crf','28','-movflags','+faststart',str(mp4)],check=True)
        mins=round(len(K)*(QS+AS)/60); meta.append([okr,lab,mins])
        print(okr,len(K),'karet', mp4.stat().st_size//1024,'KB', mins,'min')
    if subj=='mk': (out/'mk_videa.json').write_text(json.dumps(meta,ensure_ascii=False),encoding='utf-8')
main()
