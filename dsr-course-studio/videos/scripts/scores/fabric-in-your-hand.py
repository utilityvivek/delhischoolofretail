#!/usr/bin/env python3
"""Sound for "The Fabric in Your Hand": he knows cloth by touching it.
Music and effects: ElevenLabs. "Main dekh nahi sakta" and "Aankhen band kijiye" have no music. The tune of the farewell is heard once in the store, before anybody knows what it is for."""
from mixkit import Mix
E0 = ("emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "read-the-labels", "ask-before-you-explain", "the-right-accessory", "one-step-routine", "loyalty-programme", "fashion-second-item", "suggest-the-right-product")
m = Mix("fabric-in-your-hand", 5.4, shared=E0); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .2, S('k3', -1.0), -46); bed('textilemill', S('k3', -1.1), S('k4', -.6), -36, fin=.5, fout=.6); bed('fashionstore', S('k4', -.7), S('h1', -1.0), -47, fin=.3); bed('weddingfar', S('h1', -1.1), m.total - .5, -35, fin=.6, fout=1.2)
hit('clothtouch', S('a1', -.35), -20); hit('clothtouch', W('a1', 'touch', -.10), -18); hit('canetap', S('b1', -.55), -25); [hit('tick', W('b1', w, -.05), -28) for w in ('Price', 'brand', 'offer')]; hit('heartstop', W('b2', 'Forty', -.05), -22); hit('clothtouch', W('c1', 'ध्यान', .0), -24)
for l, a, b in (('e1', 'Soft', 'absorb'), ('e2', 'rough', 'गर्मी'), ('e3', 'fall', 'गीला'), ('e4', 'जल्दी', 'shrink'), ('e5', 'मोटा', 'उल्टा'), ('e6', 'blend', 'cotton')): hit('clothtouch', W(l, a, .15), -25); hit('fabric', W(l, b, .15), -30)
hit('clothtouch', S('k7', -.3), -20); hit('fold', E('n4', .3), -30)
for w in ('Tub', 'Triangle', 'Square', 'Iron', 'circle', 'Cross'): hit('tick', W('e7', w, -.10), -26)
for l, w in (('n4', 'gentle'), ('n4', 'Bleach'), ('n4', 'iron'), ('g1', 'touch'), ('g1', 'care')): hit('tick', W(l, w, -.10), -28)
tune('priceandbrand', .15, S('k2', -.30), -24.5, 0, fin=.25, fout=.6)
tune('bidaai', S('k4', -.2), S('c1', -.9), -28, 0, fin=.7, fout=1.0)
tune('eyesclosed', W('k6', 'अब', -.1), S('k7', -.5), -26, 0, fin=.7, fout=.9); tune('eyesclosed', S('n3', -.3), S('h1', -1.1), -26.5, 34, fin=.7, fout=1.0); last('bidaai', S('h1', -.7), -24.5, 40.0, fin=.7)
LEVELS = (('opening', S('a1'), E('a2')), ('price', S('b1'), E('n1')), ('blind', S('k2'), E('k2')), ('mill', S('k3'), E('k3')), ('hug', S('k4'), E('k5')), ('c1', S('c1'), E('c1')), ('fabrics', S('e1'), E('e6')), ('this one', S('k7'), E('k8')), ('care', S('e7'), E('g1')), ('farewell', S('h1'), E('v1')), ('end', E('v1'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
