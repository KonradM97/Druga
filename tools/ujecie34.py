"""Kadr 34 (operacja, zamiast ekranu): nieme ujecie 4 s w 720p z film_kadry/34_refren3_operacja.png; do filmu 0,2-3,8 s (141,7-145,3). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic medical-drama scene comes to life, as in @Image1: in a dim modern operating room, a surgeon in a mask and loupes and his scrub assistant, a woman with a black bob, in realistic photography. Keep the look, the cool blue-green colours, the light and the composition of @Image1 throughout.

0-1.2s: the assistant on the right places the scalpel's handle into the surgeon's open gloved palm; his fingers close firmly around the handle and he takes it from her.
1.2-2.5s: the surgeon turns his eyes and his head back down to the operating table and lowers the hand with the scalpel calmly and steadily below the bottom edge of the frame, out of view; he is in charge, focused and sure.
1.2-4s: the assistant lets go, draws her hand back to her side and watches him attentively above her mask, then gives one small calm nod. Her black bob with the heavy bangs, the one clay-orange streak and the clay-orange star clip stay exactly as in @Image1.
Throughout: the green lines on the monitors in the background move slowly; the surgical lamp glows steadily.

Camera: a very slow, gentle push-in toward the two of them; one continuous shot, no cuts.

Requirements: the same two people as in @Image1, no one else; one scalpel, a slim steel handle with a small blade, which keeps its shape; the surgery itself stays below the frame: no wound, no blood, no body; natural anatomy, five fingers on each hand; no on-screen text, no numbers; silent."""
job=dict(id='K34',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/34_refren3_operacja.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=141.5,show=[141.7,145.3])
json.dump(job,open(R+'build/jobs/K34.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K34_prompt.txt','w',encoding='utf-8').write(prompt)
