# score.py -> mix.wav : VO + recorded sound effects from SoundKit by Soundza (CC0, non-AI).
# No music, no synthesis. Each sound is placed so its marked hit point (syncMs) lands on the cue,
# loudness-matched (RMS of its loud part), then given a gain and a pan.
import sys, json, subprocess, numpy as np, soundfile as sf, io
from scipy.signal import resample_poly
SR=48000
# cue times below are in the authored animation timeline; warp.json maps them to real (VO) time
K=json.load(open('warp.json')); T=K[-1][0]; N=int(T*SR)
def real(b):
    for (a0,b0),(a1,b1) in zip(K,K[1:]):
        if b<=b1: return a0+(a1-a0)*(b-b0)/(b1-b0)
    return K[-1][0]
LIB=sys.argv[1] if len(sys.argv)>1 else '/home/user/sfxcand/soundkit-mp3'
CAT={c['name']:c for c in json.load(open(LIB+'/catalog.json'))}
_c={}
def S(name):
    if name not in _c:
        raw=subprocess.run(['ffmpeg','-v','error','-i',f'{LIB}/{name}.mp3','-ac','1','-ar',str(SR),'-f','wav','-'],capture_output=True,check=True).stdout
        a,_=sf.read(io.BytesIO(raw))
        w=int(.02*SR); n=max(1,len(a)//w); r=np.sqrt((a[:n*w].reshape(n,w)**2).mean(1)) if len(a)>=w else np.array([np.sqrt(np.mean(a**2))])
        loud=np.mean(np.sort(r)[-max(1,n//5):])          # RMS of the loudest 20 %
        _c[name]=a/(loud+1e-9)*0.1                         # -> loud part at -20 dBFS RMS
    return _c[name]
mix=np.zeros((N,2)); used={}
def hit(t,name,db=0.,pan=0.):
    """place sound so its hit point lands at t; db relative to the matched level"""
    x=S(name)*10**(db/20); used[name]=used.get(name,0)+1
    i=int((real(t)-CAT[name]['sync']/1000)*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,N-i)]
    l=np.cos((pan+1)*np.pi/4)*1.41; r=np.sin((pan+1)*np.pi/4)*1.41
    mix[i:i+len(x),0]+=x*l; mix[i:i+len(x),1]+=x*r

# --- hook
hit(.12,'bubble-pop-ui-tap',2)
hit(.45,'soft-ui-tap',-6); hit(.76,'soft-ui-tap',-6); hit(1.10,'soft-ui-tap',-6)   # words land
hit(1.86,'clean-mouth-pop',-3)                                                       # "all day?"
hit(2.70,'mouth-bubble-pop-2',-3)                                                    # chat bubble
hit(3.14,'punch-swish',-1,-.2)                                                       # strike-through
hit(3.62,'air-whoosh',7)                                                            # tile grows into phone
hit(5.30,'super-slow-whoosh',1)                                                     # pull back
# --- chat wall
WALL=[5.42,5.55,5.66,5.83,5.92,6.08,6.2,6.31,6.47,6.6,6.7,6.86,7.0,7.16]
POPS=['bubble-1','crisp-mouth-pop','low-bubble-pop','short-pop','mouth-bubble-pop-2','plop-2','bubble-pop-ui-tap']
for k,t0 in enumerate(WALL): hit(t0,POPS[k%len(POPS)],-9,-.55 if k%2==0 else .55)
for t0 in (7.58,8.22,8.86): hit(t0,'hit-4',-4); hit(t0,'clean-mouth-pop',-6)
hit(9.80,'reverse-impact-riser',-12)                                                 # riser into the stamp
hit(9.80,'deep-bass-thump',0); hit(9.80,'crisp-block-click',-3)                      # stamp
hit(11.10,'fast-cloth-whoosh',2)                                                    # wall clears
# --- no perfect text
KEYS=['soft-keyboard-click','computer-keyboard-click','mechanical-keyboard-keystroke','clicky-keyboard-click']
for k in range(8): hit(12.9+k*.07,KEYS[k%4],-6,.15)
hit(13.60,'light-rope-whoosh',-1,.3)                                                 # send
hit(14.22,'pop-up-notification-chime',-8,-.3)                                        # "ok"
hit(14.97,'swipe-ui-transition',-1)                                                  # call screen
hit(16.15,'error-notification-tone',-10)                                             # no answer
hit(16.98,'air-whoosh',5)                                                           # button -> tile
# --- the difference? (near-silence) -> ONE PHOTO
hit(18.15,'fast-ascend-riser',-8); hit(18.15,'deep-bass-thump',-4); hit(18.15,'glass-ding',-6)
# --- features
hit(19.12,'compressed-air-whoosh',5)                                                # tile -> camera
hit(19.95,'camera-shutter-snap',5)                                                   # shutter
hit(20.42,'bright-cloth-swish',2)                                                   # photo flies
hit(21.15,'waterdrop-ui-click',0); hit(21.15,'deep-bass-thump',-10)                 # lands in widget
for k in range(18): hit(21.85+k*.085,'tick-1',-8,.35*np.sin(k))                      # clock runs
hit(23.60,'super-slow-whoosh',4)                                                    # mom card
hit(25.32,'fast-cloth-swish',0)                                                     # into avatars
hit(26.50,'clean-mouth-pop',-3,-.3); hit(26.56,'crisp-mouth-pop',-4,.3)              # closer
hit(27.62,'air-whoosh',5)                                                           # into mom's home screen
hit(28.60,'drop-1',-6,-.3); hit(28.80,'drop-2',-6,.3)                                # friend widgets
hit(31.45,'fast-cloth-whoosh',1)                                                    # phone drops away
hit(31.98,'mouse-click-crisp',-4)                                                    # "1 s"
tk=33.25
while tk<35.1:                                                                       # counter rolls
    hit(tk,'tick-1',-8); tk+=.03+.10*((tk-33.25)/1.85)**2
hit(35.12,'glass-3',-6)
# --- end card
hit(38.20,'air-whoosh',5)                                                           # sliver -> button
hit(38.42,'bubble-pop-ui-tap',-2); hit(38.42,'crystalline-shimmer-sting',-12)         # icon + logo sting
hit(40.92,'mouse-click-crisp',-1)                                                    # button press

# --- VO on top
vo,sr=sf.read('vo.wav'); vo=resample_poly(vo,2,1) if sr==24000 else vo
vo=vo/np.max(np.abs(vo))*.8; V=np.zeros(N); V[:len(vo)]=vo[:N]
mix=mix*0.57+np.stack([V,V],1)   # sfx about 4 dB lower than v3
mix/=np.max(np.abs(mix))/.85
sf.write('mix.wav',mix,SR,subtype='PCM_24')
with open('sfx-used.txt','w') as f:
    for n,c in sorted(used.items()): f.write(f"{n}  ({CAT[n]['title']}, x{c})  https://soundza.com/sound/{n}\n")
print('peak',round(float(np.max(np.abs(mix))),3),'sounds',len(used))
