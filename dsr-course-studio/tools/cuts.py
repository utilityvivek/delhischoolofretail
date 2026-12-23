# every camera cut of a film lesson, 2 frames before to 2 after, so people never vanish or arrive late
import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); slug,video,out=sys.argv[1:4]; J=json.load(open(f'{ROOT}/videos/public/lessons/{slug}/lesson.json'))
L={l['id']:l['start'] for l in J['lines']}; r=lambda x:int(x+.5) if x>=0 else -int(-x+.5)
F=[]
for s in J['scenes']:
    F.append((75+r(L[s['from']]*30)-r((s.get('lead') or 0)*30),'scene '+s['from']))
    if s['type']=='shots': F+=[(75+r(L[c['at']]*30)+r((c.get('delay') or 0)*30),c['at']+':'+c['shot']) for c in s['shots'][1:]]; continue
    F+=[(75+r(L[c['at']]*30)+r((c.get('delay') or 0)*30),c['at']) for c in s['cams'] if 'at' in c and not c.get('dur')]
F=sorted(set(F))[1:]
def g(k): i,(f,n)=k; subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{(f-2.4)/30:.4f}','-i',video,'-frames:v','1','-vf',f'scale=232:-1,tile=4x1:padding=2',f'{out}/k{i:02d}.png'])
with ThreadPoolExecutor(4) as e: list(e.map(g,enumerate(F)))
subprocess.run(['ffmpeg','-v','error','-y','-pattern_type','glob','-i',f'{out}/k*.png','-vf','tile=2x%d:padding=6:color=red'%((len(F)+1)//2),'-frames:v','1',f'{out}/all.png']); print(len(F),'cuts:',' '.join(n for _,n in F))
