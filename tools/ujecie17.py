"""Kadr 17 (nauczyciel): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 0,5-3,0 s (73,3-75,8). Nic nie wysyla.
Bez slowa 'children' w prompcie (filtr); postacie to 'the class' / 'the pupils'."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A painted scene comes to life, as in @Image1: an old village schoolroom with whitewashed walls, warm sunlight falling through the window on the right, in a rich, realistic oil-painting style. Keep the look, the colours, the light and the composition of @Image1 throughout.

On the left, the red-haired teacher in a brown tweed jacket leans against the big empty blackboard, scratching his head and looking down. The class stands in the middle and looks at him. On the right, at the wooden table with an open book, sits a woman of about thirty in a cream dress and a cream headscarf, with a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1; she watches the teacher.

0-1s: the teacher keeps scratching his head, thinking.
1-2.5s: he lowers his hand from his head, lifts his eyes and turns his head toward the woman at the table on the right; he looks at her.
2.5-4s: still looking at her, he opens his mouth and starts to say something, his hand on his hip gesturing slightly.
The whole time, everyone else in the room follows the teacher with their eyes: their heads and gazes turn slightly with him. The woman meets his gaze calmly, her arms resting on the table. Dust motes drift in the sunbeam; the leaves outside the window move gently.

Camera: a slow push-in; one continuous shot, no cuts.

Requirements: the blackboard stays empty; everyone keeps their clothes and places; natural anatomy, five fingers on each hand; no on-screen text; silent."""
job=dict(id='K17',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/17_zwrotka2_nauczyciel.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=72.8,show=[73.3,75.8])
json.dump(job,open(R+'build/jobs/K17.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K17_prompt.txt','w',encoding='utf-8').write(prompt)
