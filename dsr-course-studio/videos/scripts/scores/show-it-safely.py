#!/usr/bin/env python3
"""Sound for "Show It Safely": five seconds and a glass of water.
Music and effects: ElevenLabs. Mohan ji's three answers have no music. The glass of water is heard at the end, after the lock."""
from mixkit import Mix
m = Mix("show-it-safely", 5.4, shared=("gold-in-plain-words", "show-the-hallmark", "silver-diamonds-stones", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .1, m.total - .5, -47, fin=.2)
hit('steps', S('a1', -.4), -28, dur=1.6, fout=.4); hit('heartstop', W('a2', 'diamond', -.1), -20); hit('ringput', W('m1', 'मेरी', -.10), -24)
hit('chime', S('b1', -.70), -28); hit('velvettray', W('b2', 'two', -.05), -21); hit('velvettray', W('b2', 'trays', .25), -22); hit('steps', S('b3', .3), -27, dur=1.2, fout=.4); [hit('tick', W('b3', 'सिर्फ़', .15 + .42 * i), -28 + i) for i in range(5)]
hit('heartstop', W('b4', 'एक', -.10), -19); [hit('signpop', W('b5', 'एक-एक', d), -22) for d in (-.25, .15, .55, .95)]; hit('ringput', S('n2', -1.05), -23); hit('heartstop', S('n2', -1.0), -21)
hit('cardflip', S('b7', -.55), -26); hit('cardflip', W('b7', 'Count', -.12, n=2), -25)
hit('velvettray', S('e1', -.35), -24); hit('velvettray', W('e1', 'सिर्फ़', -.12), -23); [hit('ringcounter', W('e2', 'Three', d), -25) for d in (-.10, .22, .54)]; [hit('ringcounter', t, -25) for t in (W('e2', 'One', -.10), W('e2', 'two', -.10), W('e2', 'three', -.10, n=2))]; hit('traylock', W('e3', 'lock', .05), -20)
hit('papersheet', S('g1', -.55), -26); [hit('tick', W('g1', w, -.10), -26) for w in ('three', 'दिखाइए', 'count', 'साथ')]; hit('chime', S('h1', -.80), -28)
[hit('ringcounter', t, -24) for t in (W('n3', 'One', -.10), W('n3', 'two', -.10), W('n3', 'three', -.10, n=2))]; hit('traylock', W('n4', 'lock', .15), -19); hit('waterglass', W('n4', 'पानी', -.25), -21); hit('ringput', E('m7', .5), -22)
tune('kaunthaa', .15, S('b1', -1.0), -27, 0, fin=.25, fout=.9); tune('apnehain', S('b1', -.8), S('b4', -1.2), -26, 0, fin=.6, fout=.9); tune('kaunthaa', S('b4', -.9), S('n2', -1.2), -28, 17, fin=.6, fout=.5)
tune('countandlock', S('b7', -.7), S('h1', -1.2), -28, 27, fin=.7, fout=.9)
last('sachmein', S('h1', -.8), -25, 36.5, fin=.6)
LEVELS = (('opening', S('a1'), E('a2')), ('pocket', S('m1'), E('m1')), ('morning', S('b1'), E('b2')), ('5 seconds', S('m2'), E('b3')), ('doubt', S('b4'), E('b6')), ('drill', S('n2'), E('m5')), ('count', S('b7'), E('b7')), ('rules', S('e1'), E('e4')), ('practice', S('g1'), E('g1')), ('next day', S('h1'), E('n4')), ('really', S('m7'), E('m7')), ('end', E('m7'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
