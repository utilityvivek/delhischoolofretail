"""Shared by every lesson script. A lesson script lists its lines, then its shots; the voice decides the time of everything.

LINES   N1 = V('narrator', None, 'narrator'); lines = [N1('a1', 'spoken text (Devanagari)', 'Roman text', gap_before), ...]
        Third argument of V is the take: all lines of one take are recorded together. Options: radio=True (a small speaker), more=.25
        (keep a soft last sound), same='r3' (play line r3 again).
CUES    A('a1') = when line a1 starts; A('a1', 'शब्द', -.1) = 0.1 s before that word; n=2 = its second time; A('a1', E, .2) = after its end.
SHOTS   shot(cue, 'folder of the shot', (zoom from, to), 'origin x% y%', [items], [overlays], fade=True)
ITEMS   st('state', on, off)                       a tick, a screen, a light
        st('n1', on, wipe=1.1, **w)                  written by a pen: see pen_writes() below
        thing('hand', x, y, [A(..., x=0, y=0, dur=.7)], [(cue, 'state')])   slides in; never pull an arm away from its own edge
        who_('neha', (cue, 'mood'), ..., seqs=[G('g', line, word, pad, back)])   a person: moods, gestures; speaking is automatic
        dict(k='num', pt='p1', text='1', on=cue)    a counting number at a point of the shot
        dict(k='seq', n='tilt', layer=True, keys=[A(..., to=1, dur=1.5)])   real movement, frame by frame
OVERS   chip(cue, 'short text')   term(cue, 'Big word', 'what it means', side='right')"""
import json, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; LESSONS = ROOT / 'videos/public/lessons'
def V(who,name,take): return lambda id,say,text,gap=.4,**k:dict(id=id,who=who,take=take,say=say,text=text,gap=gap,**({'name':name} if name else {}),**k)
E='$end'
def A(at,w=None,pad=0,n=None,**k): return {'at':at,**({'w':w,'pad':pad} if w else ({'delay':pad} if pad else {})),**({'n_':n} if False else {}),**({'n':n} if n and w else {}),**k}
def who(n,moods=(),seqs=(),**k): return dict(k='who',n=n,**({'moods':[{**c,'m':m} for c,m in moods]} if moods else {}),**({'seqs':list(seqs)} if seqs else {}),**k)
def st(n,on,off=None,wipe=0,**k): return dict(k='state',n=n,on=on,**({'off':off} if off else {}),**({'wipe':wipe} if wipe else {}),**k)
def thing(n,x=0,y=0,keys=(),states=(),r=0,**k): return dict(k='thing',n=n,x=x,y=y,r=r,keys=list(keys),states=[{**c,'n':m} for c,m in states],**k)
def shot(cue,name,z=(1,1.05),o='50% 45%',items=(),over=(),**k): return {**cue,'shot':name,'z':list(z),'o':o,'items':list(items),'over':list(over),**k}
G=lambda n,at,w=None,pad=0,back=None,dur=.55: {**A(at,w,pad),'n':n,'dur':dur,**({'back':back} if back else {})}
VOICE_OF = json.loads((ROOT / 'tools/voice-of.json').read_text())   # a picture of a person under another name -> the name the voice uses. Without this the lips stay shut.
who_=lambda n,*moods,**k: who(n,[(c,m) for c,m in moods],**{**({'as':VOICE_OF[n]} if n in VOICE_OF else {}),**k})
chip=lambda c,t,off=None,**k: {**c,**k,'kind':'chip','text':t,**({'off':off} if off else {})}; term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
def pen_rows(slug, name, hand='hand', d=.6):
    """a hand that writes (rows cut by tools/rows.py, the hand photographed with its pen at pts.tip). W = pen_rows(slug, 'padh'); W([(cue, 'a1', .8), ...], first, away) = [the rows..., the hand]:
    every row grows under the pen, the pen walks to the next row; first = cue it slides in (None: it is there), away = cue it leaves"""
    j = json.loads((ROOT / 'videos/shots' / slug / name / 'shot.json').read_text()); T = [round(v * 1920) for v in j['pts']['tip']]
    def go(rows, first=None, away=None, up=26):
        P, keys = [], []; start = None
        for cue, n, dur in rows:
            x0, x1, y = j['ink'][n]; q = [v * 1920 for v in j['rects'][n]]; f = lambda v: round((v - q[0]) / (q[2] - q[0]), 4); X0, X1, Y = max(-600 if hand in j.get('wide', []) else 0, x0 - T[0]), x1 - T[0], y - T[1]; P.append(st(n, cue, wipe=dur, **{'from': f(x0), 'to': f(x1 + 6)}))
            if start is None: start = (X0, Y)
            else: keys.append({**cue, 'x': X0, 'y': Y - up, 'dur': .24, 'delay': round(cue.get('delay', 0) - .26, 3)} if 'w' not in cue else {**cue, 'x': X0, 'y': Y - up, 'dur': .24, 'pad': round(cue.get('pad', 0) - .26, 3)})
            keys.append({**cue, 'x': X1, 'y': Y, 'dur': dur, 'spring': True})
        if away: keys.append({**away, 'x': X1 + 1500, 'y': Y + 380, 'dur': .7})
        if first: keys.insert(0, {**first, 'x': start[0], 'y': start[1] - up, 'dur': .5}); start = (start[0] + 1500, start[1] + 300)
        return P + [thing(hand, start[0], start[1], keys, d=d)]
    return go
far = lambda at: A(at, pad=-3)   # "already so when the shot starts"
def record(slug, lines, VO, TAG):
    """with "order" on the command line: writes the texts to record; effects and music already in order.json stay"""
    D = LESSONS / slug; D.mkdir(parents=True, exist_ok=True); takes = {}
    for l in lines:
        if 'say' in l: takes.setdefault(l['take'], []).append(TAG.get(l['id'], '') + l['say'])
    if 'order' in sys.argv:
        f = D / 'order.json'; old = json.loads(f.read_text()) if f.exists() else {}
        o = {'takes': {k: {'voice': VO[k.rstrip('123456789')], 'text': ' [pause] '.join(v)} for k, v in takes.items()}, 'sfx': old.get('sfx', {}), 'music': old.get('music', {})}
        f.write_text(json.dumps(o, ensure_ascii=False, indent=1)); print({k: len(v['text']) for k, v in o['takes'].items()}, 'letters =', sum(len(v['text']) for v in o['takes'].values()), 'credits')
def save(slug, spec):
    (LESSONS / slug / 'dialogue.json').write_text(json.dumps(spec, ensure_ascii=False, indent=1)); L = spec['lines']; print(len(L), 'lines', sum(len(l.get('say', '').split()) for l in L), 'words')
