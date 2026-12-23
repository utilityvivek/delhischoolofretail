#!/usr/bin/env python3
"""Sound for "The Five-Minute Huddle": rain all day, a clock that runs away, four quick points, and no music while Nikhil finally speaks.
Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('five-minute-huddle', 2.8, shared=('run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, m.total - 3., -53); bed('rain', .3, S('b1', -.9), -50); bed('rain', S('b1', -.9), W('b1', 'Huddle', -.1), -36, .3, .4); bed('rain', W('b1', 'Huddle', -.2), S('b3', -.4), -50); bed('rain', S('b3', -.4), S('n2', -.4), -35, .2, .4); bed('rain', S('n2', -.4), S('e2', -.6), -51); bed('rain', S('e2', -.6), W('e2', 'हर', -.1), -37, .2, .4); bed('rain', W('e2', 'हर', -.2), E('e4', .3), -51); bed('rain', E('e4', .3), S('f1', -.6), -34, .3, .5); bed('rain', S('f1', -.7), m.total - 3., -53)
# ---- a hand nobody sees
hit('fold', W('a1', 'hand', .1), -29, .5); hit('error', W('a3', 'ग्यारह', -.05), -28)
hit('tick', W('b1', 'Huddle', -.1), -29, 2.6, fin=.1, fout=.3); hit('tick', S('b2', -.4), -27, 4.0, fin=.1, fout=.3); [hit('whoosh', W('b2', w, -.12), -31) for w in ('पाँच', 'दस', 'बाईस')]
# ---- five minutes left, four things
hit('carton', S('c2', -.5), -25, .9); hit('tap', W('c2', 'Store', .3), -25); [hit('marker', W(l, w, -.05), -24, .5) for l, w in (('d1', 'number'), ('d2', 'goal'), ('d3', 'focus'), ('d4', 'नाम'))]; hit('doorbell', W('n5', 'door', .0), -29)
# ---- Nikhil
hit('fold', W('e1', 'बार', .1), -29, .5); hit('put', W('k1', 'umbrellas', .0), -26, .5); hit('carton', W('k1', 'दो', .0), -24, .9); hit('pen', W('n7', 'umbrella', -.05), -25, .6); [hit('put', E('n7', .70 + .3 * i), -24, .4) for i in range(3)]
hit('timer', S('e4', -.25), -25); hit('stamp', W('e4', 'इक्यावन', .0), -24, .5); [hit('umbrella', E('e4', .42 + .22 * i), -26, pan=(-.4, 0, .4)[i]) for i in range(3)]
# ---- yours
[hit('marker', W('f1', w, .0), -26, .4) for w in ('Standing', 'On', 'Every')]; hit('pen', W('g1', 'huddle', .0), -26, .8); hit('tap', W('g1', 'timer', .1), -24); hit('chime', E('g2', .3), -30, 1.2)
# ---- music
tune('rainyday', .15, E('n2', .15), -25, fin=.3, fout=.5); tune('rainyday', S('c1', -.6), S('c2', -.6), -27, 36.5, fin=.6, fout=.6); tune('fourthings', S('c2', -.7), E('n6', .5), -27, fin=.6, fout=1.2)
tune('heard', S('n7', -.7), m.total - .05, -24, 54.6 - (m.total - S('n7')) - .85, fin=.8, fout=.9); m.dip(E('e4', .3), S('f1', -.2), -3, .5)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('long huddle', S('b1'), E('b3')), ('silence', E('n2', .5), S('b4')), ('why', S('c1'), E('c1')), ('four things', S('d1'), E('n6')), ('Nikhil', S('k1'), E('k1')), ('found', S('e2'), E('e3')), ('umbrellas', E('e4', .4), S('f1', -.8)), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
