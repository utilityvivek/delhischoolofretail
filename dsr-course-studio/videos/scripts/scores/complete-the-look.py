#!/usr/bin/env python3
"""Sound for "Complete the Look": nine white shirts, one red sock and one green.
Music and effects: ElevenLabs. From "Kaun sa red hai?" until Arjun has told it all there is no music, only a class that laughs."""
from mixkit import Mix
E0 = ("fabric-in-your-hand", "fit-and-size", "fitting-room-is-the-sale", "private-means-private", "complete-the-look", "alterations-and-promises", "handover-at-billing", "emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "loyalty-programme", "fashion-second-item", "suggest-the-right-product")
m = Mix("complete-the-look", 5.4, shared=tuple(x for x in E0 if x != "complete-the-look")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .2, S('h1', -1.0), -47); bed('smallhall', S('h1', -1.1), m.total - .5, -36, fin=.6, fout=1.2)
hit('hangerrail', S('a1', -.2), -23); hit('hangerrail', S('j1', -.5) if False else W('r1', 'Olive', -.2), -26); hit('fold', W('r1', 'rust', -.10), -27); hit('fold', W('r1', 'maroon', -.10), -27); hit('heartstop', W('b3', 'socks', -.15), -21); hit('heartstop', E('j2', .95), -19); hit('classlaugh', S('j4', -.5), -25, dur=4.6, fout=.6); hit('classlaugh', W('c1', 'सबसे', -.3), -30, dur=2.6, fout=.5)
hit('jacketon', W('e1', 'पूरा', -.25), -22); hit('cardflip', W('e2', 'Colour', -.1), -27); hit('jacketon', W('e2', 'dark', -.15), -26); hit('cardflip', S('e2b', -.3), -27); hit('cardflip', W('e2b', 'season', -.15), -27); hit('jacketon', W('e3', 'jacket', -.15), -24)
for w in ('Office', 'wedding', 'travel'): hit('tick', W('g1', w, -.1), -28)
hit('softtap', E('r5', .55), -29)
tune('ninewhites', .15, W('b3', 'socks', -.20), -24.5, 0, fin=.25, fout=.4)
tune('showdont', S('r3', -.6), S('h1', -1.2), -26, 0, fin=.8, fout=1.0); last('twosocks', S('h1', -.7), -25, 34.4, fin=.8)
LEVELS = (('opening', S('a1'), E('a2')), ('white nahi', S('r1'), E('j1')), ('socks', S('r2'), E('r2')), ('which is red', S('j2'), E('j3')), ('college', S('j4'), E('j4')), ('c1', S('c1'), E('c1')), ('method', S('e1'), E('e3')), ('dark', S('j5'), E('r4')), ('award', S('h1'), E('s1')), ('end', E('r5'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
