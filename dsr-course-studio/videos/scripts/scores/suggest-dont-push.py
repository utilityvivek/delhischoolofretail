#!/usr/bin/env python3
"""Sound for "Suggest, Don't Push": a poster he sees every day.
Music and effects: ElevenLabs. When Himani asks "Maine, is mark ke baare mein, kuch poocha tha?" the music stops at once; it comes back when he sees who she is."""
from mixkit import Mix
m = Mix("suggest-dont-push", 5.4, shared=("one-step-routine", "skin-and-shade-basics", "three-minute-consultation", "gold-in-plain-words", "silver-diamonds-stones", "show-the-hallmark", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def hit(n, t, peak=-26, **k): m.hit(n, t, peak, **({'dur': .22, 'fout': .12, **k} if n == 'tick' else k))   # "tick" in the library is a clock that runs for ten seconds: we take one tick
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('beautystore', .1, E('n1', .1), -47, fin=.2, fout=.15); bed('beautystore', S('h3', -.6), S('b3', -.4), -48, fin=.4, fout=.3); bed('beautystore', S('n3', -.5), m.total - .5, -47, fin=.5)
hit('glovebag', S('b1', -.9), -26); hit('sportsbag', W('b1', 'Tracksuit', -.3), -28)
hit('boxbell', W('b3', 'National', -.35), -21); hit('boxbell', W('h4', 'national', -.45), -25)
hit('softtap', S('e1', -.35), -26); [hit('cardflip', W('e4', w, d), -23) for w, d in (('Mark', -.10), ('age', -.12), ('weight', -.12))]
hit('cupdown', W('e2', 'One', -.10), -25); hit('cardflip', W('e2', 'one', -.10), -25); hit('cupdown', W('e3', 'One', -.10), -25); hit('sportsbag', W('h5', 'gym', -.2), -27)
hit('papersheet', S('g1', -.55), -27); [hit('tick', W('g1', w, -.10), -25) for w in ('three', 'one')]; hit('glassesnose', E('n7', .05), -22)
tune('posterdoor', .15, E('n1', .10), -25, 0, fin=.25, fout=.12); tune('posterdoor', S('b3', -.45), S('n3', -.55), -26, 33, fin=.5, fout=.7)
tune('onemain', S('e1', -1.0), S('j1', -1.1), -27, 0, fin=.7, fout=.9)
last('teamday', S('j1', -1.05), -25, 42.0, fin=.6)
LEVELS = (('opening', S('a1'), E('a2')), ('dry skin', S('b1'), E('h1')), ('two minutes', S('n1'), E('n1')), ('stern', S('h2'), E('h2', 1.0)), ('school', S('b2'), E('b2')), ('champion', S('b3'), E('h4')), ('sorry', S('n3'), E('n3')), ('concern', S('e1'), E('e4')), ('suggest', S('e2'), E('n5')), ('small pack', S('h5'), E('h5')), ('practice', S('g1'), E('g1')), ('the team', S('j1'), E('n6')), ('end', E('n7', .3), m.total))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
