"""Kadr 14 (Nec mergitur, dlonie): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 0,25-3,95 s (58,3-62,0). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic close-up comes to life, as in @Image1: a man's hands on the big wet wooden ship's wheel in a storm at night, in a rich, detailed oil-painting style. Keep the painterly look, the colours, the light and the composition of @Image1 throughout; his face stays out of frame above, only his chin is visible.

One hand grips the rim of the wheel, the other the handle at the top. The whole time: rain and sea spray lash across the frame, water drops run down the varnished wood and his knuckles; the dark-green waves behind heave and break; the red sail flaps hard and the ropes shudder in the wind.
0-1.5s: his hands tighten their grip, the knuckles and tendons tense against the force of the sea.
1.5-4s: with steady strength he turns the wheel firmly, hand over hand, the top of the wheel moving toward the left side of the frame; he holds the course against the storm.

Camera: a slow push-in that rocks gently with the ship; one continuous shot, no cuts.

Requirements: the wheel stays one solid wheel with the same spokes and handles; natural anatomy, five fingers on each hand; no on-screen text; silent."""
job=dict(id='K14',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/14_refren1_nec-mergitur-dlonie.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=58.05,show=[58.3,62.0])
json.dump(job,open(R+'build/jobs/K14.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K14_prompt.txt','w',encoding='utf-8').write(prompt)
