#!/usr/bin/env python3
"""Sound for "The Three-Minute Consultation": first music that never stops talking; then a pen on paper.
Music and effects: ElevenLabs. From the moment she writes "Main bol nahi sakti" until Kajal's apology there is no music: only the pen."""
from mixkit import Mix
m = Mix("three-minute-consultation", 5.4, shared=("one-step-routine", "skin-and-shade-basics", "gold-in-plain-words", "silver-diamonds-stones", "show-the-hallmark", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def hit(n, t, peak=-26, **k): m.hit(n, t, peak, **({'dur': .22, 'fout': .12, **k} if n == 'tick' else k))   # "tick" in the library is a clock that runs for ten seconds: we take one tick
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('beautystore', .1, S('b3', -.6), -47, fin=.2, fout=.4); bed('beautystore', W('b3', 'Doctor', -.35), S('b5', -.5), -48, fin=.4, fout=.3); bed('beautystore', S('k2', -.35), m.total - .5, -47, fin=.5)
hit('signpop', W('a1', 'five', -.12), -21); hit('signpop', W('a1', 'एक', -.12), -21); hit('cupdown', W('k1', 'इसमें', .1), -28)
[hit('padwrite', W(l, w, d), -17, dur=n, skip=k) for l, w, d, n, k in (('b2', 'मैं', -.12, .60, 0), ('b2', 'नहीं', -.12, .80, .7), ('b4', 'Almond', -.12, .62, 0), ('b4', 'allergy', -.10, .62, .8))]
hit('papersheet', W('b1', 'notepad', -.05), -25); hit('tanpura', S('b3', -.50), -25, fout=.8)
hit('stopwatch', W('e1', 'three', -.55), -24, dur=2.0, fout=.3); [hit('cardflip', W(l, w, -.12), -24) for l, w in (('k3', 'Concern'), ('k4', 'Routine'), ('k5', 'Allergies'), ('k6', 'budget'))]; hit('stopclick', E('k6', .25), -24)
hit('tick', W('k7', 'ताकि', .05), -24); [hit('padwrite', W('k7', w, -.12), -22, dur=.6, skip=k) for w, k in (('आपको', 0), ('बताना', .8))]
[hit('padwrite', W('c1', w, d), -18, dur=n, skip=k) for w, d, n, k in (('Stage', -.05, .95, 0), ('skin', -.10, .95, .9), ('Budget', .0, 1.25, .4))]
[hit('tick', W('c2', w, d), -27) for w, d in (('label', .10), ('सारे', .05), ('पढ़े', -.05))]; hit('chime', W('c2', 'जिसमें', -.05), -24)
hit('papersheet', S('g1', -.55), -27); [hit('tick', W('g1', w, -.10), -26) for w in ('Concern', 'routine', 'allergies', 'budget')]
hit('signpop', W('j2', 'five', -.12), -21); hit('signpop', W('j2', 'एक', -.12), -21); hit('papersheet', E('s2', .10), -25)
tune('talktalk', .15, W('b1', 'notepad', -.10), -25, 0, fin=.2, fout=.12)
tune('listening', S('e1', -1.0), S('j1', -1.0), -27, 0, fin=.7, fout=.9)
last('voiceback', S('j1', -.95), -25, 46.0, fin=.7)
LEVELS = (('opening', S('a1'), E('a1')), ('Kajal talks', S('k1'), E('k1')), ('silence', S('a2'), E('a2')), ('she writes', W('b1', 'notepad'), E('b2')), ('singer', S('b3'), E('b3')), ('almond', S('b4'), E('b5', 1.5)), ('sorry', S('k2'), E('k2')), ('questions', S('e1'), E('k6')), ('listen', S('e2'), E('k7')), ('answers', S('c1'), E('c3')), ('practice', S('g1'), E('g1')), ('her voice', S('j1'), E('s1')), ('500 and 0', S('j2'), E('s2')), ('end', E('s2', .3), m.total))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
