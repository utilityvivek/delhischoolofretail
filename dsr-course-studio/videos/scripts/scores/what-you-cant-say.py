#!/usr/bin/env python3
"""Sound for "What You Can't Say": a red marker on a calendar, a week of hope, then a mirror and no music at all until Kajal takes her promise back.
Music and effects: ElevenLabs. No music from "Pimples, vahin the" until the end of "Aur main bhi nahi", and none when Khushi asks how she can go to the party."""
from mixkit import Mix
m = Mix("what-you-cant-say", 5.4, shared=("one-step-routine", "skin-and-shade-basics", "three-minute-consultation", "clean-testers-clean-hands", "show-the-hallmark", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def hit(n, t, peak=-26, **k): m.hit(n, t, peak, **({'dur': .22, 'fout': .12, **k} if n == 'tick' else k))   # "tick" in the library is a clock that runs for ten seconds: we take one tick
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('homenight', .1, S('k1', -.6), -50, fin=.2, fout=.4); bed('beautystore', S('k1', -.65), S('b4', -.4), -47, fin=.4, fout=.4); bed('homenight', S('b4', -.45), S('b3', -.6), -50, fin=.3, fout=.4)
bed('beautystore', S('b3', -.6), S('j1', -.7), -47, fin=.4, fout=.4); bed('parkday', S('j1', -.6), S('j2', -.7), -42, fin=.4, fout=.4); bed('beautystore', W('j2', 'और', -.25), W('u3', 'सब', -.3), -47, fin=.3, fout=.2); bed('birthdayroom', W('u3', 'सब', -.32), E('u3', 2.75), -33, fin=.12, fout=.5); bed('beautystore', E('u3', 2.7), m.total - .4, -48, fin=.4)
[hit('markercross', W('a1', w, d), -24) for w, d in (('calendar', -.10), ('seven', -.05), ('crosses', .35))]; hit('signpop', W('a2', 'eighth', -.10), -24)
hit('chime', W('k1', 'Guaranteed', -.10), -24); hit('papersheet', W('b1', 'Next', -.30), -25)
[hit('creamdab', W('b4', w, d), -23) for w, d in (('cream', -.05), ('रोज़', -.05), ('miss', -.10))]; hit('heartstop', W('b2', 'Pimples', -.15), -21)
hit('cardflip', S('e1', -.60), -26); hit('tick', W('e1', 'Cosmetic', -.12), -25); hit('tick', W('e1', 'Treatment', -.12), -25); hit('papersheet', S('e2', -.35), -28)
[hit('signpop', W(l, w, -.12), -24) for l, w in (('e3', 'यह'), ('e4', 'Seven'), ('e5', 'यह'))]; [hit('tick', W(l, w, -.10), -23) for l, w in (('k3', 'treatment'), ('k4', 'result'), ('k5', 'patch'))]
hit('creamdab', W('k5', 'थोड़ी', .05), -24); [hit('tick', W('k5', w, -.10), -27) for w in ('हिस्से', 'seven', 'ten')]; hit('chime', S('e6', -.35), -27)
hit('papersheet', S('g1', -.55), -27); [hit('tick', W('g1', w, d), -26) for w, d in (('हर', -.10), ('एक', -.05), ('line', -.10))]
hit('curtainday', S('j1', -.85), -21)
tune('sevencrosses', .15, W('b2', 'Pimples', -.12), -25, 0, fin=.2, fout=.12)
tune('honestline', S('e1', -.70), S('u2', -.80), -27, 0, fin=.7, fout=.8)
last('cakeday', S('j1', -.65), -24.5, 38.0, fin=.7)
LEVELS = (('opening', S('a1'), E('a2')), ('promise', S('k1'), E('k1')), ('tears', S('b1'), E('b1')), ('every day', S('b4'), E('b4')), ('mirror', W('b2', 'Pimples'), E('b2')), ('silence', S('b3'), E('u1')), ('her promise', S('k2'), E('k2')), ('rule', S('e1'), E('e2')), ('three claims', S('e3'), E('e5')), ('patch test', S('k5'), E('k5')), ('practice', S('g1'), E('g1')), ('today', S('u2'), E('k6')), ('outside', S('j1'), E('j1')), ('doctor', S('j2'), E('j2')), ('cake', S('u3'), E('u3')), ('end', E('u3', .3), m.total))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
