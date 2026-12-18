"""Kadr 13 (kucie dzis): nieme ujecie 4 s w 720p z pierwszej klatki, od 55,0 s utworu: cios lewego kowala w 2,0 s (57,0),
prawego w 3,0 s (57,99 - kick). Do filmu 0,5-3,3 s (55,5-58,3). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: a dark old forge at night, lit by the fire and two hanging lamps. Keep the look, the colours, the light and the composition of @Image1 throughout.

At the anvil in the centre lies one straight, glowing orange iron bar. The blacksmith on the left holds his sledgehammer high above his head with both hands. The bearded blacksmith on the right holds the bar on the anvil with long tongs in one hand and his hammer raised high in the other. Behind the anvil an engineer in glasses holds a rolled-up plan; an old man in tweed sits on the right; on the left a worker tends the fire, and behind him stands a woman of about thirty in a long white coat with her arms crossed, with a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1.

0-2s: tense stillness before the blow; both hammers stay raised, the fire roars, a few sparks drift, everyone watches the bar.
At 2s exactly: the LEFT blacksmith brings his sledgehammer down hard onto the glowing bar on the anvil, one heavy blow; a burst of bright sparks flies out. The right blacksmith keeps his hammer raised.
2-3s: the left blacksmith lifts his hammer back up; the right blacksmith swings his hammer down.
At 3s exactly: the RIGHT blacksmith strikes the glowing bar hard, one heavy blow; a big burst of sparks.
3-4s: the sparks fall and fade; the left hammer is raised again.
The bar stays one straight round bar the whole time. The engineer watches the anvil, the old man watches, the woman watches calmly with her arms crossed and gives a small approving nod.

Camera: a slow push-in toward the anvil; one continuous shot, no cuts.

Requirements: only one hammer hits the bar at a time and only on the bar; natural anatomy, five fingers on each hand; no one speaks; no on-screen text; silent."""
job=dict(id='K13',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/13_refren1_kucie-dzis.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=55.0,show=[55.5,58.3])
json.dump(job,open(R+'build/jobs/K13.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K13_prompt.txt','w',encoding='utf-8').write(prompt)
