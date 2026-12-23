#!/usr/bin/env python3
"""Sound for "Upselling Without Pushing": one line, said in the morning and heard again in the evening.
Music and effects: ElevenLabs. The music stops when the tiffin box goes back, and again when Maa repeats the line; nothing plays under her question.
Her melody comes back when he answers, and once more at home."""
from mixkit import Mix
m = Mix('upselling-without-pushing', 3.6, shared=('add-ons-that-help', 'suggest-the-right-product', 'sell-benefits-not-features', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('store', .3, S('c1', -1.7), -50); bed('store', S('c1', -1.7), S('d1', -.65), -52); bed('store', S('e1', -.75), S('g1', -1.1), -50)
hit('whoosh', .1, -28)
# ---- the morning
hit('phonebuzz', W('a2', 'phone', -.5), -30, 1.0); hit('steps', S('b1', -.6), -30, 1.4); hit('boxput', W('b1', 'grandson', -.2), -28)
hit('tag', S('b3', -.2), -27); hit('put', W('b3', 'mixer', .1), -27); hit('boxput', W('b3', 'tiffin', .75), -21)
# ---- the evening
hit('phonebuzz', S('c1', -1.5), -23); hit('boxput', S('c2', -.35), -30)
# ---- his diary, both models
hit('fold', S('d1', -.4), -28, .6); [hit('pen', q, -28, .6) for q in (W('d2', 'दोनों', -.1), W('d3', 'difference', -.1), W('d4', 'ख़ुद', -.1))]
hit('steps', S('e1', -.6), -30, 1.4); hit('put', W('e1', 'दोनों', .0), -26); hit('tag', W('r3', 'छोटी', -.05), -26); hit('tag', W('r4', 'price', -.35), -26)
hit('boxput', W('e3', 'tiffin', -.05), -23)
[hit('marker', W('f1', w, -.05), -26, .5) for w in ('product', 'good', 'better', 'तीस')]
# ---- Maa again
hit('phonebuzz', S('g1', -.95), -24); hit('mixer', E('g1', .10), -31, 2.0, fout=.4)
# ---- music (the first 20 s of "oneline" are recorded much softer than the rest)
tune('oneline', .2, 20.7, -19.5, 0, fin=.3, fout=.6); tune('oneline', 20.4, W('b3', 'और', .2), -26.5, 20.9, fin=.5, fout=.9)
tune('maacall', S('c1', -.6), W('m2', 'आपके', -.1), -26, 0, fin=.4, fout=.5); tune('maacall', S('r2', -.3), S('d1', -.5), -29, 22., fin=.7, fout=1.2)
m.repeat('bothmodels', 30, 16); tune('bothmodels', S('d1', -.6), E('f1', .8), -25, fin=.4, fout=1.6)
d = m.total - S('g1', -.9); tune('maacall', S('g1', -.9), m.total - .05, -22, max(0, 35.6 - d), fin=.6, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('the sale', S('b1'), E('r1')), ('tiffin back', S('b4'), E('b4')), ('Maa calls', S('c1'), E('m1')), ('her question', S('m3'), E('m3', 1)), ('his answer', S('r2'), E('r2')), ('rules', S('d1'), E('d4')), ('both models', S('e1'), E('v1')), ('last line', S('m4'), E('m4')), ('end', E('m4', .5), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
