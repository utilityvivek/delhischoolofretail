#!/usr/bin/env python3
"""Sound for "Keep Your Good People": a letter in a bag, two cups of tea, two questions, and the same letter on day ninety.
Music and effects: ElevenLabs. No music while Simran says what is wrong, and none between the letter and its date."""
from mixkit import Mix
m = Mix('keep-people', 2.8, shared=('three-numbers', 'tempers-rise', 'hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('night', .3, S('n3', -.5), -50); bed('store', S('n3', -.6), m.total - 3., -52)
hit('letter', .2, -23, 1.6, fout=.3); hit('tick', W('b1', 'join', -.2), -33, 2.0, fin=.2, fout=.4); [hit('marker', W('b2', w, -.05), -27, .45) for w in ('पहले', 'दूसरे', 'महीने')]; hit('letter', W('b3', 'एक', -.2), -29, 1.2, fout=.4)
[hit('marker', W('c1', w, -.05), -26, .45) for w in ('late', 'चुप', 'phone')]; hit('door', W('c2', 'वो', -.2), -29, 1.2); hit('cupdown', W('c2', 'break', .2), -27, 1.2, fout=.3)
hit('busnight', W('s2', 'घर', -.2), -26, 4.0, fin=.3, fout=1.0); [hit('pen', W('d1', w, -.05), -26, .5) for w in ('bill', 'लेकर', 'पाँच')]; hit('busnight', S('d2', -.4), -30, 3.0, fin=.3, fout=.8)
[hit('marker', W('d3', w, -.05), -25, .5) for w in ('क्या', 'कितने', 'कब')]; hit('cab', E('d3', .2), -25, 2.0, fin=.1, fout=.5)
hit('letter', E('e1', .3), -25, 1.6, fout=.3); hit('fold', W('s3', 'यह', -.15), -25, .6); hit('stamp', W('s3', 'सैंतालीसवें', -.05), -26, .4); [hit('marker', W('e2', w, -.05), -26, .45) for w in ('store', 'तीन', 'ideas')]; hit('chime', E('e2', .2), -31, 1.2)
[hit('marker', W('g1', w, -.05), -26, .45) for w in ('क्या', 'और')]; hit('letter', S('g2', -.4), -29, 1.4, fout=.4)
tune('letterbag', .15, W('c2', 'वो', -.1), -26, fin=.3, fout=1.2); tune('twocups', W('c2', 'वो', .0), S('s1', -.6), -29, fin=1.0, fout=.9); tune('twocups', S('d1', -.6), S('e1', -.8), -28, 12.0, fin=.9, fout=1.2)
tune('ninety', S('e2', -.6), m.total - .05, -24, 43.2 - (m.total - S('e2')) - .85, fin=1.2, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('b3')), ('signs', S('c1'), E('c2')), ('what is wrong', S('s1'), E('s2')), ('solving', S('d1'), E('d3')), ('day ninety', S('e1'), E('s3')), ('ideas', S('e2'), E('e2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
