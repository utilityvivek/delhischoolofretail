#!/usr/bin/env python3
"""Sound for "Coach in Two Minutes": a busy electronics store, a silence after one sentence, five steps, and a video call that is finally clear.
Music and effects: ElevenLabs. No music from Neha's remark until the day is over, nor under "Maine poocha hi nahi"."""
from mixkit import Mix
m = Mix('coach-two-minutes', 2.8, shared=('fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, S('e2', -.9), -50); bed('crowd', S('b1', -.8), S('b3', -.4), -44, .8, .8); bed('night', S('e2', -.9), S('e3', -.8), -48); bed('store', S('e3', -.8), m.total - 3., -51)
hit('chime', E('a1', .05), -28, 1.0); hit('error', W('a2', 'salesperson', .1), -29); hit('headset', W('b1', 'headphones', .1), -24); [hit('tap', W('r1', w, -.02), -29) for w in ('Noise', 'Fast', 'तीन')]; hit('scan', W('b2', 'sale', .3), -27); hit('paid', E('n1', .1), -31, 1.0)
hit('tick', S('b4', -.6), -32, 3.0, fin=.3, fout=.5)
[hit('marker', W(l, w, -.05), -25, .5) for l, w in (('d1', 'Watch'), ('d2', 'Ask'), ('d4', 'Show'), ('d5', 'try'), ('e3', 'Check'))]; hit('pen', W('d1', 'note', -.05), -25, .7); hit('fold', W('n4', 'headphones', .0), -29, .5); hit('doorbell', S('r3', -.8), -28); hit('headset', S('e1', .6), -25)
hit('videocall', S('e2', -.75), -26, 2.4, fout=.5); hit('chuckle', E('e2', .3), -30, 1.2); hit('chime', W('n5', 'साफ़', .0), -31, 1.2)
[hit('marker', W('f1', w, .0), -27, .4) for w in ('Correction', 'Praise', 'एक')]; hit('timer', W('g1', 'minute', .2), -29); hit('headset', S('g2', -.4), -27)
# ---- music
tune('lostseller', .15, E('b3', .1), -26, fin=.3, fout=.5); tune('lostseller', S('c1', -.6), S('c2', -.7), -28, 34., fin=.8, fout=.6); tune('fivesteps', S('c2', -.7), E('n3', .1), -26, fin=.6, fout=.7); tune('fivesteps', S('d3', -.4), E('d5', .5), -27, 26., fin=.8, fout=.9)
tune('clearvoice', S('h1', -.4), S('e3', -.5), -25, .5, fin=1.0, fout=1.2); tune('fivesteps', S('e3', -.6), S('n5', -.4), -28, 40., fin=.6, fout=.6); tune('clearvoice', S('n5', -.6), m.total - .05, -24, 50.4 - (m.total - S('n5')) - .85, fin=.8, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('selling', S('b1'), E('n1')), ('remark', S('n2'), E('b4')), ('steps', S('d1'), E('d2')), ('he sees it', S('r2'), E('r2')), ('Sharma ji', S('h1'), E('h1')), ('the call', E('e2', .2), S('e3', -.9)), ('finale', S('g2'), m.total - 1)): print(f'{n:14}', m.level(a, b))
