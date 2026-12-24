#!/usr/bin/env python3
"""Sound for "Read the Pack": the last two hours of the year; the music stops when Vikram asks "before ka matlab?" and starts again when Rohit runs.
Music and effects: ElevenLabs. No music from "before ka matlab" until "Exchange ka approval": only the closed store."""
from mixkit import Mix
m = Mix("read-the-pack", 5.4, shared=("one-step-routine", "skin-and-shade-basics", "three-minute-consultation", "clean-testers-clean-hands", "show-the-hallmark", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def hit(n, t, peak=-26, **k): m.hit(n, t, peak, **({'dur': .22, 'fout': .12, **k} if n == 'tick' else k))   # "tick" in the library is a clock that runs for ten seconds: we take one tick
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('crowdnight', .1, S('a2', -.35), -38, fin=.2, fout=.4); bed('beautystore', S('b1', -.6), W('b1', 'आज', -.3), -47, fin=.4, fout=.3); bed('crowdnight', W('b1', 'आज', -.35), S('r1', -.4), -40, fin=.3, fout=.3); bed('beautystore', S('r1', -.4), S('b3', -.6), -47, fin=.3, fout=.4)
bed('storenight', S('b3', -.7), S('c1', -.7), -46, fin=.5, fout=.4); bed('crowdnight', S('c1', -.75), S('e0', -.4), -36, fin=.3, fout=.4); bed('beautystore', S('e0', -.4), S('c2', -.5), -48, fin=.4, fout=.3); bed('beautystore', S('e3', -.4), S('j1', -.8), -48, fin=.4, fout=.4)
bed('crowdnight', S('j1', -.8), W('j1', 'सिर्फ़', -.3), -34, fin=.4, fout=.3); bed('crowdnight', W('j1', 'सिर्फ़', -.3), E('j1', .35), -42, fin=.2, fout=.1); bed('crowdnight', E('j1', .35), W('j2', 'श्रुति', -.3), -34, fin=.05, fout=.5); bed('crowdnight', W('j2', 'श्रुति', -.3), m.total - .5, -50, fin=.4, fout=1.)
[hit('softtap', S('a2', -.30 + .72 * i), -31) for i in range(6)]
hit('papersheet', S('b2', -.40), -28); hit('signpop', W('b2', 'use', -.12), -26); hit('signpop', W('b2', 'सिर्फ़', -.12), -22); [hit('cupdown', W('b3', w, d), -30) for w, d in (('shelf', .05), ('ten', .10), ('products', .20))]; hit('heartstop', W('b3', 'वही', -.05), -22)
hit('cardflip', W('v2', 'पहले', -.34), -25); hit('tick', W('v2', 'पहले', -.12), -25); hit('stamp', W('v2', 'January', -.12, n=2), -25)
[hit('runmall', t, -27, dur=min(3.4, e - t), fin=.08, fout=.15) for a, e in ((S('c1', -.75), S('e0', -.45)), (W('c2', 'रोहित', -.30), S('e3', -.45)), (W('j1', 'सिर्फ़', -.30), E('j1', .35))) for t in [a + 3.2 * i for i in range(3)] if e - t > .5]
hit('papersheet', S('e0', -.40), -27); [hit('tick', W(l, w, -.12), -25) for l, w in (('e1', 'batch'), ('e2', 'licence'), ('e2', 'Import'), ('e3', 'date'))]; hit('softtap', W('c2', 'full', -.10), -24); hit('cardflip', W('e3', 'use', -.40), -25)
[hit('tick', W('e3', w, -.12), -25) for w in ('first', 'last')]; hit('signpop', W('e4', 'difference', -.12), -23); hit('softtap', W('e5', 'date', -.55), -24); hit('stamp', W('e5', 'कभी', -.12), -24)
hit('papersheet', S('g1', -.55), -27); [hit('tick', W('g1', w, d), -26) for w, d in (('three', -.10), ('details', -.02), ('check', -.02), ('supervisor', -.12))]
[hit('signpop', W('j1', w, -.05), -23) for w in ('Ten', 'Nine', 'Eight')]; hit('fireworksfar', E('j1', .40), -22); hit('fireworksfar', E('j1', 1.9), -28, fout=1.); hit('applause', E('j1', .60), -27, dur=3.4, fin=.1, fout=1.2); hit('jarlid', W('j2', 'उठाया', -.05), -24)
hit('whoosh', S('r4', -.40), -28)
tune('lasthours', .15, W('v1', 'before', -.15), -25, 0, fin=.2, fout=.15)
tune('lasthours', S('c1', -.75), S('e0', -.35), -23, 40.0, fin=.15, fout=.5)
tune('readpack', S('e0', -.40), S('c2', -.45), -27, 0, fin=.4, fout=.3)
tune('lasthours', S('c2', -.55), S('e3', -.30), -24, 45.0, fin=.15, fout=.5)
tune('readpack', S('e3', -.40), S('j1', -.75), -27, 18.0, fin=.4, fout=.8)
tune('lasthours', S('j1', -.80), E('j1', .38), -24, 53.0, fin=.4, fout=.06)
last('newyearnight', E('j1', .40), -24.5, 41.0, fin=.05)
LEVELS = (('opening', S('a1'), E('a1')), ('the evening', S('b1'), E('b1')), ('read in a hurry', S('b2'), E('b2')), ('silence', S('r2'), E('r3')), ('approval', S('v3'), E('v3')), ('he runs', S('c1'), E('c1')), ('batch', S('e1'), E('e2')), ('stairs', S('c2'), E('c2')), ('dates', S('e3'), E('e4')), ('practice', S('g1'), E('g1')), ('countdown', S('j1'), E('j1')), ('new year', E('j1', .4), S('j2')), ('green room', S('j2'), E('j2')), ('out of breath', S('r4'), E('s1')), ('end', E('s1', .3), m.total))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
