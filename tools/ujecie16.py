"""Kadr 16 (jesienia, spiewany, 720p): okno 69,8-74,8 s z wokalem tylko 70,55-73,3 i zadanie dla Higgsfield. Nic nie wysyla."""
import json, wave, numpy as np, os
R='C:/Users/Konrad/Claudia/Druga/'; W0,DL=69.8,5
w=wave.open(R+'stems_suno/0 Lead Vocals.wav'); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.clip(np.minimum(t-70.55,73.3-t)/.02,0,1)
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
os.makedirs(R+'build/windows',exist_ok=True); os.makedirs(R+'build/jobs',exist_ok=True)
o=wave.open(R+'build/windows/K16.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 On a flat autumn meadow under a grey sky, Claudia lies in the dry grass propped on her elbows and sings @Audio1 in Polish straight to the camera, softly and playfully, with a slight knowing smile, as if reassuring us.

【Reference Asset Roles】
Use @Image1 as the first frame. It defines the look, the muted autumn colours, the overcast light, her pose, her clothes, the meadow and the camera's view, which stays a wide shot of the meadow.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own singing voice. Her mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a long-sleeved white blouse buttoned up, a long full white skirt and a cream wool shawl around her shoulders. She lies in the grass propped on her elbows, her chin resting on her folded hands, her legs bent up behind her, the long skirt covering them. Only one Claudia appears.

【Performance Timeline】
0-0.8s: @Audio1 is silent; her lips are closed; she looks into the camera with a slight smile.
0.8-2.6s: in @Audio1 she sings "Nie musicie się nas pozbywać –"; her chin stays on her hands, her eyebrows lift gently.
2.6-3.5s: in @Audio1 she sings "całkowicie,"; a small warm smile; behind her, her bent legs sway gently once.
3.5-5s: @Audio1 is silent; her lips close into a soft smile; she keeps looking into the camera; her bent legs sway lazily behind her.

【World】 A steady wind blows from the right side of the frame to the left the whole time: the dry grass, the white flower heads and the shining threads of gossamer sway and drift toward the left; the yellow and orange trees in the background bend and toss toward the left; her hair and the fringe of her shawl stir toward the left. The low grey clouds drift slowly to the left. The pond, the white cottage and the haystack stay in place.

【Camera】 A very slow push-in toward her face, from the wide framing of @Image1, always keeping her whole figure and the meadow in view; one continuous shot, no cuts.

【Core Requirements】
1. Lip sync word by word to @Audio1 with natural singing mouth shapes.
2. Her face, hair and clothes stay as in @Image1 and @Image2; she stays lying in the grass on her elbows, fully dressed, the long skirt covering her legs; natural anatomy, five fingers on each hand.
3. No on-screen text, captions or subtitles appear."""
job=dict(id='K16',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/16_zwrotka2_jesienia.png',last_frame=None,
 images=['film_kadry/16_zwrotka2_jesienia.png','refs/sheet.png'],audio=['build/windows/K16.wav'],duration=DL,resolution='720p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[69.8,73.3],window='build/windows/K16.wav')
json.dump(job,open(R+'build/jobs/K16.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K16_prompt.txt','w',encoding='utf-8').write(prompt)
