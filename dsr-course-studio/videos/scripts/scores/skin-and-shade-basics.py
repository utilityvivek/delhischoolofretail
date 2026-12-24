#!/usr/bin/env python3
"""Sound for "Skin and Shade Basics": the news was perfect, and everybody read the face.
Music and effects: ElevenLabs. When Tara sees her own face in the daylight mirror, there is no music and no sound."""
from mixkit import Mix
m = Mix("skin-and-shade-basics", 5.4, shared=("one-step-routine", "gold-in-plain-words", "silver-diamonds-stones", "show-the-hallmark", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def hit(n, t, peak=-26, **k): m.hit(n, t, peak, **({'dur': .22, 'fout': .12, **k} if n == 'tick' else k))   # "tick" in the library is a clock that runs for ten seconds: we take one tick
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('beautystore', S('b1', -.8), S('b2', -.5), -47, fin=.3, fout=.3); bed('beautystore', S('i2', -.75), S('b5', -.65), -47, fin=.3, fout=.3); bed('beautystore', S('i3', -.75), S('j1', -1.1), -47, fin=.4, fout=.5)
hit('newssting', .10, -25); hit('manymessages', S('a2', .60), -26); hit('messagein', S('a3', -.10), -20)
hit('drawerglide', S('b2', -.45), -27); [hit('tick', W('b2', w, -.12), -27) for w in ('skin', 'two')]
hit('mirrorstand', S('b4', .10), -24)
[hit('tick', W('e1', w, -.12), -26) for w in ('light', 'medium', 'deep')]; [hit('cardflip', W('e2', w, -.12), -25) for w in ('Golden', 'Pink', 'दोनों')]
[hit('softtap', W('e3', 'jawline', d), -26) for d in (-.25, .10, .45)]; hit('chime', W('e4', 'ग़ायब', -.10), -24)
[hit('cupdown', W('e5', w, -.10), -29) for w in ('light', 'deep', 'सामने')]; hit('cardflip', W('e6', 'fair', -.10), -25); hit('chime', W('e6', 'यह', -.12), -25)
[hit('softtap', W('e7', w, -.10), -26) for w in ('दोनों', 'jawline')]; hit('cardflip', W('e7', 'Choice', .10), -26)
hit('papersheet', S('g1', -.55), -27); [hit('tick', t, -26) for t in (W('g1', 'जिनका', .10), W('g1', 'हर', -.10), W('g1', 'daylight', -.05))]
hit('messagein', W('j1', 'message', -.10), -20)
tune('newsface', .15, S('b2', -.5), -25, 0, fin=.25, fout=.6); tune('newsface', S('b2', -.5), S('b5', -.70), -27, 13, fin=.8, fout=.5)
tune('daylightmatch', S('i3', -.80), S('j1', -1.0), -27, 0, fin=.7, fout=.9)
last('onlynews', S('j1', -.95), -24.5, 36.0, fin=.7)
LEVELS = (('opening', S('a1'), E('a3')), ('comes back', S('b1'), E('i1')), ('two shades', S('b2'), E('b3')), ('daylight', S('b4'), E('b4')), ('silence', S('b5'), E('b5', .8)), ('two match', S('i3'), E('i3')), ('depth', S('e1'), E('e4')), ('no difference', S('i4'), E('t3')), ('every shade', S('e5'), E('e7')), ('practice', S('g1'), E('g1')), ('one message', S('j1'), E('i5')), ('end', E('i5', .3), m.total))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
