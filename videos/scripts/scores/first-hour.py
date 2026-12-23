#!/usr/bin/env python3
"""Sound for "The First Hour": three good deeds that are wrong, one hour back, and the same hour done right. Silence after Kiran's line.
Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('first-hour', 2.8, shared=('keep-people', 'three-numbers', 'tempers-rise', 'hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, m.total - 3., -51)
hit('tick', .2, -29, 3.0, fin=.1, fout=.5); hit('door', S('i1', -.6), -28, 1.2); hit('door', S('b2', .6), -27, 1.2); [hit('marker', W(l, w, -.05), -26, .45) for l, w in (('b4', 'नई'), ('d1', 'सिर्फ़'), ('d2', 'पूछिए'), ('d3', 'Investigate'), ('d3', 'Judge'), ('d3', 'settle'), ('d4', 'revenge'), ('d5', 'उसी'), ('d5', 'नब्बे'))]
hit('tick', S('c1', .1), -30, 2.4, fin=.2, fout=.4); [hit('error', E('i2', d), -28, .5) for d in (.25, .75, 1.25)]; hit('clockback', W('d0', 'वापस', -.3), -20, 2.3, fout=.2); hit('cupdown', S('e1', .2), -28); hit('steps', W('e1', 'Shift', -.1), -30, 1.4, fout=.4); hit('chime', E('i3', .1), -31, 1.2)
tune('threewrong', .15, S('c1', -.3), -28, fin=.4, fout=1.0); tune('again510', S('d1', -.4), E('d5', .7), -28, fin=1.0, fout=1.2)
tune('trusthour', S('e1', -.6), m.total - .05, -23, 43.5 - (m.total - S('e1')) - .85, fin=1.4, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('good deeds', S('b1'), E('b4')), ('her line', S('c1'), E('i2')), ('clock', S('d0'), E('d0')), ('steps', S('d1'), E('d5')), ('ten past six', S('e1'), E('e2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
