# score.py -> mix.wav : synthesized music bed + sfx + VO (ducked), 48 kHz stereo
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
SR=48000; T=45.5; N=int(T*SR)
rng=np.random.default_rng(7)
def tt(d): return np.arange(int(d*SR))/SR
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
music=np.zeros((N,2)); sfx=np.zeros((N,2))
def add(buf,t0,x,g=1.,pan=0.):
    i=int(t0*SR); x=x[:max(0,N-i)]
    if i<0 or len(x)==0: return
    l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    buf[i:i+len(x),0]+=x*g*l*1.41; buf[i:i+len(x),1]+=x*g*r*1.41
mtof=lambda m:440*2**((m-69)/12)

# ---------------- music: C – Am – F – G, 96 bpm, 1 chord / bar ----------------
BEAT=60/96; BAR=4*BEAT
CH=[[48,52,55,60,64],[45,52,57,60,64],[41,53,57,60,65],[43,55,59,62,67]]
def env_sections(t):
    # (pad, pluck8, pluck4, bass, kick, shaker)
    if t<5.3:  return (1,0,1,0,0,0)
    if t<9.8:  return (1,1,0,0,0,.5)
    if t<11.3: return (.5,0,0,0,0,0)
    if t<17.2: return (.8,0,1,0,0,0)
    if t<18.15:return (0,0,0,0,0,0)
    return (1,1,0,1,1,1)
def pluck(f,d=.5,dec=7.):
    x=tt(d); return (np.sin(2*np.pi*f*x)+.25*np.sin(2*np.pi*4*f*x)*np.exp(-30*x))*np.exp(-dec*x)*(1-np.exp(-400*x))
nb=int(T/BEAT/2)+2
for k in range(nb):                       # 8th-note grid
    t0=k*BEAT/2; bar=int(t0//BAR); ch=CH[bar%4]
    pad,p8,p4,bass,kick,shk=env_sections(t0)
    on_beat=k%2==0
    if p8 or (p4 and on_beat):
        n=ch[[2,3,4,3,1,3,4,2][k%8]]+12
        add(music,t0,pluck(mtof(n)),.10*(p8 or p4),pan=.3*np.sin(k))
    if bass and on_beat:
        x=tt(BEAT*.95); add(music,t0,np.sin(2*np.pi*mtof(ch[0]-12)*x)*np.exp(-2.5*x)*(1-np.exp(-200*x)),.22)
    if kick and k%4==0:
        x=tt(.3); f=50+70*np.exp(-30*x); add(music,t0,np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-12*x),.38)
    if shk:
        x=tt(.06); add(music,t0,hp(rng.standard_normal(len(x)),6000)*np.exp(-60*x),.03*shk*(1.4 if not on_beat else .8),pan=.4)
# pad: one per bar, slow attack, low-passed detuned saws
for bar in range(int(T/BAR)+1):
    t0=bar*BAR; ch=CH[bar%4]; x=tt(BAR+.6)
    s=sum(((x*mtof(n)*dt)%1*2-1) for n in ch[:4] for dt in (1,1.004))
    s=lp(s,900)*np.minimum(1,x/.6)*np.minimum(1,(BAR+.6-x)/.6)
    g=np.array([env_sections(t0+u)[0] for u in x[::480]]); g=np.repeat(g,480)[:len(x)]
    add(music,t0,s*g,.018)
# end: final chord ring + fade
fade=np.ones(N); i0,i1=int(43.6*SR),N; fade[i0:i1]=np.linspace(1,0,i1-i0)**1.5
# near-silence before ONE PHOTO
tm=np.arange(N)/SR; gate=1-np.clip((tm-17.0)/.25,0,1)*(tm<18.15)
music*=(fade*gate)[:,None]

# ---------------- sfx ----------------
def pop(f=700,d=.12): x=tt(d); fr=f*(1+.7*np.exp(-60*x)); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-30*x)
def whoosh(d=.45,lo=300,hi=3000):
    x=tt(d); n=bp(rng.standard_normal(len(x)),lo,hi); return n*np.sin(np.pi*x/d)**2
def click(d=.006,f=3000): x=tt(d); return hp(rng.standard_normal(len(x)),f)*np.exp(-x/d*4)
def thud():
    x=tt(.5); f=48+60*np.exp(-25*x); s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-7*x)
    s[:len(tt(.09))]+=lp(rng.standard_normal(len(tt(.09))),1800)*np.exp(-40*tt(.09))*.8
    return s
def chime(f=1046.5,d=1.6): x=tt(d); return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*1.5*f*x)+.2*np.sin(2*np.pi*2.01*f*x))*np.exp(-3.5*x)*(1-np.exp(-300*x))
def ring(d=.9): x=tt(d); return (np.sin(2*np.pi*440*x)+np.sin(2*np.pi*480*x))*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.03)

