import json, subprocess
from pathlib import Path

ROOT=Path('/workspace')
BASE=ROOT/'短剧改编/制作资产/EP1'
VID=BASE/'video'; BU=BASE/'build'
TMP=Path('/tmp/ep1video'); TMP.mkdir(exist_ok=True)
d=json.load(open(BU/'timeline.json',encoding='utf-8'))
shots=d['shots']; total=d['duration']

# 每个目标镜头由若干真实视频素材组成；数字为该素材占用秒数
plan={
 's00_black':[('S00_手机亮起.mp4',10.01)],
 's01_car':[('S01_惊醒.mp4',8.96),('S10_林七捂嘴.mp4',8.0)],
 's02_badge':[('S02_警徽信封.mp4',9.16),('S11_笔记刻痕.mp4',9.0)],
 's03_street':[('S03_街头倒地.mp4',7.0)],
 's04_smile':[('S04_微笑死者.mp4',7.0),('S12_街面人群.mp4',6.7)],
 's05_autopsy':[('S05_解剖室交流.mp4',8.8),('S15_手机递接.mp4',3.9)],
 's06_xray':[('S06_X光钉.mp4',7.5),('S14_林七看片.mp4',7.7)],
 's07_rib':[('S13_X光细节.mp4',7.0),('S07_肋骨记录.mp4',4.33)],
 's08_memo':[('S08_姜晓备忘录.mp4',9.0),('S15_手机递接.mp4',6.2)],
 's09_end':[('S09_白布尾钩.mp4',7.4)],
}

def probe(p):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',str(p)],text=True).strip())
def run(cmd):
    r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    if r.returncode:
        print(r.stderr[-6000:]); raise RuntimeError('ffmpeg failed')

segments=[]
for s in shots:
    sid=s['id']; parts=plan[sid]
    assert abs(sum(x[1] for x in parts)-s['dur'])<.03,(sid,sum(x[1] for x in parts),s['dur'])
    for j,(fn,dur) in enumerate(parts):
        src=VID/fn; sd=probe(src)
        out=TMP/f'{sid}_{j}.mp4'
        # 若目标略长于源，仅做轻微慢放；不冻结画面
        factor=max(1.0,dur/max(sd-.05,.1))
        if factor>1.25: raise RuntimeError(f'{fn} needs extreme slow {factor}')
        vf=(f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
            f"setpts=PTS*{factor:.6f},fps=30,trim=duration={dur:.3f},setpts=PTS-STARTPTS,"
            "eq=contrast=1.03:saturation=.90")
        run(['ffmpeg','-y','-v','error','-i',str(src),'-vf',vf,'-an',
             '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',
             '-r','30','-frames:v',str(round(dur*30)),str(out)])
        segments.append(out)
        print('render',out.name,dur)

concat=TMP/'concat.txt'
concat.write_text(''.join(f"file '{p.as_posix()}'\n" for p in segments),encoding='utf-8')
silent=TMP/'silent.mp4'
run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(concat),'-c','copy',str(silent)])
out=ROOT/'短剧改编/成片/七条规则_EP1_不能说话_全视频版.mp4'
ass=BASE/'subtitles'/'EP1.ass'
if not ass.exists(): raise FileNotFoundError('缺少已验收字幕时间轴 /tmp/ep1.ass')
fc=f"[0:v][2:v]overlay=0:0,subtitles={ass}:fontsdir=/usr/share/fonts[v]"
run(['ffmpeg','-y','-v','error','-i',str(silent),'-i',str(BU/'mix.wav'),'-loop','1','-i',str(BASE/'subtitles'/'gradient.png'),
     '-filter_complex',fc,'-map','[v]','-map','1:a','-t',f'{total:.3f}',
     '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',
     '-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',str(out)])
print('OUTPUT',out)
print('TOTAL',total)
