"""Montaz 0,0-28,8 s: plansze wypalane laserem (laser.py), kadr 01 (fade in od 9,5, czarno o 18,5), loading_v5, dzwiek z Ster.wav.
uzycie: montaz.py obraz_lub_film wyjscie.mp4 [przesuniecie_s]   (film: sekunda 0 = 9,0 s piosenki)"""
import subprocess, sys
R='C:/Users/Konrad/Claudia/Druga/'; src,out=sys.argv[1:3]; d=float(sys.argv[3]) if len(sys.argv)>3 else 0
png=src.endswith('.png'); sc='scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,setsar=1,fps=24,format=yuv420p'
wej=['-loop','1','-t','9','-i',src] if png else ['-i',src]
v=f"[0:v]{'' if png else f'trim=start={.5+d}:duration=9,setpts=PTS-STARTPTS,'}{sc},tpad=stop_mode=clone:stop_duration=1,trim=duration=9,fade=t=in:st=0:d=1.4,fade=t=out:st=8:d=1[a];"
f=v+f"[3:v]fps=24,format=yuv420p,setsar=1,setpts=PTS-STARTPTS[c];[1:v]{sc},setpts=PTS-STARTPTS[l];[c][a][l]concat=n=3:v=1:a=0[v];[2:a]atrim=0:28.8,afade=t=out:st=28.5:d=0.3[s]"
subprocess.run(['ffmpeg','-y','-v','error',*wej,'-i',R+'loading/loading_v5_4k.mp4','-i',R+'Ster.wav','-i',R+'montaz/plansze_laser.mp4','-filter_complex',f,'-map','[v]','-map','[s]','-t','28.8','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',out],check=True)
