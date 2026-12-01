import sys, math, subprocess, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; FPS=30
S='/tmp/claude-0/-home-claude/89300597-16f0-528a-9cb8-ee3412aacd2e/scratchpad/'
FB='/usr/share/fonts/opentype/inter/'
def F(n,s): return ImageFont.truetype(FB+n,s)
fT=F('InterDisplay-Black.otf',104); fS=F('Inter-SemiBold.otf',46); fH=F('Inter-Bold.otf',44); fh=F('Inter-Medium.otf',34)
bg=Image.open('bg2.png').convert('RGB')
ref=Image.open('ref.png').convert('RGB'); logo=ref.crop((60,55,150,143))
def header(d,im):
    im.paste(logo,(62,57)); d.text((172,62),"PSTRUH · KAPR",font=fH,fill='white'); d.text((172,112),"iryba.cz · zdarma",font=fh,fill=(220,235,232))
def titles(d,t,s=None,y=205):
    for i,l in enumerate(t): d.text((64,y+i*118),l,font=fT,fill='white')
    if s: d.text((66,y+len(t)*118+18),s,font=fS,fill=(225,240,236))
# phone mockup: frame + screen 790 wide
PX,PY,PW=145,560,790
def phone(im,screen,yoff=0,top=None):
    top=PY if top is None else top
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((PX-22,top-22,PX+PW+22,H+80),radius=70,fill=(12,14,14))
    sc=screen.crop((0,yoff,screen.width,yoff+H-top+60))
    mask=Image.new('L',sc.size,0); ImageDraw.Draw(mask).rounded_rectangle((0,0,sc.width,sc.height+80),radius=50,fill=255)
    im.paste(sc,(PX,top),mask)
def fit(img): return img.resize((PW,int(img.height*PW/img.width)),Image.LANCZOS)
ov=fit(Image.open(S+'t/rokp-rok-cely.png').convert('RGB'))
ob=fit(Image.open(S+'t/rokp-obnova.png').convert('RGB').crop((0,0,780,500)))
# full restore screen: dialog on light bg
obs=Image.new('RGB',(PW,1500),(238,242,239)); obs.paste(ob,(0,30))
# email screen
def email_screen():
    im=Image.new('RGB',(PW,1500),'white'); d=ImageDraw.Draw(im)
    d.rectangle((0,0,PW,110),fill=(245,247,246)); d.text((36,34),"‹  Doručená pošta",font=F('Inter-Medium.otf',34),fill=(60,70,66))
    d.text((36,150),"Můj rybářský rok – lov 24. 11. 2026",font=F('Inter-Bold.otf',40),fill=(20,30,28))
    d.ellipse((36,230,106,300),fill=(17,96,90)); d.text((56,240),"J",font=F('Inter-Bold.otf',40),fill='white')
    d.text((126,236),"já",font=F('Inter-SemiBold.otf',32),fill=(20,30,28)); d.text((126,274),"24. 11. 2026",font=F('Inter-Medium.otf',28),fill=(110,120,116))
    y=350
    for l in ["1. Pstruh obecný, 34 cm – pustil zpět","Revír: Vltava 29P","Nástraha: česká nymfa","","MŮJ RYBÁŘSKÝ ROK 2026","Výprav: 7, úlovků: 7"]:
        d.text((36,y),l,font=F('Inter-Medium.otf',33),fill=(40,50,46)); y+=52
    y+=20
    d.text((36,y),"🔄 OBNOVIT MŮJ RYBÁŘSKÝ ROK".replace("🔄 ",""),font=F('Inter-Bold.otf',34),fill=(20,30,28)); y+=60
    d.rounded_rectangle((36,y,PW-36,y+96),radius=20,fill=(17,96,90)); d.text((70,y+26),"Obnovit všechna data",font=F('Inter-Bold.otf',38),fill='white')
    btn=(36,y,PW-36,y+96); y+=130
    for l in ["Tento e-mail je zároveň záloha všech tvých","úlovků. Klepni na odkaz výš a aplikace","je vrátí."]:
        d.text((36,y),l,font=F('Inter-Medium.otf',30),fill=(90,100,96)); y+=44
    return im,btn
em,embtn=email_screen()
def tap(im,x,y,p):
    if p<0 or p>1: return
    d=ImageDraw.Draw(im,'RGBA'); r=30+60*p; a=int(170*(1-p))
    d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,a//2),outline=(255,255,255,a),width=6)
def out(name,frames):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',name+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); import os; os.replace(name+'.tmp.mp4',name+'.mp4')
def ease(t): return t*t*(3-2*t)
which=sys.argv[1]
def s1(i,n):
    t=i/n; im=bg.copy(); d=ImageDraw.Draw(im); header(d,im)
    titles(d,["Celý rok úlovků"],"v jednom telefonu")
    phone(im,ov,int(ease(t)*620),top=480); return im
