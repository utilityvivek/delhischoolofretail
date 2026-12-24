#!/usr/bin/env python3
"""Sound for "Private Means Private": four hooks where there were three.
Music and effects: ElevenLabs. The black dot, "Aapne use touch kiya?" and the last "Ji, ma'am" are said without music."""
from mixkit import Mix
E0 = ("fabric-in-your-hand", "fit-and-size", "fitting-room-is-the-sale", "private-means-private", "complete-the-look", "alterations-and-promises", "handover-at-billing", "emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "loyalty-programme", "fashion-second-item", "suggest-the-right-product")
m = Mix("private-means-private", 5.4, shared=tuple(x for x in E0 if x != "private-means-private")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .2, S('b2', -.4), -50); bed('fashionstore', S('b3', -.7), m.total - .5, -47, fin=.5)
hit('hangerrail', S('a1', -.2), -26); hit('heartstop', W('a2', 'four', -.30), -19); hit('papersheet', S('b1', -.75), -26); hit('heartstop', W('b2', 'black', -.05), -18); hit('queue', S('b3', -.5), -34)
hit('drop', W('b4', 'फेंक', .12), -22); hit('curtainopen', S('i1', -.5), -24); hit('roomlock', S('i1', -.15), -23)
for w, d in (('Room', -.1), ('उस', -.05), ('manager', -.25)): hit('cardflip', W('e1', w, d), -26)
hit('phonering' if False else 'dialkeys', W('e1', 'call', .1), -30); hit('stamp', W('e2', 'Section', -.1), -25); hit('tick', W('e2', 'पहली', -.1), -26)
for w in ('Curtain', 'Extra', 'दीवार', 'कोई'): hit('cardflip', W('e3', w, -.10), -27)
hit('messagein', S('e4b', -.2), -29); hit('pocketphone', W('e4b', 'customer', .3), -24); hit('knock2', W('e5', 'knock', .0), -17); hit('tick', W('g1', 'पूरा', -.1), -28); hit('tick', W('g1', 'hooks', -.1), -28)
tune('onemorehook', .15, W('b2', 'बीच', -.3), -24.5, 0, fin=.25, fout=.35); tune('onemorehook', S('b4', -.4), S('i1', -.6), -27, 18, fin=.6, fout=.6)
tune('closetheroom', S('e1', -.6), S('p1', -.5), -26.5, 0, fin=.6, fout=.5); tune('closetheroom', S('e2', -.4), S('h1', -1.2), -26.5, 24, fin=.7, fout=1.0); last('neverknows', S('h1', -.7), -25.5, 32.0, fin=.8)
LEVELS = (('opening', S('a1'), E('a2')), ('sheet', S('b1'), E('b1')), ('dot', W('b2', 'black'), E('b2')), ('queue', S('b3'), E('s1')), ('thought', S('b4'), E('b5')), ('closed', S('i1'), E('i2')), ('3 things', S('e1'), E('e1')), ('touch', S('p1'), E('p2')), ('law', S('e2'), E('e2')), ('checks', S('e3'), E('g1')), ('never knows', S('h1'), E('s3')), ('end', E('i4'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
