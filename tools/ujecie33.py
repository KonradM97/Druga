"""Kadr 33 (tama): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 0,5-3,1 s (139,1-141,7). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: at sunset, people build a huge stone dam with wooden scaffolding and cranes, while a gigantic dark wave towers behind the wall, in a realistic, painterly epic style. Keep the look, the colours, the light and the composition of @Image1 throughout.

The gigantic wave behind the dam slowly sinks and subsides: its crest slowly lowers and falls back, the spray drifts down; it never comes over the wall and never touches the people.
In the foreground on the right, the kneeling man in the dark, muddy jacket explains the unrolled dam plan to the others, moving one hand over the drawing as he talks.
The blonde woman in the blue uniform nods in agreement.
The young man with dark curly hair lifts his eyes from the plan up to the kneeling man's face.
On the left, the woman in the long cream coat, her black bob with bangs and one orange streak blowing in the wind, slowly turns her head and glances to the right.
On the right, the line of people hauling the thick rope strain harder, leaning back, the rope pulled taut.
On top of the wall in the middle, the workers reach out with both arms and try to catch the hanging stone block swinging toward them.

Camera: static, locked off; one continuous shot, no cuts.

Requirements: the same people in the same places as in @Image1, no new people; the plan stays one sheet of paper; the wave stays behind the wall; natural anatomy, five fingers on each hand; no on-screen text; silent."""
job=dict(id='K33',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/33_refren3_tama.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=138.6,show=[139.1,141.7])
json.dump(job,open(R+'build/jobs/K33.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K33_prompt.txt','w',encoding='utf-8').write(prompt)
