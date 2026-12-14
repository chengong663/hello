import os, re, sys, json, math, wave, asyncio, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT=Path('/workspace')
BASE=ROOT/'短剧改编/制作资产/EP1'
SC=BASE/'scenes'; AU=BASE/'audio'; BU=BASE/'build'
for p in (AU,BU): p.mkdir(parents=True,exist_ok=True)
TMP=Path('/tmp/ep1'); TMP.mkdir(exist_ok=True)
PROXY=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
SR=48000; FPS=30

# ---------- image reframing ----------
def reframe(src,dst,cx=.5,cy=.55,width_frac=1.0):
    im=Image.open(src).convert('RGB'); w,h=im.size
    cw=w*width_frac; ch=cw*16/9
    if ch>h:
        ch=h; cw=ch*9/16
    x0=max(0,min(w-cw,w*cx-cw/2)); y0=max(0,min(h-ch,h*cy-ch/2))
    im=im.crop((round(x0),round(y0),round(x0+cw),round(y0+ch))).resize((1080,1920),Image.Resampling.LANCZOS)
    im.save(dst,quality=94)

reframe(SC/'S02_车内惊醒.jpg',BU/'car.jpg',.43,.85,.50)
reframe(SC/'S04_警徽信封.jpg',BU/'badge.jpg',.50,.58,.88)
reframe(SC/'S03_早餐摊倒地.jpg',BU/'street.jpg',.50,.52,1.0)
reframe(SC/'S08_微笑死者.jpg',BU/'smile.jpg',.52,.50,.92)
reframe(SC/'S05_解剖室.jpg',BU/'autopsy.jpg',.50,.53,.95)
reframe(SC/'S06_七钉X光.jpg',BU/'xray.jpg',.50,.43,.86)
reframe(SC/'S07_姜晓近景.jpg',BU/'jiang.jpg',.50,.23,.44)
_op=Image.open(BU/'car.jpg').convert('RGB').filter(ImageFilter.GaussianBlur(5))
_op=ImageEnhance.Brightness(_op).enhance(.28)
_op.save(BU/'opening.jpg',quality=92)

# top/bottom legibility gradient
grad=Image.new('RGBA',(1080,1920),(0,0,0,0)); px=grad.load()
for y in range(1920):
    a=0
    if y<250: a=int(150*(1-y/250)**1.6)
    if y>1510: a=max(a,int(205*((y-1510)/410)**1.35))
    if a:
        for x in range(1080): px[x,y]=(0,0,0,a)
grad.save(TMP/'gradient.png')

# ---------- voice ----------
async def tts(text,voice,out,rate='-10%',pitch='-6Hz'):
    import edge_tts
    for i in range(3):
        try:
            c=edge_tts.Communicate(text,voice,rate=rate,pitch=pitch,proxy=PROXY)
            await c.save(str(out))
            if out.stat().st_size>1000: return
        except Exception as e:
            print('TTS retry',i,text[:12],repr(e)[:120]); await asyncio.sleep(2)
    raise RuntimeError('TTS failed: '+text)

