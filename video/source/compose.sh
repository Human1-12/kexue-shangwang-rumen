set -e
cd "$(dirname "$0")"
D=media/videos/script/1080p60
SC="A0Intro A1Wall A2Proxy A3Airport A4Routes A5Choose A6Start A7Safe A9Learn A8End"
python3 - "$D" $SC <<'PY'
import json,subprocess,sys
D=sys.argv[1];scenes=sys.argv[2:]
narr=json.load(open('narration.json'))
narr=dict(narr) if isinstance(narr,list) else narr
inv={v:k for k,v in narr.items()}
off=0.0;events=[];srt=[];n=0
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace('.',',')
def parse(t):
    h,m,s=t.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(s)
sfx=[]
for sc in scenes:
    f=f'{D}/{sc}.mp4'
    dur=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f]))
    has=subprocess.check_output(['ffprobe','-v','0','-select_streams','a','-show_entries','stream=index','-of','csv=p=0',f]).strip()
    o=f'tmp_sfx_{sc}.wav'
    if has: subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vn','-af',f'aformat=sample_rates=44100:channel_layouts=stereo,apad,atrim=0:{dur}','-ar','44100',o],check=True)
    else: subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-t',str(dur),o],check=True)
    sfx.append(o)
    for b in open(f'{D}/{sc}.srt',encoding='utf-8').read().strip().split('\n\n'):
        L=b.split('\n');a,e=L[1].split(' --> ');body='\n'.join(L[2:])
        st=off+parse(a);events.append((inv[body],st));n+=1
        srt.append(f"{n}\n{ts(st)} --> {ts(off+parse(e))}\n{body}\n")
    off+=dur
open('final.srt','w',encoding='utf-8').write('\n'.join(srt))
open('sfx_list.txt','w').write(''.join(f"file '{x}'\n" for x in sfx))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','sfx_list.txt','-c','copy','sfx_all.wav'],check=True)
args=['ffmpeg','-v','error','-y'];f=[]
for i,(sid,st) in enumerate(events):
    args+=['-i',f'audio/{sid}.mp3'];ms=int(st*1000)+50
    f.append(f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{i}]')
f.append(''.join(f'[a{i}]' for i in range(len(events)))+f'amix=inputs={len(events)}:normalize=0,apad,atrim=0:{off}[out]')
args+=['-filter_complex',';'.join(f),'-map','[out]','-ar','44100','voice.wav']
subprocess.run(args,check=True)
# bgm ~ -28 dB under voice, ducks a bit more while speaking
subprocess.run(['ffmpeg','-v','error','-y','-i','voice.wav','-i','sfx_all.wav','-i','bgm/bgm.wav','-filter_complex',
 f"[2:a]atrim=0:{off},volume=-20dB,lowpass=f=7000[bg];[0:a]volume=9dB,asplit=2[v1][v2];[bg][v2]sidechaincompress=threshold=0.05:ratio=4:attack=60:release=600[bgd];"
 f"[v1][1:a][bgd]amix=inputs=3:normalize=0,alimiter=limit=0.95[m]",'-map','[m]','-c:a','aac','-b:a','192k','mix.m4a'],check=True)
print(len(events),round(off,2))
PY
for s in $SC; do echo "file '$D/$s.mp4'"; done > concat.txt
ffmpeg -v error -y -f concat -safe 0 -i concat.txt -map 0:v -c copy video_only.mp4
ffmpeg -v error -y -i video_only.mp4 -i mix.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart final.mp4
rm -f tmp_sfx_*.wav
