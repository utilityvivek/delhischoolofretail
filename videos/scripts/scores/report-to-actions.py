#!/usr/bin/env python3
"""Sound for "From Report to Three Actions": a note on a door, a wrong eighteen percent, and two stories. No music when the note is gone. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('report-to-actions', 2.8, shared=('ai-can-cannot', 'ask-well', 'keep-data-safe', 'two-languages', 'roster-draft', 'report-to-actions', 'train-and-quiz', 'date-first', 'fresh-display', 'keep-people', 'three-numbers', 'tempers-rise', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -55) # the room is never completely silent
hit('steps', .5, -32, 1.4, fout=.4); hit('fold', W('a1', 'Papa', -.2), -30, .6); hit('typing', W('b1', 'Numbers', -.1), -30, 2.4, fout=.3); hit('typing', W('b2', 'सिर्फ़', .0), -30, 2.2, fout=.3); hit('aichime', S('i1', -.3), -26); hit('error', W('c1', 'गलत', .0), -28, .5); [hit('calcbeep', W('c1', w, -.05), -28) for w in ('चार', 'तीन', 'पंद्रह')]
marks(('d1', 'सिर्फ़'), ('d1', 'Sales'), ('d1', 'bills'), ('d1', 'footfall'), ('d2', 'तीन'), ('d3', 'तीन'), ('e1', 'कल'), ('e2', 'एक'), ('e2', 'पंद्रह'), ('g1', 'तीन'), ('g1', 'हर')); hit('calcbeep', S('d4', .9), -28); hit('ping', W('e1', 'सही', -.1), -30)
hit('steps', W('e2', 'और', -.1), -31, 1.8, fout=.5); hit('doorsoft', E('e2', .2), -27); hit('chime', E('g2', .1), -32, 1.2)
tune('paperchit', .15, S('i1', -.4), -23, fin=.4, fout=1.0); tune('threereasons', S('c1', -.4), E('d2', .5), -28, fin=1.0, fout=.9); tune('threereasons', S('d3', -.6), W('e2', 'और', -.2), -28, 7.5, fin=.9, fout=1.4); m.finale('twostories', S('t1', -.3), -22, fin=.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('door', S('a1'), E('a2')), ('every night', S('b1'), E('b2')), ('answer', S('i1'), E('k1')), ('fifteen', S('c1'), E('c2')), ('steps', S('d1'), E('d4')), ('no note', W('e2', 'और'), E('e2')), ('story', S('t1'), E('k2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
