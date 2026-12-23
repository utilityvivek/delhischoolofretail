#!/usr/bin/env python3
"""Sound for "Serial Numbers, Exchange and Handover": two minutes that would have cost 214 voices.
Music and effects: ElevenLabs. "Ek button. Aur 2 years ki aawaaz" has no music; the sea is heard before the ship is seen again."""
from mixkit import Mix
E0 = ("emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "read-the-labels", "ask-before-you-explain", "the-right-accessory", "one-step-routine", "loyalty-programme", "suggest-the-right-product")
m = Mix("serial-exchange-handover", 5.4, shared=tuple(x for x in E0 if x != "serial-exchange-handover")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)   # the end of the tune is the end of the film
bed('electronicsstore', .2, W('m2', 'ship', -.3), -48); bed('shipnight', W('m2', 'ship', -.35), W('m3', 'एक', -.25), -42, fin=.3, fout=.3); bed('electronicsstore', W('m3', 'एक', -.3), S('h1', -.8), -48, fin=.3); bed('shipnight', S('h1', -.9), S('h2', -.4), -38, fin=.5, fout=.5); bed('homenight', S('h2', -.45), E('m7', 2.6), -47, fin=.3, fout=.4); bed('shipnight', E('m7', 2.4), m.total - .5, -40, fin=.5, fout=1.0)
hit('tick', W('a1', 'three', -.05), -26); hit('softtap', W('d1', 'reset', .0), -27); hit('heartstop', W('b2', 'number', -.10), -20); hit('softtap', W('d2', 'two', -.15), -26); hit('heartstop', W('c1', 'button', .15), -21)
hit('tick', W('e1', 'check', -.05), -26); hit('softtap', E('d5', .50), -22); hit('sealcut', W('e2', 'खोलिए', -.55), -24); hit('phoneon', W('e2', 'switch', .0), -25)
hit('dialkeys', S('e3', .05), -28); [hit('cardflip', W('e3', w, -.10), -27) for w in ('Phone', 'box', 'bill')]; hit('heartstop', W('d6', 'last', -.15), -22); hit('printbill', W('d8', 'नया', -.10), -27); hit('tick', W('d8', 'bill', .10), -26)
for w, d in (('IMEI', -.1), ('सही', .3)): hit('tick', W('g1', w, d), -27)
hit('messagein', W('h2', 'message', -.40), -23)
tune('quickhelp', .15, W('b2', 'तभी', -.15), -23.5, 0, fin=.25, fout=.35)
tune('voicesfromsea', S('m2', -.3), S('d3', -.35), -27.5, 0, fin=.8, fout=.9); tune('voicesfromsea', E('c1', .4), S('d4', -.3), -29, 20, fin=.9, fout=.8)
tune('threeplaces', S('d4', -.4), S('h1', -.9), -26, 0, fin=.5, fout=.9); last('twofifteen', S('h1', -.4), -25, 32.0, fin=.8)
LEVELS = (('opening', S('a1'), E('a2')), ('2 minute', S('b1'), E('m1')), ('214', S('d2'), E('d2')), ('ship', S('m2'), E('m3b')), ('backup', S('d3'), E('m4')), ('ek button', S('c1'), E('c1')), ('method', S('e1'), E('e3')), ('digit', S('d6'), E('d8')), ('that night', S('h1'), E('h2')), ('215', S('m7'), E('m7')), ('end', E('m7'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
