#!/usr/bin/env python3
"""Sound for "Sell Benefits, Not Features": a perfect answer, a question mark, one burnt pan, and one line that puts it right.
Music and effects: ElevenLabs. No music from the question mark to the burnt pan, and none while Sharma ji tells his secret."""
from mixkit import Mix
m = Mix('sell-benefits-not-features', 3.0, shared=('friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune   # start of a line, end of a line, a word; room sound, effect, music
# ---- rooms
bed('store', 2.2, S('b2', -.5), -50); bed('night', S('b2', -.5), S('s1', -.9), -47); bed('store', S('s1', -.9), S('c2', -.5), -50); bed('night', S('c2', -.5), S('c4', -.8), -50); bed('morning', S('c4', -.8), S('c5', -.45), -47); bed('night', S('c5', -.45), S('d1', -.8), -51); bed('store', S('d1', -.8), m.total - 3., -51)
hit('whoosh', .1, -27); hit('steps', S('a3', .2), -30, 1.8)
# ---- the question, the brochures, the perfect answer
hit('error', W('b1', 'answer', -.1), -28); hit('lamp', S('b2', -.35), -25); hit('fold', W('b2', 'product', .2), -26, .8); hit('put', W('n1', 'यह', .1), -29); hit('fold', S('c1', .1), -25, .7); hit('steps', E('s2', .0), -29, 1.2)
# ---- the question mark, the pan
hit('fold', W('c2', 'वही', -.1), -27, .6); hit('pencircle', W('c3', 'एक', -.1, 2), -24)
bed('gasflame', S('c4', -.8), E('c4', -.05), -42, fin=.5, fout=.15); hit('lamp', E('c4', -.05), -24)
# ---- one line, three steps
hit('fold', W('d1', 'Feature', .0), -27, .4); hit('fold', W('d1', 'Benefit', .0), -27, .4); hit('put', W('d2', 'So', -.05), -23); hit('chime', W('d2', 'So', .05), -30, 1.0); hit('pen', W('d3', 'आसान', .3), -26, .9)
hit('kettleclick', W('d3', 'पानी', -.15), -27, 3.0); hit('marker', W('d4', 'जिससे', -.05), -26, .4); hit('marker', W('d5', 'वही', -.05), -26, .4); [hit('tag', t, -27) for t in (W('d6', 'तीन'), W('d6', 'products', .2), W('d6', 'हर', -.05, 2))]
# ---- he comes back
hit('steps', S('e1', -.4), -30, 1.4); hit('kettleclick', W('n3', 'यह', -.2), -29, 2.2); hit('put', W('s4', 'kettle', .1), -26); hit('pen', W('f1', 'हर', .0), -26, 1.6); hit('chime', E('n4', .4), -31, 1.2)
# ---- music
tune('specs', .2, E('c2', .3), -24, fin=.3, fout=1.6); tune('memory', S('c5', -.5), E('n2', .5), -28, fin=1.0, fout=1.0); tune('soyoucan', S('d1', -.7), E('d6', .5), -26, fin=.3, fout=1.2)
tune('understood', S('e1', -.8), E('n3', .4), -26, fin=.6, fout=1.2); tune('understood', S('s4', -.5), m.total - .05, -23, 50. - (m.total - S('s4')) - .6, fin=1.0, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('perfect answer', S('n1'), E('c1')), ('question mark', S('c3'), E('c3')), ('burnt pan', S('c4'), E('c4')), ('steps', S('d1'), E('d6')), ('his secret', S('s3'), E('s3')), ('last line', S('s5'), E('n4')), ('end', E('n4', .5), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
