#!/usr/bin/env python3
"""Sound for "A Demo That Works": a fast demo, a phone put back, and a slow finger that learns.
Music and effects: ElevenLabs. Dev's tune is too fast on purpose; it stops at "Par main, nahi chala paunga".
The bicycle bell of the postman rings again with his first message."""
from mixkit import Mix
m = Mix('a-demo-that-works', 5.4, shared=('specs-into-benefits', 'ask-before-you-explain', 'loyalty-programme', 'the-right-accessory', 'one-step-routine'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('electronicsstore', .2, S('h1', -.7), -48); bed('electronicsstore', S('h1', -.75), S('j6', -.75), -50, fin=.4)
# ---- the fast demo
hit('screentap', W('a1', 'demo', -.1), -27); hit('screentap', W('d1', 'Triple', .1), -29); hit('screentap', W('d1', 'Split', .0), -29); hit('screentap', S('b2', .1), -28)
hit('bikebell', W('b1', 'पैंतीस', -.10), -27); hit('letterbag', W('b1', 'letters', .0), -28)
hit('put', E('j2', .35), -26)
# ---- the method
for w, d in (('charged', -.10), ('Clean', -.10), ('connected', -.30)): hit('cardflip', W('e1', w, d), -27)
hit('cloth', W('e1', 'Clean', .15), -31); hit('phoneoff', W('e1b', 'ख़त्म', -.15), -27)
for w in ('Student', 'Travel', 'और'): hit('cardflip', W('e3b', w, -.08), -27)
hit('softtap', W('d4', 'बड़ा', .08), -23); hit('softtap', W('d5', 'tap', .0), -23); hit('micon', W('d6', 'बोलिए', -.05), -25)
hit('put', S('e4', -.30), -27)
for w, d in (('उनके', .1), ('और', .0), ('पीछे', .0)): hit('tick', W('g1', w, d), -27)
# ---- his first message
hit('messagein', S('h1', -.55), -24); hit('bikebell', W('h2', 'पैंतीस', -.10), -28); hit('messagein', E('j6', .62), -24)
# ---- music
tune('perfectdemo', .15, S('j2', -.45), -23.5, 0, fin=.25, fout=.45)
tune('cannotuse', E('j2', .9), S('c3', -.4), -28.5, 0, fin=.8, fout=.9)
tune('handsbehind', S('c3', -.3), S('d4', .1), -26.5, 0, fin=.5, fout=1.0); tune('handsbehind', S('d4', -.8), S('j5', -.35), -26.5, 14, fin=1.0, fout=.6); tune('handsbehind', S('g1', -.5), S('h1', -.8), -27, 12, fin=.4, fout=.7)
end = m.total - .05; tune('daak', S('h1', -.45), end, -24, max(0, 35.0 - (end - S('h1', -.45))), fin=.5, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('demo', S('d1'), E('b2')), ('nahi chala paunga', S('j2'), E('j2')), ('silence', E('j2', .5), S('c1', -.1)), ('proved', S('c1'), E('c2b')), ('method', S('e1'), E('e3b')), ('his hand', S('d4'), E('j4')), ('aapko beta', S('j5'), E('j5')), ('daak', S('j6'), E('j6')), ('end', E('j6'), m.total - .6)): print(f'{n:18s}', m.level(a, b))
