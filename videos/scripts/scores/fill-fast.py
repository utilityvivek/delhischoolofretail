#!/usr/bin/env python3
"""Sound for "Fill Fast at Peak": a full trolley left behind, a tower of cartons and a child at the corner. Silence after the brake. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('fill-fast', 2.8, shared=('date-first', 'cold-stays-cold', 'fresh-display', 'clean-hands', 'weigh-right', 'off-the-shelf', 'fill-fast', 'food-complaint', 'keep-people', 'three-numbers', 'tempers-rise', 'fair-roster', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -48)
hit('trolleyroll', .5, -31, 2.2, fin=.4, fout=.6); hit('steps', W('a1', 'और', .1), -30, 2.0, fout=.6); hit('put', W('a2', 'नमक', -.05), -28); hit('keybeep', W('b1', 'check', -.1), -30)
marks(('b1', 'दो'), ('c1', 'Milk'), ('c1', 'Bread'), ('c1', 'Eggs'), ('c1', 'आटा'), ('c1', 'नमक'), ('c1', 'चीनी'), ('c1', 'चाय'), ('c2', 'बीस'), ('c3', 'extra'), ('c3', 'back'), ('c3', 'वहीं'), ('e1', 'धीरे'), ('e1', 'मोड़'), ('e1', 'Customer'), ('g1', 'घंटे'), ('g1', 'round'))
hit('fillpack', S('c1', .4), -30); hit('carton', W('d1', 'गलती', -.4), -28, .9); hit('trolleyroll', S('d2', -.2), -25, 3.0, fin=.4, fout=.3); hit('trolleyroll', S('d3', -.4), -24, 1.9, fin=.2, fout=.05); hit('brake', E('d3', .05), -19); hit('trolleyroll', W('e2', 'काम', -.1), -31, 1.8, fin=.3, fout=.5); hit('fillpack', W('e3', 'shelf', -.2), -29); hit('chime', E('q2', .1), -31, 1.2)
tune('sixpm', .15, E('q1', .3), -26, fin=.4, fout=1.0); tune('toptwenty', S('b1', -.4), E('c3', .5), -28, fin=.8, fout=1.0); tune('sixpm', S('d1', -.4), E('d3', .05), -26, 18., fin=.5, fout=.06); m.finale('fullshelf', S('e1', -.4))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('Sneha', S('q1'), E('q1')), ('stock room', S('b1'), E('n1')), ('top 20', S('c1'), E('c3')), ('tower', S('d1'), E('d3')), ('brake', E('d3'), S('k1')), ('rules', S('e1'), E('e2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
