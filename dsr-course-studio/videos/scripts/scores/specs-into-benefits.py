#!/usr/bin/env python3
"""Sound for "Specs into Benefits": a proud son, a proud mother, and one honest question.
Music and effects: ElevenLabs. The show-off tune stops at "Samajh aaya?"; "Kyunki, aap bol rahe the" stands almost alone.
Every pot on the stove is a sound of its own, and the kitchen tune is built on pots."""
from mixkit import Mix
m = Mix('specs-into-benefits', 5.4, shared=('ask-before-you-explain', 'the-right-accessory', 'one-step-routine', 'loyalty-programme'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('electronicsstore', .2, S('r5', -.75), -48); bed('homenight', S('r5', -.7), W('r5', 'RAM', -.25), -50, fin=.2, fout=.2); bed('electronicsstore', S('m6', -.4), S('h1', -.7), -49, fin=.4); bed('storenight', S('h1', -.75), m.total - .8, -47, fin=.5, fout=1.0)
# ---- the specifications fall like cards
for w, d, n in (('specifications', -.05, 1), ('बताईं', .0, 1), ('एक', .1, 2), ('mistake', .0, 1)): hit('put', W('a1', w, d, n), -28)
for w in ('Hundred', 'five'): hit('put', W('r1', w, -.10), -28)
hit('clapmaa', E('m1', .05), -28)
# ---- the stove
hit('flameon', S('r5', -.55), -27)
for i, d in enumerate((.05, .40, .75, 1.10)): hit('potput', W('r5', 'चार', d, 2), -24 - .5 * i)
for w, d, n in (('ज़्यादा', .0, 1), ('एक', .0, 2), ('बिना', .0, 1)): hit('tick', W('r5', w, d, n), -27)
# ---- the method
for w in ('RAM', 'Storage', 'Refresh', 'Battery'): hit('cardflip', W('e2', w, -.10), -27)
for w in ('AC', 'Fridge', 'Mixer', 'energy'): hit('cardflip', W('e3', w, -.10), -27)
hit('put', W('e4', 'skip', -.05), -25)
for w in ('हज़ारों', 'पूरा'): hit('put', W('r6', w, -.08), -27)
for w, d, n in (('eight', .20, 1), ('और', .0, 1), ('एक', .3, 2)): hit('tick', W('g1', w, d, n), -27)
# ---- music
tune('proudson', .15, S('m2', -.35), -23.5, 0, fin=.25, fout=.5)
tune('didnotunderstand', E('m3', .25), S('m4', -.35), -29, 6, fin=.8, fout=.8)
tune('fourburners', S('r5', -.6), S('r6', -.7), -26.5, 0, fin=.4, fout=.8); tune('fourburners', S('r6', -.6), S('h1', -.75), -27, 24, fin=.4, fout=.8)
end = m.total - .05; tune('ramfull', S('h1', -.45), end, -24, max(0, 33.0 - (end - S('h1', -.45))), fin=.5, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('proud', S('b1'), E('m1')), ('nahi beta', S('m2'), E('m2')), ('achha kyun', S('r3'), E('r3')), ('bol rahe the', S('m3'), E('m3')), ('achha kehte hain', S('c1'), E('c2')), ('stove', S('r5'), E('r5')), ('method', S('e1'), E('e4')), ('simple', S('r6'), E('r7')), ('last', S('m7'), E('m7')), ('end', E('m7'), m.total - .6)): print(f'{n:18s}', m.level(a, b))
