#!/usr/bin/env python3
"""Sound for "Messages in Two Languages": a perfect message nobody understands, and an old radio. No music at "cancel ho gaya hai". Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('two-languages', 2.8, shared=('ai-can-cannot', 'ask-well', 'keep-data-safe', 'two-languages', 'roster-draft', 'report-to-actions', 'train-and-quiz', 'date-first', 'fresh-display', 'keep-people', 'three-numbers', 'tempers-rise', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -55) # the room is never completely silent
hit('ping', S('a1', .2), -27); hit('fold', W('a1', 'हर', -.1), -33, .6); hit('error', S('i1', -.35), -31, .5); hit('radiodial', W('b1', 'radio', -.2), -28, 1.5, fout=.3); hit('door', S('j1', -.9), -31, 1.0); hit('steps', S('j1', -.6), -33, 1.0, fout=.4)
marks(('d1', 'क्या'), ('d1', 'कब'), ('d1', 'हम'), ('d1', 'किसे'), ('d3', 'मत'), ('d3', 'ख़ुद'), ('g1', 'Hinglish'), ('g1', 'English')); hit('typing', S('d2', -.1), -31, 1.6, fout=.3); hit('aichime', W('d2', 'Hinglish', -.35), -27); hit('ping', S('i2', -.3), -26); hit('tag', W('d4', 'अगर', -.1), -30)
hit('doorbell', W('e1', 'bell', -.1), -25, 1.6, fout=.4); hit('radiodial', W('e1', 'शाम', .1), -27, 1.4, fout=.3); hit('chime', E('g2', .1), -32, 1.2)
tune('bigwords', .15, S('j1', -.6), -25, fin=.4, fout=1.0); tune('plainwords', S('c2', -.4), E('d4', .5), -27, fin=1.0, fout=1.2); m.finale('oldradio', W('e1', 'शाम', .4), -21, fin=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('i1')), ('gift', S('b1'), E('b1')), ('cancelled', S('j1'), E('r1')), ('aloud', S('c1'), E('c2')), ('four', S('d1'), E('d4')), ('radio', S('e1'), E('j2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
