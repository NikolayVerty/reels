# Нарезка блока вопросов зала (камера только на спикера, слайда нет): кроп следует за спикером.
# python3 -I cut_qa.py TALK WAV WORDS OUT "[(s,e),...]"  — последний сегмент = тихий хвост, предпоследний — финальная фраза (без tight)
import json, wave, numpy as np, subprocess, sys, os, io
from PIL import Image
TALK, WAV, WORDS, OUT, SEGS = sys.argv[1:6]
segs=eval(SEGS)
wf=wave.open(WAV); a=np.frombuffer(wf.readframes(wf.getnframes()),dtype=np.int16).astype(np.float32)/32768
db=20*np.log10(np.sqrt(np.convolve(a**2,np.ones(400)/400,'same'))[::160]+1e-9); thr=np.percentile(db,95)-30
def tight(s,e):
    i0,i1=int(s*100),int(e*100); idx=np.where(db[i0:i1]>thr)[0]
    return (s,e) if len(idx)==0 else (max(s,(i0+idx[0])/100-0.06), min(e,(i0+idx[-1])/100+0.10))
cuts=[tight(*x) for x in segs[:-2]]+segs[-2:]
from rembg import remove,new_session
ses=new_session('u2net_human_seg')
CW,CH,CY=640,600,90
def cx_at(t):
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',TALK,'-frames:v','1','-vf','scale=480:270','-f','image2pipe','-vcodec','png','-'],capture_output=True,check=True).stdout
    m=np.array(remove(Image.open(io.BytesIO(p)).convert('RGB'),session=ses,only_mask=True))>128
    ys,xs=np.where(m[:120]) if m[:120].any() else np.where(m)
    if len(xs)==0: return None
    top=ys.min(); band=xs[ys<top+40]
    return float(np.median(band))*4  # к 1920
track=[]
for s,e in cuts:
    ts=np.arange(s,e+0.01,0.4); xs=[cx_at(t) for t in ts]
    xs=[x if x is not None else np.nan for x in xs]; xs=np.array(xs)
    if np.isnan(xs).all(): xs[:]=960
    xs=np.where(np.isnan(xs),np.nanmedian(xs),xs)
    k=np.ones(5)/5; xp=np.pad(xs,2,mode='edge'); xs=np.convolve(xp,k,'valid')  # сглаживание
    track.append([(round(t-s,2),float(np.clip(x-CW/2,0,1920-CW))) for t,x in zip(ts,xs)])
def expr(tr):
    if len(tr)==1: return f'{tr[0][1]:.0f}'
    e=f'{tr[-1][1]:.1f}'
    for (t0,x0),(t1,x1) in reversed(list(zip(tr,tr[1:]))):
        e=f'if(lt(t,{t1}),{x0:.1f}+({x1:.1f}-{x0:.1f})*(t-{t0})/{max(t1-t0,0.01):.2f},{e})'
    return e
words=json.load(open(WORDS))['words']; nw=[]; off=0
for s,e in cuts:
    for x in words:
        if min(x['end'],e)-max(x['start'],s)>0.06: nw.append({'text':x['text'],'start':round(max(x['start'],s)-s+off,3),'end':round(min(x['end'],e)-s+off,3)})
    off+=e-s
os.makedirs(OUT,exist_ok=True)
json.dump({'source':'Николай Вертий Суровый питерский.mp4','layout':'qa-tracking','cuts':[{'start':round(s,3),'end':round(e,3)} for s,e in cuts],'track':track},open(OUT+'/edit-decisions.json','w'),indent=1)
json.dump({'words':nw},open(OUT+'/transcript.json','w'),ensure_ascii=False,indent=0)
f=[]; n=len(cuts)
for i,(s,e) in enumerate(cuts):
    d=e-s; vol=',volume=0' if i==n-1 else ''; fo=0.08 if i==n-2 else 0.02
    f.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS,crop={CW}:{CH}:'{expr(track[i])}':{CY},scale=1080:1012:flags=lanczos,unsharp=5:5:0.4[v{i}];[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={d-fo:.3f}:d={fo}{vol}[a{i}]")
f.append(''.join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[sp][a]")
f.append("color=c=0x0F0F12:s=1080x1920:r=30[bg];[bg][sp]overlay=0:908:shortest=1,fps=30,format=yuv420p[vo]")
f.append("[a]highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[ao]")
subprocess.run(['ffmpeg','-v','error','-y','-i',TALK,'-filter_complex',';'.join(f),'-map','[vo]','-map','[ao]','-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-b:a','192k',OUT+'/base.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT+'/base.mp4','-vn','-c:a','pcm_s16le',OUT+'/voice.wav'],check=True)
print([(round(s,2),round(e,2)) for s,e in cuts], round(off,2))
