"""Kadr 38 (ogrod z wazka): nieme ujecie 6 s w 720p tylko z pierwszej klatki; kamera stoi 1,5 s, potem wznosi sie przez korony
i zatrzymuje przy szklanym dachu kopuly. Do filmu 158,0-ok. 163,5, dalej 39. Bez podpisu. Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A rich, painterly, realistic scene comes to life, as in @Image1: a sunlit apple orchard with flower garlands under a dome of hexagonal glass panels. Keep the look, the colours, the light and the painterly texture of @Image1.

0-1.5s: the camera holds completely still. The woman with the black bob in the long dark blue dress stands still under an apple tree with her raised hand on an apple, looking into the camera; the two other figures in rust-red suits play with the garlands and the flowers; the large silver dragonfly sculpture hovers gently above them, its glass wings shimmering.
1.5-5s: the camera rises straight up, smoothly and steadily, up through the leafy crowns of the apple trees; leaves and green apples pass close to the lens; the camera climbs out above the treetops toward the glass roof of the dome.
5-6s: the camera slows down and stops right at the glass roof, the hexagonal glass panels and their thin silver frames filling the whole view from just below, the light shining through them.

Camera: still for 1.5 seconds, then one continuous upward crane movement that slows and stops at the glass roof; no cuts, no dissolve, no fade.

Requirements: the two other figures in rust-red suits stay with the woman in the orchard; natural anatomy; no on-screen text; silent."""
job=dict(id='K38',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/38_melodia_ogrod-wazka.png',
 last_frame=None,images=[],audio=[],duration=6,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=158.0,show=[158.0,164.0])
json.dump(job,open(R+'build/jobs/K38.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K38_prompt.txt','w',encoding='utf-8').write(prompt)
