"""Kadr 08 (kajdany), wersja bez spiewu: nieme ujecie 4 s z pierwszej klatki; do filmu 1,0-4,0 s (39,2-42,2). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A painted scene comes to life, as in @Image1: a dim, smoky olive-green room in a soft, detailed oil-painting style. Keep the painterly look, the colours, the light and the composition of @Image1 throughout.

A woman of about thirty in a loose crinkled white shirt leans over a stone table, her wrists in heavy iron cuffs joined by a rusty chain with a padlock. She has a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1. Behind her on the right, a grey-haired older man in a grey cardigan with a blank ID badge reads a glowing tablet.

0-3s: her eyes stay lowered to the table, sorrowful and quiet; she breathes slowly, her lips closed; her hands rest on the stone.
3-4s: at the very end she slowly raises only her eyes to look straight at us, into the camera, with a quiet look of pity.

The whole time the man keeps his eyes on the tablet and only moves his thumb over the screen; its bluish glow flickers on his face. He never looks at her. Dust drifts slowly through the slanted beam of light on the left.

Camera: a very slow, gentle push-in toward her face; one continuous shot, no cuts.

Requirements: her face and hair stay as in @Image1; no one speaks or sings, all lips stay closed; five fingers on each hand; the chain stays one continuous chain, separate from her fingers; no on-screen text, the ID badge stays blank; silent."""
job=dict(id='K08',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/08_zwrotka1_kajdany.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='480p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=38.2,show=[39.2,42.2])
json.dump(job,open(R+'build/jobs/K08.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K08_prompt.txt','w',encoding='utf-8').write(prompt)
