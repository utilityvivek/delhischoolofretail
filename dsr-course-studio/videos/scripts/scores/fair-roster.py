#!/usr/bin/env python3
"""Sound for "Rosters That Are Fair": two steel plates on a quiet Sunday, seven rosters on a table, a fair plan, and the same two plates, both full.
Music and effects: ElevenLabs. No music after what Ritu's mother says."""
from mixkit import Mix
m = Mix('fair-roster', 2.8, shared=('five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('homeday', .3, S('b1', -.8), -44); bed('store', S('b1', -.8), S('c1', -.8), -52); bed('night', S('c1', -.8), S('d1', -.8), -51); bed('store', S('d1', -.8), E('e3', .3), -52); bed('homeday', E('e3', .3), S('g1', -.6), -42, .5, .5); bed('homeday', S('g2', -.7), m.total - 2.5, -43, .5, 1.0)
# ---- two plates
hit('plates', W('a1', 'दो', -.1), -22); hit('error', W('a2', 'ख़ाली', .0), -31); hit('papers', W('a3', 'roster', -.5), -25, .9)
hit('pen', W('b1', 'roster', .0), -26, .7); hit('tap', S('r1', -.1), -30); hit('pen', W('b3', 'नाम', -.05), -23, .7); hit('stamp', W('b3', 'नाम', .3), -28, .4)
hit('door', S('c1', -.4), -28, 1.2); hit('plates', W('m1', 'दोनों', -.35), -23)
[hit('papers', S('c2', .3 + .42 * i), -27, .7) for i in range(6)]; hit('error', W('c3', 'एक', -.05), -26); hit('stamp', W('c3', 'छप्पन', .0), -27, .4)
# ---- four steps
hit('marker', W('d1', 'सबसे', -.05), -25, .5); [hit('marker', W('d2', w, -.05), -26, .4) for w in ('closing', 'weekly', 'पूरी')]; hit('pen', W('d2', 'हर', .3), -26, .7); [hit('stamp', W('d3', w, -.05), -26, .4) for w in ('आठ', 'अड़तालीस', 'double')]; hit('cab', S('d4', -.5), -27, 2.6, fout=.5); [hit('marker', W('d4', w, -.05), -25, .5) for w in ('written', 'safe')]
# ---- whose name is there now
hit('papers', S('e1', -.4), -26, .9); hit('marker', W('e2', 'weekly', -.05), -24, .5); hit('pen', W('e3', 'नेहा', -.05), -23, .7); hit('plates', E('e3', .75), -24); hit('papers', S('g1', -.3), -27, .8); hit('error', W('g1', 'हर', -.05), -30); hit('plates', E('g2', .45), -26)
# ---- music
tune('emptyplate', .15, E('b3', .4), -25, fin=.3, fout=1.0); tune('emptyplate', S('c2', -.5), E('c4', .7), -27, 30., fin=1.0, fout=1.0); tune('fairplan', S('d1', -.8), E('d5', .6), -28, fin=.6, fout=1.0); tune('bothplates', S('e1', -.8), m.total - .05, -25, 45.0 - (m.total - S('e1')) - .85, fin=.8, fout=.9); m.dip(E('e3', .4), S('g1', -.2), -4, .6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('Sunday', S('b1'), E('b3')), ('Maa', S('m1'), E('m1')), ('after', E('m1', .3), S('c2', -.8)), ('rosters', S('c2'), E('c4')), ('steps', S('d1'), E('d5')), ('home', E('e3', .6), S('g1', -.8)), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
