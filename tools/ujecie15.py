"""Kadr 15 (Nec mergitur, rufa): nieme ujecie 8 s w 720p z pierwszej klatki; do filmu 0,1-7,9 s (62,0-69,8). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A painted scene comes to life, as in @Image1: a gilded sailing ship seen from behind, from the stern, riding a stormy night sea, in a rich, impasto oil-painting style. Keep the painterly brushwork, the colours, the light and the composition of @Image1 throughout.

The whole time: the storm is easing; the big navy and green waves swell calmly and slowly with colourful glints, a long, gentle swell rather than breaking surf; soft foam curls around the rudder and the wake trails behind the ship. The ship rises slowly on a long wave and sinks gently into the trough, and sails steadily on, a little further away from us, into the storm. The red sails billow in the wind, the three lanterns and the lit stern windows glow and flicker warmly, the golden chains sway. The night sky is dreamlike and a little psychedelic: the aurora ripples slowly in shimmering green, violet and magenta curtains, colours gently shifting, the stars twinkling in many colours. The whole starry sky turns very, very slowly, about ten degrees over the whole shot, like a star-trail rotation centred on the ship's wheel.
On the top deck, two small figures seen from behind: the woman in the white dress at the railing, the wind blowing her long white dress and her hair out to the left, and the man at the wheel steering, steady.

Camera: almost still, drifting very slowly back and rising gently with the swell; one continuous shot, no cuts.

Requirements: the ship stays one ship with the same shape; the two figures stay small and seen from behind; no on-screen text; silent."""
job=dict(id='K15',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/15_refren1_nec-mergitur-rufa.png',
 last_frame=None,images=[],audio=[],duration=8,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=61.9,show=[62.0,69.8])
json.dump(job,open(R+'build/jobs/K15.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K15_prompt.txt','w',encoding='utf-8').write(prompt)
