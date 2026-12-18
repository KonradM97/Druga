"""Kadr 12 (Pozoga): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 0,5-3,0 s (53,0-55,5). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: night, a burning town seen from a rocky hillside. Keep the look, the colours, the light and the composition of @Image1 throughout.

On the left, a woman of about thirty in a rough linen robe and sandals sits on the rocks, her head resting on her hand, looking down. She has a black jaw-length bob with heavy bangs and a small star hair clip, as in @Image1. A wounded, dirty man in a torn shirt leans against her knees and looks up at her.

The whole time: the apartment blocks in the background burn, flames flicker and leap, red-lit smoke billows and rolls slowly up into the sky; glowing embers drift through the air. Bright missile trails arc slowly across the night sky. Along the road the line of refugees with bags keeps walking steadily the way they face, a woman's headscarf moving in the wind. The street lamps flicker.
She looks down at the wounded man with deep, quiet sorrow, breathing slowly, her lips closed; her star hair clip glows and twinkles like a spark. The man breathes heavily and keeps looking up at her; slowly, with a trembling hand, he lifts his visible arm (the one resting on the ground in front of him) toward her face, as if he wants to touch her, but his fingers stop short and never touch her. The cracked phone lies still on the ground.

Camera: a slow push-in toward the two of them; one continuous shot, no cuts.

Requirements: her face and hair stay as in @Image1; no one speaks or sings; natural anatomy, five fingers on each hand; no on-screen text; silent."""
job=dict(id='K12',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/12_refren1_pozoga.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=52.5,show=[53.0,55.5])
json.dump(job,open(R+'build/jobs/K12.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K12_prompt.txt','w',encoding='utf-8').write(prompt)
