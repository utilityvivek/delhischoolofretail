#!/usr/bin/env python3
"""Sound for "Keep Your Shelf Ready": a packet that should not be there, a morning of shelf work, and Papa.
Music and effects: ElevenLabs. Two themes of lesson 4 return when the customer keeps her promise."""
from mixkit import Mix
m = Mix('shelf-ready', 1.9); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
have = lambda n: m.find(f'music/{n}.mp3')
def steps(t, dur, v=-31, pan=0., skip=0.): hit('steps', t, v, dur, skip, pan, fout=.15)
def pats(a, n, step, v=-28): [hit('put', a + i * step, v - (i % 3), .4, pan=(-.4, .1, .4, -.1)[i % 4]) for i in range(n)]
bed('store', 2.2, m.total - 3.5, -46); hit('whoosh', .1, -27); hit('whoosh', 2.25, -27)
# ---- the packet
hit('heart', S('n1', .2), -30, 4.4, fout=1.); hit('crinkle', W('n1', 'छह', 1.55), -24, 1.1); hit('marker', W('n1', 'एक्सपायर', .1), -26); hit('crinkle', W('n2', 'होना', -.1), -27, .9)
hit('rewind', S('n3', -.95), -23)
# ---- waiting
hit('door', E('n4', .5), -30, 1.8, pan=-.4); hit('chime', E('n4', .6), -25, pan=-.3); steps(E('n4', .8), 1.0, -33, -.3); hit('whoosh', S('k0', -.55), -27)
steps(E('n5', -.1), 1.2, -32, .4); [hit('put', W('h2', w), -27) for w in ('भरो', 'आगे', 'मिलाओ')]
# ---- bharo
hit('trolley', W('n6', 'स्टॉक', -.7), -30, 2.4, pan=-.4); hit('carton', W('n6', 'स्टॉक', .1, 2), -29, 1.2, pan=-.2); pats(W('n6', 'जो', .15), 6, .3)
[hit('slide', W('n7', 'नया', -.05) + i * .38, -28 - i, .8) for i in range(4)]; hit('slide', W('n7', 'जिसकी', .45), -29, .9)
hit('crinkle', S('n8', .1), -26, 1.1); hit('marker', W('n8', 'डेट', .15), -26); hit('drop', W('n9', 'फटा', .1), -29); hit('drop', W('n9', 'हटाकर', .3), -24)
hit('door', W('n10', 'दरवाज़ा', -.1), -28, 1.8, pan=-.5); hit('chime', W('n10', 'दरवाज़ा', .05), -24, pan=-.4); hit('put', W('n11', 'वापस', .15), -22); hit('thud', W('n11', 'वापस', .22), -25); hit('run', W('n11', 'सिर्फ़', -.1), -27, 1.0, pan=-.1); steps(W('n11', 'सिर्फ़', .9), 1.6, -30, -.3); steps(S('n12', -1.2), 1.0, -33, -.5)
# ---- aage lao
[hit('slide', W('n13', 'किनारे', -.15) + i * .3, -27 - i, .8, pan=(-.3, .1, .4)[i]) for i in range(3)]; hit('put', W('n13', 'सीधा', .35), -27)
hit('bottle', W('n14', 'उसे', -.05), -27); hit('put', W('n14', 'उसे', .95), -26); hit('thud', W('n15', 'वाला', -.1), -21)
# ---- milao
hit('marker', W('n17', 'निन्यानवे', -.15), -25); hit('marker', W('n17', 'नवासी', -.15), -25); hit('bottle', S('n16', -.2), -30); hit('tag', W('m2', 'बदलवाती', .4), -23)
hit('door', E('r5x', .5), -28, 2.0, pan=-.5); hit('chime', E('r5x', .2), -23, pan=-.4); steps(E('r5x', 1.1), 1.8, -31, -.4)
# ---- Papa
hit('put', E('r6', 1.8), -25); steps(E('r7', .2), 2.4, -31, .2); hit('heart', S('n19', -.3), -25, 4.6, fout=1.); hit('crinkle', W('n19', 'वही', 1.05), -24, 1.1)
hit('heart', S('n20', .2), -28, 4.6, fout=1.2); hit('run', W('r8', 'सर', -.6), -30, .6); hit('crinkle', W('r8', 'रुकिए', .1), -21, .9); hit('thud', W('r8', 'रुकिए', .08), -23)
hit('crinkle', S('p1', -1.0), -29, .8); hit('whoosh', W('p3', 'मैंने', -.3), -29); hit('put', W('p3', 'मैंने', .7), -26); hit('crinkle', W('p4', 'अब', .1), -27, .9); hit('drop', E('p4', 1.95), -23); steps(E('p4', 3.2), 2.2, -32, .3)
hit('fold', S('n21', -.7), -33, .7); [hit('marker', W('n21', w), -33) for w in ('आज', 'एक', 'भरो', 'पहले')]
# ---- music
tune('her-view', .15, S('n3', -.9), -27, fin=.4, fout=.15)   # her uneasy theme from lesson 4: it is her father's hand
if have('work'): tune('work', S('n4', -.7), E('n4', .45), -28, fin=.5, fout=.4); tune('work', S('n6', -.7), W('n10', 'तभी', -.1), -26, fin=.6, fout=.5); tune('work', S('n13', -.8), E('r5x', .1), -26, m.W('n10', 'तभी') - S('n6'), fin=.6, fout=.12); m.dip(S('n15', -.1), S('n16', -.7), -9)
if have('evening'): tune('evening', S('k0', -.5), E('k0', .7), -27, 6.6, fin=.3, fout=.7); tune('evening', E('r5x', .9), S('n19', -.4), -27, 0., fin=1.2, fout=.5)
if have('papa'): a = S('p2', -.4); tune('papa', a, m.total - .1, -25, max(0., 40. - (m.total - .1 - a)), fin=1.4, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('n1'), E('n1')), ('promise', S('k0'), E('k0')), ('work', S('n6'), E('n6')), ('put back', W('n11', 'वापस'), W('n11', 'वापस', 1)), ('that one too', S('n15'), E('n15')), ('they came', S('n18'), E('n18')), ('could hide it', S('n20'), E('n20')), ('after galti', E('r9', .4), S('p1', -1.1)), ('papa', S('p3'), E('p3')), ('end', E('n21', .5), m.total - 1)): print(f'{n:15}{m.level(a, b):7}')
