#!/usr/bin/env python3
"""Sound for "Open the Counter": payments that never arrive, a sheet that says they were checked, and six real checks.
Music and effects: ElevenLabs. Silence belongs to Rohit's answer."""
from mixkit import Mix
m = Mix('open-the-counter', 2.2, shared=('first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def steps(t, dur, v=-31, pan=0.): hit('steps', t, v, dur, 0, pan, fout=.15)
bed('store', 2.2, S('h1', -.4), -46); bed('store', S('h1', -.8), S('d1', -.5), -58); bed('store', S('d1', -.9), S('e2', 6.5), -46); bed('store', S('f2', -.4), m.total - 3., -47); hit('whoosh', .1, -27); hit('whoosh', 2.25, -28)
# ---- nine payments, no money
hit('whoosh', W('a1', 'इस', -.3), -33); hit('paid', W('a1', 'पेमेंट', .1), -23); [hit('tick', S('a2', -.02) + .13 * i, -33 + i * .5) for i in range(9)]; hit('thud', W('a2', 'पर', -.1), -20); hit('fold', S('a3', -.2), -31, .5); hit('marker', W('a3', 'QR', -.05), -27); hit('marker', W('a3', 'नीचे'), -27)
# ---- that morning
hit('rewind', S('b1', -1.0), -25); hit('whoosh', S('b2', -.45), -32); [hit('pen', W('b3', 'शीट', .06 + .30 * i), -25, .22) for i in range(6)]
# ---- a quarter past twelve
hit('door', S('c1', -.7), -29, 1.8, pan=-.4); hit('chime', S('c1', -.5), -25, pan=-.3); steps(S('c1', .2), 1.8, -32, .3); hit('whoosh', W('k1', 'मेरे', -.15), -33); hit('marker', W('k1', 'किसी', -.05), -26); hit('peel', W('c3', 'अपना', -.15), -22, 1.7); hit('fold', S('h1', -.75), -28, .6)
# ---- six checks
hit('door', S('d1', -.8), -31, 1.6, pan=.4); hit('notes', W('m4', 'काउंटर'), -26, 1.2); hit('notes', W('m4', 'रखा'), -27, 1.0); hit('coin', W('m4', 'उसे', .1), -29); hit('notes', S('m5'), -28, .8); hit('notes', W('m5', 'आप', -.1), -28, .8); hit('pen', E('m6', .66), -23, .25)
hit('keys', W('d2', 'यूज़र', -.05), -26, 1.3); hit('tap', W('d2', 'किया', .02), -21); hit('printer', W('d3', 'एक', -.05), -25, 2.0); hit('bottle', W('d4', 'एक', .3), -30); hit('scan', W('d4', 'स्कैन', .0, 2), -22); hit('soundbox', S('x1', -.42), -21)
hit('slide', W('m7', 'ऊपर'), -31, .8); hit('whoosh', W('m7', 'फिर'), -33); hit('tap', W('m7', 'स्कैन', .25), -23); hit('marker', W('m7', 'नाम', -.15), -27); hit('pen', S('d6', -1.13), -24, .55); hit('pen', W('d6', 'दोनों', .1), -24, .55); hit('door', W('d6', 'और'), -27, 1.8, pan=-.4); hit('chime', W('d6', 'और', .1), -23, pan=-.3)
# ---- nobody knows; and a true night
hit('crinkle', S('e1', -.5), -30, .9); bed('nightst', S('f1', -.95), S('f2', -.4), -40, .5, .5); [hit('shutter', W('f1', 'एक', -.03 + .30 * i), -22, pan=(0, -.3, .3, -.6, .6)[i]) for i in range(5)]
[hit('pen', W('f2', 'यही', .04 + .24 * i), -27, .2) for i in range(6)]; hit('pen', W('f2', 'साइन', -.33), -26, .4); hit('pen', W('f2', 'साइन', .17), -26, .4); hit('pen', E('f3', .22), -20, .3)
# ---- music
tune('trace', .15, E('b4', .7), -26, fin=.4, fout=.9); tune('trace', S('c1', -.8), S('h1', -.5), -27, 10., fin=.6, fout=1.0); m.dip(W('c2', 'वो', -.2), E('c2', .4), -16, .25)
tune('mirror', S('m2', -.7), E('c5', .8), -27, fin=1.0, fout=.9); tune('check', S('d1', -.9), E('d6', .6), -26, fin=.4, fout=1.0); tune('mirror', S('e1', -.6), S('f1', -.7), -27, 12.5, fin=.9, fout=.8); tune('trace', S('f1', -.7), S('f2', -.3), -28, 30., fin=.5, fout=.5); a = S('f2', -.3); tune('mirror', a, m.total - .1, -25, max(0., 40. - (m.total - .1 - a)), fin=.8, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('hook', S('a1'), E('a2')), ('ticks', W('b3', 'शीट'), E('b3')), ('silent box', W('c2', 'वो'), E('c2')), ('his answer', S('c4'), E('r2')), ('she too', S('m2'), E('m3')), ('checks', S('d2'), E('d4')), ('night', S('f1'), E('f1')), ('end', E('f3', .5), m.total - 1)): print(f'{n:14}{m.level(a, b):7}')
