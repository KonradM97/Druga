"""Kadr 31 (kazanie, refren 3, spiewany/wolany, 720p, rozjazd ust dopuszczony): okno 133,6-137,6 s (4 s) z wokalem 133,92-135,85.
Do filmu 0,2-2,9 s ujecia (133,8-136,5). Nic nie wysyla."""
import json, wave, numpy as np
R='C:/Users/Konrad/Claudia/Druga/'; W0,DL=133.6,4
w=wave.open(R+'stems_suno/0 Lead Vocals.wav'); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.clip(np.minimum(t-133.90,135.88-t)/.02,0,1)
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
o=wave.open(R+'build/windows/K31.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 In a dark, rich hall full of powerful people, Claudia stands high on the steps in a shaft of light like a preacher and sings @Audio1 in Polish to the crowd with strong, earnest conviction, both arms raised high; the audience clearly reacts to her.

【Reference Asset Roles】
Use @Image1 as the first frame. It defines the look, the dark velvet-and-gold hall, the shaft of light, the chandelier, every person, their clothes and places, and the camera's view.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own singing voice. Her mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a long white high-necked dress and a golden stole. She stands on the steps on the right, in the beam of light. Her face stays natural and human: calm intensity, natural singing mouth shapes, never a scream, never an exaggerated or distorted face. Only one Claudia appears.

【Performance Timeline】
0-0.32s: @Audio1 is silent; she stands with both arms raised high, as in @Image1.
0.32-2.25s: in @Audio1 she sings "Opamiętajcie się, póki czas," with earnest conviction; like a preacher she slowly moves her raised arms: she opens her hands wide above her head and lowers her arms halfway, spread toward the crowd, then raises them again.
2.25-4s: @Audio1 is silent; her lips close; she keeps her arms raised, looking down at the crowd with a serious face.

【The audience: clearly visible movements, all within the first 2.5 seconds】
- The grey-haired man in the dark red coat sitting large in the right foreground turns his whole head and shoulders up toward Claudia.
- The man in the red suit in the middle uncrosses his arms, lets them drop, then crosses them again.
- The man in the dark suit with the grey waistcoat, standing just left of the man in the red suit, takes his hand off his hip, nods once and pushes both hands deep into his trouser pockets, so his hands are no longer visible.
- The man in the blue suit lounging on the gilded chair lowers the phone to his lap and lifts his head to look up at Claudia.
- The old man in the purple robe on the far left keeps his hands clasped in prayer and nods slowly twice.
- In the crowd behind, several people turn their heads up toward Claudia, others shift in their seats.

【World】 The shaft of light stays steady and unchanged as in @Image1; the chandelier hangs still; the black glove lies still on the carpet.

【Camera】 Static, locked off, the framing of @Image1; one continuous shot, no cuts.

【Core Requirements】
1. Her mouth follows @Audio1.
2. Every person keeps their face, clothes and place as in @Image1; no one appears or disappears; natural anatomy, five fingers on each hand.
3. No on-screen text, captions or subtitles appear."""
job=dict(id='K31',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/31_refren3_kazanie.png',last_frame=None,
 images=['film_kadry/31_refren3_kazanie.png','refs/sheet.png'],audio=['build/windows/K31.wav'],duration=DL,resolution='720p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[133.8,136.5],window='build/windows/K31.wav')
json.dump(job,open(R+'build/jobs/K31.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K31_prompt.txt','w',encoding='utf-8').write(prompt)
