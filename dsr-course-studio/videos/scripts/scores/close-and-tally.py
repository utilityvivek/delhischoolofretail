#!/usr/bin/env python3
"""Sound for "Close and Tally": 26 perfect days, one question, three reports, four rules, and the most honest closing of the month.
Music and effects: ElevenLabs. No music from Harpreet's question until Ritu has answered."""
from mixkit import Mix
m = Mix('close-and-tally', 3.2, shared=('returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', 2.2, S('b1', -.8), -50); bed('night', S('b1', -.8), S('d1', -.8), -49); bed('store', S('d1', -.8), S('e1', -.8), -52); bed('night', S('e1', -.8), S('f1', -.6), -50); bed('store', S('f1', -.6), m.total - 3., -50); hit('whoosh', .1, -27); hit('whoosh', 2.25, -28)
# ---- 26 days, and the first evening
[hit('marker', W('a1', 'छब्बीस', .65 * i), -26, .4) for i in range(4)]; hit('drawer', S('a2', -.3), -25); hit('lightsoff', S('b1', -.75), -27, 1.6); hit('error', W('b1', 'दो', -.1), -27); hit('zip', W('b2', 'उसने', -.2), -23, .9); hit('notes', W('b2', 'दो', -.1), -26, .8); hit('put', W('b2', 'ड्रॉअर', .4), -25)
hit('fold', W('b3', 'डेढ़', -.05), -26, .5); hit('fold', W('b3', 'तीन', -.05), -26, .5); hit('zip', W('b3', 'हर', .1), -26, .8); hit('tiffin', W('b4', 'बंद', -.05), -20)
# ---- the reports
hit('papers', W('c1', 'पूरे', -.1), -25, 1.0); hit('marker', W('c2', 'match', -.1), -26, .4); hit('marker', W('c2', 'match', -.1, 2), -26, .4); hit('error', W('c2', 'तीन', -.05), -24); hit('tap', W('c3', 'cash', -.05), -21); hit('error', W('c3', 'cash', .1), -26); hit('tiffin', S('c4', -.4), -28)
# ---- four rules
hit('riffle', W('d1', 'पहले', .1), -26, 1.5); hit('pen', W('d1', 'count', .0), -26, .6); hit('tap', W('d1', 'expected', .0), -24); [hit('marker', W('d2', w, -.05), -26, .35) for w in ('कैश', 'UPI', 'card')]; hit('tap', W('d2', 'mode', .0), -22); hit('chime', W('d2', 'mode', .1), -29, 1.0)
hit('pen', W('d3', 'difference', -.05), -25, .7); hit('pen', W('d3', 'supervisor', .3), -26, .7); hit('zip', S('d4', .2), -27, .8)
# ---- honest
hit('fold', W('e1', 'रितु', .0), -26, .7); hit('error', W('e2', 'सौ', -.05), -29); hit('pen', W('r3', 'मैंने', .2), -27, .7); hit('stamp', E('h3', .35), -23, .5); hit('chime', E('h3', .45), -27, 1.2)
# ---- music
tune('perfect', .15, S('h1', -.7), -24, fin=.3, fout=.9); tune('perfect', S('c1', -.6), E('r2', .4), -26, 33., fin=.6, fout=.9)
tune('finale', S('c4', -.6), E('h2', .5), -27, fin=.8, fout=.8); tune('fourrules', S('d1', -.7), E('d4', .5), -27, fin=.4, fout=.9); tune('finale', S('e1', -.8), m.total - .05, -23, 54. - (m.total - S('e1')) - .85, fin=.6, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('her money', S('b1'), E('b4')), ('silence', S('h1'), E('r1')), ('reports', S('c1'), E('c2')), ('never lost', S('c4'), E('h2')), ('rules', S('d1'), E('d4')), ('honest', S('e1'), E('h3')), ('finale', S('f2'), E('f3')), ('end', E('f3', .5), m.total - 1)): print(f'{n:14}{m.level(a, b):7}')
