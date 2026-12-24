#!/usr/bin/env python3
"""Sound for "Handover at Billing": a letter in a new jacket.
Music and effects: ElevenLabs. "Kisi ne bataya nahi" and Tara's answer have no music. The scissors of lesson 2 are used at last."""
from mixkit import Mix
E0 = ("fabric-in-your-hand", "fit-and-size", "fitting-room-is-the-sale", "private-means-private", "complete-the-look", "alterations-and-promises", "handover-at-billing", "emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "loyalty-programme", "fashion-second-item", "suggest-the-right-product")
m = Mix("handover-at-billing", 5.4, shared=tuple(x for x in E0 if x != "handover-at-billing")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('homeday', .1, S('s2', -.8), -47, fin=.2); bed('fashionstore', S('s2', -.9), m.total - .5, -47, fin=.5)
hit('hangerrail', S('a1', -.3), -23); hit('letteropen', W('a2', 'pocket', .05), -20); hit('papersheet', S('s1', -.5), -25); hit('heartstop', S('b1', -.5), -21); hit('tag', W('b2', 'price', -.1), -23); hit('heartstop', W('b3', 'stain', -.1), -20); hit('runin', S('g0', -1.7), -22); hit('papersheet', S('g0', -.3), -26)
hit('papersheet', S('t1', -1.0), -26); hit('tick', W('t1', 'लिखा', .15), -25); hit('sectick', S('c1', -1.1), -24, dur=3.0, fout=.3); hit('foldjacket', W('c1', 'नई', -.25), -26); hit('papersheet', W('c1', 'राघव', -.05), -26)
hit('foldjacket', W('e1', 'fold', -.2), -22); [hit('cardflip', W('e1', w, -.10), -27) for w in ('एक', 'Exchange', 'bill')]; [hit('tick', W('t2', w, -.05), -28) for w in ('ठंडे', 'Exchange', 'Bill', 'कोई')]; hit('stamp', S('e2', -.35), -27); [hit('cardflip', W('e3', w, -.10), -27) for w in ('Tag', 'Stains', 'पहनने', 'हर')]
hit('hangerrail', W('b5', 'राघव', -.2), -27); hit('tick', W('p1', 'fifteen', -.1), -28); hit('tick', W('p1', 'time', -.1), -28); hit('snip', E('g5', 1.05), -16)
tune('somebodysletter', .15, S('g2', -.9), -25, 0, fin=.25, fout=.9)
tune('fifteenseconds', S('e1', -.6), S('p1', -.8) if False else S('b5', -1.0), -26, 0, fin=.6, fout=.9); tune('fifteenseconds', S('p1', -.7), S('t3', -1.2), -27, 20, fin=.5, fout=.8); tune('thistime', S('b5', -.6), S('p1', -.8), -27, 0, fin=.7, fout=.8); last('thistime', S('t3', -1.1), -25, 44.0, fin=.7)
LEVELS = (('opening', S('a1'), E('a2')), ('letter', S('s1'), E('b1')), ('tag', S('b2'), E('b3')), ('in time', S('g0'), E('g0')), ('not told', S('g3'), E('t1')), ('15 s', S('c1'), E('c1')), ('4 things', S('e1'), E('t2')), ('law', S('e2'), E('e3')), ('old jacket', S('b5'), E('s3')), ('this time', S('t3'), E('g5')), ('end', E('g5'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
