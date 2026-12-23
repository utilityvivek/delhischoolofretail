#!/usr/bin/env python3
"""Sound for "Cash and Suspect Notes": a false note in the drawer, an old confession, look-feel-tilt, and a quiet word at the counter.
Music and effects: ElevenLabs. The opening is "worry" from Your Pay Slip. No music under Harpreet's last words about his mother (h4)."""
from mixkit import Mix
m = Mix('cash-and-suspect-notes', 2.4, shared=('trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', 2.2, S('b1', -.5), -48); bed('queue', S('b1', -.6), W('b1', 'ड्रॉअर', -.1), -41, .4, .5); bed('store', S('c1', -.8), S('h2', -.6), -47); bed('store', S('h2', -.9), S('h5', -.8), -54); bed('store', S('h5', -1.), S('f1', -.9), -50); bed('store', S('f1', -.9), S('h7', -.7), -46); bed('store', S('g1', -.5), m.total - 3., -49); hit('whoosh', .1, -27); hit('whoosh', 2.25, -28)
# ---- the note in the drawer
hit('fold', S('a1', .1), -30, .5); hit('drawer', W('b1', 'ड्रॉअर', -.35), -23); hit('tick', W('b1', 'एक', -.05), -28); hit('riffle', W('c1', 'दो', -.1), -24, 1.8); hit('fold', W('k1', 'स्कूल', -.2), -28, .5); hit('drawer', S('c2', -.35), -25); [hit('heart', S('n1', -.4 + .95 * i), -27, .8) for i in range(3)]; hit('fold', S('c3', -.1), -27, .6); hit('fold', W('h2', 'उस', .2), -26, .7)
hit('put', W('c4', 'पहुँच', -.05), -30); hit('stamp', W('c6', 'रिसीट', -.05), -23, .5); hit('pen', W('c6', 'डिफ़रेंस', -.55), -26, .9)
# ---- look, feel, tilt
hit('lamp', W('d1', 'लाइट', .05), -20); hit('marker', W('d1', 'वॉटरमार्क', -.1), -27, .4); hit('marker', W('d1', 'पूरा', -.1), -26, .4); hit('put', W('d2', 'फ़िंगर', .15), -30); hit('marker', W('d2', 'उभरी', -.1), -27, .4); hit('fold', W('d3', 'तिरछा', .0), -26, .6); hit('chime', W('d3', 'ब्लू', -.1), -30, 1.0)
[hit('tick', E('d4', .30 + .5 * i), -26) for i in range(4)]; hit('marker', W('d5', 'ब्लू', -.45), -25, .4); hit('error', W('d5', 'ग्रीन', -.05), -25); hit('fold', S('d6', -.4), -29, .6)
hit('drawer', W('h6', 'ड्रॉअर', -.1), -28); [hit('tap', W('e1', 'दो', -.10 + .22 * i), -25) for i in range(4)]; hit('riffle', W('e1', 'अपना', .5), -27, 1.6)
# ---- a week later
hit('fold', W('f1', 'अर्जुन', .1), -27, .6); hit('error', W('f1', 'ग्रीन', -.05), -27); bed('queue', W('f2', 'politely', -.2), E('f2', .2), -43, .4, .6); hit('fold', E('n4', .1), -30, .5)
hit('stamp', W('g1', 'एक', -.1, 2), -26, .5); hit('lamp', W('g2', 'Look', -.05), -23); hit('put', W('g2', 'Feel', -.05), -28); hit('fold', W('g2', 'Tilt', -.1), -26, .6)
# ---- music
tune('worry', .15, S('n1', -.4), -25, 10.6, fin=.3, fout=.9); tune('memory', S('h2', -.6), W('h4', 'माँ', -.4), -25, fin=.4, fout=.8); tune('memory', S('c4', -.7), E('c6', .5), -26, 15., fin=.6, fout=.9)
tune('lamplight', S('h5', -.9), S('d6', -.4), -26, fin=.4, fout=.7); m.dip(E('d4', -.1), W('d5', 'ब्लू', -.4), -9); tune('lamplight', S('h6', -.6), E('e1', .5), -28, 28., fin=.6, fout=.9)
tune('worry', S('f1', -.9), S('n3', -.5), -28, 24., fin=.5, fout=.5); tune('dignity', S('n3', -.4), S('g1', -.3), -25, 12., fin=.6, fout=.9); tune('lamplight', S('g1', -.3), m.total - .1, -26, 60. - (m.total - S('g1')) - .4, fin=.5, fout=1.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('temptation', S('c2'), E('n1')), ('confession', S('h2'), E('h2')), ('silence', W('h4', 'माँ'), E('h4')), ('look', S('d1'), E('d1')), ('five again', E('d4'), S('d5')), ('Arjun', S('n3'), E('n4')), ('one Neha', S('h7'), E('h7', 1.)), ('end', E('g3', .5), m.total - 1)): print(f'{n:14}{m.level(a, b):7}')
