import sys, math, random, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; FPS=30
FB='/usr/share/fonts/opentype/inter/'
def F(n,s): return ImageFont.truetype(FB+n,s)
fH=F('Inter-Bold.otf',44); fh=F('Inter-Medium.otf',34)
bg=Image.open('bg2.png').convert('RGB').resize((W,H))
logo=Image.open('logo.png').convert('RGBA').resize((92,92))
GOLD=(246,196,83)
def header(im):
    d=ImageDraw.Draw(im); im.paste(logo,(62,57),logo); d.text((172,62),"PSTRUH · KAPR",font=fH,fill='white'); d.text((172,112),"iryba.cz · zdarma",font=fh,fill=(220,235,232))
def night():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line((0,y,W,y),fill=(int(8+10*t),int(18+40*t),int(40+30*t)))
    return im
NIGHT=night()
random.seed(7)
BURSTS=[(random.uniform(150,930),random.choice([random.uniform(260,400),random.uniform(1400,1720)]),random.uniform(0,2.4),random.choice([(255,214,102),(255,140,120),(140,220,255),(190,255,170),(255,255,255)])) for _ in range(9)]
def fireworks(im,t,dur=1.3):
    d=ImageDraw.Draw(im,'RGBA')
    for k,(x,y,t0,c) in enumerate(BURSTS):
        u=(t-t0)/dur
        if 0<=u<=1:
            r=30+190*(1-(1-u)**2); a=int(255*(1-u))
            for j in range(22):
                ang=j/22*2*math.pi+k
                px=x+r*math.cos(ang); py=y+r*math.sin(ang)+90*u*u
                rr=6*(1-u)+2
                d.ellipse((px-rr,py-rr,px+rr,py+rr),fill=c+(a,))
                px2=x+r*0.75*math.cos(ang); py2=y+r*0.75*math.sin(ang)+70*u*u
                d.line((px2,py2,px,py),fill=c+(a//2,),width=3)
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def pop(t,t0,d=0.35):
    u=max(0,min(1,(t-t0)/d)); return 1-(1-u)**3
def text_c(d,y,s,font,fill):
    w=d.textlength(s,font=font); d.text(((W-w)/2,y),s,font=font,fill=fill)
def layer_text(im,lines,y0,font,fill,alpha,dy,lh):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for i,s in enumerate(lines): text_c(d,y0+i*lh+dy,s,font,fill)
    if alpha<1: L.putalpha(L.split()[3].point(lambda v:int(v*alpha)))
    im.paste(L,(0,0),L)
def out(name,frames):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',name+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(name+'.tmp.mp4',name+'.mp4')
fBig=F('InterDisplay-Black.otf',150); fMid=F('InterDisplay-Black.otf',104); fS=F('Inter-SemiBold.otf',50)
def k1(t):
    im=NIGHT.copy(); fireworks(im,t); header(im)
    a=pop(t,0.05); layer_text(im,["Kolik jsi","letos chytil?"],560,fBig,'white',a,int(60*(1-a)),170)
    b=pop(t,0.7); d=ImageDraw.Draw(im,'RGBA')
    if b>0:
        s="31. 12. 2026"; w=d.textlength(s,font=fS)+80; x=(W-w)/2; y=980
        L=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(L); dl.rounded_rectangle((x,y,x+w,y+92),radius=46,fill=GOLD+(255,)); dl.text((x+40,y+16),s,font=fS,fill=(40,30,0))
        L.putalpha(L.split()[3].point(lambda v:int(v*b))); im.paste(L,(0,0),L)
    return im
rok=Image.open('d-rok.png').convert('RGB'); PW=760; rok=rok.resize((PW,int(rok.height*PW/rok.width)),Image.LANCZOS)
PX=(W-PW)//2
def phone(im,yoff,top):
    d=ImageDraw.Draw(im); d.rounded_rectangle((PX-22,top-22,PX+PW+22,H+80),radius=70,fill=(12,14,14))
    sc=rok.crop((0,yoff,PW,yoff+H-top+60)); m=Image.new('L',sc.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,sc.width,sc.height+80),radius=50,fill=255); im.paste(sc,(PX,top),m)
fT=F('InterDisplay-Black.otf',96)
def k2(t,D=3.6):
    im=bg.copy(); header(im); d=ImageDraw.Draw(im)
    a=pop(t,0.0); layer_text(im,["Můj rybářský rok","to ví za tebe"],215,fT,'white',a,int(40*(1-a)),110)
    u=ease((t-0.6)/(D-1.0)); maxoff=rok.height-(H-540)-40
    phone(im,int(u*maxoff),540); return im
CARDS=[("22 ryb · 14 výprav","za celý rok 2026"),("pstruh duhový 42 cm","největší ryba"),("Vltava 29P","nejlepší revír"),("při klesajícím tlaku","nejvíc ti bralo")]
fC=F('InterDisplay-Black.otf',70); fc=F('Inter-SemiBold.otf',40)
def k3(t):
    im=bg.copy(); header(im)
    layer_text(im,["Tvůj rok 2026"],215,fT,'white',pop(t,0),0,110)
    for i,(a,b) in enumerate(CARDS):
        p=pop(t,0.35+i*0.55,0.4)
        if p<=0: continue
        y=420+i*300; L=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(L)
        x0=70+int((1-p)*120); dl.rounded_rectangle((x0,y,x0+W-140,y+250),radius=36,fill=(255,255,255,240))
        dl.rounded_rectangle((x0,y,x0+16,y+250),radius=8,fill=GOLD+(255,))
        txt=a
        if i==0:
            n=int(round(22*ease((t-0.35)/0.9))); txt=f"{n} ryb · 14 výprav"
        dl.text((x0+56,y+46),txt,font=fC,fill=(17,70,64)); dl.text((x0+58,y+150),b,font=fc,fill=(90,104,98))
        L.putalpha(L.split()[3].point(lambda v:int(v*p))); im.paste(L,(0,0),L)
    return im
fN=F('InterDisplay-Black.otf',260)
def k4(t):
    im=NIGHT.copy(); fireworks(im,t+0.8); header(im)
    a=pop(t,0.05); layer_text(im,["V roce 2027","to budeš vědět","přesně."],470,fMid,'white',a,int(50*(1-a)),125)
    b=pop(t,0.6,0.5); layer_text(im,["2027"],1000,fN,GOLD,b,int(80*(1-b)),0)
    return im
fE=F('InterDisplay-Black.otf',112); fe=F('Inter-SemiBold.otf',46); fB=F('Inter-Bold.otf',52)
def k6(t):
    im=bg.copy(); header(im); d=ImageDraw.Draw(im)
    a=pop(t,0.0); layer_text(im,["🎁".replace("🎁",""),"Můj rybářský rok"],330,fE,'white',a,int(40*(1-a)),130)
    layer_text(im,["zdarma pro každého,","kdo se zaregistruje"],640,fe,(225,240,236),pop(t,0.25),0,62)
    p=pop(t,0.5,0.4); s=1+0.04*math.sin(max(0,t-0.9)*2*math.pi*1.2)
    if p>0:
        L=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(L); txt="Zaregistruj se na iryba.cz"
        bw=(dl.textlength(txt,font=fB)+120)*s; bh=130*s; x=(W-bw)/2; y=880-(bh-130)/2
        dl.rounded_rectangle((x,y,x+bw,y+bh),radius=bh/2,fill=GOLD+(255,)); tw=dl.textlength(txt,font=fB); dl.text(((W-tw)/2,y+bh/2-32),txt,font=fB,fill=(40,30,0))
        L.putalpha(L.split()[3].point(lambda v:int(v*p))); im.paste(L,(0,0),L)
    layer_text(im,["a začni zapisovat hned 1. 1. 2027"],1060,fe,'white',pop(t,0.8),0,0)
    layer_text(im,["v aplikacích Pstruh a Kapr"],1180,fh,(200,220,214),pop(t,1.0),0,0)
    layer_text(im,["Pavel z Pstruh & Kapr"],1620,F('Inter-SemiBold.otf',40),(225,240,236),pop(t,1.2),0,0)
    return im
SC={'k1':(k1,2.8),'k2':(k2,3.6),'k3':(k3,3.4),'k4':(k4,2.2),'k6':(k6,3.4)}
name=sys.argv[1]; fn,D=SC[name]
if len(sys.argv)>2: fn(float(sys.argv[2])).save(f'p_{name}.jpg',quality=88)
else: n=int(D*FPS); out(name,(fn(i/FPS) for i in range(n)))
