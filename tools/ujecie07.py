"""Kadr 07 (Judah, spiewany): okno 36,2-41,2 s z wokalem tylko 36,25-39,2 i zadanie dla Higgsfield. Nic nie wysyla."""
import json, wave, numpy as np, os
R='C:/Users/Konrad/Claudia/Druga/'; W0,DL=36.2,5
w=wave.open(R+'stems_suno/0 Lead Vocals.wav'); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.clip(np.minimum(t-36.25,39.2-t)/.02,0,1)
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
os.makedirs(R+'build/windows',exist_ok=True); os.makedirs(R+'build/jobs',exist_ok=True)
o=wave.open(R+'build/windows/K07.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 A painted scene comes to life: on a rocky hilltop above the sea at sunset, Claudia sings @Audio1 in Polish, inspired and proud, as if introducing herself to the whole world.

【Reference Asset Roles】
Use @Image1 as the first frame. It defines the painterly oil-painting look, her clothes, the rock, the tree, the lyre, the sea, the sunset light and the camera's view.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own singing voice. Her mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a white linen shirt buttoned to the neck under a heavy brown fur cloak. Only one Claudia appears.

【Performance Timeline】
0-1.3s: from the very first moment, in @Audio1 she sings "nazywam się Milijon,"; gazing up to the right at the sky, she lifts her chin from her hand and her eyes shine.
1.3-3s: in @Audio1 she sings "ja waszym kolektywem."; her hand on her chest presses the fur a little closer, proud and moved.
3-5s: @Audio1 is silent; her lips close; she keeps looking up to the right, breathing, the wind in her hair.

【World】 On the right, the sea at sunset is alive: small waves roll steadily from right to left toward the shore below the mountain, and the sun's golden reflection on the water glitters and moves with them. The clouds drift slowly. A light wind moves her hair, the fur, the ivy and the leaves of the old tree. The lyre stays leaning in the ivy on the left.

【Camera】 A very slow push-in toward her face, from the framing of @Image1; one continuous shot, no cuts.

【Core Requirements】
1. Lip sync word by word to @Audio1 with natural singing mouth shapes.
2. Her face, hair and clothes stay as in @Image1 and @Image2; the painterly look and the sunset light stay the same; five fingers on each hand.
3. No on-screen text, captions or subtitles appear."""
job=dict(id='K07',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/07_zwrotka1_judah.png',last_frame=None,
 images=['film_kadry/07_zwrotka1_judah.png','refs/sheet.png'],audio=['build/windows/K07.wav'],duration=DL,resolution='480p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[36.3,39.2],window='build/windows/K07.wav')
json.dump(job,open(R+'build/jobs/K07.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K07_prompt.txt','w',encoding='utf-8').write(prompt)