LIN='zh-CN-YunxiNeural'; RULE='zh-CN-YunyangNeural'; MAN='zh-CN-YunxiNeural'
# id, text, voice, rate, pitch
voices={
 'rule':('77777。第四十七条规则。一整天不能说话。说话，等于死亡。',RULE,'-8%','-10Hz'),
 'car1':('规则降临第四十七天。每天七点零七分一条新规则，违反的人，会死。',LIN,'+0%','-8Hz'),
 'cartest':('我试着发出一点气声，没事。可刚恢复正常音量，心脏就像被一只手猛地攥住。',LIN,'-4%','-8Hz'),
 'badge1':('信封上写着，别说话了。警徽是我辞职时扔进护城河的，三天前，它自己回到了车里。',LIN,'+0%','-8Hz'),
 'badge2':('背面有二十八道划痕。我亲手刻了二十七道。多出来的一道，不是我的字。',LIN,'+0%','-8Hz'),
 'man1':('喂？喂——',MAN,'+2%','+0Hz'),
 'street1':('他只是接了个电话。',LIN,'-4%','-8Hz'),
 'smile1':('他死了。可他在笑。',LIN,'-4%','-8Hz'),
 'smile2':('别的死者瞳孔放大，只有他，笑得像终于看见了答案。',LIN,'+0%','-8Hz'),
 'autopsy1':('姜晓在鉴定中心等我。她今天的规则，是必须戴手套。',LIN,'+0%','-8Hz'),
 'autopsy2':('我们交换了今天的规则，却谁也不敢出声。',LIN,'-4%','-8Hz'),
 'xray1':('死者嘴里有七颗钉子，排成北斗。',LIN,'-4%','-8Hz'),
 'xray2':('第四十六条规则，是不要抬头。有人告诉他，抬头就能看见，七是谁。',LIN,'+0%','-8Hz'),
 'rib1':('肋骨二十八根，每根都刻着一个七。',LIN,'-4%','-8Hz'),
 'rib2':('二十八等于四乘七。七，又是七。',LIN,'-4%','-8Hz'),
 'memo1':('她给我看了一条旧备忘录。日期，停在规则第三天。',LIN,'+0%','-8Hz'),
 'end1':('她的规则，从来没有那么简单。',LIN,'-6%','-10Hz'),
}
async def make_all_voices():
    for k,(txt,v,r,p) in voices.items():
        mp3=AU/(k+'.mp3'); wav=AU/(k+'.wav')
        if not mp3.exists() or mp3.stat().st_size<1000:
            await tts(txt,v,mp3,r,p)
        if not wav.exists():
            subprocess.run(['ffmpeg','-y','-v','error','-i',str(mp3),'-ar',str(SR),'-ac','1',str(wav)],check=True)
asyncio.run(make_all_voices())

def wav_dur(k):
    with wave.open(str(AU/(k+'.wav')),'rb') as w: return w.getnframes()/w.getframerate()

# shot: id, image or None, min duration, cues[(offset,key,display)]
shots=[
 dict(id='s00_black',img='opening.jpg',min=8.4,cues=[(.45,'rule','77777。第47条规则。\n一整天不能说话。说话＝死亡。')]),
 dict(id='s01_car',img='car.jpg',min=15.5,cues=[(.45,'car1','规则降临第47天。每天7:07，都会有一条新规则。违反的人，会死。'),(.45,'cartest','我试着发出一点气声，没事。可刚恢复正常音量，心脏就像被一只手猛地攥住。')]),
 dict(id='s02_badge',img='badge.jpg',min=15.5,cues=[(.45,'badge1','这枚警徽，我辞职那天扔进了护城河。三天前，它自己回到了车里。'),(7.75,'badge2','背面有28道划痕。我亲手刻了27道。多出来的一道，不是我的字。')]),
 dict(id='s03_street',img='street.jpg',min=6.8,cues=[(.35,'man1','西装男人：喂？喂——'),(2.75,'street1','他只是接了个电话。')]),
 dict(id='s04_smile',img='smile.jpg',min=13.5,cues=[(.45,'smile1','他死了。可他在笑。'),(4.15,'smile2','别的死者瞳孔放大，只有他，笑得像终于看见了答案。')]),
 dict(id='s05_autopsy',img='autopsy.jpg',min=12.5,cues=[(.45,'autopsy1','姜晓在鉴定中心等我。她今天的规则，是必须戴手套。'),(7.35,'autopsy2','我们交换了今天的规则，却谁也不敢出声。')]),
 dict(id='s06_xray',img='xray.jpg',min=15.0,cues=[(.45,'xray1','死者嘴里有七颗钉子，排成北斗。'),(5.15,'xray2','第46条规则，是不要抬头。有人告诉他，抬头就能看见“7”是谁。')]),
 dict(id='s07_rib',img='autopsy.jpg',min=11.0,cues=[(.45,'rib1','肋骨28根，每根都刻着一个“7”。'),(5.75,'rib2','28＝4×7。七，又是七。')]),
 dict(id='s08_memo',img='jiang.jpg',min=15.0,cues=[(.45,'memo1','她给我看了一条旧备忘录。日期，停在规则第三天。')]),
 dict(id='s09_end',img='autopsy.jpg',min=7.2,cues=[(.45,'end1','她的规则，从来没有那么简单。')]),
]
# 按每条配音的实际时长顺序排布，避免字幕/旁白重叠
for s in shots:
    cursor=.45
    spaced=[]
    for off,k,txt in s['cues']:
        off=max(off,cursor)
        spaced.append((off,k,txt))
        cursor=off+wav_dur(k)+.30
    s['cues']=spaced
