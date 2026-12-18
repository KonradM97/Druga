"""Kadr 20 (babie lato): nieme ujecie 6 s w 720p z pierwszej klatki; do filmu 0,2-5,8 s (86,3-91,9). Nic nie wysyla.
Kamera nieruchoma: na niebie w montazu napis 'Daj, ac ja pobrusze, a ty poczywaj' przerenderowany na tekst piosenki (Python)."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A painted scene comes to life, as in @Image1: a vast autumn steppe under a huge pale-blue sky with thin high clouds, in a realistic 19th-century oil-painting style. Keep the painterly look, the colours, the soft light and the composition of @Image1 throughout.

In the foreground a woman in a white linen dress and a yellow headscarf lies on her back on a sackcloth, barefoot, eyes half-closed, dreamy; her raised hand holds a long glistening thread of gossamer. A shepherd's crook lies beside her.
Everything is slow and lazy: she slowly turns the thread between her fingers and lets it drift and glint in the light, breathing calmly, a faint dreamy smile; her other hand rests on the grass.
Further back on the left, a woman of about thirty in a white sweater sits cross-legged with her back turned to her, typing on a laptop on her lap, her fingers moving over the keys, eyes on the screen. She has a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1.
Gossamer threads float and shimmer slowly in the air; the grass sways gently; the distant herd of cows grazes, a few cows slowly moving; the thin clouds drift slowly.

Camera: still, locked off; one continuous shot, no cuts.

Requirements: the sky stays clear and empty, with no writing or letters in it; natural anatomy, five fingers on each hand; no one speaks; no on-screen text; silent."""
job=dict(id='K20',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/20_zwrotka2_babie-lato-1.png',
 last_frame=None,images=[],audio=[],duration=6,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=86.1,show=[86.3,91.9])
json.dump(job,open(R+'build/jobs/K20.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K20_prompt.txt','w',encoding='utf-8').write(prompt)
