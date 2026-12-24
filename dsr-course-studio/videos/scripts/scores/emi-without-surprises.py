#!/usr/bin/env python3
"""Sound for "EMI Without Surprises": the friendly tune ends with the statement; "zero, zero nahi tha?" stands alone.
Music and effects: ElevenLabs."""
from mixkit import Mix
E0 = ("emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "read-the-labels", "ask-before-you-explain", "the-right-accessory", "one-step-routine", "loyalty-programme", "suggest-the-right-product")
m = Mix("emi-without-surprises", 5.4, shared=tuple(x for x in E0 if x != "emi-without-surprises")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)   # the end of the tune is the end of the film
bed('electronicsstore', .2, S('b3', -.7), -48); bed('homenight', S('b3', -.7), S('k2', -.4), -50, fin=.2, fout=.3); bed('electronicsstore', S('k2', -.4), S('h1', -.75), -48, fin=.3); bed('helplineroom', W('k5', 'helpline', -.45), W('k5', 'Store', -.25), -44, fin=.2, fout=.2); bed('helplineroom', S('h1', -.8), E('k8', 1.3), -46, fin=.4, fout=.5); bed('electronicsstore', E('k8', 1.2), m.total - .8, -48, fin=.4, fout=1.0)
hit('put', W('a1', 'twenty', -.05), -26); hit('tick', W('a2', 'thirty', .0), -25); hit('papersheet', W('r1', 'Six', -.35), -29); hit('messagein', S('b3', -.45), -25); hit('tick', W('b3', 'thirty', .1), -24)
for w in ('Price', 'कितने', 'हर', 'Total', 'processing'): hit('cardflip', W('e2', w, -.10), -27)
hit('cardflip', S('e3', -.1), -28); hit('cardflip', W('e3', 'हर', -.15), -28)
for w in ('Principal', 'interest', 'discount'): hit('tick', W('e4', w, .0), -27)
hit('softtap', W('e5', 'OTP', -.35), -27); [hit('softtap', W('e5', 'enter', .10 * i), -28) for i in range(4)]
hit('calcbeep', W('r5', 'Six', -.05), -30); hit('tick', W('r5', 'Processing', -.05), -27); hit('put', W('r5', 'Total', .08), -26)
for w, d in (('colleague', .0), ('total', .1)): hit('tick', W('g1', w, d), -27)
hit('headsetring', S('h1', -.35), -26); hit('headsetring', E('h1', .35), -27)
tune('nocostzero', .15, S('b3', -.75), -23.5, 0, fin=.25, fout=.5)
tune('zerowasnot', E('k3', .5), S('e1', -.6), -29, 0, fin=.8, fout=.8)
tune('fullamount', S('e1', -.6), S('h1', -.75), -26.5, 0, fin=.5, fout=.8); last('firsttimeheard', S('h1', -.45), -24, 33.0, fin=.5)
LEVELS = (('opening', S('a1'), E('a2')), ('no cost', S('r1'), E('r2')), ('236', S('k2'), E('r3')), ('zero nahi tha', S('k3'), E('k3')), ('helpline', S('k4'), E('k5')), ('yahi TV leti', S('k6'), E('k6')), ('method', S('e1'), E('e5')), ('complete', S('r5'), E('s1')), ('last', S('k7'), E('k8')), ('end', E('k8'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
