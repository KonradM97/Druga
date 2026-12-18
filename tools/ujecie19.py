"""Kadr 19 (ogrod): nieme ujecie 4 s w 720p z pierwszej klatki; 81,3-83,5 na zywo (0-2,2 s), od 83,5 (drugi wers) rozciagniete + analiza jak w 18.
Kamera nieruchoma (pod ramki analizy). Bez slow o wieku postaci w prompcie (filtr)."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene comes to life, as in @Image1: a sunlit apple orchard full of flowers and garlands, under a glass dome. Keep the look, the colours, the warm sunlight and the composition of @Image1 throughout.

On the left stands a woman of about thirty in a long sapphire-blue gown with a high collar, her raised hand holding a green apple on the branch, looking straight into the camera. She has a black jaw-length bob with heavy bangs, one orange streak and a small orange star hair clip, as in @Image1.
0-0.6s: she looks into the camera with a calm, unreadable face.
0.6-1.8s: she plucks the green apple off the branch with a small twist and slowly lowers her hand, holding the apple; at the same time a slow, cynical, knowing half-smile spreads across her face, one corner of her mouth lifting, her eyes narrowing slightly, as if she knows more than she says.
1.8-4s: she holds the apple in front of her at chest height and keeps that cynical half-smile, still looking into the camera; the branch springs back and sways.

The two figures in matching brick-red jumpsuits play with the flowers the whole time: the one on the right, with curly blond hair, laughs and skips a few steps forward, swinging the two tall red hollyhocks in his hands; the one in the background laughs and hangs the flower garland between the trees, lifting and arranging the flowers.
Sun flecks flicker through the leaves, the leaves and flowers sway in a light breeze, petals drift.

Camera: still, locked off; one continuous shot, no cuts.

Requirements: her face, hair and gown stay as in @Image1; everyone keeps their clothes; natural anatomy, five fingers on each hand; no one speaks; no on-screen text; silent."""
job=dict(id='K19',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='film_kadry/19_zwrotka2_ogrod-1c.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=81.3,show=[81.3,86.3])
json.dump(job,open(R+'build/jobs/K19.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K19_prompt.txt','w',encoding='utf-8').write(prompt)
