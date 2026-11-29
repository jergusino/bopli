# score.py -> mix.wav : VO + recorded CC0 sound effects (Kenney packs), no music, no synthesis.
# Every sound is a file from a Kenney pack, placed in time with gain + pan only.
import sys, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from math import gcd
SR=48000; T=45.5; N=int(T*SR)
LIB=sys.argv[1] if len(sys.argv)>1 else '/home/user'
I=LIB+'/calinou/kenney-interface-sounds/addons/kenney_interface_sounds/'
P=LIB+'/boyquotes/kenney-impact-sounds-for-godot/addons/kenney impact sounds/'
C=LIB+'/zuujis-cc0/opengameart-kenney-sound-effect/54-casino-sound-effects-cards-dice-chips/kenney_casino-audio/Audio/'
G=LIB+'/zuujis-cc0/opengameart-kenney-sound-effect/50-rpg-sound-effects/RPGsounds_Kenney/OGG/'
_cache={}
def S(path):
    if path not in _cache:
        a,sr=sf.read(path,always_2d=True); a=a.mean(1)
        if sr!=SR: g=gcd(sr,SR); a=resample_poly(a,SR//g,sr//g)
        _cache[path]=a/(np.max(np.abs(a))+1e-9)
    return _cache[path]
mix=np.zeros((N,2)); used=set()
def add(t0,path,g=.3,pan=0.):
    x=S(path); used.add(path); i=int(t0*SR); x=x[:max(0,N-i)]
    l=np.cos((pan+1)*np.pi/4)*1.41; r=np.sin((pan+1)*np.pi/4)*1.41
    mix[i:i+len(x),0]+=x*g*l; mix[i:i+len(x),1]+=x*g*r

# hook
add(.12,I+'drop_002.wav',.30)
add(2.70,I+'drop_003.wav',.28)
add(3.12,I+'scratch_004.wav',.30,-.2)          # strike-through
add(3.52,I+'maximize_004.wav',.30)             # tile grows into the phone
# chat wall: bubbles pop in, alternating sides
WALL=[5.42,5.55,5.66,5.83,5.92,6.08,6.2,6.31,6.47,6.6,6.7,6.86,7.0,7.16]
DROPS=['drop_001.wav','drop_002.wav','drop_003.wav','drop_004.wav','pluck_001.wav','pluck_002.wav']
for k,t0 in enumerate(WALL): add(t0,I+DROPS[k%6],.16,-.6 if k%2==0 else .6)
for k,t0 in enumerate([7.58,8.22,8.86]): add(t0,P+f'impact_soft_heavy_00{k}.ogg',.55)
add(9.80,P+'impact_wood_heavy_002.ogg',.85); add(9.80,P+'impact_punch_medium_002.ogg',.55)   # stamp
add(11.05,C+'card-slide-2.ogg',.40)            # wall clears
# no perfect text
for k in range(8): add(12.9+k*.07,I+f'click_00{2+k%4}.wav',.30,.2)   # typing
add(13.58,I+'maximize_007.wav',.25,.3)          # send
add(14.22,I+'drop_001.wav',.28,-.3)             # "ok" arrives
add(14.95,I+'maximize_002.wav',.22)             # call screen
add(16.12,I+'close_003.wav',.35)                # no answer
add(16.95,C+'card-slide-5.ogg',.35)             # end button -> tile
add(18.13,I+'glass_004.wav',.35)                # ONE PHOTO
# features
add(19.05,I+'maximize_005.wav',.30)             # tile -> camera
add(19.93,G+'metalLatch.ogg',.55); add(19.95,I+'click_001.wav',.40)  # shutter
add(20.35,C+'card-slide-7.ogg',.40)             # photo flies
add(21.12,C+'card-place-2.ogg',.50); add(21.14,I+'drop_004.wav',.25)  # lands in widget
for k in range(18): add(21.85+k*.085,I+f'tick_00{[1,2,4][k%3]}.wav',.22,.4*np.sin(k))   # clock runs
add(23.55,C+'card-slide-3.ogg',.30)             # mom card
add(25.28,I+'minimize_005.wav',.30)             # into avatars
add(26.45,I+'pluck_002.wav',.30,-.3); add(26.52,I+'pluck_001.wav',.30,.3)   # closer
add(27.55,I+'maximize_006.wav',.28)             # into mom's home screen
add(28.55,I+'drop_002.wav',.18,-.3); add(28.75,I+'drop_003.wav',.18,.3)   # friend widgets
add(31.38,C+'card-slide-1.ogg',.35)             # phone drops away
add(31.98,I+'tick_004.wav',.35)                 # 1 s
tk=33.25; k=0
while tk<35.1:                                  # counter rolls
    add(tk,I+f'tick_00{[1,2,4][k%3]}.wav',.20); tk+=.03+.10*((tk-33.25)/1.85)**2; k+=1
add(35.12,C+'chips-stack-3.ogg',.30)
# end card
add(38.18,I+'maximize_004.wav',.30)             # sliver -> button
add(38.40,I+'confirmation_004.wav',.35)         # icon pops
add(40.90,I+'switch_003.wav',.45)               # button press on "Join the waitlist"

# VO
vo,sr=sf.read('vo.wav'); vo=resample_poly(vo,2,1) if sr==24000 else vo
vo=vo/np.max(np.abs(vo))*.8; V=np.zeros(N); V[:len(vo)]=vo[:N]
mix+=np.stack([V,V],1)
mix/=np.max(np.abs(mix))/.85
sf.write('mix.wav',mix,SR,subtype='PCM_24')
open('sfx-used.txt','w').write('\n'.join(sorted(p.replace(LIB+'/','') for p in used))+'\n')
print('peak',round(float(np.max(np.abs(mix))),3),'sounds used',len(used))
