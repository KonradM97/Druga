"""Kadr 21 (powrot z balu): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 0,5-3,4 s (91,9-94,8). Nic nie wysyla.
Kamera 'zawieszona na saniach' (jedzie razem z nimi), galop, sniezyca pedzi w lewo."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: a wooden sleigh races to the right through a fierce blizzard across a snowy plain, pulled by two dark bay horses at full gallop, in a realistic 19th-century oil-painting style. Keep the look, the colours, the light and the composition of @Image1 throughout.

The camera is mounted on the side of the sleigh and travels with it at the same speed: the sleigh, the horses and the people stay in the same place in the frame, shaking and jolting with the ride, while the snowy ground, the snow spray and the whole landscape rush past from right to left very fast. Thick snow streaks fly horizontally past the camera from right to left, motion-blurred, giving a strong feeling of speed; snow sprays up from the hooves and the runners.

The two horses gallop hard and fast in a real gallop rhythm: their legs reach forward and push back powerfully, hooves kicking up snow, heads bobbing, nostrils steaming; their long manes and tails whip and stream back in the wind.
The driver in a sheepskin coat and fur hat urges the horses on: he shakes and snaps the reins, leans forward and shouts; the large sheet behind him is thin, soft linen that obeys gravity: it does not stand up above the driver's head, it sinks down and streams back low and horizontally to the left at shoulder height and below, sagging and hanging down behind him, the wind lifting it only a little; rippling and fluttering fast all over, with many small quick waves running along it and its loose edges snapping and whipping; it is never stiff, never moves as one rigid piece; the blue net on the horses' backs flutters.
In the back, a woman of about thirty in a pale fur coat, fur hat and muff sleeps deeply, head tilted back, eyes closed; she does not wake, only her head and body jolt slightly when the sleigh bumps over the snow. She has a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1.

Camera: travelling with the sleigh, handheld vibration; one continuous shot, no cuts.

Requirements: exactly two horses with four legs each, natural horse anatomy and gallop; the harness and reins stay connected; natural anatomy, five fingers on each hand; no on-screen text; silent."""
job=dict(id='K21',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/21_refren2_powrot-z-balu.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=91.4,show=[91.9,94.8])
json.dump(job,open(R+'build/jobs/K21.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K21_prompt.txt','w',encoding='utf-8').write(prompt)
