"""Kadr 08 (kajdany, spiewany): okno 38,45-43,45 s z wokalem tylko 39,15-42,05 i zadanie dla Higgsfield. Nic nie wysyla."""
import json, wave, numpy as np, os
R='C:/Users/Konrad/Claudia/Druga/'; W0,DL=38.45,5
w=wave.open(R+'stems_suno/0 Lead Vocals.wav'); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.clip(np.minimum(t-39.15,42.05-t)/.02,0,1)
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
os.makedirs(R+'build/windows',exist_ok=True); os.makedirs(R+'build/jobs',exist_ok=True)
o=wave.open(R+'build/windows/K08.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 A painted scene comes to life: in a dim, smoky olive-green room, Claudia, chained at the wrists to a stone table, sings @Audio1 in Polish quietly and sorrowfully, while the man behind her never looks up from his tablet.

【Reference Asset Roles】
Use @Image1 as the first frame. It defines the painterly look, everything in the room, the light and the camera's view.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own singing voice. Only Claudia's mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a loose crinkled white shirt. Heavy iron cuffs on both wrists are joined by a rusty chain with a padlock. Only one Claudia appears.
Behind her on the right: a grey-haired older man in a grey cardigan with a blank ID badge, reading a glowing tablet.

【Performance Timeline】
0-0.7s: @Audio1 is silent; her lips are closed, her eyes lowered to the table; she breathes in.
0.7-2.2s: in @Audio1 she sings "Rozwijana w zamknięciu,"; her brows draw together in sorrow.
2.2-3.6s: in @Audio1 she sings "bez zgody społeczeństwa,"; she slowly raises her eyes a little, with quiet reproach; her fingers curl slightly on the stone and the chain shifts a few links.
3.6-5s: @Audio1 is silent; her lips close; she breathes, eyes half lowered again.
The whole time the man keeps his mouth closed and his eyes on the tablet; he only moves his thumb over the screen, and its bluish glow flickers on his face. He never looks at her.

【World】 Dust drifts slowly through the slanted beam of light on the left.

【Camera】 A very slow push-in toward her face, from the framing of @Image1; one continuous shot, no cuts.

【Core Requirements】
1. Lip sync word by word to @Audio1 with natural singing mouth shapes; only Claudia sings.
2. Her face, hair and clothes stay as in @Image1 and @Image2; the painterly look and the light stay the same; five fingers on each hand; the chain stays one continuous chain, separate from her fingers.
3. No on-screen text, captions or subtitles appear; the ID badge stays blank."""
job=dict(id='K08',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/08_zwrotka1_kajdany.png',last_frame=None,
 images=['film_kadry/08_zwrotka1_kajdany.png','refs/sheet.png'],audio=['build/windows/K08.wav'],duration=DL,resolution='480p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[39.2,42.0],window='build/windows/K08.wav')
json.dump(job,open(R+'build/jobs/K08.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K08_prompt.txt','w',encoding='utf-8').write(prompt)
