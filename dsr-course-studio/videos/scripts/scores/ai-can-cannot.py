#!/usr/bin/env python3
"""Sound for "What AI Can and Can't Do": a closed shutter and a message nobody wrote. No music while Meera and Vikram speak. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('ai-can-cannot', 2.8, shared=('ai-can-cannot', 'ask-well', 'keep-data-safe', 'two-languages', 'roster-draft', 'report-to-actions', 'train-and-quiz', 'date-first', 'fresh-display', 'keep-people', 'three-numbers', 'tempers-rise', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('street', .3, S('b1', -.7), -46, .6, .6); bed('street', S('m1', -.6), S('c1', -.6), -48, .4, .5); bed('street', S('e1', -.7), S('e2', -.7), -47, .5, .5)
hit('ping', S('a2', -.45), -26); hit('typing', W('b1', 'हमारे', -.2), -29, 2.4, fout=.3); hit('aichime', S('i1', -.25), -25); hit('whoosh', W('b2', 'भेज', -.1), -29); hit('error', W('b2', 'नौ', .2), -28, .5)
hit('aichime', W('c1', 'लिख', -.1), -30); marks(('d1', 'Draft'), ('d1', 'short'), ('d1', 'Translation'), ('d1', 'नए'), ('d4', 'Draft'), ('d4', 'Check')); [hit('stamp', W('d2', w, -.1), -27, .4) for w in ('facts', 'prices', 'law')]
hit('shutterup', W('e1', 'दोबारा', .0), -23, 2.6, fout=.4); hit('chime', E('m2', .05), -31, 1.2); hit('typing', S('e2', -.2), -30, 2.2, fout=.3); hit('tick', W('e2', 'सिर्फ़', -.1), -31, 1.6, fout=.3); hit('error', W('g1', 'एक', -.02), -29, .5)
tune('nineforty', .15, S('m1', -.4), -25, fin=.4, fout=1.0); tune('surebutwrong', S('d1', -.5), E('d4', .5), -28, fin=1.0, fout=1.2); m.finale('reopened', S('e1', -.5))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('message', S('b1'), E('b2')), ('she and he', S('m1'), E('k1')), ('guess', S('c1'), E('c1')), ('good, bad', S('d1'), E('d4')), ('shutter', S('e1'), E('m2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
