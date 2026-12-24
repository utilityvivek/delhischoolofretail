#!/usr/bin/env python3
"""Sound for "Five Steps for Any Complaint: a phone that does not ring. Silence before the question that Harpreet asks." Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('five-steps', 2.8, shared=('real-want', 'five-steps', 'words-help', 'return-law', 'say-no', 'crosses-line', 'after-customer', 'ai-can-cannot', 'ask-well', 'keep-data-safe', 'two-languages', 'roster-draft', 'report-to-actions', 'train-and-quiz', 'date-first', 'fresh-display', 'keep-people', 'three-numbers', 'hard-talk', 'tempers-rise', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, d), v, .45) for a, w, d in [(*z, -.05)[:3] for z in q]]
bed('homeday', .3, S('b1', -.6), -50, .6, .6); bed('store', S('b1', -.6), S('t3', -.8), -50, .6, .6); bed('store', S('e3', -.5), m.total - 3., -52)
hit('plates', .45, -31, 1.2, fout=.4); hit('tick', W('a1', 'खाने', -.1), -31, 1.6, fout=.3); hit('fold', S('b1', -.6), -30, .6); hit('whoosh', W('b2', 'दोनों', -.3), -31); hit('heart', S('h1', -.6), -29, 1.2, fout=.3); hit('error', W('c1', 'कोई', -.1), -28, .5)
hit('breath', W('d1', 'गहरी', -.1), -30); marks(('d1', 'calm', -.3), ('d2', 'पूरी'), ('d2', 'अठहत्तर'), ('d3', 'sorry'), ('d4', 'कौन'), ('d4', 'नाम'), ('d4', 'time'), ('d5', 'सब'), ('e1', 'नहीं', -.15), ('g1', 'time'), ('g2', 'यह'), ('g2', 'promise', -.45))
hit('phonebuzz', S('t3', -.75), -22, 1.2); hit('handset', W('t3', 'part', -.25), -31, .6); hit('chime', W('g2', 'promise', .35), -31, 1.2)
tune('waiting', .15, S('h1', -.8), -25, fin=.4, fout=1.2); tune('fivesteps2', S('d1', -.5), E('d5', .6), -28, fin=1.0, fout=1.2); m.finale('promisekept', S('s2', -.4), -22, fin=1.0)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('phone', S('a1'), E('a2')), ('one line', S('b1'), E('b2')), ('who?', S('h1'), E('h1')), ('steps', S('d1'), E('d5')), ('five o clock', S('e1'), E('t3')), ('finale', S('s2'), m.total - 1)): print(f'{n:14}', m.level(a, b))
