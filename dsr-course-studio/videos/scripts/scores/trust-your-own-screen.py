#!/usr/bin/env python3
"""Sound for "UPI: Trust Your Own Screen": a silent sound box, two opposite mistakes, and one polite sentence.
Music and effects: ElevenLabs. No music under "Woh sirf ek tasveer thi", under Vikram's answer and under Ritu's apology.
The first 20 s of music/doubt.mp3 are nearly silent: use it from 21.5 s. The opening is Lesson 1's "trace", Sneha's scene is "question"."""
from mixkit import Mix
m = Mix('trust-your-own-screen', 2.4, shared=('same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', 2.2, S('b3', -.4), -46); bed('queue', S('b1', -.4), S('b2', 2.4), -43, .5, .5); bed('store', S('c1', -.9), S('v2', -.8), -47); bed('queue', S('c2', -.5), E('c2', .1), -43, .4, .6); bed('store', S('f1', -1.), m.total - 3., -47); hit('whoosh', .1, -27); hit('whoosh', 2.25, -28)
# ---- the claim
hit('ping', S('a1', -.22), -26, .6); [hit('tick', W('a3', 'और', .1 + 1.0 * i), -29) for i in range(4)]; hit('train', S('x1', -.9), -34, 1.8, pan=.5); hit('tap', S('x1', -.05), -28); hit('boxslide', W('b2', 'बॉक्स', -.2), -23); hit('error', W('b3', 'कभी', -.1), -29); hit('tap', W('v1', 'सिर्फ़', .03), -25)
# ---- the opposite mistake
hit('ping', W('s1', 'यह', .3), -27, .6); hit('tick', W('c3', 'पेंडिंग', -.1), -26); hit('thud', W('c2', 'और', -.15), -30, .8)
# ---- what counts as proof
hit('soundbox', W('v3', 'साउंड', -.05), -25); hit('tap', W('v3', 'स्टोर', -.05), -24); hit('tap', W('v3', 'POS', -.05), -24); [hit('marker', W('v4', w, -.03), -26, .4) for w in ('राशि', 'समय', 'स्टेटस')]; hit('stamp', W('d1', 'होल्ड', -.05), -27, .5); [hit('tick', W('d1', 'दो', .5 * i), -29) for i in range(3)]
hit('soundbox', S('y1', -.42), -20); hit('error', W('d2', 'फ़ेल', -.05), -27); hit('ping', W('d2', 'लौटा', -.15), -26, .6); hit('error', W('d3', 'ग़लत', -.05), -27); hit('paid', W('d3', 'वापस', -.15), -27, 1.0); hit('ping', W('d4', 'पैसे', -.15), -27, .6); hit('error', W('d4', 'जा', -.10), -23)
# ---- a month later
hit('door', S('f1', -.8), -30, 1.4, pan=.4); hit('train', S('x2', -.95), -33, 1.8, pan=.5); hit('tap', S('x2', -.05), -28); hit('steps', W('f2', 'फिर', .15), -29, 1.8, pan=.3); hit('door', W('f2', 'चला', .1), -31, 1.4, pan=.5); hit('whoosh', S('g1', -1.05), -31)
# ---- music
tune('trace', .15, E('b3', .5), -25, fin=.4, fout=.8); tune('question', S('c1', -.9), E('c3', .4), -26, fin=.4, fout=.9)
tune('proof', S('v3', -.5), S('y1', -.5), -26, fin=.5, fout=.5); tune('proof', S('d2', -.6), E('d4', .6), -27, 22., fin=.6, fout=.9)
tune('calm', S('v5', -.6), E('e1', .6), -26, fin=.6, fout=.9); tune('doubt', S('f1', -.8), S('r4', -.5), -29, 21.5, fin=.6, fout=.6); tune('calm', S('r4', -.4), S('g1', -.8), -26, 14., fin=.6, fout=1.0)
tune('doubt', S('g1', -.6), E('g1', .5), -29, 31., fin=.6, fout=.7); tune('proof', S('g2', -.6), m.total - .1, -25, 42., fin=.5, fout=1.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('just a picture', S('v1'), E('v1')), ('trust neither', S('v2'), E('v2')), ('proof', S('v3'), E('v4')), ('received', S('y1', -.4), E('y1')), ('apology', S('r2'), E('r2', .8)), ('PIN', S('d4'), E('d4')), ('a month later', S('f1'), E('f3')), ('end', E('g3', .5), m.total - 1)): print(f'{n:15}{m.level(a, b):7}')
