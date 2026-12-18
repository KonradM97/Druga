"""Kadr 32 (thanatos): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 0,5-3,1 s (136,5-139,1). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: after the rain, in a garden of blooming lilacs, a woman in a long red dress walks away from us toward a modern white house, carrying a scythe on her shoulder, in a realistic, painterly style. Keep the look, the colours, the light and the composition of @Image1 throughout.

The woman, seen from behind, walks slowly and steadily toward the house with calm, even steps; her feet step firmly on the wet red earth; the long red dress sways and trails behind her over the wet ground; the scythe stays rigid and still on her shoulder, the blade keeps its shape. She has a black bob with one orange streak and a small orange star hair clip, as in @Image1.
In the open window, the grey-haired old man rests his head on his arms and sleeps on, breathing calmly.
The black-and-white dog sitting by the door follows her with its eyes and slowly lowers its ears.
The lilac branches sway gently; drops fall from the leaves and make small rings in the puddles.

Camera: static, locked off; one continuous shot, no cuts.

Requirements: one scythe with a straight wooden handle and one curved blade, which never bends or changes; one dog; natural walking, no sliding feet; no on-screen text; silent."""
job=dict(id='K32',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/32_refren3_thanatos.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=136.0,show=[136.5,139.1])
json.dump(job,open(R+'build/jobs/K32.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K32_prompt.txt','w',encoding='utf-8').write(prompt)
