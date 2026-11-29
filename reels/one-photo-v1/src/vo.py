# Generate VO line by line with Kokoro; write vo.wav + vo.json (line start/end times).
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
T='/tmp/claude-0/-home-user-bopli/c85ddbdc-6ba5-51ea-8433-a0771da2dfe2/scratchpad/tts/'
voice=sys.argv[1]; out=sys.argv[2]; speed=float(sys.argv[3]) if len(sys.argv)>3 else 1.05
# (text, pause after in s). "Bop-lee" = pronunciation of Bopli.
L=[("What if your mom could see you... all day?",.35),
("Not in a chat. Right on her home screen.",.6),
("Every family chat asks the same thing.",.2),
("How are you? All good? Send a pic!",.3),
("Wrong question.",.7),
("There's no perfect text.",.25),
("You type, all good. They read, okay.",.3),
("You call. Nobody picks up.",.8),
("The difference? One photo.",.45),
("Snap it in the morning.",.2),
("It lands in their widget.",.2),
("And it stays there. All day.",.3),
("Like being in the room.",.8),
("Same miles apart. Way closer.",.8),
("Mom's home screen, eight oh two. You, with your coffee.",.6),
("Bop-lee takes one second.",.3),
("The other eighty-six thousand, three hundred and ninety-nine? You just live your day.",.8),
("Bop-lee is coming to iPhone and Android.",.3),
("Join the waitlist.",.25),
("Link in bio.",.6)]
k=Kokoro(T+'kokoro-v1.0.onnx',T+'voices-v1.0.bin')
sr=24000; buf=[np.zeros(int(.4*sr))]; t=.4; meta=[]
for i,(txt,p) in enumerate(L):
    a,sr=k.create(txt,voice=voice,speed=speed,lang='en-us')
    # trim edge silence
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+480]
    meta.append({"i":i+1,"text":txt,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    buf+= [a, np.zeros(int(p*sr))]; t+=len(a)/sr+p
sf.write(out+'.wav',np.concatenate(buf),sr)
json.dump(meta,open(out+'.json','w'),indent=1)
print(voice, round(t,2),'s')
