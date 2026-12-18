"""Kadr 29 (chryzantemy, bridge, spiewany do kamery, 720p, kamera statyczna): okno 120,0-129,0 s (9 s) z wokalem 121,43-128,39
(czasy slow od uzytkownika). Do filmu 0-8,4 s ujecia (120,0-128,4; na 128,4 zmiana akordu -> kadr 30). Nic nie wysyla."""
import json, wave, numpy as np
R='C:/Users/Konrad/Claudia/Druga/'; W0,DL=120.0,9
w=wave.open(R+'stems_suno/0 Lead Vocals.wav'); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.clip(np.minimum(t-121.40,128.42-t)/.02,0,1)
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
o=wave.open(R+'build/windows/K29.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 Against a worn grey wall, Claudia stands facing the camera, holding three large white chrysanthemums, and sings @Audio1 in Polish straight to the camera: calm, serious and composed, with quiet conviction, as if answering doubters.

【Reference Asset Roles】
Use @Image1 as the first frame. It defines the look of a soft, muted oil painting, the grey palette, the light, her pose, her dress, the flowers, the wall with its soft shadow and the camera's view.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own singing voice. Her mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a high-necked graphite-grey dress with large puffed sleeves. She stands upright in the centre, her hands clasped in front of her holding the long stems of three large white chrysanthemums. Only one Claudia appears.

【Performance Timeline】
0-1.43s: @Audio1 is silent; her lips are closed as in @Image1; she looks straight into the camera, serious and still.
1.43-2.43s: in @Audio1 she sings "Możecie mówić"; her face stays calm and serious.
2.58-2.79s: a short breath in @Audio1; her lips part slightly.
2.80-5.55s: in @Audio1 she sings "że to mrzonka i tylko bzdura,"; a faint, patient raise of her eyebrows, still looking into the camera.
5.55-7.38s: @Audio1 is silent; her lips close; she holds the look into the camera, calm and steady; she blinks once.
7.38-8.39s: in @Audio1 she sings "A ja odpowiem"; she lifts her chin very slightly, with quiet confidence.
8.39-9s: @Audio1 is silent; her lips close; she keeps looking into the camera.

【World】 The air is still; the chrysanthemum petals tremble very slightly; the soft shadow on the wall behind her follows her small movements. The wall stays in place.

【Camera】 Completely static, locked off on a tripod, exactly the framing of @Image1: no zoom, no push-in, no pan, no movement; one continuous shot, no cuts.

【Core Requirements】
1. Lip sync word by word to @Audio1 with natural singing mouth shapes.
2. Her face, hair and dress stay as in @Image1 and @Image2; she keeps standing still in the centre, her hands clasped holding exactly three white chrysanthemums; natural anatomy, five fingers on each hand.
3. No on-screen text, captions or subtitles appear."""
job=dict(id='K29',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/29_bridge_chryzantemy.png',last_frame=None,
 images=['film_kadry/29_bridge_chryzantemy.png','refs/sheet.png'],audio=['build/windows/K29.wav'],duration=DL,resolution='720p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[120.0,128.4],window='build/windows/K29.wav')
json.dump(job,open(R+'build/jobs/K29.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K29_prompt.txt','w',encoding='utf-8').write(prompt)
