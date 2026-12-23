#!/usr/bin/env python3
"""Sound for "What Respect Looks Like on the Floor": a group that laughs, five papers that agree, and one real laugh. No music between Rohit's own chit and Simran's answer.
Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('respect-floor', 2.8, shared=('keep-people', 'three-numbers', 'tempers-rise', 'hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, m.total - 3., -50)
hit('ping', .25, -27, .8); hit('laugh', W('a1', 'सब', .0), -27, 2.0, fout=.4); hit('leave', W('a2', 'group', .05), -23); hit('laugh', E('r1', -.05), -28, 1.8, fout=.4); hit('ping', W('b3', 'और', -.1), -27, .8)
hit('chit', S('c1', .8), -25); [hit('chit', W('c3', w, -.10), -23, .7) for w in ('पहली', 'दूसरी', 'तीसरी', 'चौथी', 'पाँचवीं')]; hit('chit', W('c4', 'कुछ', -.45), -23, .8)
[hit('marker', W(l, w, -.05), -26, .45) for l, w in (('d1', 'आपका'), ('d1', 'सामने'), ('d2', 'Jokes'), ('d3', 'Touch'), ('d4', 'Comments'), ('d5', 'WhatsApp'))]
hit('steps', S('e1', -.3), -29, 1.6, fout=.4); hit('chime', E('e2', .05), -31, 1.2); hit('pen', W('g1', 'rule', -.1), -25, .8)
tune('group', .15, E('b4', .8), -25, fin=.4, fout=1.0); tune('chits', S('c1', -.6), S('c4', -.2), -27, fin=.8, fout=1.2)
tune('reallaugh', S('d1', -.4), E('d5', .7), -28, fin=1.4, fout=1.0); tune('reallaugh', S('e1', -.5), m.total - .05, -26, 55.5 - (m.total - S('e1')) - .85, fin=1.2, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('funny', S('b1'), E('b4')), ('chits', S('c1'), E('c3')), ('his chit', S('c4'), E('s1')), ('rules', S('d1'), E('d5')), ('sorry', S('e1'), E('e2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
