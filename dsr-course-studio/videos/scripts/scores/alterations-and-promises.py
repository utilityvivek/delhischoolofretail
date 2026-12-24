#!/usr/bin/env python3
"""Sound for "Alterations and Promises": at midnight one machine is running.
Music and effects: ElevenLabs. The sewing machine opens the film before the music. "Mera left shoulder thoda neeche hai" and "Maine cut nahi kiya tha" have no music."""
from mixkit import Mix
E0 = ("fabric-in-your-hand", "fit-and-size", "fitting-room-is-the-sale", "private-means-private", "complete-the-look", "alterations-and-promises", "handover-at-billing", "emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "loyalty-programme", "fashion-second-item", "suggest-the-right-product")
m = Mix("alterations-and-promises", 5.4, shared=tuple(x for x in E0 if x != "alterations-and-promises")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('homenight', .1, S('b1', -.9), -48, fin=.2); bed('fashionstore', W('b1', 'अब', -.4), S('h1', -1.1), -48, fin=.5); bed('smallhall', S('h1', -1.2), S('h2', -.7), -35, fin=.5, fout=.5); bed('fashionstore', S('h2', -.8), m.total - .5, -49, fin=.5)
hit('sewing', .10, -19, dur=S('a2', -.45) - .1, fout=.35); hit('sewstop', S('a2', -.45), -23); hit('bikebell', S('b1', -.6), -28); hit('letterbag', W('b1', 'letters', -.2), -27); hit('letteropen', S('b2', -.4), -23); hit('pinsleeve', W('b3', 'pin', -.1), -22); hit('pen', W('b3', 'लिखा', -.2), -23)
hit('tick', S('b4', -.5), -24); hit('heartstop', W('j2', 'छोटी', -.1), -20); hit('papersheet', W('m1', 'मैंने', -.2), -27); hit('letterbag', E('j3', -.05), -25); hit('tick', S('c1', -.7), -23); hit('tick', S('c1', -.1), -24); hit('snip', W('c1', 'cut', .0), -22); hit('fabric', W('m2', 'fold', .0), -23); hit('steampress', E('m2', .45), -23); hit('sewing', E('m2', 1.0), -28, dur=1.3, fout=.3)
hit('pinsleeve', W('e1', 'pin', -.05), -25); hit('tapemeasure', W('e1', 'measure', -.05), -25); [hit('pen', W('e2', w, -.05), -27, dur=.5) for w in ('Name', 'phone', 'garment', 'side', 'inch', 'date')]; hit('tick', W('e4', 'name', -.05), -26); hit('tick', W('g1', 'पूरी', -.1), -28); hit('tick', W('g1', 'एक', -.05, n=2), -28); hit('applause', S('h1', -.7), -27, dur=4.2, fout=1.2)
tune('kalmiljaayega', S('b1', -1.0), S('j2', -.7), -26, 0, fin=.6, fout=.6); tune('foldednotcut', E('m2', .3), S('e1', -.6), -28, 0, fin=.4, fout=.5)
tune('slipcomplete', S('e1', -.5), S('h1', -1.2), -26, 0, fin=.6, fout=1.0); last('foldednotcut', S('h1', -.5), -25.5, 34.0, fin=.8)
LEVELS = (('midnight', S('a1', -.6), E('a2')), ('letter', S('b1'), E('b2')), ('promise', S('j1'), E('b3')), ('short', S('j2'), E('m1')), ('shoulder', S('j3'), E('j3')), ('c1', S('c1'), E('c1')), ('folded', S('m2'), E('m2')), ('method', S('e1'), E('e4')), ('stage', S('h1'), E('h1')), ('kal tak', S('d3'), E('m3')), ('end', E('m3'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
