#!/usr/bin/env python3
"""Sound for "Read the Labels": a guard with a small march, and an iron that was never switched on.
Music and effects: ElevenLabs. "Maine, beta" has no music at all. In the end the steam of the new iron answers the creased shirt of the beginning."""
from mixkit import Mix
m = Mix('read-the-labels', 5.4, shared=('specs-into-benefits', 'ask-before-you-explain', 'the-right-accessory', 'suggest-the-right-product', 'one-step-routine'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('mallmorning', .2, S('m1', -.6), -48); bed('electronicsstore', S('m1', -.7), S('h1', -.7), -48, fin=.3); bed('mallmorning', S('h1', -.6), m.total - .8, -48, fin=.4, fout=1.0)
# ---- ID cards and an iron
hit('badgebeep', W('a1', 'check', .0), -27); hit('put', W('a2', 'iron', -.10), -26); hit('ironput', S('m1', -.35), -24); hit('ironturn', S('b1', .05), -26)
for w in ('MRP', 'Model'): hit('tick', W('b1', w, .10), -28)
hit('put', W('n3', 'बिक', .0), -27)
hit('boxstack', W('d1', 'हट', -.45), -25); hit('tapepull', W('d1', 'Company', .0), -29); hit('put', W('d1', 'refund', -.05), -28)
# ---- five labels
for w in ('One', 'Two', 'Three', 'Four', 'Five'): hit('cardflip', W('e2', w, -.05), -27)
for w in ('TV', 'fridge', 'AC'): hit('tick', W('e3', w, .0), -28)
hit('put', S('e4', -.35), -26); hit('ironput', S('n5', -.35), -24)
for w in ('MRP', 'Model', 'Warranty'): hit('tick', W('m6', w, .05), -28)
for w, d in (('three', .1), ('हर', .0), ('five', .0)): hit('tick', W('g1', w, d), -27)
hit('steam', S('h1', -.50), -25); hit('badgebeep', E('m8', .10), -27)
# ---- music
tune('gatecheck', .15, S('b1', -.35), -23.5, 0, fin=.25, fout=.7)
tune('missingmark', S('b1', -.2), S('m4', -1.0), -27, 0, fin=.5, fout=.7)
tune('missingmark', S('n4', -.4), S('d1', -.4), -30, 30, fin=.8, fout=.8)
tune('fivethings', S('d1', -.5), S('d1', -.5) + 47, -26.5, 0, fin=.5, fout=.8) if S('h1') - S('d1') > 47 else None
a = S('d1', -.5) + 46.3; tune('fivethings', a, S('h1', -.8), -26.5, 8, fin=.8, fout=.7) if S('h1', -.8) > a else None
end = m.total - .05; tune('pressed', S('h1', -.55), end, -24, max(0, 33.0 - (end - S('h1', -.55))), fin=.4, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('ID card', S('m1'), E('m2')), ('khaali', S('b1'), E('m3')), ('maine beta', S('m4'), E('m4')), ('silence', E('m4', .2), S('c1', -.1)), ('last night', S('c1'), E('c1')), ('gate', S('n4'), E('m5')), ('method', S('e1'), E('e4')), ('andar', S('n5'), E('m7')), ('last', S('m8'), E('m9')), ('end', E('m9'), m.total - .6)): print(f'{n:18s}', m.level(a, b))
