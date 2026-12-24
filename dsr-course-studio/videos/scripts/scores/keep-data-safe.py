#!/usr/bin/env python3
"""Sound for "Keep Data Safe": one button, twenty-nine people and line fourteen. Silence when Neha finds her own name. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('keep-data-safe', 2.8, shared=('ai-can-cannot', 'ask-well', 'keep-data-safe', 'two-languages', 'roster-draft', 'report-to-actions', 'train-and-quiz', 'date-first', 'fresh-display', 'keep-people', 'three-numbers', 'tempers-rise', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -55) # the room is never completely silent
hit('heartlow', S('a1', .9), -25); hit('heartlow', S('a2', -.4), -25); hit('heartlow', S('a2', 2.2), -26); hit('typing', W('b1', 'नेहा', .4), -29, 2.2, fout=.3); hit('tag', W('b1', 'paste', -.05), -27); hit('heartlow', W('b2', 'चौदहवीं', -.1), -23); hit('heartlow', W('b2', 'चौदहवीं', 1.2), -24)
hit('wipeaway', W('c1', 'delete', .0), -23); [hit('stamp', W('d1', w, -.1), -27, .4) for w in ('नाम', 'Phone', 'Staff', 'Salary', 'sales')]; marks(('d2', 'Staff'), ('d3', 'Digital'), ('d3', 'तेरह')); hit('typing', W('e1', 'Staff', -.1), -30, 2.4, fout=.3); hit('aichime', W('e1', 'Summary', -.05), -26); hit('wipeaway', W('g1', 'private', -.1), -26); hit('chime', E('g2', .1), -32, 1.2)
tune('onebutton', .15, S('b3', -.3), -25, fin=.4, fout=1.4); tune('neverpaste', S('c1', -.4), E('d4', .5), -28, fin=1.0, fout=1.2); m.finale('ownname', S('e1', -.6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('list', S('b1'), E('b2')), ('her line', S('b3'), E('n1')), ('deleted', S('c1'), E('k1')), ('never', S('d1'), E('d4')), ('new list', S('e1'), E('e2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
