"""Kadr 10 (Rejtan): nieme ujecie 4 s (min. Higgsfield; bierzemy 1-4 s) od kadru zerowego (rejtan/10_rejtan_0s.png) do kadru 2 s (ostatnia klatka). Nic nie wysyla."""
import json
R='C:/Users/Konrad/Claudia/Druga/'
prompt="""A cinematic scene in a dark navy corporate boardroom comes to life, as in @Image1, and the drama breaks out in real time, at natural speed, no slow motion. Keep the look, the light, every person's face and clothes and the composition of @Image1 throughout.

0-0.7s: a tense moment, everyone still holds the pose of @Image1; only the cigar smoke moves and people breathe.
0.7-3s: the drama breaks out; everyone reacts at once, with continuous, natural human movements at real speed:
- the man in the bright cobalt blue suit lifts his wrist and looks at his smartwatch, his other hand slides into his pocket;
- the man in the charcoal suit throws his arm out and points at the doorway; the gold coin slips from his other hand and falls to the floor;
- the man lying in the doorway on the right rips his white shirt open with both hands;
- the steel doors swing open and reveal the two security guards in black suits standing still in the doorway;
- in the crowd: a man throws his arm high into the air, the curly-haired man in a light grey jacket pulls out his smartphone and holds it up to film, the old man with long grey curly hair stretches both arms out in front of him, a man on the right buries his face in his hands, a seated man raises an open palm, and the whole crowd on the left leans forward, shocked, toward the centre;
- up in the glass box, the man in the red suit keeps smoking his cigar; the cigar smoke rises naturally, curling, thinning and drifting in soft wisps; the blonde woman beside him leans in toward him.
3-4s: everyone holds these new poses, breathing, the coin lies on the floor, the smoke keeps drifting.

The large portrait of the woman in the white gown in the gold frame is a painting on the wall: it never moves.

Camera: locked, exactly the framing of @Image1, no zoom and no camera movement; one continuous shot, no cuts.

Requirements: natural anatomy, five fingers on each hand; no on-screen text, no logos; silent."""
job=dict(id='K10',kind='silent',model='seedance-2.5',form='seedance',mode='image',prompt=prompt,first_frame='rejtan/10_rejtan_0s.png',
 last_frame=None,images=[],audio=[],duration=4,resolution='720p',aspect_ratio='16:9',generate_audio=False,sync='none',w0=44.7,show=[44.7,50.3])
json.dump(job,open(R+'build/jobs/K10.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(R+'build/jobs/K10_prompt.txt','w',encoding='utf-8').write(prompt)
