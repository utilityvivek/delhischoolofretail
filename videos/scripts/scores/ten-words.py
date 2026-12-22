#!/usr/bin/env python3
"""Score for "10 Words Everyone Uses": a nervous, playful pluck, a clock that runs to ten, one held
breath when Rohit nearly pretends again, and the diary's own small tune."""
from kit import Score
s = Score('ten-words', 1.8); S, E, W = s.S, s.E, s.W
TUNE = [('E5', 0), ('G5', .42), ('A5', .84), ('G5', 1.5), ('E5', 1.92), ('D5', 2.6), ('C5', 3.1)]   # belongs to the diary
def tune(t, v=.5, n=7, stretch=1.0): [s.piano(a, t + b * stretch, v, 3.5) for a, b in TUNE[:n]]
def walk(a, b, step, bars, v=.6, tick=True):
    s.every(a, b, step, lambda t, k: (s.pluck(bars[(k // 4) % len(bars)][k % 4], t, v), s.low(t, v * .4, 60, .3) if k % 4 == 0 else None, s.click(t, .2, 1500) if tick and k % 2 else None))
C = [('C3', 'E4', 'G3', 'E4'), ('A2', 'E4', 'A3', 'C4'), ('F2', 'C4', 'A3', 'C4'), ('G2', 'D4', 'B3', 'F4')]
s.pad(['C3', 'G3', 'E4'], .1, 2.2, .8, .6, 1.)
# Neha's burst, then the smile that knows nothing
s.every(S('k1') - .1, E('k1'), .2, lambda t, k: s.pluck(['C4', 'E4', 'G4', 'B4', 'C5', 'B4', 'G4', 'E4'][k % 8], t, .5)); s.pluck('C5', E('k2') + .1, .8); s.pluck('G4', E('k2') + .3, .7)
s.slide('E4', 'A3', S('n1') + .5, .7, .7); s.pad(['A2', 'E3', 'G3'], S('n2') - .2, E('n2') - S('n2') + .3, .6, .6, 1.); s.piano('E5', E('n2') - .5, .4)
walk(S('n3') - .3, S('k3') - .6, .3, C, .7)
# "SKU ji?" into an empty store; the mirror; his own back
s.pluck('C5', E('k3') + .35, .9); s.pluck('F#4', E('k3') + .75, .9); walk(S('n5') - .4, W('n5', 3) - .2, .3, C[1:], .6); [s.pluck(n, W('n5', 3) + i * .13, .6) for i, n in enumerate(('E5', 'G5', 'B5', 'E6'))]; s.bell(E('n5') + .1, .6)
walk(S('n6') - .2, S('n6') + .7, .3, C[2:], .6); s.slide('G4', 'C4', W('n6', 5), .5, .6); s.slide('C4', 'F4', W('n6', 5) + .55, .4, .5)
# the diary
s.pad(['F2', 'C3', 'A3', 'E4'], S('n7') - .4, 4., .8, .9, 1.6); tune(S('n7') + .3, .55); s.paper(S('n8') - .3, .9, .6); s.pluck('E5', E('n8') - .2, .6); s.pluck('C5', E('n8') + .05, .6)
walk(S('n9') + .2, E('n13'), .29, C, .62); [s.piano(n, t, .4, 3) for n, t in (('G5', W('n9', 8)), ('E5', W('n9', 16)), ('A5', S('n12')), ('G5', S('n13')))]
s.beep(W('n10', 5) + .5, 1800, .8); s.beep(W('n11', 3), 1800, .8); s.pluck('G5', W('n13', 5), .6)
# the back room and the shelf: the pulse tightens
s.pad(['D3', 'A3'], S('n14') - .3, E('n14') - S('n14') + .3, .8, .5, .8); s.every(S('n14'), E('n14') + .3, .5, lambda t, k: s.click(t, .5)); s.paper(S('k4') - .4, .8); [s.pluck(n, E('k4') + .1 + i * .12, .7) for i, n in enumerate(('C5', 'E5', 'G5'))]
walk(S('n15') - .1, S('n17b') - .4, .27, C, .68); [s.pluck(n, W('n17', 2) + i * .3, .75) for i, n in enumerate(('C5', 'D5', 'E5', 'G5', 'A5', 'C6'))]
s.paper(S('n17b') - .25, .9); tune(S('n17b') + .1, .42, 4); s.pluck('A4', E('n17b') + .1, .8); s.pluck('C5', E('n17b') + .25, .8); s.pluck('F5', E('n17b') + .4, .8)
# whose name is on the roster
s.pad(['F2', 'C3', 'A3'], S('n18') - .4, 3.4, .7, .8, 1.2); tune(S('n18') + .1, .42, 5); s.every(W('n18', 7), S('n19'), .5, lambda t, k: s.click(t, .45))
s.pad(['A2', 'E3', 'C4'], S('n19') - .2, E('n19') - S('n19') + .9, .95, .8, 1.); s.low(W('n19', 6), 1., 46, 1.); s.piano('A3', W('n19', 6), .8, 4)
# 9:59
s.every(S('h1') - .7, S('k6') - .4, .5, lambda t, k: (s.click(t, .7 if k % 2 else .55, 2500), s.low(t, .5, 55, .35) if k % 2 == 0 else None)); [s.paper(S('n20') + d, .8, .35) for d in (-.15, .35, .85, 1.4)]
# held breath: nothing at all from "Ji. Samajh" to his question, and again until the answer
s.piano('F4', E('h2') + .5, .5, 3); s.piano('A4', E('h2') + .8, .5, 3); s.pad(['F2', 'C3', 'A3'], S('h3') - .3, 2.6, .8, .7, 1.2); [s.piano(n, E('h3') + .05 + i * .14, .55, 3) for i, n in enumerate(('C5', 'E5', 'G5', 'C6'))]
# the same sentence, understood
s.every(S('k1b') - .1, E('k1b'), .2, lambda t, k: (s.pluck(['C4', 'E4', 'G4', 'C5', 'E5', 'C5', 'G4', 'E4'][k % 8], t, .55), s.low(t, .35, 60, .3) if k % 4 == 0 else None)); [s.bell(t, .5) for t in (W('k1b', 4), W('k1b', 8), W('k1b', 16))]
[s.piano(n, E('k8') + .1 + i * .12, .6, 3) for i, n in enumerate(('C4', 'G4', 'C5', 'E5', 'G5'))]
s.pad(['F2', 'C3', 'A3', 'E4'], S('m2') - .3, 3., .85, .9, 1.6); tune(W('m2', 1), .5, 7, 1.05); s.pad(['G2', 'D3', 'B3'], W('m2', 9), 2.2, .8, .8, 1.2); [s.pluck(n, E('m3') + .05 + i * .13, .8) for i, n in enumerate(('A4', 'C5', 'F5', 'A5'))]
# word ten, and back on the table
walk(S('n21') - .2, E('n21') + .6, .34, C, .5, False); s.pluck('E4', W('n21', 5) + .5, .8); s.slide('A4', 'D4', W('n21', 6), .5, .6); s.paper(W('n21', 9), .7, .3)
s.pad(['F2', 'C3', 'A3', 'E4'], S('n22') - .4, 3., .85, .8, 1.6); tune(S('n22') - .1, .55, 7, .95); s.paper(S('n23') - .8, .7)
s.bell(W('n23', 5) - .5, .9); s.bell(W('n23', 5) - .1, .6); walk(W('n23', 5), S('n24') - .4, .27, C, .9); s.pad(['C3', 'G3', 'E4', 'G4'], W('n23', 5) - .2, S('n24') - W('n23', 5), .9, .6, 1.4)
walk(S('n24') - .2, E('n24') + .2, .31, C, .55); tune(E('n24') + .3, .6, 7, .8); s.pad(['C3', 'G3', 'E4'], E('n24'), s.total - E('n24') - 1.4, 1., .8, 1.8)
s.write()
for n, a, b in (('hook', S('k1'), E('k1')), ('diary', S('n7'), E('n8')), ('words', S('n9'), E('n13')), ('roster', S('n19'), E('n19')), ('9:59', S('h1'), E('n20')), ('held breath', E('k6') + .1, S('k7')), ('after the question', E('k7'), S('h2')), ('understood', S('k1b'), E('k1b')), ('doors', W('n23', 5), S('n24')), ('end', S('n24'), E('n24'))): print(f'{n:19}{s.db(a, b)} dB')
