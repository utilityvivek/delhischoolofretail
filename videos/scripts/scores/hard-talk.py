#!/usr/bin/env python3
"""Sound for "The Talk You Are Avoiding": a rehearsal in front of a mirror, twenty calm seconds in a stock room, a long silence, and a telephone at six o'clock.
Music and effects: ElevenLabs. No music from Neha's silence until the narrator explains what Rohit was afraid of."""
from mixkit import Mix
m = Mix('hard-talk', 2.8, shared=('coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, S('d3', -.9), -52); bed('night', S('d3', -.9), S('f2', -.9), -50); bed('store', S('f2', -.9), m.total - 3., -52)
hit('curtain', .25, -25); hit('hangers', S('b1', -.5), -29, 1.2); hit('ping', W('b1', 'phone', .1), -28, .8); hit('tick', W('b1', 'चार', -.3), -31, 2.6, fin=.2, fout=.4); hit('steps', S('b2', .3), -29, 2.0, fout=.4); hit('curtain', S('c1', -.6), -26); hit('curtain', E('c2', .05), -22)
[hit('marker', W('d1', w, -.05), -25, .5) for w in ('क्या', 'उसका', 'आप', 'कब')]; [hit('error', S('d2', .2 + .75 * i), -30, .5) for i in range(2)]
hit('door', S('d3', -.6), -28, 1.2); hit('lockerdoor', W('n5', 'locker', .15), -23); hit('tick', S('r1', -2.0), -35, 2.2, fin=.4, fout=.3)
[hit('pen', W('f1', w, -.05), -25, .6) for w in ('Date', 'बात', 'decide')]; hit('landline', W('f2', 'phone', -.15), -23, 2.2, fout=.2); hit('handset', E('f2', .75), -24); hit('chime', E('r2', .1), -31, 1.2)
hit('pen', W('g1', 'लिखिए', -.3), -26, .8); hit('curtain', W('g1', 'अपने', -.2), -29); hit('steps', W('g2', 'उसी', -.1), -30, 1.4, fout=.4)
tune('mirror', .15, E('b3', .5), -26, fin=.3, fout=1.0); tune('mirror', S('c1', -.7), E('c2', .0), -27, 32., fin=.6, fout=.25); tune('fourlines', S('h2', -.3), E('n5', .5), -28, fin=.9, fout=1.0)
tune('notalone', S('e2', -.4), S('f2', -.8), -27, .5, fin=1.4, fout=1.0); tune('notalone', S('r2', -.1), m.total - .05, -24, 51.0 - (m.total - S('r2')) - .85, fin=.9, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('the phone', S('b1'), E('b3')), ('mirror', S('c1'), E('c2')), ('four lines', S('d1'), E('d2')), ('the talk', S('n3'), E('n5')), ('silence', E('e1', .2), S('r1')), ('Papa', S('r1'), E('r1')), ('six o clock', S('f2'), S('r2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
