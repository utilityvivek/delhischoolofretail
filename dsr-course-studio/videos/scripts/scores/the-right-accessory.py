#!/usr/bin/env python3
"""Sound for "Electronics: The Right Accessory": five accessories, and the one thing that is missing.
Music and effects: ElevenLabs. The happy pizzicato stops at 3 %. The battery piece is so quiet that the phone switching off is the loudest thing in the room;
"Papa? Hello? Papa?" has no music at all. The talk at the gate is only birds and the street. The dinner melody opens with the second call and ends the film."""
from mixkit import Mix
m = Mix('the-right-accessory', 5.4, shared=('fashion-second-item', 'repeat-customers', 'loyalty-programme', 'soft-closing', 'customers-who-compare', 'its-too-expensive'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('mall', .2, S('a3', -.4), -47); bed('mallmorning11', S('a3', -.5), S('b1', -.6), -43, fin=.3, fout=.3); bed('mall', S('b1', -.7), S('c1', -.6), -48, fin=.3)
bed('homenight', S('c1', -.7), S('d1', -.7), -44, fin=.4, fout=.4); bed('mallmorning11', S('d1', -.75), S('e1', -.6), -42, fin=.4, fout=.4); bed('mall', S('e1', -.7), S('f1', -.55), -49, fin=.4)
bed('homenight', S('f1', -.6), S('g1', -.6), -46, fin=.3, fout=.4); bed('mall', S('g1', -.7), S('r7', -.8), -50); bed('mallmorning11', S('r7', -.9), W('m8', 'रोज़', -.1), -42, fin=.3, fout=.4); bed('homenight', W('m8', 'रोज़', -.3), m.total - .8, -44, fin=.3, fout=1.0)
# ---- five accessories
for w in ('Cover', 'Screen', 'Ring', 'Selfie', 'car'): hit('put', W('a2', w, -.10), -27)
hit('bikebell', S('a3', -.35), -31)
hit('scan', S('r1', -.30), -32)
# ---- ten to nine
hit('phonebuzz', S('c1', -.15), -29); hit('boxopen', W('c2', 'box', -.10), -26); hit('tick', W('c2', 'Charging', -.10), -28)
hit('videoring', E('c3', .30), -23, S('n1') - E('c3', .45)); hit('phoneoff', E('m2', -.02), -20)
# ---- the method
hit('boxopen', W('e1', 'आजकल', -.10), -28); hit('tick', W('e1', 'आजकल', .08), -28); hit('tick', W('e1', 'box', -.10, n=2), -28); hit('thud', W('e1', 'charger', .13), -27)
hit('tick', W('e2', 'सही', -.05), -26); hit('put', W('e2', 'cover', -.10), -27); hit('put', W('e2', 'screen', -.10), -27); hit('marker', W('e3', 'ज़रूरी', -.10), -26, .5)
hit('put', W('r5', 'twenty-five', -.10, n=2) if False else W('r5', 'यह', .10), -28); hit('put', S('r6', -.30), -27); hit('tag', W('r6', 'नहीं', -.10), -27)
# ---- nine o'clock again
hit('videoring', S('f1', -.50), -27, 1.6)
hit('marker', W('g1', 'honest', -.10), -26, .5); hit('marker', W('g1', 'क्या', -.10), -26, .5); hit('marker', W('g1', 'क्या', -.10, n=2), -26, .5)
hit('bikebell', S('r7', -.80), -30); hit('dinnerplate', W('m8', 'रोज़', -.10), -26)
# ---- music
tune('fiveaccessories', .15, S('c1', -.35), -22.8, 0, fin=.25, fout=.7)
tune('threepercent', S('c1', -.1), E('c3', .30), -28, 0, fin=.4, fout=.6)
tune('threepercent', S('d3', -.35), S('e1', -.25), -28.5, 16, fin=.5, fout=.6)
tune('dayone', S('e1', -.4), S('f1', -.40), -26.5, 0, fin=.4, fout=.8)
tune('dinnercall', S('f1', -.15), S('g1', -.30), -24.5, 0, fin=.5, fout=.8)
tune('dayone', S('g1', -.5), S('r7', -.75), -27.5, 8, fin=.3, fout=.7)
end = m.total - .05; d = end - S('m7', -.40); tune('dinnercall', S('m7', -.40), end, -19.5, max(0, 42.6 - d), fin=.6, fout=.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('sab kuch hai na', S('m1'), E('r1')), ('3 percent', S('c1'), E('c3')), ('ringing', E('c3', .2), S('n1')), ('hello papa', S('n2'), E('n2')), ('after hello', E('n2', .1), S('d1', -.7)), ('charger nahi tha', S('m4'), E('m4')), ('silence', E('m4', .1), S('r4')), ('method', S('e1'), E('r6')), ('dinner', S('f1'), E('m6')), ('sorry', S('r7'), E('r7')), ('end', E('m8'), m.total - .6)): print(f'{n:18s}', m.level(a, b))
