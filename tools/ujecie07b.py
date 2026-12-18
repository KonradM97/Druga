"""Kadr 07, take-2 (Judah, spiewany, 720p, kamera statyczna; najazd robimy sami w montazu): okno 35,5-40,5 s, wokal tylko 36,28-39,00
(czasy slow od uzytkownika), 0,8 s ciszy na rozbieg ust. Do filmu 0,8-3,7 s ujecia (36,3-39,2). Nic nie wysyla."""
import json, wave, numpy as np
from pathlib import Path
R=Path(__file__).resolve().parent.parent; W0,DL=35.5,5
w=wave.open(str(R/'stems_suno/0 Lead Vocals.wav')); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.clip(np.minimum(t-36.28,39.00-t)/.02,0,1)
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
o=wave.open(str(R/'build/windows/K07.wav'),'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 A painted scene comes to life: on a rocky hilltop above the sea at sunset, Claudia sings @Audio1 in Polish, inspired and proud, as if introducing herself to the whole world.

【Reference Asset Roles】
Use @Image1 as the first frame. It defines the painterly oil-painting look, her pose, her clothes, the rock, the tree, the lyre, the sea, the sunset light and the camera's view.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own singing voice. Her mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a white linen shirt buttoned to the neck under a heavy brown fur cloak. Only one Claudia appears.

【Performance Timeline】 She sings one quick, flowing phrase in a single breath, word after word.
0-0.8s: @Audio1 is silent; she gazes up to the right at the sky, her lips softly parted, ready to sing.
0.80-1.23s: in @Audio1 she sings "nazywam".
1.24-1.42s: "się".
1.43-2.07s: "Milijon," with a wide open mouth on the last syllable "-jon"; her eyes shine.
2.08-2.22s: "ja".
2.27-2.54s: "waszym", following on at once.
2.58-3.48s: "kolektywem.", following on at once; her lips close on the final "m". Her hand on her chest presses the fur a little closer, proud and moved.
3.5-5s: @Audio1 is silent; her lips stay closed in a faint proud smile; she keeps looking up to the right.
Throughout, her left hand stays where it is in @Image1, its fingers resting lightly against her cheek, clear of her lips, so her whole mouth stays visible and her jaw moves freely as she sings.

【World】 On the right, the sea at sunset is alive: small waves roll steadily from right to left toward the shore below the mountain, and the sun's golden reflection on the water glitters and moves with them. The clouds drift slowly. A light wind moves her hair, the fur, the ivy and the leaves of the old tree. The lyre stays leaning in the ivy on the left.

【Camera】 Completely static, locked off on a tripod, exactly the framing of @Image1: no zoom, no push-in, no pan, no movement; one continuous shot, no cuts.

【Core Requirements】
1. Lip sync word by word to @Audio1 with natural, quick singing mouth shapes.
2. Her face, hair and clothes stay as in @Image1 and @Image2; the painterly look and the sunset light stay the same; natural anatomy, five fingers on each hand.
3. No on-screen text, captions or subtitles appear."""
job=dict(id='K07',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/07_zwrotka1_judah.png',last_frame=None,
 images=['film_kadry/07_zwrotka1_judah.png','refs/sheet.png'],audio=['build/windows/K07.wav'],duration=DL,resolution='720p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[36.3,39.2],window='build/windows/K07.wav')
json.dump(job,open(R/'build/jobs/K07.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R/'build/jobs/K07_prompt.txt','w',encoding='utf-8').write(prompt)
