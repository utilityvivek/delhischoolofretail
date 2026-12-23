#!/usr/bin/env python3
"""Sound for "Your Pay Slip and Your First 90 Days": a worried sum at night, a slip that slowly makes sense, and the
theme from the station run when a familiar face stands at the door. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('pay-slip', 2.2, shared=('first-customer', 'shelf-ready', 'billing-counter', 'speak-up')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def steps(t, dur, v=-31, pan=0., skip=0.): hit('steps', t, v, dur, skip, pan, fout=.15)
bed('night', 2.0, S('b1', -.7), -44, .8, .3); bed('store', S('b1', -.7), S('q1', -1.0), -52, .3, .3); bed('night', S('q1', -1.0), S('m1', -1.0), -45, .3, .4); bed('store', S('m1', -1.0), S('r6', -1.1), -47, .4, .4)
bed('night', S('r6', -1.1), S('d1', -1.0), -45, .3, .3); bed('morning', S('d1', -1.0), S('r8', -.8), -40, .3, .4); bed('store', S('r8', -.8), S('e1', -.9), -47, .4, .3); bed('street', S('e1', -.9), S('e2', -2.9), -42, .3, .4); bed('store', S('e2', -2.9), m.total - 3.5, -54)
hit('whoosh', .1, -27); hit('whoosh', 2.25, -27)
# ---- the sum
hit('marker', W('a1', 'एक', 0), -27); [hit('marker', W('a1', 'ग़लतियों', d), -30) for d in (-.3, .2, .7)]; hit('pen', S('a2', -.1), -34, 1.8)
hit('put', W('b1', 'अठारह', -.25), -28); hit('ping', S('b2', -.15), -21); hit('phone', S('b2', .0), -34, .5); hit('thud', E('b2', .3), -27)
hit('put', W('q1', 'सैलरी', .1), -32); steps(S('b3', -.05), 2.4, -35, .3); hit('pen', S('b4', .3), -31, 1.9)
for w, n in (('उसने', 1), ('उसने', 2), ('उसने', 3)): hit('whoosh', W('b5', w, -.2, n), -31)
hit('crinkle', W('b5', 'एक्सपायर्ड', .1), -29); hit('bag', W('b5', 'बैग', -.1), -28); hit('marker', W('b6', 'पैसे', -.1), -28)
# ---- the slip
hit('heart', E('m2', .15), -30, 1.4, fout=.5); hit('fold', S('m5', -.35), -27, .8); hit('tag', W('m5', 'ग्रॉस', -.05), -27); hit('tag', W('m6', 'पी', -.05), -27)
[hit('coin', S('m7', .5 + i * .35), -25 - i) for i in range(3)]; [hit('coin', W('m7', 'कंपनी', .2 + i * .35), -25 - i, pan=.2) for i in range(3)]
hit('tag', W('m8', 'ई', -.05), -27); hit('chime', W('m9', 'इलाज', .1), -30)
hit('marker', W('c1', 'कटौती', .0), -26); hit('marker', W('c1', 'कटौती', .4), -27); hit('marker', W('c1', 'कटौती', .8), -27)
hit('tag', W('c2', 'बारह', -.05), -28); hit('tag', W('c2', 'एक', -.05), -28); hit('tag', W('c2', 'सोलह', -.1), -26); [hit('put', W('c3', w, -.05), -30) for w in ('यू', 'ई', 'इंसेंटिव')]; hit('pen', W('c3', 'इन'), -33, 1.8)
# ---- this week; the ninety days
steps(S('d1', -.9), 3.2, -31, -.1); hit('chime', W('d1', 'के', .2), -31); hit('pen', E('r8', .2), -33, 1.6)
hit('pen', S('d3', .4), -34, 1.4); hit('put', W('d3', 'साठ', .1), -30); hit('scan', W('d3', 'नब्बे', .2), -30); hit('printer', W('d3', 'नब्बे', .9), -33, 1.0)
# ---- a familiar face
steps(S('e1', -.6), 4.2, -30, -.2); hit('door', W('e1', 'पैंतालीस', .1), -28); hit('rewind', E('s2', .2), -29, .6); hit('pavement', E('s2', .35), -29, 1.1, fout=.3)
steps(E('r10', .5), 1.0, -31); hit('locker', S('e2', -2.6), -27); hit('marker', S('e2', -1.75), -29)
hit('marker', W('e2', 'आपका'), -30); hit('stamp', W('e2', 'पूरा', .12), -20)
# ---- music
tune('worry', .15, S('q1', -.8), -26, 0., fin=.4, fout=1.2)
tune('worry', S('b4', -.9), S('m1', -.4), -27, 25., fin=.8, fout=1.2)
tune('clear', S('m4', -.2), S('r5', -.2), -28, 0., fin=.6, fout=1.2)
tune('care', E('r5', .1), S('c2', -.3), -26, 0., fin=.8, fout=1.0)
tune('clear', S('c2', -.4), S('r6', -.7), -28, 26., fin=.4, fout=1.0)
tune('grow', E('r7', -.6), S('e1', -.3), -26, 0., fin=.8, fout=1.2)
a = S('s2', -.3); tune('breath', a, m.total - .1, -24, max(0., 44. - (m.total - .1 - a)), fin=1.2, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
print(' '.join(f'{n}:{m.level(a, b)}' for n, a, b in (('sum', S('a1'), E('a2')), ('home', S('q2'), E('q2')), ('list', S('b5'), E('b5')), ('slip', S('m6'), E('m6')), ('maa?', S('r5'), E('r5')), ('c1', S('c1'), E('c1')), ('hospital', S('d1', -.9), S('d1')), ('days', S('d3'), E('d3')), ('flash', E('s2', .3), E('s2', 1.5)), ('locker', S('e2', -2.5), S('e2', -.4)), ('end', E('e2', .5), m.total - 1))))
