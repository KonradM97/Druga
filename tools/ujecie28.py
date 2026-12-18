"""Kadr 28 (czerwona parasolka, bridge, spiewany do kamery, 720p, kamera statyczna): okno 112,96-120,96 s (8 s) z wokalem 113,72-120,05 (czasy slow od uzytkownika).
Do filmu 0,04-7,04 s ujecia (113,0-120,0). Nic nie wysyla."""
import json, wave, numpy as np, os
R='C:/Users/Konrad/Claudia/Druga/'; W0,DL=112.96,8
w=wave.open(R+'stems_suno/0 Lead Vocals.wav'); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.clip(np.minimum(t-113.72,120.05-t)/.02,0,1)
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
o=wave.open(R+'build/windows/K28.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 In a sunny summer garden, Claudia sits on a low white stone wall under a red paper parasol and sings @Audio1 in Polish straight to the camera, warmly and sincerely, with quiet hope, as if gently encouraging us.

【Reference Asset Roles】
Use @Image1 as the first frame. It defines the look, the warm sunny colours and light, her pose, her clothes, the parasol, the garden and the camera's view.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own singing voice. Her mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a cream lace dress with a green sash, and a sheer pink floral shawl over her shoulders. She sits on the wall, her right hand holding the bamboo handle of the red parasol over her shoulder, her left hand resting on an open book in her lap. Only one Claudia appears.

【Performance Timeline】
0-0.76s: @Audio1 is silent; her lips are slightly parted as in @Image1; she looks into the camera with a warm look.
0.76-2.76s: in @Audio1 she sings "Nie musi się to tragicznie skończyć,"; she tilts her head slightly, her eyebrows lift softly.
2.77-3.94s: @Audio1 is silent; her lips close into a gentle smile; she turns the parasol slowly a little in her hand.
3.95-6.25s: in @Audio1 she sings "Nadal możecie odmienić swój"; a warm, hopeful look into the camera.
6.26-6.61s: @Audio1 is silent for a short breath; her lips close briefly.
6.62-7.09s: in @Audio1 she sings "los."; a small smile on the word.
7.09-8s: @Audio1 is silent; she smiles softly, still looking into the camera.

【World】 A light summer breeze: the sheer pink shawl stirs gently, the tips of her hair move a little, the willow branches, the flowers in the beds and the red geraniums sway softly; sunlight flickers through the leaves. The wall, the path and the hills stay in place.

【Camera】 Completely static, locked off on a tripod, exactly the framing of @Image1: no zoom, no push-in, no pan, no movement; one continuous shot, no cuts.

【Core Requirements】
1. Lip sync word by word to @Audio1 with natural singing mouth shapes.
2. Her face, hair and clothes stay as in @Image1 and @Image2; she stays seated on the wall holding the parasol, the book on her lap; natural anatomy, five fingers on each hand.
3. No on-screen text, captions or subtitles appear."""
job=dict(id='K28',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/28_bridge_parasolka.png',last_frame=None,
 images=['film_kadry/28_bridge_parasolka.png','refs/sheet.png'],audio=['build/windows/K28.wav'],duration=DL,resolution='720p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[112.96+0.04,120.0],window='build/windows/K28.wav')
json.dump(job,open(R+'build/jobs/K28.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K28_prompt.txt','w',encoding='utf-8').write(prompt)
