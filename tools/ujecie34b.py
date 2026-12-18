"""Kadr 34, take-2: skalpel caly czas ostrzem w dol (w take-1 chirurg go obracal), zywe kardiomonitory. 4 s, 720p, z film_kadry/34_refren3_operacja.png; do filmu 141,7-145,3. Nic nie wysyla."""
import json
from pathlib import Path
R=Path(__file__).resolve().parent.parent
prompt="""A cinematic medical-drama scene comes to life, as in @Image1: in a dim modern operating room, a surgeon in a mask and loupes and his scrub assistant, a woman with a black bob, in realistic photography. Keep the look, the cool blue-green colours, the light and the composition of @Image1 throughout.

0-1.3s: the scalpel stays exactly at the angle it has in @Image1, its small blade at the lower end, pointing down at the table. The surgeon closes his thumb and first two fingers around the middle of the handle, the way one holds a pen, and the assistant opens her fingers and lets go of the top of the handle.
1.3-2.6s: holding the scalpel like a pen, blade down, the surgeon moves his hand smoothly down and to the left toward the operating table; the blade leads the way down and the handle's end points up, until hand and scalpel pass below the bottom edge of the frame. His eyes and head follow down to the table, focused and sure.
1.3-4s: the assistant draws her empty hand back to her side and watches him attentively above her mask, then gives one small calm nod. Her black bob with the heavy bangs, the one clay-orange streak and the clay-orange star clip stay exactly as in @Image1.

The two heart monitors in the background are running live the whole time: on each screen the green trace travels steadily from right to left, a new sharp heartbeat peak enters at the right edge about once a second and slides across to the left edge, and the lower green wave rolls along with it. The screens stay softly out of focus, as in @Image1. The surgical lamp glows steadily.

Camera: a very slow, gentle push-in toward the two of them; one continuous shot, no cuts.

Requirements: the same two people as in @Image1, no one else; one scalpel, a slim steel handle with one small blade at its lower end, which keeps its shape and keeps its blade pointing down from the first frame until it leaves the frame; the surgery itself stays below the frame: no wound, no blood, no body; natural anatomy, five fingers on each hand; no on-screen text, no numbers; silent."""
job=dict(id='K34',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/34_refren3_operacja.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=141.5,show=[141.7,145.3])
json.dump(job,open(R/'build/jobs/K34.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R/'build/jobs/K34_prompt.txt','w',encoding='utf-8').write(prompt)
