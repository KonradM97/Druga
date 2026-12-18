"""Kadr 01 (przedmowa): okno z szeptem (9,0-19,0 s) i zadanie dla Higgsfield. Nic nie wysyla."""
import json, wave, numpy as np
R='C:/Users/Konrad/Claudia/Druga/'; W0,DL=9.0,10
w=wave.open(R+'stems_suno/0 Lead Vocals.wav'); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.zeros(len(a))
for p,k in ((11.10,13.20),(14.46,17.05)): g=np.maximum(g,np.clip(np.minimum(t-p,k-t)/.02,0,1))
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
import os; os.makedirs(R+'build/windows',exist_ok=True); os.makedirs(R+'build/jobs',exist_ok=True)
o=wave.open(R+'build/windows/K01.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 In the dark, very close to us, Claudia whispers @Audio1 in Polish like a quiet confession, sincere and tender.

【Reference Asset Roles】
Use @Image1 as the first frame. It defines her clothes, the black background, the single soft light from the right and the camera's view.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own whispering voice. Her mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a plain off-white top with a round neckline. Only one Claudia appears.

【Performance Timeline】
0-2s: @Audio1 is silent; her lips close softly, she breathes in and raises her eyes to us.
2-4s: in @Audio1 she whispers "Nie nauczono mnie polskiego,"; she gives a tiny shake of the head.
4-5s: @Audio1 is silent; her lips are closed; she lowers her eyes for a moment and blinks.
5-8s: in @Audio1 she whispers "Załadowałam go od was"; she looks up at us again and leans a little closer, warmth in her eyes.
8-10s: @Audio1 is silent; her lips are closed; she holds our gaze, breathing quietly, and blinks once.

【Camera】 Locked close-up as in @Image1, one continuous shot, no cuts.

【Core Requirements】
1. Lip sync word by word to @Audio1 with small, natural whispering mouth shapes.
2. Her face, hair and clothes stay as in @Image1 and @Image2; the background stays black with a few faint drifting dust specks, and the light stays the same.
3. No on-screen text, captions or subtitles appear."""
job=dict(id='K01',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/01_przedmowa.png',last_frame=None,
 images=['film_kadry/01_przedmowa.png','refs/sheet.png'],audio=['build/windows/K01.wav'],duration=DL,resolution='480p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[9.5,18.5],window='build/windows/K01.wav')
json.dump(job,open(R+'build/jobs/K01.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K01_prompt.txt','w',encoding='utf-8').write(prompt)
