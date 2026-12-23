#!/usr/bin/env python3
"""Sound for "Helping Customers Decide: Soft Closing". Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('soft-closing', 3.0, shared=('close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune   # start of a line, end of a line, a word; room sound, effect, music
bed('store', 2.2, m.total - 3., -50); hit('whoosh', .1, -27)
# tune('worry', .15, S('r1', -.7), -24, fin=.3, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
