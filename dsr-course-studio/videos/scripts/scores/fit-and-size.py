#!/usr/bin/env python3
"""Sound for "Fit and Size Without Embarrassment": the size label she always cuts out.
Music and effects: ElevenLabs. When Rohit has shouted the size, the store is silent: only the lamps hum. "Galti, mere size ki hai" has no music."""
from mixkit import Mix
E0 = ("fabric-in-your-hand", "emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "read-the-labels", "ask-before-you-explain", "the-right-accessory", "one-step-routine", "loyalty-programme", "fashion-second-item", "suggest-the-right-product")
m = Mix("fit-and-size", 5.4, shared=E0); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .2, E('r1', .1), -44, fout=.12); bed('fashionstore', S('b3b', -.6), S('k3', -.5), -50, fin=.8, fout=.6); bed('fashionstore', S('i2', -.8), m.total - .5, -47, fin=.8)
hit('snip', W('a1', 'काट', .0), -19); hit('tag', S('a2', -.35), -27); hit('curtainopen', S('b1', -.75), -28); hit('snip', W('c1', 'काट', .0), -23)
hit('tapemeasure', W('e1', 'tape', -.1), -23); [hit('tick', W('e2', w, -.15), -27) for w in ('Chest', 'hip', 'Waist')]; hit('tapemeasure', W('e3', 'inner', -.2), -25); hit('pen', W('b4', 'लिख', .1), -22); [hit('hangerrail', W('b4', 'फिर', d), -26) for d in (.0,)]
for d in (-.15, .55, 1.15): hit('tick', S('k4', d), -26)
for w in ('अलग', 'दूसरे'): hit('cardflip', W('e4', w, -.15), -27)
hit('cardflip', S('e4', -.6), -28); hit('tick', W('g1', 'measurement', .1), -28); hit('tick', W('g1', 'three', -.1), -28); hit('scissorsput', S('h1', -.35), -22); hit('foldjacket' if False else 'fold', E('k5', 2.2), -28)
tune('helpingloud', .15, E('r1', .05), -24.5, 0, fin=.25, fout=.10)
tune('measuretwice', S('i2', -.5), S('h1', -1.2), -26, 0, fin=.7, fout=1.0); last('labelstays', S('h1', -.6), -25, 38.0, fin=.8)
LEVELS = (('opening', S('a1'), E('a2')), ('XL', S('r1'), E('r1')), ('silence', S('b3', -1.5), S('b3')), ('my size', S('k3'), E('k3')), ('c1', S('c1'), E('c1')), ('tape', S('e1'), E('e3')), ('3 kurte', S('i3'), E('i4')), ('charts', S('e4'), E('r2')), ('billing', S('h1'), E('k5')), ('end', E('k5'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
