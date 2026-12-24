#!/usr/bin/env python3
"""Sound for "Large Purchases": a milk can with three lakh rupees.
Music and effects: ElevenLabs. "Mera paisa galat hai?" and the answer have no music. His name on the cheque: only the pen."""
from mixkit import Mix
m = Mix("large-purchases", 5.4, shared=("gold-in-plain-words", "show-the-hallmark", "silver-diamonds-stones", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .1, S('b1', -.7), -47, fin=.2, fout=.4); bed('parkday', S('b1', -.7), W('b1', 'बेटी', -.3), -44, fin=.3, fout=.4); bed('fashionstore', W('b1', 'बेटी', -.3), m.total - .5, -47, fin=.4)
hit('milkcan', S('a1', -.30), -19); hit('canlid', S('a2', -.35), -20); hit('notebundles', W('a2', 'three', -.15), -22); hit('cowbell', S('b1', -.30), -26); hit('necklaceput', W('k1', 'हार', -.1), -26); hit('heartstop', W('d1', 'cash', .05), -22)
[hit('papersheet', W('d2', 'एक', d, n=i), -25) for i, d in ((1, -.25), (2, -.12))]; hit('heartstop', S('h1', -.55), -20); hit('stamp', W('h2', 'rule', -.10), -24)
hit('papersheet', S('b3', -.55), -26); [hit('tick', W('b3', w, -.25), -25) for w in ('दिन', 'purchase', 'occasion')]; hit('cardflip', S('b4', -.30), -26); hit('stamp', W('b4', 'penalty', -.10), -24)
hit('papersheet', S('e1', -.55), -26); hit('tick', W('d3', 'कम', -.12), -25); hit('stamp', W('d3', 'Two', -.10), -26); [hit('cardflip', W('d3', w, d), -26) for w, d in (('आप', -.2), ('card', -.12), ('account', -.12))]; hit('papersheet', S('e2', -.40), -27); [hit('tick', W('e2', w, -.12), -26) for w in ('PAN', 'manager')]; [hit('cardflip', W('e3', w, d), -26) for w, d in (('जब', -.2), ('PAN', -.12), ('split', -.35))]
hit('papersheet', S('g1', -.55), -26); [hit('tick', W('g1', w, -.10), -26) for w in ('practice', 'Question', 'cash')]; hit('chime', S('j1', -.85), -28); hit('slowsign', W('j2', 'लिखा', -.10), -22)
tune('doodhkacan', .15, W('d2', 'एक', -.4), -25, 0, fin=.25, fout=.9)
tune('rulecash', S('b3', -.7), S('k3', -1.5), -27, 0, fin=.6, fout=.9); tune('rulecash', S('e1', -.9), S('j1', -1.3), -27, 16, fin=.6, fout=.9)
last('meranaam', S('j1', -.9), -24, 36.0, fin=.7)
LEVELS = (('opening', S('a1'), E('a2')), ('dairy', S('b1'), E('k2')), ('2 bills', S('d2'), E('h2')), ('rule', S('b3'), E('b4')), ('my money', S('k3'), E('h3')), ('answer', S('e1'), E('d3')), ('PAN', S('e2'), E('e3')), ('practice', S('g1'), E('g1')), ('cheque', S('j1'), E('j2')), ('my name', S('k4'), E('k4')), ('end', E('k4'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
