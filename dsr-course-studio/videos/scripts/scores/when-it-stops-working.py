#!/usr/bin/env python3
"""Sound for "When It Stops Working": a phone that rings four times, and three polite answers.
Music and effects: ElevenLabs. "Aapka serial number, hamare bill mein hai" has no music. The last tune belongs to the whole course."""
from mixkit import Mix
E0 = ("emi-without-surprises", "warranty-and-plans", "serial-exchange-handover", "when-it-stops-working", "specs-into-benefits", "a-demo-that-works", "read-the-labels", "ask-before-you-explain", "the-right-accessory", "one-step-routine", "loyalty-programme", "suggest-the-right-product")
m = Mix("when-it-stops-working", 5.4, shared=tuple(x for x in E0 if x != "when-it-stops-working")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)   # the end of the tune is the end of the film
bed('electronicsstore', .2, S('h1', -.8), -48); bed('homenight', S('k1', -.4), S('t2', -.85), -48, fin=.3, fout=.3); bed('electronicsstore', S('h1', -.85), m.total - .8, -48, fin=.3, fout=1.0)
hit('storephone', W('a1', 'four', -.35), -28); hit('storephone', S('b1', -.70), -25); hit('storephone', S('b2', -.55), -30); hit('storephone', S('b3', -.55), -30); hit('storephone', S('b5', -.75), -26)
for i in ('n1', 'r1', 'd1'): hit('handsetup', S(i, -.28), -27); hit('handsetdown', E(i, .06), -25)
hit('handsetup', S('t1', -.30), -27); [hit('tick', S(i, -.02), -27) for i in ('b2', 'b3', 'b4')]; hit('typing', S('t2', -.85), -29); hit('tick', W('t2', 'bill', .0), -25); hit('tick', W('c1b', 'help', .0), -26)
for w in ('One', 'Two', 'Three', 'four'): hit('cardflip', W('e2', w, -.10), -27)
hit('typing', W('t3', 'request', -.2), -28); hit('tick', S('t4', -.30), -25); hit('put', S('h1', -.45), -30); hit('storephone', S('t5', -2.0), -32); hit('tvon', S('k4', -.40), -25)
for w, d in (('Four', -.1), ('पूरे', .3)): hit('tick', W('g1', w, d), -27)
hit('put', W('h2', 'card', -.12), -26); hit('storephone', E('h2', .10), -25); hit('handsetup', S('n2', -.32), -26)
tune('rightanswers', .15, W('b4', 'किसी', -.15, 2), -23.5, 0, fin=.25, fout=.5)
tune('fivedays', S('k1', .2), S('t2', -.95), -29.5, 0, fin=1.0, fout=.8); tune('fivedays', S('c1b', -.6), S('e1', -.6), -30, 20, fin=.6, fout=.7)
tune('stayontheline', S('e1', -.6), S('h1', -.85), -26.5, 0, fin=.5, fout=.8); tune('stayontheline', S('k4', -.3), S('h2', -.85), -26.5, 42, fin=.3, fout=.7); last('karwadeta', S('h2', -.45), -24, 32.0, fin=.6)
LEVELS = (('opening', S('a1'), E('a3')), ('3 answers', S('b1'), E('b4')), ('kya kaha', S('t1'), E('t1')), ('TV ke peeche', S('k1'), E('k2b')), ('hamare bill mein', S('t2'), E('t2')), ('pura time', S('c1'), E('c1')), ('method', S('e1'), E('e2b')), ('line par', S('t3'), E('t4b')), ('chal gaya', S('t5'), E('t5')), ('last', S('n2'), E('n2')), ('end', E('n2'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
