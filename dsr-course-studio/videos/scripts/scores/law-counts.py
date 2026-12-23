#!/usr/bin/env python3
"""Sound for "What the Law Counts as Harassment": eight cards, three boxes, and the eighth card walks in through the door. Almost no music while Sneha speaks.
Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('law-counts', 2.8, shared=('keep-people', 'three-numbers', 'tempers-rise', 'hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, m.total - 3., -51)
[hit('cardput', W('a2', w, d), -24) for w, d in (('सात', .2), ('सही', -.1), ('box', .2))]; hit('door', W('a2', 'अगले', .1), -27, 1.2)
[hit('stamp', W(l, w, -.05, *n), -25, .45) for l, w, n in (('b1', 'ठीक', ()), ('b2', 'ठीक', ()), ('c1', 'Serious', ()), ('c2', 'Serious', ()), ('c3', 'Serious', ()), ('c3', 'भी', ()))]; hit('cardput', S('c0', .1), -25)
hit('msgnight', W('d1', 'personal', -.1), -23); hit('msgnight', W('d1', 'messages', .2), -24); hit('door', S('e1', -.4), -26, 1.2); hit('steps', S('e1', .5), -28, 1.8, fout=.4); hit('msgnight', W('s2', 'फिर', -.05), -25)
hit('cardput', W('e2', 'serious', -.05), -20); [hit('marker', W(l, w, -.05), -26, .45) for l, w in (('f2', 'unwelcome'), ('g1', 'ठीक'), ('g1', 'serious'))]
tune('eightcards', .15, E('c3', .5), -28, fin=.3, fout=1.2); tune('eightcards', S('d1', -.4), E('d2', .6), -29, 12.0, fin=1.2, fout=1.2); tune('walksin', S('e1', -.3), E('e2', .6), -31, fin=1.0, fout=1.2)
tune('everywoman', S('f1', -.6), S('g1', -.8), -28, fin=1.2, fout=1.0); tune('everywoman', S('g1', -.9), m.total - .05, -24, 59.0 - (m.total - S('g1')) - .85, fin=1.0, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('cards', S('b1'), E('c3')), ('card eight', S('d1'), E('d2')), ('Sneha', S('e1'), E('s2')), ('law', S('f1'), E('f4')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
