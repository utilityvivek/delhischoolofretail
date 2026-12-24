#!/usr/bin/env python3
"""Sound for "Clean Testers, Clean Hands": a small hand shines on the dark glass.
Music and effects: ElevenLabs. After Pihu's "Thank you, Ritu didi!" everything stops: only the shining hand, and Vikram's "Har baar, powder nahi hota". At the end nothing shines, and the music is almost a lullaby."""
from mixkit import Mix
m = Mix("clean-testers-clean-hands", 5.4, shared=("one-step-routine", "skin-and-shade-basics", "three-minute-consultation", "suggest-dont-push", "gold-in-plain-words", "silver-diamonds-stones", "show-the-hallmark", "explain-every-line", "weddings-and-families", "handover-at-billing", "specs-into-benefits", "close-and-tally")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def hit(n, t, peak=-26, **k): m.hit(n, t, peak, **({'dur': .22, 'fout': .12, **k} if n == 'tick' else k))   # "tick" in the library is a clock that runs for ten seconds: we take one tick
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('storenight', .1, S('b2', -.6), -48, fin=.2, fout=.4); bed('beautystore', S('b2', -.6), S('r5', -.45), -46, fin=.4, fout=.4); bed('storenight', S('r5', -.45), S('b4', -.65), -48, fin=.4, fout=.4); bed('beautystore', S('b4', -.65), E('p1', .28), -46, fin=.4, fout=.12)
bed('beautystore', S('r3', -.45), S('j2', -.6), -47, fin=.5, fout=.5); bed('storenight', S('j2', -.6), m.total - .4, -48, fin=.4)
hit('lightsoff', W('a1', 'off', .05), -19); hit('bluelamp', W('a1', 'और', -.35), -24); hit('glowtone', W('a1', 'एक', -.10), -22)
hit('softtap', W('v1', 'cap', -.10), -29); hit('glowtone', W('v1', 'blue', -.10), -24); hit('glowtone', W('b1', 'store', -.10), -24)
[hit('glowtone', t, -26, dur=1.2, fout=.4) for t in (W('b3', 'cap', -.12), W('b3', 'पर', -.35), W('b3', 'billing', -.10), W('b3', 'चाय', -.10))]
hit('toffee', W('b5', 'toffee', -.25), -21); hit('glowtone', E('p1', .28), -21)
[hit('cardflip', W('b6', w, -.10), -26) for w in ('एक', 'सीधे', 'next')]
hit('handwash', S('e1', -.60), -27, dur=3.6, fout=.6); hit('cupdown', W('e2', 'applicator', -.2), -29); [hit('cardflip', W('e2', w, -.12), -25) for w in ('Lipstick', 'Eye')]
hit('softtap', W('e3', 'Third', .30), -28); hit('stamp', W('e3', 'No', -.12), -26); hit('padwrite', W('e4', 'उसी', .30), -19, dur=1.05); hit('softtap', W('e5', 'तुरंत', -.10), -25); hit('cardflip', W('e5', 'हटा', -.12), -26)
hit('spraywipe', S('g1', -.45), -22); hit('tick', W('g1', 'clean', .05), -25); hit('tick', W('g1', 'opening', -.10), -25)
hit('lightsoff', W('j2', 'off', .05), -19); hit('bluelamp', E('j2', .55), -25)
tune('bluehand', .15, S('b2', -.5), -25, 0, fin=.25, fout=.7); tune('bluehand', S('b3', -.5), E('p1', .28), -26, 28, fin=.7, fout=.10)
tune('freshone', S('v3', -.35), S('j1', -.5), -27, 0, fin=.8, fout=.9)
last('gooddark', S('j1', -.55), -24, 33.0, fin=.8)
LEVELS = (('opening', S('a1'), E('r1')), ('powder', S('v1'), E('b1')), ('lips', S('b2'), E('r5')), ('the way', S('b3'), E('r2')), ('Pihu', S('b4'), E('p1')), ('silence', E('p1', .5), S('v2')), ('not powder', S('v2'), E('b6')), ('applicator', S('v3'), E('r4')), ('four rules', S('e1'), E('e5')), ('practice', S('g1'), E('g1')), ('again', S('j1'), E('j3')), ('end', E('j3', .3), m.total))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
