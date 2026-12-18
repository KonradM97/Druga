"""Kadr 22 (szal uniesien): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 0,5-3,2 s (94,8-97,5). Nic nie wysyla.
Kon staje deba, piana, grzywa jak dym, suknia lopocze, Claudia spokojna wtula sie; powolny najazd na jej twarz."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A dreamlike scene comes to life, as in @Image1: a huge black horse rears up in a storm of golden dust and darkness, and a woman in a white satin dress clings to its neck, in the loose, expressive oil-painting style of @Image1. Keep the look, the colours, the light and the composition of @Image1 throughout.

The black horse rears higher on its hind legs: its front legs strike and paw at the air, it tosses its head wildly, its eye rolls, it bares its teeth, and foam sprays from its mouth in flying droplets. Its enormous mane on the right side surges and billows like thick dark smoke, swirling and dissolving into the darkness.
The woman of about thirty stays calm: her eyes stay closed and her face is peaceful, almost serene; she hugs the horse's neck and slowly presses herself closer into it. Her long white satin dress ripples and flutters back to the right in the wind. She has a black bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1.
On the left, golden dust and light drift and glitter in the air.

Camera: a slow, steady push-in toward the woman's face; one continuous shot, no cuts.

Requirements: one horse only; the horse may look slightly strange and painterly, as in @Image1; the woman never opens her eyes and never lets go; natural anatomy, five fingers on each hand; no on-screen text; silent."""
job=dict(id='K22',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/22_refren2_szal.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=94.3,show=[94.8,97.5])
json.dump(job,open(R+'build/jobs/K22.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K22_prompt.txt','w',encoding='utf-8').write(prompt)
