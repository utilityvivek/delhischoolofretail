#!/usr/bin/env python3
"""Sound for "Rosters and Checklists": an empty counter, one letter and two people called S. A light riddle. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('roster-draft', 2.8, shared=('ai-can-cannot', 'ask-well', 'keep-data-safe', 'two-languages', 'roster-draft', 'report-to-actions', 'train-and-quiz', 'date-first', 'fresh-display', 'keep-people', 'three-numbers', 'tempers-rise', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, S('b1', -.5), -49); bed('store', S('e1', -.7), S('e2', -.5), -49)
hit('boardmarker', W('a1', 'S', -.1), -24); hit('tag', S('a2', .1), -30); hit('tag', W('a2', 'और', .1), -30); hit('aichime', S('b1', .7), -27); hit('error', W('c2', 'K', .2), -29, .5); hit('error', W('c2', 'R', .2), -29, .5); hit('error', W('c2', 'Saturday', .2), -29, .5)
marks(('d1', 'Shifts'), ('d1', 'Weekly'), ('d1', 'Busy'), ('d1', 'initials'), ('d2', 'Hours'), ('d2', 'Weekly'), ('d2', 'fairness'), ('d4', 'जोड़िए'), ('e2', 'दो'), ('e2', 'पच्चीस'), ('e2', 'पाँच'), ('e2', 'बीस')); hit('typing', S('d2', -.2), -31, 1.6, fout=.3); hit('switch', W('h2', 'light', -.05), -27); hit('switch', W('h2', 'light', .45), -27)
hit('boardmarker', S('s1', .5), -29); hit('cupdown', W('u1', 'tea', -.05), -28); hit('error', W('g1', 'ढूँढिए', -.05), -30, .5); hit('chime', E('g2', .1), -32, 1.2)
tune('twoletters', .15, E('c2', .3), -24, fin=.4, fout=1.4); tune('threechecks', S('d1', -.4), E('d4', .6), -27, fin=1.0, fout=1.2); m.finale('twos', S('e1', -.6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('initials', S('b1'), E('h1')), ('mistakes', S('c1'), E('c2')), ('checks', S('d1'), E('d3')), ('light', S('h2'), E('h2')), ('two S', S('s1'), E('u1')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
