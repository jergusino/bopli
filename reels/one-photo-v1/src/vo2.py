# vo2.py: phrase-by-phrase VO with natural pauses and pace (Kokoro, af_heart).
# Each phrase has an anchor: the time in the authored animation where that phrase starts.
# Output: vo.wav, vo.json (phrases with real start/end), warp.js (real time -> authored time knots).
import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
T='../tts/'; V='af_heart'
# (text, speed, pause after [s], authored anchor [s])
P=[
("What if...",                          .92, .42, .42),
("your mom could see you...",           .98, .16, .74),
("all day?",                            .92, .55, 1.86),
("Not in a chat.",                     1.00, .30, 2.69),
("Right on her home screen.",           .98, .5, 3.72),
("Every family chat asks the same thing.",1.02,.30, 5.33),
("How are you?",                       1.08, .14, 7.58),
("All good?",                          1.08, .14, 8.22),
("Send a pic!",                        1.00, .40, 8.86),
("Wrong question.",                     .90, .6, 9.79),
("There's no perfect text.",            .98, .32, 11.33),
("You type, all good.",                1.00, .28, 12.87),
("They read: okay.",                    .96, .50, 13.95),
("You call.",                           .98, .30, 15.00),
("Nobody picks up.",                    .94, .62, 15.75),
("The difference?",                     .94, .55, 17.28),
("One photo.",                          .88, .60, 18.15),
("Snap it in the morning.",            1.02, .22, 19.10),
("It lands in their widget.",          1.02, .22, 20.40),
("And it stays there...",               .98, .14, 21.80),
("all day.",                            .94, .35, 22.70),
("Like being in the room.",             .94, .6, 23.60),
("Same miles apart.",                   .96, .25, 25.42),
("Way closer.",                         .92, .62, 26.45),
("Mom's home screen, eight oh two.",   1.00, .25, 28.05),
("You, with your coffee.",              .96, .60, 29.70),
("Bop-lee takes one second.",          1.00, .35, 31.50),
("The other eighty-six thousand, three hundred and ninety-nine?",1.06,.30,33.16),
("You just live your day.",             .95, .6, 35.70),
("Bop-lee is coming to iPhone and Android.",1.00,.35,38.37),
("Join the waitlist.",                 1.00, .25, 40.83),
("Link in bio.",                        .96, .60, 42.06),
]
k=Kokoro(T+'kokoro-v1.0.onnx',T+'voices-v1.0.bin')
sr=24000; t=.42; buf=[np.zeros(int(t*sr))]; meta=[]
for i,(txt,sp,pause,anc) in enumerate(P):
    a,sr=k.create(txt,voice=V,speed=sp,lang='en-us')
    st=np.where(np.abs(a)>0.002)[0][0]; nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,st-240):nz[-1]+600]
    if txt.startswith('What if'): a=a[:-int(.085*sr)-600]   # long 'f' read as 'ifs'
    fade=np.ones(len(a)); f=min(480,len(a)//4); fade[-f:]=np.linspace(1,0,f); a=a*fade
    meta.append(dict(i=i+1,text=txt,start=round(t,3),end=round(t+len(a)/sr,3),anchor=anc,speed=sp))
    buf+=[a,np.zeros(int(pause*sr))]; t+=len(a)/sr+pause
TEND=round(meta[-1]['end']+2.6,2)
sf.write('vo.wav',np.concatenate(buf),sr)
json.dump(meta,open('vo.json','w'),indent=1)
# warp knots: real -> authored. Phrase starts map to anchors; film end maps to authored 45.5.
knots=[[0,0]]+[[m['start'],m['anchor']] for m in meta]+[[TEND,45.5]]
open('comp/warp.js','w').write(f"window.WARP={json.dumps(knots)};window.__T={TEND};\n")
json.dump(knots,open('warp.json','w'))
r=[(knots[j+1][0]-knots[j][0])/(knots[j+1][1]-knots[j][1]) for j in range(len(knots)-1)]
print('VO',round(t,2),'s  film',TEND,'s  stretch min/max',round(min(r),2),round(max(r),2))
for j,x in enumerate(r):
    if x<.75 or x>1.35: print('  big stretch',j,knots[j],knots[j+1],round(x,2))
