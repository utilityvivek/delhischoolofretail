#!/usr/bin/env python3
"""Sound for "The Same Order, Every Bill": a customer who changes queues, a hundred bills, eight steps, and a refund.
Music and effects: ElevenLabs. No music under "Unhone sirf queue badal li" and under Sharma ji's answer."""
from mixkit import Mix
m = Mix('same-order-every-bill', 2.2, shared=('open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def steps(t, dur, v=-31, pan=0.): hit('steps', t, v, dur, 0, pan, fout=.15)
bed('store', 2.2, S('h2', -.5), -45); bed('store', S('h2', -.8), S('r2', -.4), -56); bed('store', S('r2', -.8), S('s1', -.5), -46); bed('store', S('s1', -.8), S('f1', -.8), -56); bed('store', S('f1', -1.1), m.total - 3., -46); hit('whoosh', .1, -27); hit('whoosh', 2.25, -28)
bed('queue', 2.6, E('a2', .5), -41, .5, .8); steps(S('a2', -.1), 2.0, -29, -.2)
hit('scan', W('b1', 'एक', .38), -23); hit('put', W('b1', 'एक', .9), -29); [hit('tick', W('b2', 'कस्टमर', .1 + .26 * i), -30) for i in range(5)]
# ---- the bills
hit('papers', S('c1', -.55), -23, 1.4); hit('stamp', W('h1', 'छह', -.03), -24, .5)
hit('scan', W('c2', 'दो', -.04), -21); hit('scan', W('c2', 'स्कैन', .01, 2), -21); hit('error', W('c2', 'दो', -.03, 2), -24); hit('bagdrop', W('c3', 'सीधे', .25), -22); hit('fold', S('c4', -.4), -30, .5); hit('error', W('c4', 'मीडियम', -.03), -24); hit('fold', W('h2', 'तेल', -.15), -29, .5); hit('marker', W('h2', 'दो', -.03), -25)
# ---- the order
hit('scan', W('p2', 'बीप', -.06), -21); [hit('tick', W('p3', 'काउंटर', .24 * i), -29) for i in range(5)]; [hit('tap', W('p3', 'स्क्रीन', -.1 + .18 * i), -30) for i in range(5)]; hit('marker', W('p4', 'ऑफ़र', .02), -27); hit('put', W('p4', 'टोटल', -.08), -29); hit('soundbox', W('p5', 'कन्फ़र्म', -.05), -22); hit('fold', W('p5', 'बिल', -.05), -28, .5); hit('bagdrop', W('p5', 'पैकिंग', .15), -22)
hit('scan', S('d1', .5), -28); hit('scan', S('d1', 1.9), -28); hit('scan', S('d1', 3.4), -28); hit('door', S('e1', -.85), -28, 1.8, pan=-.4); hit('chime', S('e1', -.6), -24, pan=-.3); hit('fold', W('r3', 'यह', -.1), -27, .5)
# ---- a week later, and the viewer's turn
hit('door', S('f1', -.75), -31, 1.4, pan=.4); bed('queue', S('f2', -.4), S('g1', -.8), -42, .4, .7); [hit('tap', W('g2', w, -.05), -24) for w in ('नमस्ते', 'स्कैन', 'गिनती', 'ऑफ़र', 'टोटल', 'पेमेंट', 'बिल', 'पैकिंग')]
# ---- music
tune('puzzle', .15, S('c1', -.7), -25, fin=.4, fout=.9); tune('puzzle', S('c1', -.5), S('h2', -.4), -27, 14., fin=.6, fout=.8)
tune('order', S('r2', -.6), E('d2', .7), -26, fin=.6, fout=1.0); tune('trust', S('e1', -.9), E('s1', .4), -27, fin=.9, fout=.9); tune('trust', S('f1', -1.2), S('g1', -.6), -25, 30., fin=.7, fout=.7); tune('order', S('g1', -.7), m.total - .1, -25, 8., fin=.4, fout=1.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('two beeps', S('c2'), E('c2')), ('queue changed', S('h3'), S('r2', -.8)), ('eight steps', S('p2'), E('p5')), ('his answer', S('s2'), E('s2', 1.)), ('a week later', S('f1'), E('f2')), ('end', E('g3', .5), m.total - 1)): print(f'{n:14}{m.level(a, b):7}')
