"""Kadr 05 (Kochanowski): ujecie nieme z pierwszej klatki, bez dzwieku. Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A painted scene comes to life, as in @Image1: a warm summer evening in the garden of an old white manor house, painted in a soft, detailed oil-painting style with golden light. Keep the painterly look, the colours and the composition of @Image1 throughout.

Under a great oak, a woman of about thirty in a long cream dress sits on a wooden bench, leaning on the table, her cheek resting on her hand, holding a white quill pen loosely in her other hand. She has a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1.

0-2s: lost in thought, eyes lowered, she breathes slowly and lets the quill turn a little between her fingers; a light breeze stirs the leaves of the oak and the hem of her dress.
2-4s: she slowly lifts her eyes from the table and looks up at the white dove in the sky, her head still resting on her hand.
4-6s: she follows the dove with her eyes, a quiet, wistful longing on her face.

A single white dove flies across the evening sky from left to right, flapping its wings in strong, steady wingbeats, its wings rising and falling with every beat; it glides forward, above the roof of the house, and is still in the sky at the end of the shot. It is the only bird. The beagle sleeps curled on the grass, breathing slowly and deeply: its side and belly rise and fall visibly with every breath, its eyes stay closed. The lute, the inkwell, the book and the papers stay in place.

Camera: locked on a tripod exactly as in @Image1, no zoom and no camera movement; one continuous shot, no cuts.

Requirements: her face and hair stay as in @Image1; natural anatomy, five fingers on each hand; no on-screen text; silent."""
job=dict(id='K05',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='frames/P-kochanowski-f.png',
 last_frame=None,images=[],audio=[],duration=6,resolution='480p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=28.3,show=[28.8,33.4])
json.dump(job,open(R+'build/jobs/K05.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K05_prompt.txt','w',encoding='utf-8').write(prompt)
