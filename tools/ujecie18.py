"""Kadr 18 (Stanczyk 1): nieme ujecie 4 s w 720p z pierwszej klatki (kometa-d); 75,8-78,5 na zywo, od 78,5 (drugi wers) rozciagniete + analiza jak w K10. Nic nie wysyla.
Napis na tablecie moze sie rozplynac - w razie czego nakladamy go z powrotem w postprodukcji."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: a dark navy private study at night in a high-rise; through the open doors on the right, a bright party hall. Keep the look, the colours, the light and the composition of @Image1 throughout.

In the armchair in the middle sits a woman of about thirty in a white military dress uniform with gold braiding, fringed epaulettes, a sash and tall white boots, slumped back, her hands folded on her stomach, looking down into emptiness. She has a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1.

She stays almost still and melancholic. 0.5-2.5s: she takes one slow, deep breath and sighs, her shoulders rising and falling, and her head tilts slightly further forward. 2.5-4s: she stays still in that pose. Her folded fingers stay still.

Through the doors on the right the party is loud and lively the whole time: a man pops a champagne bottle and the champagne sprays high in a sparkling fountain; the guests in evening wear raise their glasses, toast, clink, laugh, cheer and shout, and dance; the lights shimmer on the glossy floor.

Through the window on the left, the night city glitters; the comet in the sky glows brightly with its long shining tail and moves almost imperceptibly slowly along its path toward the lower left, slipping a tiny bit closer to the city.

Camera: still, locked off; one continuous shot, no cuts.

Requirements: the tablet on the glass table keeps its screen and text unchanged; the microphone stays on the carpet; natural anatomy, five fingers on each hand; no new on-screen text; silent."""
job=dict(id='K18',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/18_zwrotka2_stanczyk-1.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=75.8,show=[75.8,81.3])
json.dump(job,open(R+'build/jobs/K18.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K18_prompt.txt','w',encoding='utf-8').write(prompt)
