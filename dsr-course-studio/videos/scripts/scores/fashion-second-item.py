#!/usr/bin/env python3
"""Sound for "Fashion: The Second Item": the best salesman of the store is a mannequin.
Music and effects: ElevenLabs. The sly walking bass of the silent salesman stops at the closed curtain; "main dikh hi nahi rahi", the city question and
"Chennai mein" have no music at all, only the shop and then the sea. The method has its own light piece; the mirror melody opens when she can see herself."""
from mixkit import Mix
m = Mix('fashion-second-item', 5.4, shared=('repeat-customers', 'loyalty-programme', 'soft-closing', 'customers-who-compare', 'its-too-expensive', 'upselling-without-pushing', 'add-ons-that-help', 'suggest-the-right-product', 'sell-benefits-not-features', 'friend-to-supervisor', 'speak-up'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('fashionstore', .2, S('d1', -.3), -47); bed('seaside', S('d1', -.40), W('d1', 'winter', -.40), -38, fin=.2, fout=.3); bed('fashionstore', W('d1', 'winter', -.5), W('v5', 'और', -.15), -48, fin=.3)
bed('seaside', W('v5', 'और', -.20), W('v5', 'light', -.10), -39, fin=.2, fout=.3); bed('fashionstore', W('v5', 'light', -.2), m.total - .8, -48, fin=.3, fout=1.0)
# ---- the silent salesman
hit('tag', W('a3', 'items', -.10), -27); hit('fabric', S('b1', -.35), -28); hit('tick', W('b1', 'Complete', -.10), -27)
hit('scan', W('b2', 'bill', -.05), -31)
# ---- three items, one curtain
hit('fabric', W('c2', 'sweater', -.35), -28); hit('scan', W('c2', 'तीन', -.10), -31); hit('curtainopen', S('c3', -.50), -27); hit('curtainopen', E('v1', .40), -29)
# ---- the method
hit('tag', W('e1', 'Second', -.10), -26); hit('tag', W('e1', 'permission', -.10), -27); hit('marker', W('e2', 'Colour', -.12), -26, .5); hit('marker', W('e2', 'Occasion', -.12), -26, .5); hit('marker', W('e2', 'season', -.12), -26, .5)
hit('fabric', W('v4', 'navy', -.20), -26); hit('tag', W('v5', 'blazer', -.05), -27); hit('fabric', W('v5', 'light', -.15), -28); hit('tick', W('e3', 'एक', -.10), -26)
hit('curtainopen', E('e3', .45), -27)
# ---- the practice
hit('marker', W('g1', 'colour', -.10), -26, .5); hit('marker', W('g1', 'occasion', -.10), -26, .5); hit('marker', W('g1', 'season', -.10), -26, .5)
# ---- music
tune('silentseller', .15, S('c3', -.10), -24.5, 0, fin=.25, fout=.9)
tune('onequestion', S('d2', -.35), E('e3', .45), -26, 0, fin=.4, fout=.8)
tune('inthemirror', E('e3', .60), S('g1', -.25), -24.5, 0, fin=.4, fout=.8)
tune('onequestion', S('g1', -.5), S('h1', -.45), -27, 12, fin=.3, fout=.7)
end = m.total - .05; d = end - S('h1', -.55); tune('inthemirror', S('h1', -.55), end, -23, max(0, 47.6 - d), fin=.5, fout=.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('is it Dev', S('b2'), E('b3')), ('curtain', S('c3'), E('v1')), ('silence', E('v1', .2), S('n2')), ('not myself', S('n2'), E('n2')), ('which city', E('v2', .2), S('n3')), ('method', S('e1'), E('e3')), ('mirror', S('n4'), E('n4')), ('end', E('o2'), m.total - .6)): print(f'{n:14s}', m.level(a, b))
