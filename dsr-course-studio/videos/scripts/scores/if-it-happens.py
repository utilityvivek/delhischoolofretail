#!/usr/bin/env python3
"""Sound for "What to Do If It Happens to You": five lines written in fear, day eighty-eight, and a sixth line. No music while Sunita says the most important sentence.
Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('if-it-happens', 2.8, shared=('keep-people', 'three-numbers', 'tempers-rise', 'hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('night', .3, S('c3', -.8), -47); bed('store', S('c3', -.8), S('e2', -.9), -52); bed('night', S('e2', -.9), S('g1', -.8), -48); bed('store', S('g1', -.8), m.total - 3., -52)
hit('notebook', .2, -24); hit('tick', S('b2', .1), -34, 2.2, fin=.3, fout=.4); hit('notebook', S('b3', .3), -26); [hit('pen', W('c1', w, -.05), -25, .6) for w in ('Date', 'Time', 'जगह', 'कहा', 'कौन')]
[hit('marker', W(l, w, -.05), -26, .45) for l, w in (('c2', 'महीना'), ('c2', 'दो'), ('t1', 'आज'), ('d1', 'तीन'), ('d1', 'committee'), ('d3', 'दस'), ('d3', 'district'), ('d4', 'danger'))]
hit('cupdown', S('d2', -.2), -28); hit('door', S('e1', -.5), -28, 1.2); hit('notebook', S('p3', 1.6), -28); hit('pen', W('p4', 'किसी', -.3), -23, 1.0); hit('chime', E('p4', .5), -32, 1.2); [hit('pen', W('g1', w, -.3), -27, .5) for w in ('phone',)]
tune('fivelines', .15, S('t1', -.4), -28, fin=.5, fout=1.0); tune('day88', S('t1', -.1), E('d4', .6), -28, fin=1.0, fout=1.2)
tune('sixthline', S('e2', -.6), m.total - .05, -24, 53.0 - (m.total - S('e2')) - .85, fin=1.6, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('stock room', S('b1'), E('b3')), ('88', S('c3'), E('t1')), ('how', S('d1'), E('d4')), ('Sunita', S('e1'), E('u2')), ('sixth line', S('e2'), E('p4')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
