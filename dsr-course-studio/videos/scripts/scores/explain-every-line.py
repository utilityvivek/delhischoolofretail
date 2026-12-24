#!/usr/bin/env python3
"""Sound for "Explain Every Line": the right answer, zero marks.
Music and effects: ElevenLabs. From "do gram kahan gaye" until Rohit starts to write there is no music. The red pen is heard twice: zero, and ten."""
from mixkit import Mix
m = Mix("explain-every-line", 5.4, shared=("gold-in-plain-words", "show-the-hallmark", "silver-diamonds-stones", "weddings-and-families", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .1, m.total - .5, -47, fin=.2)
hit('papersheet', S('a1', -.45), -25); hit('redzero', W('a2', 'zero', -.35), -18); hit('bagslift', W('b1', 'red', -.30), -28); hit('papersheet', S('b2', -.35), -26); [hit('tick', W('b3', w, d), -27) for w, d in (('numbers', -.2), ('customer', -.1), ('confuse', -.1))]
hit('neckscale', W('l2', 'twelve', -.25), -22); hit('heartstop', W('l2', 'Two', -.12), -22); hit('penlines', W('l3', 'वहीं', -.30), -24, dur=.8)
hit('papersheet', S('r3', -.55), -26); hit('penlines', S('r3', .1), -24); hit('penlines', W('r4', 'net', -.35), -25, dur=1.0); hit('ringput', W('r5', 'two', -.15), -26); [hit('penlines', W(l, w, -.35), -25, dur=1.0) for l, w in (('e1', 'making'), ('e2', 'stones'), ('e3', 'GST'))]; hit('stamp', W('e4', 'पूरा', -.12), -26); hit('printbill', W('e4', 'final', -.35), -31, dur=1.4, fout=.3)
hit('papersheet', S('g1', -.55), -26); [hit('tick', t, -26) for t in (W('g1', 'sample', -.10), W('g1', 'colleague', -.10), W('g1', 'line', -.10), W('g1', 'line', -.10, n=2), W('g1', 'समझाइए', -.10))]
hit('heartstop', W('h1', 'और', -.15), -21); hit('redzero', S('l5', -.85), -17); hit('cameraclick', W('h2', 'photo', .0), -25); hit('phoneon', W('h2', 'घर', -.3), -27); hit('applause' if False else 'tick', E('r6', .5), -27)
tune('onlythetotal', .15, S('l2', -.8), -26, 0, fin=.25, fout=.9)
tune('stepbystep', S('r3', -.7), S('h1', -1.2), -27, 0, fin=.7, fout=.9)
last('tenoutoften', S('l5', -.55), -24, 36.0, fin=.3)
LEVELS = (('opening', S('a1'), E('a2')), ('teacher', S('b1'), E('l1')), ('only total', S('b2'), E('b3')), ('2 gram', S('l2'), E('l3')), ('steps', S('r3'), E('r5')), ('not told', S('l4'), E('l4')), ('3 4 5', S('e1'), E('e4')), ('practice', S('g1'), E('g1')), ('red pen', S('h1'), E('h1')), ('ten', S('l5'), E('r6')), ('end', E('r6'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
