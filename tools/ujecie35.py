"""Kadr 35 (happyend): nieme ujecie 5 s w 720p z pierwszej klatki; do filmu 0,2-4,9 s (145,3-150,0). Napisy tabletu do wklejenia z powrotem w Pythonie. Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A warm, calm present-day film scene comes to life, as in @Image1: a bright, simple room in soft morning sunlight, a man with curly hair sitting in an armchair with a tablet, and a woman in a simple white dress standing on the right, in realistic photography. Keep the look, the warm colours, the light and the composition of @Image1 throughout.

The man in the armchair keeps smiling warmly at the woman the whole time, relaxed and content, his eyes on her; he holds the tablet still on his knee with both hands, its screen facing the camera, unmoving, exactly as in @Image1.
The woman, with her black bob, heavy bangs, the one clay-orange streak and the clay-orange star clip exactly as in @Image1:
0-1.5s: her gentle smile grows warmer as she looks at him.
1.5-3.2s: she makes a small, graceful, polite curtsy: she slides one foot slightly behind the other, bends her knees a little and lowers her head briefly, her hands staying lightly folded in front of her; elegant, modest and charming, not theatrical.
3.2-5s: she rises back up and keeps smiling at him, calm and happy.
Throughout: the leaves of the plants stir very slightly; the sunlight stays steady.

Camera: static, locked off; one continuous shot, no cuts.

Requirements: the same two people as in @Image1, no one else; the tablet keeps its exact place, size and screen; natural anatomy, five fingers on each hand; silent."""
job=dict(id='K35',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/35_refren3_happyend.png',
 last_frame=None,images=[],audio=[],duration=5,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=145.1,show=[145.3,150.0])
json.dump(job,open(R+'build/jobs/K35.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K35_prompt.txt','w',encoding='utf-8').write(prompt)
