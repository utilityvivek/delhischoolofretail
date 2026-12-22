#!/usr/bin/env python3
"""Sound for "Your First Customer": four pieces of music (morning, her view, learning, evening), room sound and
effects on the action. Music and effects: ElevenLabs. The uneasy tune of her view comes back when she does."""
import os
from mixkit import Mix
m = Mix('first-customer', 1.9); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
have = lambda n: os.path.exists(m.d / f'music/{n}.mp3')
def steps(t, dur, v=-30, pan=0., skip=0.): hit('steps', t, v, dur, skip, pan, fout=.15)
def ticks(a, n, step, v=-27): [hit('tick', a + i * step, v, .2, 1.0 if i % 2 else 0, fout=.06, exact=False) for i in range(n)]
# ---- room
bed('store', 2.2, E('k8', 1.4), -45); bed('store', S('n13', -1), m.total - 3.5, -47)
hit('whoosh', .1, -27); hit('whoosh', 2.25, -26)
# ---- 1 · morning, as Rohit saw it
hit('door', E('n1', .3), -31, 1.6, pan=-.4); hit('chime', E('n1', .5), -27, pan=-.3); steps(E('n1', .55), 1.0, -34, -.3); hit('run', E('n1', 1.0), -24, 1.0, pan=.3)
steps(E('c1', .5), 1.3, -33); hit('hangers', E('c1', 1.55), -28, 1.2, pan=.25); hit('fold', E('c1', 2.05), -32, .9); hit('hangers', E('k2', .95), -32, .6, pan=.2); steps(E('k2', 1.25), 1.6, -33, -.3)
# ---- 2 · the same seconds, through her eyes
hit('rewind', E('n2', .1), -24); hit('whoosh', W('n3', 'कस्टमर', .1), -27); hit('run', S('k1x', -.95), -20, 1.0); hit('thud', S('k1x', -.14), -20)
steps(S('n4', -.5), 1.1, -30, .2); steps(S('n4', -.36), 1.15, -28, -.35, 1.2); steps(W('n4', 'रोहित', .05), 1.4, -30, .3, .5); steps(W('n4', 'रोहित', .2), 1.45, -27, -.2, 2.)
hit('phone', E('n4', .6), -25, 2.4); hit('phone', E('n4', 2.6), -30, 1.5, skip=.6)
hit('fold', S('n7', -.3), -28, .8); hit('thud', W('n7', 'साठ'), -19); hit('marker', W('n7', 'साठ', .55), -25); steps(W('n8', 'चली', -.3), 1.8, -30, -.4); hit('door', W('n8', 'चली', -.3), -32, 2.2, pan=-.4)
# ---- 3 · Neha plays Rohit
steps(E('m1', .15), .55, -33, -.2); hit('run', E('m1', .82), -23, 1.0, pan=-.1); hit('heart', E('k3', .45), -29, 2.0, fout=.6)
ticks(S('n9'), 3, 1.0); steps(S('n9', -.6), 1.7, -35, -.3); ticks(S('n10'), 12, .5167, -30); hit('fold', W('n10', 'थोड़ा'), -32); steps(W('n10', 'तीन', .25), 2.8, -35, .2); hit('hangers', W('n11', 'रुक', .1), -31, 1.3, pan=.25); hit('fold', W('n11', 'उठाया'), -32, 1.)
# ---- 4 · three answers he kept in
for k in ('k6', 'k7', 'k8'): hit('marker', E(k, .12), -23)
hit('whoosh', S('k7', -.75), -31); hit('whoosh', S('k8', -.75), -31); steps(E('k8', .75), .7, -33, .2)
# ---- 5 · 6:40
hit('door', W('n13', 'दरवाज़ा', .1), -27, pan=-.4); hit('chime', W('n13', 'दरवाज़ा', .4), -26, pan=-.3); hit('street', W('n13', 'दरवाज़ा', .15), -30, 5.0, fin=.4, fout=2.6, exact=False); steps(W('n13', 'दरवाज़ा', .4), 1.8, -31, -.3)
hit('heart', E('n14', .35), -23, 2.5, fout=.7); steps(E('k9', .5), 3.9, -32, .2); hit('fold', E('k9', .7), -33)
ticks(S('n15', -.75), 12, .3667, -25); hit('hangers', E('n15', .4), -28, 1.2, pan=.25); hit('fold', E('n15', .95), -31, 1.); steps(E('n15', 1.8), 1.4, -31, -.2)
hit('heart', E('c2y', .25), -22, 4.4, fout=1.0)                      # no music here: only her question and his heart
hit('fold', E('k11', .75), -27, .8); hit('thud', E('k11', 1.75), -20); steps(W('k12', 'आइए', .05), 2.2, -31, -.15); steps(W('k12', 'आइए', .2), 2.1, -32, .2, 1.4); hit('hangers', S('c3', -.5), -30, 1.1, pan=.2)
hit('whoosh', W('c3', 'उनकी', -.2), -28); hit('whoosh', W('c3', 'सिर्फ़', -.3), -32); steps(E('c4', .4), 1.0, -33); steps(E('c4', 1.5), 1.2, -32, -.3, 1.); hit('door', E('c4', 2.0), -30, 2.4, pan=-.5); hit('chime', E('c4', 4.1), -29, pan=-.4); hit('street', E('c4', 2.1), -35, 3.0, fin=.4, fout=1.2, exact=False)
# ---- 6 · your turn
hit('fold', S('n17', -.7), -33, .7)
for t in (S('n17'), W('n17', 'पाँच'), W('n17', 'नमस्ते'), W('n17', 'बेचना')): hit('marker', t, -32)
# ---- music
if have('morning'): m.repeat('morning', 14, 4.8); tune('morning', .15, E('n2', .12), -25, fin=.1, fout=.12)
if have('her-view'): tune('her-view', S('n3', .3), E('n8', 1.6), -28, fin=1.4, fout=1.6); tune('her-view', W('n13', 'दरवाज़ा', .9), E('c2y', .1), -30, 4., fin=1.8, fout=.5)
if have('learning'): tune('learning', S('m1', -.8), E('k8', 1.4), -26, fin=.6, fout=1.6); m.dip(E('k3', .1), S('n9', -.15), -16)
if have('evening'): L = 54.; a = S('k11', -.1); tune('evening', a, m.total - .1, -25, max(0., L - (m.total - .1 - a)), fin=1.2, fout=.8); m.dip(E('k11', .5), E('k11', 1.75), -9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('logo', .3, 2.2), ('opening gap', E('n1', .2), S('k1')), ('under narrator', S('n2'), E('n2')), ('phone', E('n4', .6), S('n5')), ('realises', E('k3', .4), S('n9', -.3)), ('tension', E('n14', .3), S('k9')), ('no music', E('c2y', .2), E('n16', 1.)), ('goodbye', E('c4', 1.6), S('m7', -.4)), ('last line', S('k14'), E('k14')), ('end', E('n17', .5), m.total - 1)): print(f'{n:15}{m.level(a, b):7}')
