#!/usr/bin/env python3
"""Sound for "Ask Well": four words, a page nobody reads, and tea in the morning. No music while Nikhil asks his question. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('ask-well', 2.8, shared=('ai-can-cannot', 'ask-well', 'keep-data-safe', 'two-languages', 'roster-draft', 'report-to-actions', 'train-and-quiz', 'date-first', 'fresh-display', 'keep-people', 'three-numbers', 'tempers-rise', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -55) # the room is never completely silent
hit('typing', W('a1', 'Staff', -.3), -29, 1.6, fout=.3); hit('aichime', S('a2', .1), -27); hit('pagedrop', W('a2', 'और', -.1), -27); hit('fold', S('i1', -.3), -31, .7)
hit('steps', S('c1', -.2), -32, 1.6, fout=.4); hit('typing', S('c2', .1), -32, 1.6, fout=.3); marks(('d1', 'कौन'), ('d2', 'आपको'), ('d3', 'Facts'), ('d4', 'Format'), ('d4', 'Language')); hit('aichime', S('i2', -.35), -26)
hit('typing', W('e1', 'इसे', -.4), -30, 2.0, fout=.3); hit('pagedrop', S('e2', -.3), -28); hit('steps', W('e2', 'पूरी', -.3), -30, 1.8, fout=.5); hit('teacups', E('e2', .2), -28); marks(('g1', 'एक'), ('g1', 'उसे'), ('g1', 'improve')); hit('chime', E('g2', .1), -32, 1.2)
tune('fourwords', .15, E('h1', .3), -25, fin=.4, fout=1.0); tune('firstday', S('c1', -.6), E('i2', .5), -27, fin=1.2, fout=1.2); m.finale('morningtea', S('e1', -.4))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('page', S('i1'), E('h1')), ('question', S('k1'), E('k1')), ('first day', S('c1'), E('c2')), ('five', S('d1'), E('d4')), ('tea', S('h2'), E('k2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
