#!/bin/bash
# timing.sh <slug>: how long every shot stays. Under 1 s is a flash, over 8 s is slow.
ROOT=$(cd "$(dirname "$0")/.." && pwd); python3 -c "
import json; J=json.load(open('$ROOT/videos/public/lessons/$1/lesson.json')); L={l['id']:l for l in J['lines']}; S=J['scenes'][0]['shots']
t=[max(0,L[s['at']]['start']+s.get('delay',0)) for s in S]; t[0]=0; assert t==sorted(t),'a shot starts before the one in front of it'; d=[round(b-a,1) for a,b in zip(t,t[1:]+[J['lines'][-1]['end']+J.get('tail',2.4)])]; print(len(S),'shots',[(s['at'],s['shot'],x) for s,x in zip(S,d)])"
