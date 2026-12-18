"""Kadr 09 (serwerownia): ujecie nieme z pierwszej klatki, bez dzwieku. Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: a long, dark brick-vaulted cellar turned into a server room. Keep the look, the colours and the composition of @Image1 throughout.

Two rows of black server racks behind mesh doors lead toward a closed round-handled steel vault door at the far end. Hundreds of small amber status LEDs and a few white ones blink and flicker irregularly on the racks, quickly and independently, like busy machines at work. A low, thin mist creeps slowly along the wet floor, swirling gently and drifting toward the vault door; the amber lights shimmer in the reflections on the wet floor. The cables and pipes under the vault stay still.

Camera: a slow, steady push-in straight down the corridor toward the vault door; one continuous shot, no cuts.

Requirements: no people; the vault door stays closed; no on-screen text; silent."""
job=dict(id='K09',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/09_zwrotka1_serwerownia.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='480p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=41.6,show=[42.0,44.7])
json.dump(job,open(R+'build/jobs/K09.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K09_prompt.txt','w',encoding='utf-8').write(prompt)
