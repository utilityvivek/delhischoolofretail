#!/usr/bin/env python3
"""Sound for "Gold in Plain Words": 24 laddoos.
Music and effects: ElevenLabs. The family party stops at one word. Dev's confession and Bua ji's last doubt have no music."""
from mixkit import Mix
m = Mix("gold-in-plain-words", 5.4, shared=("show-the-hallmark", "silver-diamonds-stones", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('familyfunction', .1, W('a2', 'चुप', .35), -43, fin=.2, fout=.45); bed('eveninghome', W('a2', 'चुप', .3), S('b2', -.6), -50, fin=.8, fout=.5); bed('fashionstore', S('b2', -.6), S('b4', -.7), -47, fin=.4, fout=.5); bed('eveninghome', S('b4', -.7), S('c1', -1.2), -48, fin=.4, fout=.4); bed('fashionstore', S('c1', -1.1), S('h1', -.9), -47, fin=.4, fout=.5); bed('familyfunction', S('h1', -.9), m.total - .5, -45, fin=.6)
hit('heartstop', W('a2', 'चुप', .30), -21); hit('papersheet', W('b1', 'नंदिनी', -.25), -27); hit('ringput', S('b2', -.2), -28); hit('phonebuzz', S('b4', -.55), -27, dur=.9); hit('ringboxshut', W('b5', 'बंद', .40), -18)
hit('chime', S('c1', -.85), -28); hit('laddoobox', W('c1', 'लड्डू', -.05), -25)
hit('laddoobox', S('d4', -.65), -22); hit('sparkle' if False else 'cardflip', W('d4', 'pure', -.12), -25); hit('laddooput', W('d5', 'two', -.12), -22); hit('laddooput', W('d5', 'दूसरे', .05), -24); hit('cardflip', W('e1', 'nine', -.12, n=2), -25); hit('laddooput', W('d6', 'six', -.12), -22); hit('laddooput', W('d6', 'दूसरे', .0), -24)
hit('ringput', W('d7', 'उतना', .55), -25); hit('tick', W('d7', 'इस', -.35), -27)
hit('coindrop', S('e2', -.45), -26); hit('banglesclink', S('e3', -.20), -25); hit('ringput', S('e4', -.20), -26); hit('chainput', S('e5', -.20), -26); hit('papersheet', S('e6', -.35), -27); hit('papersheet', S('g1', -.55), -26); [hit('tick', W('g1', w, -.10), -26) for w in ('eighteen', 'हर')]
hit('ringput', W('h1', 'पहनाई', .0), -23); hit('laddoobox', S('k6', -.15), -25); hit('laddooput', E('k6', 1.15), -20)
tune('kamwaala', .15, S('b2', -.7), -26, 0, fin=.25, fout=.9); tune('kamwaala', S('b4', -.6), S('c1', -1.3), -28, 24, fin=.6, fout=.7)
tune('twentyfourladdoo', W('d3', 'क्या', -.3), S('k4', -.8), -26, 0, fin=.7, fout=.9); tune('twentyfourladdoo', S('e2', -.75), S('h1', -1.1), -27, 47, fin=.5, fout=.9)
last('sahiwaali', S('h1', -.8), -24, 38.0, fin=.7)
LEVELS = (('opening', S('a1'), E('a2')), ('750?', S('k1'), E('k1')), ('father', S('b1'), E('b1')), ('ashamed', S('b3'), E('b3')), ('box shut', S('b4'), E('b5')), ('I did not say', S('d2'), E('d2')), ('laddoos', S('d4'), E('d6')), ('soft', S('d7'), E('d7')), ('the right one', S('k4'), E('d8')), ('5 numbers', S('e2'), E('e5')), ('practice', S('g1'), E('g1')), ('Sunday', S('h1'), E('k6')), ('end', E('k6'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
