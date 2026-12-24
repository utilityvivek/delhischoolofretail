#!/usr/bin/env python3
"""Sound for "Show the Hallmark": a store where thoughts can be read.
Music and effects: ElevenLabs. Every thought opens with the same small wooden sound. Meera's story about her mother has no music."""
from mixkit import Mix
m = Mix("show-the-hallmark", 5.4, shared=("gold-in-plain-words", "silver-diamonds-stones", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .1, W('m2', 'Twenty', -.35), -47, fin=.2, fout=.5); bed('eveninghome', W('m2', 'Twenty', -.35), S('m3', -.65), -49, fin=.4, fout=.4); bed('fashionstore', S('m3', -.65), m.total - .5, -47, fin=.4)
[hit('signpop', W('a1', w, d), -21) for w, d in (('सोच', -.10), ('दिखाई', -.10), ('देती', .05))]
hit('banglesclink', W('b1', 'bangles', -.15), -23); hit('signpop', W('b2', 'असली', -.12), -20); hit('cardflip', W('b2', 'पूछूँगी', -.10), -25); hit('signpop', W('b3', 'Hallmark', -.12), -20); hit('chime', S('b5', .75), -28)
hit('loupeopen', S('e1', -.60), -20); [hit('tick', t, -26) for t in (W('e1', 'BIS', -.12), W('e2', 'Twenty', -.12), W('e3', 'HUID', -.12))]
hit('phoneon', S('e4', -.35), -28); hit('screentap', W('e4', 'Verify', -.12), -25); hit('typing', W('e4', 'enter', -.60), -29, dur=.9); hit('appverified', S('e5', -.40), -24); [hit('tick', W('e5', w, -.12), -27) for w in ('purity', 'item')]; hit('screentap', W('e5', 'Details', -.12), -26)
hit('banglesclink', W('m2', 'Twenty', -.30), -25); hit('signpop', E('i4', .45), -20); hit('papersheet', S('e6', -.35), -27); hit('cardflip', W('e6', 'Customer', -.12, n=2), -25)
hit('papersheet', S('g1', -.55), -26); [hit('tick', t, -26) for t in (W('g1', 'three', .10), W('g1', 'HUID', -.05), W('g1', 'app', .10))]; hit('signpop', W('j2', 'दिखाई', -.12), -20)
tune('visiblethoughts', .15, S('h1', -.8), -25, 0, fin=.25, fout=.9)
tune('lookclosely', S('i3', -1.7), S('m2', -1.3), -27, 0, fin=.7, fout=.9); tune('lookclosely', S('e6', -.8), S('j1', -1.2), -27, 44, fin=.6, fout=.9)
last('sochdikhti', S('j1', -1.0), -25.5, 44.0, fin=.7)
LEVELS = (('opening', S('a1'), E('a2')), ('bangles', S('b1'), E('i1')), ('thoughts', S('b2'), E('b4')), ('what did he think', S('h1'), E('h2')), ('glass', S('e1'), E('e3')), ('app', S('e4'), E('e5')), ('Maa', S('m2'), E('m3')), ('trust', S('e6'), E('e6')), ('practice', S('g1'), E('g1')), ('only this', S('j1'), E('h3')), ('end', E('j2'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