add(sfx,.12,pop(520),.25)
add(sfx,2.7,pop(640),.18); add(sfx,3.12,whoosh(.25,1500,6000),.12,pan=-.3)
add(sfx,3.5,whoosh(.6,200,2000),.22)
WALL=[5.42,5.55,5.66,5.83,5.92,6.08,6.2,6.31,6.47,6.6,6.7,6.86,7.0,7.16]
for i,t0 in enumerate(WALL): add(sfx,t0,pop(500+90*((i*7)%5)),.10,pan=(-.6 if i%2==0 else .6))
for t0,f in [(7.58,380),(8.22,420),(8.86,460)]: add(sfx,t0,pop(f,.2),.32); add(sfx,t0,thud()[:SR//6],.25)
add(sfx,9.8,thud(),.75); add(sfx,9.8,click(.02,1500),.3)
add(sfx,11.05,whoosh(.45,300,3000),.2)
for i in range(8): add(sfx,12.9+i*.07+.01*((i*3)%2),click(.004,2500),.18,pan=.2)
add(sfx,13.58,whoosh(.25,800,5000),.14,pan=.4); add(sfx,13.6,pop(880,.1),.15,pan=.3)
add(sfx,14.22,pop(560,.1),.18,pan=-.4)
add(sfx,15.1,ring(.9),.05)
for i,f in enumerate([480,400,320]): x=tt(.12); add(sfx,16.15+i*.13,np.sin(2*np.pi*f*x)*np.sin(np.pi*x/.12),.10)
add(sfx,16.95,whoosh(.5,300,2500),.18)
add(sfx,18.13,chime(784),.16); add(sfx,18.13,chime(1175),.07)
add(sfx,19.05,whoosh(.55,250,2500),.18)
add(sfx,19.95,click(.008,2000),.5); add(sfx,20.01,click(.012,1200),.4)
add(sfx,20.35,whoosh(.8,200,3000),.24)
add(sfx,21.12,thud()[:SR//4],.4); add(sfx,21.14,pop(620),.22)
for i in range(18): add(sfx,21.85+i*.085,click(.003,4000),.10,pan=.5*np.sin(i))
add(sfx,23.55,whoosh(.7,200,1800),.16)
add(sfx,25.28,whoosh(.6,300,2500),.16)
add(sfx,26.45,pop(500,.15),.22,pan=-.3); add(sfx,26.5,pop(750,.15),.22,pan=.3)
add(sfx,27.55,whoosh(.7,250,2500),.16)
add(sfx,28.55,pop(700),.12,pan=-.3); add(sfx,28.75,pop(820),.12,pan=.3)
add(sfx,31.38,whoosh(.6,200,2200),.2)
add(sfx,31.98,pop(1200,.08),.15)
tk=33.25
while tk<35.1:
    add(sfx,tk,click(.003,3500),.12); tk+=.03+.10*((tk-33.25)/1.85)**2
add(sfx,35.1,chime(1568,.8),.05)
add(sfx,38.18,whoosh(.7,250,2500),.18)
add(sfx,38.4,pop(520,.18),.3)
add(sfx,38.4,chime(1046.5,2.5),.10); add(sfx,38.42,chime(1318.5,2.5),.06); add(sfx,38.44,chime(1568,2.5),.05)
add(sfx,40.92,click(.01,1200),.35); add(sfx,40.93,pop(300,.1),.2)

# room: short exponential-noise reverb on music + sfx
ir=rng.standard_normal(int(.7*SR))*np.exp(-np.arange(int(.7*SR))/SR*7); ir=lp(ir,5000); ir/=np.sqrt((ir**2).sum())
def room(x,wet): return x+wet*np.stack([fftconvolve(x[:,c],ir)[:len(x)] for c in (0,1)],1)
music=room(music,.25); sfx=room(sfx,.18)

# ---------------- VO + duck ----------------
vo,sr=sf.read('vo.wav'); vo=resample_poly(vo,2,1) if sr==24000 else vo
vo=hp(vo,80); vo/=np.max(np.abs(vo)); vo*=.8
V=np.zeros(N); V[int(.0*SR):int(.0*SR)+len(vo)]=vo[:N]
envv=lp(np.abs(V),8); envv=np.clip(envv/ (np.percentile(envv[envv>1e-3],80)+1e-9),0,1)
duck=1-.45*envv
mix=music*duck[:,None]+sfx+np.stack([V,V],1)*.9
mix/=np.max(np.abs(mix))/.85
sf.write('mix.wav',mix,SR,subtype='PCM_24')
print('peak',np.max(np.abs(mix)),'len',len(mix)/SR)
