"""Kadr 23 (kucie - programisci): nieme ujecie 4 s w 480p z pierwszej klatki; kamera stoi (najazd 5-10% dorobimy w Pythonie).
Do filmu ok. 0,5-3,0 s (97,5-100,0). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: a night workshop with brick walls and wooden beams, lit only by the warm amber glow of two computer monitors on a wooden table, in a realistic oil-painting style. Keep the look, the colours, the light and the composition of @Image1 throughout.

The bearded man on the right, in a wide lunging stance, types fast and hard on the keyboard, with determined, forceful keystrokes, like a smith forging.
The man on the left leans on the table with both hands and leans in toward the screen, focused, then points at the screen with one hand.
The woman in glasses and a green cardigan, behind the table, holding a notebook to her chest, nods slowly in agreement.
The grey-bearded old man on the right sits still with his hands clasped and watches in silence, blinking.
In the shadow on the left, by the server cabinets, a woman of about thirty in a long coat stands still and only watches, calm; she has a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1. The small lights on the servers blink; the amber light from the monitors flickers softly.

Camera: completely static, locked off on a tripod, no zoom, no pan, no movement; one continuous shot, no cuts.

Requirements: the same five people as in @Image1, no new people; natural anatomy, five fingers on each hand; the monitor screens face away from the camera; no on-screen text; silent."""
job=dict(id='K23',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/23_refren2_kucie-programisci.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='480p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=97.0,show=[97.5,100.0])
json.dump(job,open(R+'build/jobs/K23.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K23_prompt.txt','w',encoding='utf-8').write(prompt)