def s2(i,n):
    t=i/n; im=Image.open('water.png').convert('RGB'); im=Image.blend(im,Image.new('RGB',im.size,(10,30,28)),0.15)
    d=ImageDraw.Draw(im,'RGBA')
    pw0=360; sc=fit(ov).crop((0,0,PW,int(PW*2.05))).resize((pw0,int(pw0*2.05)))
    ph=Image.new('RGBA',(pw0+24,sc.height+24),(0,0,0,0)); pd=ImageDraw.Draw(ph); pd.rounded_rectangle((0,0,ph.width,ph.height),radius=40,fill=(12,14,14,255)); ph.paste(sc,(12,12))
    impact=0.38
    if t<impact:
        u=t/impact; y=-ph.height+(H*0.55)*u*u; ang=-25*u
        r=ph.rotate(ang,expand=True,resample=Image.BICUBIC); im.paste(r,(int(W/2-r.width/2),int(y)),r)
    else:
        u=(t-impact)/(1-impact); s=max(0.05,1-0.75*u); a=max(0,1-1.2*u)
        r=ph.rotate(-25,expand=True,resample=Image.BICUBIC); r=r.resize((max(1,int(r.width*s)),max(1,int(r.height*s))))
        al=r.split()[3].point(lambda v:int(v*a)); r.putalpha(al)
        cy=int(H*0.55+ph.height*0.35); im.paste(r,(int(W/2-r.width/2),int(cy-r.height/2+u*120)),r)
        for k in range(4):
            rr=(u*900-k*160)
            if rr>0: d.ellipse((W/2-rr,cy-rr*0.35,W/2+rr,cy+rr*0.35),outline=(255,255,255,int(max(0,200-rr*0.22))),width=8)
        random.seed(3)
        for k in range(26):
            bx=W/2+random.uniform(-160,160); by=cy-u*random.uniform(200,700); br=random.uniform(6,18)
            if u>0.05: d.ellipse((bx-br,by-br,bx+br,by+br),outline=(255,255,255,int(200*(1-u))),width=3)
        d2=ImageDraw.Draw(im); d2.text((64,260),"Žbluňk.",font=fT,fill='white')
    return im
def s4(i,n):
    t=i/n*5.0; im=bg.copy(); d=ImageDraw.Draw(im); header(d,im)
    titles(d,["Nový telefon.","Jedno klepnutí."],"Všechno je zpátky z posledního e-mailu.")
    top=640
    if t<1.7:
        phone(im,em,0,top); bx=(embtn[0]+embtn[2])/2+PX; by=(embtn[1]+embtn[3])/2+top; tap(im,int(bx),int(by),(t-1.1)/0.5)
    elif t<3.1:
        phone(im,obs,0,top); tap(im,int(PX+PW/2),int(top+30+ob.height*0.62),(t-2.5)/0.5)
    else:
        phone(im,ov,int(ease(min(1,(t-3.1)/1.9))*500),top)
        d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle((PX+60,top+60,PX+PW-60,top+170),radius=30,fill=(17,96,90,235))
        d.text((PX+100,top+92),"✓ Hotovo. Obnoveno 7 výprav.".replace("✓ ",""),font=F('Inter-Bold.otf',36),fill='white')
    return im
def s5(i,n):
    t=i/n; im=bg.copy(); d=ImageDraw.Draw(im)
    lg=logo.resize((180,176)); im.paste(lg,(W//2-90,470))
    def c(txt,f,y,fill='white'): w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill=fill)
    c("Můj rybářský rok",F('InterDisplay-Black.otf',96),720)
    d.rounded_rectangle((150,880,930,990),radius=55,fill=(233,180,76)); c("Zaregistruj se – máš ho zdarma",F('Inter-Bold.otf',44),906,(22,32,30))
    c("v aplikacích Pstruh a Kapr",F('Inter-SemiBold.otf',46),1060,(225,240,236))
    c("iryba.cz",F('InterDisplay-Black.otf',88),1180)
    if t>0.85: 
        a=(t-0.85)/0.15; im=Image.blend(im,Image.new('RGB',im.size,(0,0,0)),a*0.0)
    return im
cfg={'s1':(s1,2.6),'s2':(s2,2.4),'s4':(s4,5.0),'s5':(s5,3.0)}
zp=fit(Image.open(S+'t/rokp-zapis.png').convert('RGB'))
def g1(i,n):
    t=i/n; im=bg.copy(); d=ImageDraw.Draw(im); header(d,im)
    titles(d,["Můj rybářský rok"],"deník všech tvých výprav a úlovků")
    phone(im,ov,int(ease(t)*520),top=480); return im
def g2(i,n):
    t=i/n; im=bg.copy(); d=ImageDraw.Draw(im); header(d,im)
    titles(d,["Zápis za pár","vteřin"],"Fotku úlovku máš připravenou i pro RIS.")
    off=int(ease(t)*80); phone(im,zp,off,top=640)
    if t>0.35:
        k=zp.width/780; y0=640+int(604*k)-off; y1=640+int(678*k)-off; a=int(255*min(1,(t-0.35)/0.15))
        dd=ImageDraw.Draw(im,'RGBA'); dd.rounded_rectangle((PX+8,y0-10,PX+PW-8,y1+10),radius=24,outline=(233,180,76,a),width=9)
    return im
cfg.update({'g1':(g1,3.2),'g2':(g2,3.4)})
fn,dur=cfg[which]; n=int(dur*FPS)
if len(sys.argv)>2: fn(int(float(sys.argv[2])*n),n).save(f'{which}_{sys.argv[2]}.jpg',quality=88)
else: out(which,(fn(i,n) for i in range(n)))
