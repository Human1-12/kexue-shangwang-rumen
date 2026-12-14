import numpy as np, wave
SR=44100; BPM=78; beat=60/BPM; bar=4*beat
def n2f(n): return 440*2**((n-69)/12)
prog=[[48,55,64,71],[45,52,60,67],[41,48,57,64],[43,50,59,65]]  # Cmaj7 Am7 Fmaj7 G7
L=340; N=int(L*SR); out=np.zeros((N,2))
t_all=np.arange(N)/SR
def env(n,a,r):
    e=np.ones(n); a=int(a*SR); r=int(r*SR)
    e[:a]=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r); return e
rng=np.random.default_rng(7)
nb=int(L/bar)+1
for b in range(nb):
    ch=prog[b%4]; s=int(b*bar*SR); n=int(bar*SR*1.15); n=min(n,N-s)
    if n<=0: break
    t=np.arange(n)/SR
    pad=sum(np.sin(2*np.pi*n2f(m)*t)*0.5+np.sin(2*np.pi*n2f(m)*1.003*t)*0.5 for m in ch)/len(ch)
    pad*=env(n,1.2,1.4)*0.22
    out[s:s+n,0]+=pad; out[s:s+n,1]+=pad
    bass=np.sin(2*np.pi*n2f(ch[0]-12)*t)*env(n,0.05,1.0)*0.18
    out[s:s+n]+=bass[:,None]
    # pluck arpeggio, eighth notes
    for k in range(8):
        if rng.random()<0.25: continue
        m=ch[[0,2,1,3,2,3,1,2][k]]+12
        ps=s+int(k*beat/2*SR); pn=int(0.9*SR); pn=min(pn,N-ps)
        if pn<=0: continue
        tp=np.arange(pn)/SR
        p=(np.sin(2*np.pi*n2f(m)*tp)+0.3*np.sin(2*np.pi*n2f(m)*2*tp))*np.exp(-tp*5)*0.09
        pan=0.3+0.4*rng.random()
        out[ps:ps+pn,0]+=p*(1-pan); out[ps:ps+pn,1]+=p*pan
    # soft kick on 1 and 3, hat on offbeats
    for k in range(4):
        ks=s+int(k*beat*SR)
        if k in (0,2):
            kn=min(int(0.3*SR),N-ks)
            if kn>0:
                tk=np.arange(kn)/SR
                kk=np.sin(2*np.pi*(50+60*np.exp(-tk*30))*tk)*np.exp(-tk*12)*0.22
                out[ks:ks+kn]+=kk[:,None]
        hs=ks+int(beat/2*SR); hn=min(int(0.06*SR),N-hs)
        if hn>0:
            h=rng.standard_normal(hn)*np.exp(-np.arange(hn)/SR*80)*0.025
            h=np.diff(np.concatenate([[0],h]))
            out[hs:hs+hn]+=h[:,None]
# vinyl noise
noise=rng.standard_normal((N,2))*0.004
out+=np.cumsum(noise,axis=0)*0.0; out+=noise
# fade in/out
f=int(3*SR); out[:f]*=np.linspace(0,1,f)[:,None]; out[-f*2:]*=np.linspace(1,0,f*2)[:,None]
out/=np.abs(out).max()*1.05
w=wave.open('bgm.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
