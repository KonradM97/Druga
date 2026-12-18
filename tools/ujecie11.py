"""Kadr 11 (Nec mergitur): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 0,5-3,2 s (50,3-53,0). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A painted scene comes to life, as in @Image1: the deck of a gilded sailing ship in a wild storm at night under a starry sky, in a rich, detailed oil-painting style. Keep the painterly look, the colours, the light and the composition of @Image1 throughout.

A man in a dark wet jacket and jeans grips the big wooden ship's wheel with both hands. Behind him on the left stands a woman of about thirty in a long white dress, with a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1.

The whole time: the storm rages. Huge dark-green waves roll and break behind the ship, white spray bursts over the railing, rain lashes across the deck. The red sail with the gold pattern billows and flaps hard in the wind, the ropes sway. The three golden lanterns swing and their flames flicker. The deck pitches slowly with the sea.
The man fights the storm: with great effort he turns the wheel hard to his right, hand over hand, so the top of the wheel moves toward the left side of the frame; his jaw is set, his eyes fixed ahead.
The woman stands steady and calm behind him, her lips closed, her gaze fixed ahead with quiet resolve; the wind whips her black hair and her orange streak across her face and blows her long white dress out behind her.

Camera: a slow push-in that rolls gently with the ship; one continuous shot, no cuts.

Requirements: her face and hair stay as in @Image1; no one speaks or sings; natural anatomy, five fingers on each hand; the wheel stays one solid wheel; no on-screen text; silent."""
job=dict(id='K11',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/11_refren1_nec-mergitur.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=49.8,show=[50.3,53.0])
json.dump(job,open(R+'build/jobs/K11.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K11_prompt.txt','w',encoding='utf-8').write(prompt)
