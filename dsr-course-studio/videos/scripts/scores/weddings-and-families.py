#!/usr/bin/env python3
"""Sound for "Weddings and Families": four tastes, one necklace, three cows.
Music and effects: ElevenLabs. "Meri Maa" and Savitri ji's answer have no music. The last joke is told in silence, and a cowbell answers."""
from mixkit import Mix
m = Mix("weddings-and-families", 5.4, shared=("gold-in-plain-words", "show-the-hallmark", "silver-diamonds-stones", "explain-every-line", "large-purchases", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .1, W('k7', 'two', -.3), -47, fin=.2, fout=.4); bed('parkday', W('k7', 'two', -.3), S('b5', -2.0), -44, fin=.3, fout=.5); bed('fashionstore', S('b5', -2.0), S('h1', -1.1), -47, fin=.4, fout=.4); bed('familyfunction', S('h1', -1.1), E('k9', .75), -46, fin=.5, fout=.4); bed('parkday', E('k9', .75), m.total - .5, -42, fin=.3)
hit('necklaceput', S('a1', -.3), -22); hit('manytrays', W('a2', 'hours', -.15), -25); [hit('necklaceput', W('a2', w, -.10), -24) for w in ('कुछ', 'नहीं')]
hit('necklaceput', S('b2', -.35), -24); [hit('necklaceput', W('b2', w, -.10), -23) for w in ('के', 'दिखाता')]; hit('bagslift', S('b3', -.45), -27); hit('heartstop', W('b4', 'Maa', -.05), -23)
hit('necklaceput', S('t1', -.35), -26); hit('papersheet', W('k7', 'Maa', -.25), -26); hit('cowbell', W('k7', 'two', -.15), -24); hit('bagslift', W('b5', 'सारे', -.10), -23)
[hit('cardflip', W('e1', w, d), -25) for w, d in (('कौन', -.25), ('किस', -.12), ('budget', -.12))]; [hit('cardflip', t, -25) for t in (S('e3', -.30), W('e3', 'Written', -.12), W('e3', 'Pressure', -.12))]
hit('phonering', S('b6', -.55), -30, dur=1.6, fout=.3); hit('papersheet', W('r2', 'twelve', -.30), -27); hit('tick', W('r2', 'two', -.12), -25); hit('papersheet', S('g1', -.55), -26); [hit('tick', W('g1', w, -.10), -26) for w in ('four', 'family', 'हर', 'अलग')]
hit('cowbell', E('k9', .55), -18)
tune('fourtastes', .15, S('b3', -1.0), -27, 0, fin=.25, fout=.9); tune('maakahaar', S('b3', -.6), S('t1', -.3), -28, 0, fin=.9, fout=.9); tune('maakahaar', W('k7', 'Maa', -.3), S('e1', -1.0), -27, 14, fin=.7, fout=.9)
tune('givetime', S('e1', -.8), S('h1', -1.4), -27, 0, fin=.6, fout=.9); tune('maakahaar', S('h1', -1.0), E('k8', .7), -26, 0, fin=.7, fout=.6)
last('threecows', E('k9', .95), -26, 37.5, fin=.15)
LEVELS = (('opening', S('a1'), E('a2')), ('4 wishes', S('k1'), E('k4')), ('trays', S('b1'), E('b2')), ('not asked', S('b3'), E('b4')), ('who', S('t1'), E('k6')), ('2 cows', S('k7'), E('k7')), ('bags', S('b5'), E('b5')), ('3 questions', S('e1'), E('e3')), ('phone', S('b6'), E('e4')), ('practice', S('g1'), E('g1')), ('wedding', S('h1'), E('k8')), ('joke', S('k9'), E('k9')), ('end', E('k9'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