t=0
for s in shots:
    end=s['min']
    for off,k,_ in s['cues']:
        end=max(end,off+wav_dur(k)+.60)
    s['dur']=round(end+.20,3); s['start']=t; t+=s['dur']
DURATION=t
print('总时长',round(DURATION,2),'秒')

# ---------- ASS timeline ----------
def ass_time(x):
    h=int(x//3600); m=int((x%3600)//60); sec=x%60
    return f'{h}:{m:02d}:{sec:05.2f}'
header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Noto Sans CJK SC,54,&H00FFFFFF,&H000000FF,&H90000000,&H80000000,0,0,0,0,100,100,0,0,1,3.2,1.2,2,70,70,190,1
Style: Rule,Noto Sans CJK SC,72,&H00F2F2FF,&H000000FF,&H00101018,&HFF080810,1,0,0,0,100,100,1,0,3,28,0,5,60,60,0,1
Style: SMS,Noto Sans CJK SC,46,&H00F4F4F4,&H000000FF,&H00101018,&HD8101820,0,0,0,0,100,100,0,0,3,22,0,5,70,70,0,1
Style: Red,Noto Sans CJK SC,52,&H004A4AFF,&H000000FF,&H00101018,&HD8101018,1,0,0,0,100,100,0,0,3,22,0,5,70,70,0,1
Style: Badge,Noto Sans CJK SC,43,&H0066D7FF,&H000000FF,&H90000000,&H90000000,1,0,0,0,100,100,1,0,1,2.5,1,9,50,55,145,1
Style: Title,Noto Sans CJK SC,64,&H00FFFFFF,&H000000FF,&H00101018,&HD9050810,1,0,0,0,100,100,3,0,3,18,0,8,50,50,200,1
Style: Small,Noto Sans CJK SC,32,&H00B8C4CC,&H000000FF,&H90000000,&H90000000,0,0,0,0,100,100,1,0,1,1.5,0,7,42,40,55,1
Style: End,Noto Sans CJK SC,66,&H00FFFFFF,&H000000FF,&H00101018,&HD9050810,1,0,0,0,100,100,2,0,3,20,0,5,60,60,0,1
'''
events=[]
def wrap_plain(text,n=16):
    out=[]
    avoid_start='。！？；，、：—”’）'
    for block in text.replace('\n','\\N').split('\\N'):
        lines=max(1,math.ceil(len(block)/n))
        if lines>1 and len(block)-(lines-1)*n<=4:
            n=math.ceil(len(block)/lines)
        line=''; i=0
        while i<len(block):
            ch=block[i]; line+=ch; i+=1
            if len(line)>=n and i<len(block):
                if block[i] in avoid_start:
                    line+=block[i]; i+=1
                if i<len(block):
                    out.append(line); line=''
        if line: out.append(line)
    return '\\N'.join(out)
def ev(start,end,style,text):
    events.append(f'Dialogue: 0,{ass_time(start)},{ass_time(end)},{style},,0,0,0,,{text}')
# persistent AI label
ev(0,DURATION,'Small','AI生成画面 · 配音样片')
for s in shots:
    st=s['start']
    for off,k,txt in s['cues']:
        a=st+off; b=min(st+s['dur']-.15,a+wav_dur(k)+.45)
        style='Rule' if k=='rule' else 'Sub'
        if k=='rule':
            txt='{\\pos(540,760)}{\\fs38\\c&H0066D7FF&}发件人 77777    07:07\\N\\N{\\fs64\\c&H00F2F2FF&}第47条规则\\N\\N一整天不能说话。\\N说话，等于死亡。'
            show=txt
        else:
            show=wrap_plain(txt)
        ev(a,b,style,show.replace('\n','\\N'))
# specific overlays
s=shots[1]; ev(s['start']+.5,s['start']+5.2,'Title','七条规则\\N{\\fs46\\c&H00D8E0E6&}第1集《不能说话》')
s=shots[2]; ev(s['start']+.6,s['start']+4.8,'SMS','{\\pos(540,1250)}牛皮纸信封：别说话了')
s=shots[2]; ev(s['start']+s['cues'][1][0]+.1,s['start']+s['dur']-.2,'Badge','警徽划痕  28')
s=shots[5]
for off,dur,txt in [(1.0,2.7,'姜晓：今天的规则？'),(4.0,2.9,'林七：一整天不能说话。你呢？'),(7.2,3.6,'姜晓：必须戴手套。\\N我们收到的，可能不是同一条。')]:
    ev(s['start']+off,s['start']+off+dur,'SMS','{\\pos(540,700)}'+txt)
s=shots[8]
ev(s['start']+6.5,s['start']+8.5,'SMS','{\\pos(540,650)}{\\fs38}规则第3天 · 旧备忘录')
ev(s['start']+8.4,s['start']+10.5,'SMS','{\\pos(540,760)}我今天的规则是——')
ev(s['start']+10.4,s['start']+s['dur']-.25,'Red','{\\pos(540,800)}必须杀死一个\\N你信任的人。')
s=shots[9]
ev(s['start']+s['cues'][0][0]+wav_dur('end1')+.25,s['start']+s['dur']-.3,'End','{\\pos(540,760)}第2集《七颗钉子》\\N\\N{\\fs38\\c&H00B8C4CC&}未完待续')
(TMP/'ep1.ass').write_text(header+'\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'+'\n'.join(events),encoding='utf-8')

# save timeline for QA
(BASE/'build'/'timeline.json').write_text(json.dumps({'duration':DURATION,'shots':shots},ensure_ascii=False,indent=2),encoding='utf-8')

# ---------- audio mix ----------
N=int(math.ceil(DURATION*SR)); mix=np.zeros(N,dtype=np.float64)
def add_sig(sig,at,gain=1.0):
    i=int(at*SR); n=len(sig)
    if i>=N: return
    n=min(n,N-i); mix[i:i+n]+=sig[:n]*gain

def read_wav(k):
    with wave.open(str(AU/(k+'.wav')),'rb') as w:
        x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
    x=x[:int(SR*.99)] if False else x
    peak=np.max(np.abs(x)) if len(x) else 0
    if peak>0: x=x*(.82/peak)
    fade=int(.015*SR)
    if len(x)>2*fade:
        x[:fade]*=np.linspace(0,1,fade); x[-fade:]*=np.linspace(1,0,fade)
    return x

for s in shots:
    for off,k,_ in s['cues']:
        add_sig(read_wav(k),s['start']+off,1.0)

tt=np.arange(N)/SR
# low drone, slow movement
drone=(np.sin(2*np.pi*48*tt)+.55*np.sin(2*np.pi*72*tt)+.28*np.sin(2*np.pi*96*tt))
drone*= (.028+.009*np.sin(2*np.pi*.07*tt))
mix+=drone
rng=np.random.default_rng(7)
def env(n,attack,decay):
    e=np.ones(n); a=min(n,int(attack*SR)); d=min(n-a,int(decay*SR))
    if a: e[:a]=np.linspace(0,1,a)
    if d: e[-d:]=np.linspace(1,0,d)**1.5
    return e

def vibe(dur=.22):
    n=int(dur*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*180*t)*(.4+.6*(np.sin(2*np.pi*24*t)>0))*np.exp(-t*4)*.5
for at in [.35,1.05,1.75]: add_sig(vibe(),at,.55)

def thud(dur=.65):
    n=int(dur*SR); t=np.arange(n)/SR
    f=90-45*t/dur
    ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)+.25*rng.standard_normal(n))*np.exp(-t*7)*env(n,.005,.6)
add_sig(thud(),shots[3]['start']+2.35,.75)

def ding(dur=.35):
    n=int(dur*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*880*t)+.45*np.sin(2*np.pi*1320*t))*np.exp(-t*12)*.35
for s,offs in [(shots[5],[1.0,4.0,7.2]),(shots[8],[6.5,8.4,10.4])]:
    for o in offs: add_sig(ding(),s['start']+o,.32)

def heartbeat(dur=.32):
    n=int(dur*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*58*t)*np.exp(-t*15)*.8
for at in [shots[4]['start']+.5,shots[4]['start']+.95,shots[8]['start']+10.4,shots[8]['start']+10.85]:
    add_sig(heartbeat(),at,.55)

def sting(dur=1.4):
    n=int(dur*SR); t=np.arange(n)/SR
    return (.5*np.sin(2*np.pi*659*t)+.5*np.sin(2*np.pi*698*t))*env(n,.25,1.1)*.20
add_sig(sting(),shots[8]['start']+10.25,.8)

def whoosh(dur=.5):
    n=int(dur*SR); x=rng.standard_normal(n)
    k=120; x=np.convolve(x,np.ones(k)/k,mode='same')
    return x*env(n,.08,.35)*.5
for s in shots[1:]: add_sig(whoosh(),s['start']-.08,.22)

# final safety limiter / normalize
mix=np.tanh(mix*1.15)
peak=np.max(np.abs(mix))
if peak>.96: mix*=.96/peak
st=np.stack([mix,np.roll(mix,317)],axis=1)
pcm=(st*32767).astype(np.int16)
with wave.open(str(BU/'mix.wav'),'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# ---------- render shots ----------
def run(cmd):
    r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    if r.returncode:
        print(r.stdout[-2000:]); print(r.stderr[-5000:]); raise RuntimeError('ffmpeg failed')
for idx,s in enumerate(shots):
    out=BU/(s['id']+'.mp4'); frames=round(s['dur']*FPS)
    if s['img'] is None:
        color='black'
        cmd=['ffmpeg','-y','-v','error','-f','lavfi','-i',f'color=c={color}:s=1080x1920:r={FPS}','-t',str(s['dur']),'-frames:v',str(frames),'-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',str(out)]
    else:
        zstep=.00032 if idx%2 else .00042
        vf=(f"scale=1620:2880,zoompan=z='min(zoom+{zstep},1.075)':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={FPS},"
            "eq=contrast=1.06:saturation=.82:brightness=-.015")
        cmd=['ffmpeg','-y','-v','error','-i',str(BU/s['img']),'-vf',vf,'-frames:v',str(frames),
             '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),str(out)]
    print('render',s['id'],frames)
    run(cmd)

concat=BU/'concat.txt'
concat.write_text(''.join(f"file '{(BU/(s['id']+'.mp4')).as_posix()}'\n" for s in shots),encoding='utf-8')
silent=BU/'silent.mp4'
run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(concat),'-c','copy',str(silent)])
outdir=ROOT/'短剧改编/成片'; outdir.mkdir(exist_ok=True)
out=outdir/'七条规则_EP1_不能说话_AI样片.mp4'
fc=f"[0:v][2:v]overlay=0:0,subtitles={TMP/'ep1.ass'}:fontsdir=/usr/share/fonts[v]"
run(['ffmpeg','-y','-v','error','-i',str(silent),'-i',str(BU/'mix.wav'),'-loop','1','-i',str(TMP/'gradient.png'),
     '-filter_complex',fc,'-map','[v]','-map','1:a','-t',str(DURATION),
     '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',
     '-c:a','aac','-b:a','192k','-ar','48000','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-movflags','+faststart',str(out)])
print('OUTPUT',out)
print('DURATION',DURATION)
