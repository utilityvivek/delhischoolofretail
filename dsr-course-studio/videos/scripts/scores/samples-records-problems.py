#!/usr/bin/env python3
"""Sound for "Samples, Records and Problems": a doll's house with a number; the music ends in the dustbin and comes back only when Dev did something right.
Music and effects: ElevenLabs. No music from the jar in the dustbin until "Ek kaam, sahi kiya tha"."""
from mixkit import Mix
m = Mix("samples-records-problems", 5.4, shared=("one-step-routine", "skin-and-shade-basics", "three-minute-consultation", "clean-testers-clean-hands", "show-the-hallmark", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def hit(n, t, peak=-26, **k): m.hit(n, t, peak, **({'dur': .22, 'fout': .12, **k} if n == 'tick' else k))   # "tick" in the library is a clock that runs for ten seconds: we take one tick
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('eveninghome', .1, W('a2', 'और', -.3), -52, fin=.2, fout=.3); bed('beautystore', W('a2', 'और', -.3), S('p1', -.4), -47, fin=.3, fout=.3); bed('eveninghome', S('p1', -.45), S('b6', -.7), -50, fin=.3, fout=.4); bed('beautystore', S('b6', -.7), E('p3', 2.2), -47, fin=.4, fout=.5); bed('eveninghome', E('p3', 2.2), m.total - .4, -52, fin=.4)
hit('signpop', W('a1', 'B', -.15), -23); hit('cupdown', W('a2', 'और', -.1), -30); hit('cupdown', W('a2', 'store', .1), -31)
hit('jarbin', W('b2', 'dustbin', .26), -18); hit('cupdown', W('b1', 'cream', .2), -30); hit('heartstop', W('b3', 'rash', -.10), -23)
hit('tick', W('v2', 'skin', -.12), -25); hit('cupdown', W('v2', 'Two', -.10), -26); hit('signpop', W('v2', 'batch', -.12), -23)
hit('papersheet', S('b5', -.40), -27); hit('tick', W('b5', 'एक', -.12), -25); hit('phonering', S('d4', -1.05), -27, dur=.95, fout=.2); hit('signpop', W('p2', 'B', -.12), -22)
hit('signpop', W('b6', 'same', -.12), -23); [hit('cupdown', W('b6', w, d), -25) for w, d in (('हर', -.10), ('jar', -.02), ('shelf', -.02))]; hit('jarsbox', W('b6', 'हटाया', -.45), -22); hit('stamp', W('b6', 'भेजी', -.10), -24)
[hit('cardflip', W(l, w, -.10), -24) for l, w in (('e1', 'First'), ('e2', 'Second'), ('e3', 'Third'), ('e4', 'Fourth'))]; hit('papersheet', S('e5', -.40), -27); hit('tick', W('e5', 'सिर्फ़', -.12), -24)
hit('papersheet', S('g1', -.55), -27); [hit('tick', W('g1', w, d, n=n), -26) for w, d, n in (('four', -.10, 1), ('steps', -.05, 1), ('follow', -.05, 1), ('कीजिए', -.02, 2))]
hit('papersheet', W('j1', 'नया', -.10), -27); hit('cardwindow', E('p3', 2.35), -24); hit('crayon', E('p3', 2.75), -20, dur=1.3, fout=.3)
tune('dollhouse', .15, W('b2', 'dustbin', .30), -25, 0, fin=.2, fout=.05)
tune('dollhouse', S('b4', -.70), S('e1', -.65), -26, 17.0, fin=.8, fout=.6)
tune('foursteps', S('e1', -.75), S('j1', -.80), -27, 6.0, fin=.6, fout=.8)
last('newhouse', S('j1', -.80), -24.5, 34.5, fin=.7)
LEVELS = (('opening', S('a1'), E('a1')), ('everybody looks', S('a2'), E('a2')), ('two days ago', S('b1'), E('d1')), ('dustbin', S('b2'), W('b2', 'dustbin')), ('told nobody', W('b2', 'और'), E('b2')), ('second rash', S('b3'), E('d2')), ('batch?', S('v1'), E('v2')), ('permission', S('b4'), E('d3')), ('phone', S('d4'), E('p1')), ('number', S('p2'), E('p2')), ('shelf', S('b6'), E('b6')), ('four steps', S('e1'), E('e4')), ('record', S('e5'), E('e5')), ('practice', S('g1'), E('g1')), ('new box', S('j1'), E('j1')), ('end', E('p3', .3), m.total))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
