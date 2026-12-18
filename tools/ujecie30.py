"""Kadr 30 (szachy, bridge, spiewany do kamery, 720p, kamera statyczna): okno 128,4-134,4 s (6 s) z wokalem 129,72-132,86
("teraz" 129,72-130,35, "wasza" 130,95-131,63, "tura" 132,32-132,86; 132,96-133,89 to chor pod glitch - wyciety).
Do filmu 0-4,6 s ujecia (128,4-133,0) na zywo, potem 133,0-133,8 glitch z ostatniej klatki (tools/derender). Nic nie wysyla."""
import json, wave, numpy as np
R='C:/Users/Konrad/Claudia/Druga/'; W0,DL=128.4,6
w=wave.open(R+'stems_suno/0 Lead Vocals.wav'); sr=w.getframerate(); w.setpos(int(W0*sr))
a=np.frombuffer(w.readframes(DL*sr),np.int16).reshape(-1,2).astype(float)
t=W0+np.arange(len(a))/sr; g=np.clip(np.minimum(t-129.69,132.89-t)/.02,0,1)
a*=g[:,None]; a*=min(4,.7*32767/np.abs(a).max())
o=wave.open(R+'build/windows/K30.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(a.round().astype('<i2').tobytes()); o.close()
prompt="""【Audio Policy】 The soundtrack is @Audio1 itself, copied with the same timing and level; add no music, other voices or sound effects.

【Generation Goal】 At a wooden table with a chessboard, in front of a painted landscape with a tree, a lake, a town and mountains, Claudia has just placed the white queen to deliver checkmate; she slowly pulls her hand back and sings @Audio1 in Polish straight to the camera, cool, confident and challenging, as if saying "your move".

【Reference Asset Roles】
Use @Image1 as the first frame. It defines the look, the colours and light, her pose, her white turtleneck, the chessboard with every piece in its place, the table, the background and the camera's view.
@Image2 is Claudia's character reference sheet: use it for her face, her hair and her skin. It is never shown as a shot; its layout and its plain background are not used.
@Audio1 is Claudia's own singing voice. Her mouth follows @Audio1.

【Subject】 Claudia: a 28-year-old woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange five-pointed star hair clip, wearing a fitted white turtleneck sweater. She sits on the left, close to the camera; her right hand rests flat on the table by the board. Only one Claudia appears.

【Performance Timeline】
0-1.3s: @Audio1 is silent; her lips are closed; she releases the white queen, which stays standing on its square next to the black king, and slowly pulls her extended left hand back off the board toward her body; she looks straight into the camera.
1.32-1.95s: in @Audio1 she sings "Teraz"; a cool, challenging look into the camera.
1.95-2.55s: @Audio1 is silent; her lips close; her hand settles on the table.
2.55-3.23s: in @Audio1 she sings "wasza".
3.23-3.92s: @Audio1 is silent; her lips close.
3.92-4.46s: in @Audio1 she sings "tura."; the corner of her mouth lifts into a slight, knowing half-smile.
4.46-6s: @Audio1 is silent; her lips are closed; she holds completely still, looking into the camera with the half-smile.

【World】 The chess pieces do not move: every piece stays exactly on its square as in @Image1, the white queen stays where she set it. The leaves of the tree stir gently; the lake and the mountains stay still.

【Camera】 Completely static, locked off on a tripod, exactly the framing of @Image1: no zoom, no push-in, no pan, no movement; one continuous shot, no cuts.

【Core Requirements】
1. Lip sync word by word to @Audio1 with natural singing mouth shapes.
2. Her face, hair and sweater stay as in @Image1 and @Image2; she stays seated; the chessboard and all pieces stay unchanged, no piece appears, disappears or moves; natural anatomy, five fingers on each hand.
3. No on-screen text, captions or subtitles appear."""
job=dict(id='K30',kind='sung',model='seedance-2.5',form='seedance',mode='reference',prompt=prompt,first_frame='film_kadry/30_bridge_szachy.png',last_frame=None,
 images=['film_kadry/30_bridge_szachy.png','refs/sheet.png'],audio=['build/windows/K30.wav'],duration=DL,resolution='720p',aspect_ratio='16:9',generate_audio=True,sync='sound',w0=W0,show=[128.4,133.0],window='build/windows/K30.wav')
json.dump(job,open(R+'build/jobs/K30.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K30_prompt.txt','w',encoding='utf-8').write(prompt)
