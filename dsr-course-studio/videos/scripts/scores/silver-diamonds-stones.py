#!/usr/bin/env python3
"""Sound for "Silver, Diamonds and Stones": the third line.
Music and effects: ElevenLabs. "Maa, maine aapse jhooth bola" and Tara's sorry have no music."""
from mixkit import Mix
m = Mix("silver-diamonds-stones", 5.4, shared=("gold-in-plain-words", "show-the-hallmark", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('eveninghome', .1, S('b1', -.6), -48, fin=.2, fout=.4); bed('fashionstore', S('b1', -.6), S('c1', -1.0), -47, fin=.4, fout=.4); bed('eveninghome', S('c1', -1.0), S('e1', -.75), -48, fin=.4, fout=.4); bed('fashionstore', S('e1', -.75), S('h1', -1.0), -47, fin=.4, fout=.4); bed('eveninghome', S('h1', -1.0), S('h2', -.5), -48, fin=.4, fout=.4); bed('parkday', S('h2', -.5), m.total - .5, -45, fin=.5)
hit('certunfold', S('a1', -.35), -24); hit('papersheet', W('a2', 'third', -.15), -27); hit('heartstop', W('a2', 'रुक', .0), -22)
hit('chainput', W('b1', 'pendant', -.35), -22); hit('phoneon', S('r1', -.40), -28); hit('tag', W('b2', 'pendant', -.15), -23); hit('tick', W('b2', 'छोटे', -.10), -25); hit('loupeopen', W('t1', 'यह', -.25), -23); [hit('tick', W('t1', w, -.12), -26) for w in ('nine', 'HUID')]
hit('cardflip', S('b3', -.30), -26); hit('cardflip', W('b3', 'Diamond', -.12), -26); hit('papersheet', S('c1', -.8), -26); hit('heartstop', S('r2', -.25), -20)
hit('phonering', S('d1', .15), -30, dur=2.2, fout=.3); hit('handsetup' if False else 'softtap', S('t2', -.35), -27); hit('tick', W('t2', 'यह', -.12), -26); hit('tick', W('t2', 'price', -.12), -26)
hit('papersheet', S('e1', -.55), -27); hit('stamp', W('e1', 'Short', -.10), -27); hit('certunfold', S('e2', -.35), -28); hit('tick', W('e2', 'Carat', -.12), -27); [hit('cardflip', W('e2', w, d), -27) for w, d in (('Gold', -.25), ('karat', -.12))]; [hit('cardflip', t, -26) for t in (S('e3', -.30), W('e3', 'Colour', -.12), W('e3', 'Clarity', -.12))]
hit('loupeopen', S('e4', -.35), -25); [hit('tick', W('e4', w, -.12), -27) for w in ('hallmark', 'HUID')]; hit('papersheet', S('g1', -.55), -26); [hit('tick', W('g1', w, -.10), -26) for w in ('बोलकर', 'हर', 'easy', 'बताइए')]
hit('chainput', W('h1', 'pendant', -.1), -26)
tune('pehlisalary', S('b1', -.5), S('b3', -.2), -26, 0, fin=.6, fout=.9)
tune('thirdline', .15, S('b1', -.8), -28, 0, fin=.25, fout=.7); tune('thirdline', S('b4', -.5), S('p1', -.1), -28, 9, fin=.6, fout=.7)
tune('easywords', S('e1', -.8), S('h1', -1.2), -26, 0, fin=.6, fout=.9)
last('pooranaam', S('p2', .2), -25, 38.0, fin=.9)
LEVELS = (('opening', S('a1'), E('a2')), ('first salary', S('b1'), E('r1')), ('tag', S('b2'), E('t1')), ('nothing', S('b3'), E('b4')), ('quiet', S('c1'), E('p1')), ('I lied', S('r3'), E('r3')), ('phone', S('d1'), E('t3')), ('full name', S('e1'), E('e1')), ('4 C', S('e2'), E('e3')), ('practice', S('g1'), E('g1')), ('Maa', S('h1'), E('p2')), ('neighbour', S('h2'), E('p3')), ('end', E('p3'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
