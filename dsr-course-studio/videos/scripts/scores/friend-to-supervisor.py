#!/usr/bin/env python3
"""Sound for "From Friend to Supervisor": laughter that stops, a page for every day, two cups at five o'clock, and nothing at all under what Priya says.
Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('friend-to-supervisor', 2.8, shared=('close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, S('c1', -.8), -51); bed('night', S('c1', -.9), S('d1', -.8), -50); bed('store', S('d1', -.8), S('f1', -.6), -51); bed('night', S('f1', -.6), S('f2', -.7), -52); bed('store', S('f2', -.7), m.total - 3., -50)
# ---- they laugh, she comes in
hit('laugh', .45, -23, fout=.3); hit('laugh', 2.35, -24, pan=-.25, fout=.3); hit('laugh', S('a1', 1.05), -30, 1.5, pan=.3, fout=.4); hit('door', W('a1', 'अंदर', -.35), -25, 1.2); hit('cupdown', W('a1', 'चुप', .55), -24); hit('stamp', W('a3', 'supervisor', -.05), -27, .5)
# ---- three days and a fourth
hit('chaipour', W('b1', 'रोज़', .1), -25); hit('papers', S('b2', -.4), -27, .9); hit('fold', W('b2', 'काम', .35), -23, .7); hit('papers', S('b3', -.35), -26, .9); hit('papers', W('b3', 'तीसरे', -.1), -26, .9); hit('papers', S('b4', -.55), -25, .9); hit('pen', W('n1', 'लिखा', -.05), -23, .7); hit('error', W('n1', 'लिखा', .3), -30)
# ---- five o'clock
hit('chaipour', S('c1', -.55), -23); hit('cupdown', W('c1', 'दो', .5), -23); hit('cupdown', W('c1', 'बनाई', .1), -24); hit('lockerdoor', S('c2', -.40), -25)
# ---- three things to stop
hit('stamp', S('d1', -.4), -28, .5); hit('papers', S('d2', -.4), -27, .9); hit('error', W('d2', 'बदलना', .3), -29); hit('fold', W('d3', 'Team', .35), -24, .7); hit('error', W('d3', 'रहना', .3), -29); hit('laugh', S('d4', -.4), -29, 2.0, fout=.4); hit('error', W('d4', 'होना', .3), -29)
# ---- five lines, a private talk, two cups
[hit('marker', W(l, w, .0), -27, .4) for l, w in (('m1', 'Thank'), ('m2', 'responsibility'), ('m3', 'same'), ('m4', 'सबसे'), ('m5', 'private'))]; hit('pen', W('m3', 'मेरे', .05), -26, .5)
hit('papers', S('f2', -.65), -27, .9); hit('cupdown', W('f2', 'दो', .35), -24); [hit('pen', W('g1', w, -.05), -26, .5) for w in ('Thank', 'responsibility', 'same', 'help', 'feedback')]; hit('cupdown', W('g2', 'friend', .3), -25)
# ---- music
tune('distance', S('a2', -.3), E('k1', .15), -25, fin=1.2, fout=.5); tune('distance', S('c1', -.6), E('c2', .8), -26, 38.4, fin=.8, fout=1.4)
tune('together', S('h1', -.7), E('h1', .8), -24, fin=.8, fout=1.0); tune('newrole', S('d1', -.7), E('d4', .7), -27, fin=.5, fout=1.0); tune('together', S('e1', -.8), E('m5', 1.2), -26, 9., fin=.9, fout=1.3); tune('together', S('f2', -.8), m.total - .05, -23, 54.4 - (m.total - S('f2')) - .85, fin=.8, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1', -1.4), E('a1')), ('two friends', S('b1'), E('b4')), ('silence', E('k1', .3), S('c1', -1.0)), ('cups', S('c1'), E('c2')), ('Priya', S('p1'), E('p2')), ('three things', S('d1'), E('d4')), ('five lines', S('m1'), E('m5')), ('private', S('n2'), E('p3')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
