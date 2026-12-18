"""Kadr 36 (babie lato 2): nieme ujecie 6 s w 720p z pierwszej klatki; do filmu 0,3-5,8 s (150,0-155,5). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A calm, painterly film scene comes to life, as in @Image1: on a wide autumn pasture under a pale sky, a woman with a black bob in a white sweater helps a woman in a white linen dress and a yellow headscarf up from a blanket on the grass, in a realistic style like a nineteenth-century oil painting. Keep the look, the muted ochre and grey-blue colours, the soft light, the painterly texture and the composition of @Image1 throughout.

0-3s: holding the other woman's hand firmly, the woman with the black bob straightens up slowly and gently pulls her up; the woman in the yellow headscarf pushes off the ground with her free hand, draws her bare feet under her and rises smoothly from the blanket until she stands on her feet.
3-6s: they stand facing each other, still holding hands for a moment, and smile warmly at each other, calm and happy; then their hands part naturally.
The woman with the black bob keeps her heavy bangs, the one clay-orange streak and the clay-orange star clip exactly as in @Image1.
Throughout: shining threads of gossamer drift slowly through the air; the herd grazes quietly on the far horizon; the grass stirs in a light breeze.

Camera: a very slow, gentle push-in; one continuous shot, no cuts.

Requirements: the same two women as in @Image1, no one else; one clasped pair of hands, each woman uses one hand, five fingers on each hand; natural, unhurried movement; the closed laptop and the shepherd's stick stay on the grass; no on-screen text; silent."""
job=dict(id='K36',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/36_melodia_babie-lato-2.png',
 last_frame=None,images=[],audio=[],duration=6,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=149.7,show=[150.0,155.5])
json.dump(job,open(R+'build/jobs/K36.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K36_prompt.txt','w',encoding='utf-8').write(prompt)
