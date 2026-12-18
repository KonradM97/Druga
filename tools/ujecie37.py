"""Kadr 37 (stanczyk 2): nieme ujecie 4 s w 720p z pierwszej klatki; do filmu 1,5-4,0 s (155,5-158,0), zeby fala doszla do okna. Napis tabletu wkleic w Pythonie. Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A dark, cinematic present-day film scene comes to life, as in @Image1: in a dark luxury office at night lit in red, a woman with a black bob in a white and gold uniform sits slumped in an armchair, looking straight at us with a tear on her cheek and a bitter half-smile, while outside the window on the left a nuclear mushroom cloud rises over the city. Keep the look, the deep red and black colours, the light and the composition of @Image1 throughout.

The woman stays seated in the same pose, still, her hands folded; she keeps looking straight into the camera from under her bangs; a single tear slowly runs down her cheek and her bitter half-smile deepens slightly. Her black bob, the one clay-orange streak and the clay-orange star clip stay exactly as in @Image1.

Outside the window, two separate things, never mixed together:
The mushroom cloud stays in its place far away on the horizon, exactly where it is in @Image1; it only rises slowly and billows, its glowing cap churning; it does not move toward the window and does not spread over the city.
The shock wave is a separate, thin, bright, transparent ring of air that spreads out low along the ground from the base of the mushroom cloud and races across the city toward the window, bending the light as it passes between the skyscrapers.
3-4s: the shock wave hits the window: the glass shudders and flashes with light, the dark curtain beside it jerks once; the glass does not break, nothing comes in.
Throughout: the red alarm lamps in the empty room on the right pulse slowly.

Camera: static, locked off; one continuous shot, no cuts.

Requirements: one woman, no one else; one mushroom cloud, which stays far away; the window glass stays whole; the tablet on the table keeps its exact place and screen; natural anatomy, five fingers on each hand; silent."""
job=dict(id='K37',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/37_refren3_stanczyk-2.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=154.0,show=[155.5,158.0])
json.dump(job,open(R+'build/jobs/K37.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K37_prompt.txt','w',encoding='utf-8').write(prompt)
