#!/usr/bin/env python3
"""Sound for "If You See It": four people wait for somebody else, an empty carton helps, and two weeks later four small excuses arrive.
Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('if-you-see', 2.8, shared=('keep-people', 'three-numbers', 'tempers-rise', 'hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, m.total - 3., -50)
hit('tick', S('b1', .2), -33, 2.4, fin=.3, fout=.4); hit('steps', W('b1', 'step', -.1), -29, 1.0, fout=.3); hit('boxset', S('k1', -.5), -23); hit('steps', S('b4', .4), -29, 1.6, fout=.4)
[hit('marker', W(l, w, -.05), -26, .45) for l, w in (('c1', 'Interrupt'), ('c2', 'साथ'), ('c3', 'पूछिए'), ('d2', 'Story'), ('d3', 'Security'), ('d3', 'supervisor'), ('d3', 'सौ'), ('e3', 'price'), ('e3', 'time'), ('e3', 'stock'), ('g1', 'दो'), ('g1', 'practice'))]
hit('cupdown', E('s2', .5), -28); hit('steps', W('e2', 'चारों', -.2), -26, 2.0, fout=.4); hit('boxset', W('e3', 'निखिल', -.05), -24); hit('chime', E('e4', .1), -31, 1.2)
tune('someoneelse', .15, S('k1', -.3), -26, fin=.4, fout=.6); tune('stay', S('c1', -.4), S('d3', .4), -29, fin=1.0, fout=1.2)
tune('fourexcuses', W('e2', 'चारों', -.3), m.total - .05, -25, 54.5 - (m.total - W('e2', 'चारों')) - .85, fin=1.0, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('b3')), ('carton', S('k1'), E('b4')), ('stay', S('c1'), E('s2')), ('story', S('d1'), E('d3')), ('two weeks', S('e1'), E('e2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
