"""Test filtra: sama klatka 39, 4 s 480p. Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A painterly, realistic scene comes to life, as in @Image1: a glass dome with an apple orchard inside seen from above, on bare grey cracked earth with pipes between them, with hundreds of glowing domes to the horizon under a grey overcast sky. Keep the look, the colours and the composition of @Image1 throughout.

The camera rises slowly and smoothly upward; silver dragonflies glide slowly across the sky.

Camera: one slow continuous upward movement, no cuts.

Requirements: no on-screen text; silent."""
job=dict(id='K39T',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='frames/P-ogrod-kopuly-szary.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='480p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=163.0,show=[163.0,167.0])
json.dump(job,open(R+'build/jobs/K39T.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K39T_prompt.txt','w',encoding='utf-8').write(prompt)
