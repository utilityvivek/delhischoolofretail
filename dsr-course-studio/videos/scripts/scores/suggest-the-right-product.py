#!/usr/bin/env python3
"""Sound for "Suggesting the Right Product": a gift that stays in its box, one wrong question, two right ones.
Music and effects: ElevenLabs. No music from the taped shoes to "Maine unse, sirf size poocha tha", and none while Anjali understands."""
from mixkit import Mix
m = Mix('suggest-the-right-product', 3.0, shared=('sell-benefits-not-features', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune   # start of a line, end of a line, a word; room sound, effect, music
# ---- rooms
bed('morning', .3, S('m1', -.9), -50); bed('mallmorning', S('m1', -.9), S('b2', -.7), -46); bed('store', S('b2', -.7), S('c1', -.8), -50); bed('mallmorning', S('c1', -.8), S('d1', -.8), -45); bed('store', S('d1', -.8), S('m5', -1.0), -51); bed('mallmorning', S('m5', -1.0), m.total - 1.5, -47)
hit('whoosh', .1, -28)
# ---- the box, the gate, the sale
hit('shoebox', W('a3', 'box', .45), -23); hit('steps', S('m1', -.8), -30, 1.4); hit('steps', S('b2', -.5), -30, 1.4); hit('put', W('n2', 'यह', .1), -27); hit('boxslide', W('b3', 'अंजलि', .2), -27, 1.2); hit('chime', E('b3', .1), -31, 1.0)
# ---- the tape
hit('tapepull', W('c1', 'मोहन', .75), -23)
# ---- two questions, two options
hit('fold', S('d2', -.4), -27, .6); hit('marker', W('d3', 'यह', -.05), -25, .5); hit('marker', W('d4', 'वो', -.05), -25, .5); hit('put', W('d5', 'दो', .0), -25); hit('put', W('d5', 'options', .1), -25); hit('tag', W('d6', 'recommend', -.03), -23)
# ---- the box comes back
hit('steps', S('e1', -.6), -30, 1.4); hit('boxslide', S('e1', 1.2), -27, 1.2); hit('put', S('n7', -.1), -26); hit('tag', W('n7', 'cushioned', -.03), -25); hit('papers', W('e3', 'bill', .1), -30, .9); hit('stamp', W('e3', 'approve', .1), -29, .6)
[hit('pen', W('f1', *q), -27, .7) for q in (('suggestion', -.3), ('customer', -.1, 2), ('questions', -.1))]
hit('steps', S('m5', -.95), -31, 1.0)
# ---- music
tune('unworn', .2, E('b3', .7), -24, fin=.3, fout=1.6); tune('twoquestions', S('d1', -.7), E('d6', .6), -26, fin=.3, fout=1.3)
tune('rightpair', S('e1', -.8), E('n6', .2), -26, fin=.6, fout=1.4); tune('rightpair', S('n7', -.8), m.total - .05, -24, 52.6 - (m.total - S('n7', -.8)), fin=1.2, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('the sale', S('b2'), E('b3')), ('tape', S('c1'), E('c1')), ('his secret', S('m2'), E('m4')), ('only the size', E('m4', .3), E('n4')), ('method', S('d1'), E('d6')), ('she understands', S('j5'), E('j6')), ('last line', S('m6'), E('m6')), ('end', E('m6', .5), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
