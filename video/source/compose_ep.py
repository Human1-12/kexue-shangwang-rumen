import json,subprocess,sys,os
# usage: compose_ep.py OUT QUALDIR scene1 scene2 ...
out,D=sys.argv[1],sys.argv[2];scenes=sys.argv[3:]
narr=dict(json.load(open('narration.json')))
inv={v:k for k,v in narr.items()}
off=0.0;events=[];srt=[];n=0
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace('.',',')
def parse(t):
    h,m,s=t.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(s)
tmp=f'tmp_{out}';os.makedirs(tmp,exist_ok=True)
sfx=[]
for sc in scenes:
    f=f'{D}/{sc}.mp4'
    dur=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f]))
    has=subprocess.check_output(['ffprobe','-v','0','-select_streams','a','-show_entries','stream=index','-of','csv=p=0',f]).strip()
    o=f'{tmp}/sfx_{sc}.wav'
    if has: subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vn','-af',f'aformat=sample_rates=44100:channel_layouts=stereo,apad,atrim=0:{dur}','-ar','44100',o],check=True)
    else: subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-t',str(dur),o],check=True)
    sfx.append(o)
    sp=f'{D}/{sc}.srt'
    if os.path.exists(sp) and open(sp,encoding='utf-8').read().strip():
        for b in open(sp,encoding='utf-8').read().strip().split('\n\n'):
            L=b.split('\n');a,e=L[1].split(' --> ');body='\n'.join(L[2:])
            st=off+parse(a);events.append((inv[body],st));n+=1
            srt.append(f"{n}\n{ts(st)} --> {ts(off+parse(e))}\n{body}\n")
    off+=dur
open(f'{out}.srt','w',encoding='utf-8').write('\n'.join(srt))
open(f'{tmp}/sfx.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in sfx))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{tmp}/sfx.txt','-c','copy',f'{tmp}/sfx_all.wav'],check=True)
args=['ffmpeg','-v','error','-y'];fl=[]
for i,(sid,st) in enumerate(events):
    args+=['-i',f'audio_fast/{sid}.mp3'];ms=int(st*1000)+50
    fl.append(f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{i}]')
fl.append(''.join(f'[a{i}]' for i in range(len(events)))+f'amix=inputs={len(events)}:normalize=0,apad,atrim=0:{off}[out]')
args+=['-filter_complex',';'.join(fl),'-map','[out]','-ar','44100',f'{tmp}/voice.wav']
subprocess.run(args,check=True)
bg_off=float(os.environ.get('BGOFF','0'))
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{tmp}/voice.wav','-i',f'{tmp}/sfx_all.wav','-stream_loop','-1','-i','bgm/bgm.wav','-filter_complex',
 f"[2:a]atrim={bg_off}:{bg_off+off},asetpts=PTS-STARTPTS,volume=-20dB,lowpass=f=7000,afade=t=in:d=1,afade=t=out:st={max(0,off-2)}:d=2[bg];[0:a]volume=9dB,asplit=2[v1][v2];[bg][v2]sidechaincompress=threshold=0.05:ratio=4:attack=60:release=600[bgd];"
 f"[v1][1:a][bgd]amix=inputs=3:normalize=0,alimiter=limit=0.95[m]",'-map','[m]','-c:a','aac','-b:a','160k',f'{tmp}/mix.m4a'],check=True)
open(f'{tmp}/v.txt','w').write(''.join(f"file '{os.path.abspath(D)}/{s}.mp4'\n" for s in scenes))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{tmp}/v.txt','-map','0:v','-c','copy',f'{tmp}/v.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{tmp}/v.mp4','-i',f'{tmp}/mix.m4a','-map','0:v','-map','1:a','-c:v','copy','-c:a','copy','-shortest','-movflags','+faststart',f'{out}.mp4'],check=True)
print(out,round(off,1),len(events))
