#!/usr/bin/env python3
"""Sound for "The Fitting Room Is the Sale": eight went in, seven came out.
Music and effects: ElevenLabs. Before Tara asks her question there is no music at all."""
from mixkit import Mix
E0 = ("fabric-in-your-hand", "fit-and-size", "fitting-room-is-the-sale", "private-means-private", "complete-the-look", "alterations-and-promises", "handover-at-billing", "emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "loyalty-programme", "fashion-second-item", "suggest-the-right-product")
m = Mix("fitting-room-is-the-sale", 6.4, shared=tuple(x for x in E0 if x != "fitting-room-is-the-sale")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .2, m.total - .5, -47)
hit('hangersmany', S('a1', -.1), -22); hit('heartstop', W('a1', 'Seven', -.05), -21); hit('curtainopen', W('b2', 'जब', -.1), -27); hit('hangersmany', W('b2', 'चुपचाप', -.1), -26); hit('curtainopen', S('b3', -.6), -26); hit('pen', W('b3', 'फिर', .1), -25); hit('heartstop', W('b3', 'Seven', -.05), -21)
hit('hangerrail', W('b4', 'Hook', -.05), -28); hit('shawl', S('u1', -.45), -20); hit('shawl', W('b6', 'shawl', -.05), -25)
hit('hangersmany', W('e1', 'count', -.2), -26); hit('countpen', W('e2', 'लिख', -.1), -23); hit('tick', W('e2', 'फिर', .30), -26); [hit('fold', W('e3', 'दूसरा', d), -28) for d in (-.15,)]; hit('softtap', W('e4', 'आपको', -.05), -28); hit('put', W('e5', 'Customer', -.1), -27); hit('fabric', W('e6', 'Hook', .0), -27); hit('fabric', W('e6', 'stool', .0), -28); hit('hangerrail', W('e6', 'floor', .1), -27)
hit('tick', W('g1', 'count', -.1), -28); hit('tick', W('g1', 'कितने', -.1, n=2), -28); hit('papersheet', W('h1', 'count', -.35), -26); hit('tick', W('n1', 'three', -.10), -26); hit('approve' if False else 'tick', W('t4', 'bill', .0), -25); hit('printbill', E('t4', 1.0), -27)
tune('sevenofeight', .15, S('b2', -.4), -24, 0, fin=.25, fout=.6); tune('sevenofeight', S('b3', -.8), S('b4', -.35), -25, 6, fin=.4, fout=.4)
tune('roomready', S('u2', -.3), S('h1', -1.2), -25.5, 14, fin=.8, fout=1.0); last('firstweek', S('h1', -.7), -25, 40.0, fin=.8)
LEVELS = (('opening', S('a1'), E('a2')), ('first week', S('b1'), E('t1')), ('count', S('b2'), E('b3')), ('gone', S('b4'), E('b5')), ('question', S('t2'), E('u1')), ('help', S('u2'), E('c1')), ('method', S('e1'), E('e6')), ('evening', S('h1'), E('t4')), ('end', E('t4'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
