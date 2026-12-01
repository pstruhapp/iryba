import numpy as np, wave
sr=48000; dur=33.6; n=int(sr*dur); t=np.arange(n)/sr; out=np.zeros(n)
def f(m): return 440*2**((m-69)/12)
beat=60/72; bar=4*beat
prog=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]]  # C Am F G
k=0; s=0.0
while s<dur:
    ch=prog[k%4]; i0=int(s*sr); L=int(bar*sr*1.15); i1=min(n,i0+L); tt=np.arange(i1-i0)/sr
    env=np.minimum(1,tt/0.8)*np.minimum(1,(L/sr-tt)/0.8)
    pad=sum(np.sin(2*np.pi*f(m-12)*tt*(1+d))+0.0 for m in ch[:3] for d in (-0.002,0.002))/6
    out[i0:i1]+=0.22*pad*env
    bass=np.sin(2*np.pi*f(ch[0]-24)*tt)*np.exp(-tt*0.9); out[i0:i1]+=0.18*bass
    for b,m in enumerate([ch[0],ch[1],ch[2],ch[3],ch[2],ch[1],ch[2],ch[3]]):
        j0=i0+int(b*beat/2*sr); 
        if j0>=n: break
        LL=min(n-j0,int(1.6*sr)); u=np.arange(LL)/sr; e=np.exp(-u*3.2)*np.minimum(1,u/0.005)
        tone=np.sin(2*np.pi*f(m+12)*u)+0.25*np.sin(2*np.pi*f(m+24)*u)*np.exp(-u*6)
        out[j0:j0+LL]+=0.10*tone*e
    s+=bar;k+=1
# soft lowpass + simple echo
a=0.25; y=np.zeros(n); 
for i in range(1,n): y[i]=y[i-1]+a*(out[i]-y[i-1])
d=int(0.36*sr); y[d:]+=0.25*y[:-d]
y/=np.max(np.abs(y))*1.1
fi=int(1.2*sr); fo=int(2.8*sr); y[:fi]*=np.linspace(0,1,fi); y[-fo:]*=np.linspace(1,0,fo)
pre=np.zeros(int(17.0*sr)); y=np.concatenate([pre,y])
st=np.stack([y,y],1); st=(st*32767*0.7).astype(np.int16)
w=wave.open("music.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes()); w.close()
