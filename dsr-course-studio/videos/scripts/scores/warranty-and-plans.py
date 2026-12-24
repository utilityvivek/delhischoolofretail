#!/usr/bin/env python3
"""Sound for "Warranty and Protection Plans": a ball, a crack, and one calm boy.
Music and effects: ElevenLabs. "Par aapne toh, sab kuch, kaha tha" has no music. The last sound is the same ball, outside, on a bat."""
from mixkit import Mix
E0 = ("emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "read-the-labels", "ask-before-you-explain", "the-right-accessory", "one-step-routine", "loyalty-programme", "suggest-the-right-product")
m = Mix("warranty-and-plans", 5.4, shared=tuple(x for x in E0 if x != "warranty-and-plans")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)   # the end of the tune is the end of the film
bed('homeday', .2, S('b1', -.7), -46); bed('electronicsstore', S('b1', -.75), S('b3', -.4), -48, fin=.3); bed('homeday', S('b3', -.45), S('j2', -.65), -46, fin=.3); bed('electronicsstore', S('j2', -.7), W('c1', 'वीर', -.3), -48, fin=.3); bed('homeday', W('c1', 'वीर', -.3), S('e1', -.7), -47, fin=.3); bed('electronicsstore', S('e1', -.75), S('h1', -.75), -48, fin=.4); bed('homeday', S('h1', -.8), E('v4', .4), -46, fin=.4, fout=.3); bed('parkday', E('v4', .3), m.total - .6, -38, fin=.3, fout=1.0)
hit('glasscrack', .30, -21); hit('put', W('b1', 'TV', .0), -28); hit('papersheet', W('b2', 'plan', -.30), -27)
hit('batball', S('b4', -.10), -25); hit('put', W('b4', 'sofa', .05), -24); hit('batball', W('b4', 'दूसरा', .15), -25); hit('glasscrack', W('b4', 'TV', -.10), -22)
hit('phonebuzz', S('j2', -.55), -27); hit('papersheet', W('r2', 'manufacturing', -.35), -28); hit('gullakdown', W('c1', 'गुल्लक', .0), -23)
for w in ('One', 'Two', 'Three', 'four'): hit('cardflip', W('e2', w, -.10), -27)
hit('papersheet', W('e3', 'Plan', -.25), -28); hit('tick', W('e3', 'line', -.15), -27); hit('put', W('r4', 'one', -.35), -28)
for w in ('two', 'screen', 'पानी'): hit('tick', W('r4', w, -.05), -27)
for w in ('समझाइए', 'covered'): hit('tick', W('g1', w, .0), -27)
hit('batball', E('v4', .75), -19); hit('batball', E('v4', 2.9), -22)
tune('rightanswers', .75, S('v1', -.45), -21.5, 0, fin=.2, fout=.4)
tune('allcovered', S('v1', -.35), S('j2', -.7), -24.5, 0, fin=.3, fout=.5)
tune('fivedays', S('j2', .2), S('j3', -.5), -31, 0, fin=.8, fout=.6)
tune('brokenscreen', E('j3', .5), S('e1', -.6), -29, 13, fin=.9, fout=.8)
tune('fourlines', S('e1', -.6), S('h1', -.8), -26.5, 0, fin=.5, fout=.8); last('gullycricket', S('h1', -.45), -24, 33.5, fin=.5)
LEVELS = (('opening', S('a1'), E('a2')), ('covered hai', S('v1'), E('v1')), ('friend', S('j1'), E('b2')), ('nahi hai', S('j2'), E('r2')), ('sab kuch kaha tha', S('j3'), E('j3')), ('mera tha', S('v2'), E('r3')), ('method', S('e1'), E('e3b')), ('complete', S('r4'), E('m1')), ('last', S('v3'), E('v4')), ('end', E('v4'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
