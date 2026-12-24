#!/usr/bin/env python3
"""Sound for "Old Gold Exchange": a message, thirty-five years late.
Music and effects: ElevenLabs. Sunita ji's wish, the reading of the message and "main roz der se ghar aata tha" have no music."""
from mixkit import Mix
m = Mix("old-gold-exchange", 5.4, shared=("gold-in-plain-words", "show-the-hallmark", "silver-diamonds-stones", "explain-every-line", "weddings-and-families", "loyalty-programme", "handover-at-billing", "specs-into-benefits")); S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
def last(name, a, dB, full, **k): end = m.total - .05; tune(name, a, end, dB, max(0, full - (end - a)), fout=.8, **k)
bed('fashionstore', .1, S('b6', -.45), -47, fin=.2, fout=.5); bed('parkday', S('b6', -.45), W('b6', 'अपना', -.3), -45, fin=.3, fout=.4); bed('fashionstore', W('b6', 'अपना', -.3), m.total - .5, -47, fin=.4)
hit('ringput', S('a1', -.25), -23); hit('torchmelt', S('a2', -.35), -26, fout=.6); hit('closeddoor', S('b1', -.35), -22); hit('banglesclink', W('b3', 'शादी', -.15), -24); hit('papersheet', W('v1', 'सब', -.30), -25); hit('heartstop', W('v2', 'melt', .0), -21)
hit('chime', S('c1', -.80), -29); hit('chainput', W('c1', 'एक', -.20), -24)
hit('scalebeep', W('e1', 'scale', .1), -25, dur=.8); hit('scalebeep', W('e1', 'weight', -.12), -23, dur=.9); hit('penlines', W('e1', 'लिख', -.15), -25, dur=.8); hit('goldtester', S('e2', -.20), -25); hit('tick', W('e2', 'screen', -.12), -26); hit('laddooput', S('e3', -.20), -27); hit('scalebeep', W('e3', 'weigh', -.05), -26, dur=.8); hit('penlines', W('e3', 'लिखिए', -.15), -25, dur=.8)
hit('torchmelt', S('e4', -.30), -28, dur=2.2, fout=.6); hit('penlines', W('e4', 'approval', .05), -24, dur=.9); hit('goldpour', S('e5', -.35), -26); hit('scalebeep', W('e5', 'weight', -.05), -26, dur=.8); hit('penlines', W('e5', 'reason', -.15), -25, dur=.8)
hit('loupeopen', S('b5', -.20), -23); hit('heartstop', W('b5', 'रुक', .0), -20); hit('loupeopen', S('v6', -.85), -27); hit('bikebell', S('b6', -.20), -28); hit('closeddoor', S('b7', -.55), -25); hit('torchmelt', W('b7', 'तो', -.25), -25, fout=.6)
hit('papersheet', S('g1', -.55), -26); [hit('tick', W('g1', w, -.10), -26) for w in ('weight', 'deduction', 'colleague')]; hit('chainput', W('h1', 'Ring', -.15), -26); hit('ringput', E('j4', .45), -21)
tune('insideroom', .15, S('s1', -.6), -26, 0, fin=.25, fout=.9)
tune('infrontofyou', S('v3', -.4), W('b5', 'और', .05), -27, 0, fin=.8, fout=.6)
tune('gharjaldi', S('b6', -.9), S('j3', -.8), -27, 0, fin=.9, fout=.9); last('gharjaldi', E('j3', .3), -25, 50.0, fin=1.0)
LEVELS = (('opening', S('a1'), E('a2')), ('back room', S('b1'), E('b3')), ('melted', S('s1'), E('b4')), ('Joshi ji', S('c1'), E('v3')), ('sheet', S('e1'), E('e5')), ('he stops', S('b5'), E('v5')), ('wife', S('j2'), E('v6')), ('postman', S('b6'), E('b6')), ('late', S('j3'), E('j3')), ('melted too', S('b7'), E('b7')), ('practice', S('g1'), E('g1')), ('delivered', S('h1'), E('j4')), ('end', E('j4'), m.total - .6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in LEVELS: print(f'{n:18s}', m.level(a, b))
