set -e
D=media/videos/script/1080p60
python3 - <<'EOF'
import json,subprocess
D='media/videos/script/1080p60'
narr=dict(json.load(open('narration.json')));inv={v:k for k,v in narr.items()}
scenes="S1Wall S2Proxy S3Airport S4Routes S5Choose S6Start S7Safe S8End".split()
off=0.0;events=[];srt=[];n=0
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace('.',',')
def parse(t):
    h,m,s=t.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(s)
for sc in scenes:
    dur=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f'{D}/{sc}.mp4']))
    for b in open(f'{D}/{sc}.srt',encoding='utf-8').read().strip().split('\n\n'):
        L=b.split('\n');a,e=L[1].split(' --> ');body='\n'.join(L[2:])
        st=off+parse(a);events.append((inv[body],st));n+=1
        srt.append(f"{n}\n{ts(st)} --> {ts(off+parse(e))}\n{body}\n")
    off+=dur
open('final.srt','w',encoding='utf-8').write('\n'.join(srt))
args=['ffmpeg','-v','error','-y'];f=[]
for i,(sid,st) in enumerate(events):
    args+=['-i',f'audio/{sid}.mp3'];ms=int(st*1000)+50
    f.append(f'[{i}:a]adelay={ms}|{ms},aformat=channel_layouts=stereo[a{i}]')
f.append(''.join(f'[a{i}]' for i in range(len(events)))+f'amix=inputs={len(events)}:normalize=0,apad,atrim=0:{off}[out]')
args+=['-filter_complex',';'.join(f),'-map','[out]','-c:a','aac','-b:a','160k','voice.m4a']
subprocess.run(args,check=True);print(len(events),off)
EOF
for s in S1Wall S2Proxy S3Airport S4Routes S5Choose S6Start S7Safe S8End; do echo "file '$D/$s.mp4'"; done > concat.txt
ffmpeg -v error -y -f concat -safe 0 -i concat.txt -c copy video_only.mp4
ffmpeg -v error -y -i video_only.mp4 -i voice.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart final.mp4
