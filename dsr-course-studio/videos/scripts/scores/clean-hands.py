#!/usr/bin/env python3
"""Sound for "Clean Hands, Clean Store": one green hand and twenty-six places. No music while Kiran speaks. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('clean-hands', 2.8, shared=('date-first', 'cold-stays-cold', 'fresh-display', 'clean-hands', 'weigh-right', 'off-the-shelf', 'fill-fast', 'food-complaint', 'keep-people', 'three-numbers', 'tempers-rise', 'fair-roster', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -51)
hit('splat', W('a1', 'green', .2), -26); hit('steps', S('a2', .2), -32, 1.8, fout=.4); hit('error', W('a3', 'छब्बीस'), -30, .5); [hit('splat', W('b1', w, .05), -23) for w in ('Door', 'Trolley', 'Billing', 'सेब', 'Bread')]; hit('splat', W('b2', 'juice'), -21)
hit('washing', S('c1', -.4), -31, 3.0, fin=.3, fout=.5); hit('washing', S('c2', -.4), -30, 3.9, fin=.3, fout=.6); hit('washing', W('g1', 'बीस', -.2), -30, 2.6, fin=.3, fout=.6)
marks(('c1', 'काम'), ('c1', 'Toilet'), ('c1', 'Raw'), ('c1', 'खाँसने'), ('c2', 'साफ़'), ('d1', 'सबसे'), ('d2', 'Droppings'), ('d2', 'कटे'), ('d2', 'दीवार'), ('e3', 'Supervisor'), ('e3', 'food'), ('e3', 'waterproof')); hit('door', S('e1', -.5), -30, 1.2); hit('steps', S('e1', .3), -32, 1.5, fout=.4); hit('chime', E('w3', .1), -32, 1.2); hit('splat', W('g2', 'colour', .3), -26)
tune('greenprints', .15, E('b2', .5), -26, fin=.4, fout=.9); tune('twentyseconds', S('c1', -.4), E('d2', .6), -28, fin=1.0, fout=1.2); m.finale('gohome', S('e2', -.4))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('prints', S('b1'), E('b2')), ('his line', S('w1'), E('w1')), ('when, how', S('c1'), E('c2')), ('apart', S('d1'), E('d2')), ('Kiran', S('e1'), E('i1')), ('go home', S('e2'), E('e3')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
