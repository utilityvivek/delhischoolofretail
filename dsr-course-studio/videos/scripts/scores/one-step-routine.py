#!/usr/bin/env python3
"""Sound for "Beauty: One Step in a Routine": the hands that nobody looks at.
Music and effects: ElevenLabs. The engagement tune is happy and stops when the bill is zero. At night there is only the ward and water; the piano leaves before
"Par aap, sirf mera face, dekh rahi thin", which has no music at all. The wedding tune comes in with the photo and ends the film."""
from mixkit import Mix
m = Mix('one-step-routine', 5.4, shared=('fashion-second-item', 'the-right-accessory', 'repeat-customers', 'loyalty-programme', 'soft-closing', 'customers-who-compare', 'its-too-expensive'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('party', .2, S('b1', -.6), -44, fout=.5); bed('beautystore', S('b1', -.7), W('c1', 'Hospital', -.35), -47, fin=.4, fout=.5); bed('hospitalnight', W('c1', 'Hospital', -.5), S('d1', -.4), -48, fin=.5, fout=.4)
bed('beautystore', S('d1', -.45), S('g1', -.5), -49, fin=.4); bed('party', S('h1', -.8), S('s8', -.6), -43, fin=.3, fout=.6); bed('beautystore', S('s8', -.8), m.total - .8, -47, fin=.5, fout=1.0)
# ---- the engagement
hit('cameraclick', S('j1', -.45), -25); hit('cameraclick', S('a2', -.55), -25); hit('cameraclick', E('a2', .30), -26)
for w, n in (('हर', 1), ('smile', 1), ('Ring', 1)): hit('cameraclick', W('a3', w, -.12), -29)
# ---- five steps
for w in ('face', 'toner', 'serum', 'cream', 'mask'): hit('put', W('r2', w, -.10), -27)
hit('paper', W('b3', 'bill', -.12), -28) if m.find('sfx/paper.mp3') else hit('tag', W('b3', 'bill', -.12), -27)
# ---- the night
hit('boxopen', W('c1', 'carton', -.05), -27); hit('handwash', W('c1', 'Hospital', .25), -30, 3.2); hit('handwash', S('c3', -.30), -30, 1.7); hit('handwash', W('c3', 'फिर', -.30), -29, 2.4)
# ---- the method
for w in ('Problem', 'कहाँ', 'कब'): hit('put', W('e1', w, -.12), -27)
hit('marker', W('e2', 'one', -.10), -26, .5); hit('tick', W('e2', 'अगर', -.08), -28); hit('tick', W('e3', 'time', -.08), -27); hit('tag', W('e3', 'guarantee', -.10), -26)
hit('creamcap', W('r5', 'Hand', -.10), -26)
for w in ('customer', 'concern', 'product'): hit('marker', W('g1', w, -.10), -26, .5)
# ---- the wedding
hit('cameraclick', S('h1', -.70), -23); hit('cameraclick', S('h2', -.40), -25)
# ---- music
tune('hiddenring', .15, S('b4', -.25), -22.8, 0, fin=.25, fout=.9) if S('b4') < 47 else (tune('hiddenring', .15, S('s1', -.3), -22.8, 0, fin=.25, fout=.9), tune('hiddenring', S('r1', -.2), S('b3', -.35), -25, 12, fin=.6, fout=.6))
tune('nightduty', S('c1', -.2), E('c4', .5), -28, 0, fin=.6, fout=1.0)
tune('nightduty', S('d1', -.35), S('e1', -.25), -28.5, 14, fin=.6, fout=.6)
tune('onestep', S('e1', -.4), S('r5', -.35), -26.5, 0, fin=.4, fout=.8); tune('onestep', S('r5', -.2), E('s7', .5), -28.5, 22, fin=.6, fout=1.0)
tune('onestep', S('g1', -.5), S('h1', -.95), -27.5, 6, fin=.3, fout=.6)
end = m.total - .05; tune('weddingphoto', S('h1', -.65), end, -24.5, max(0, 37 - (end - S('h1', -.65))), fin=.4, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('soch kar', S('s3'), E('s3')), ('bill zero', S('b3'), E('b4')), ('night', S('c1'), E('c4')), ('aapne kaha tha', S('r4'), E('r4')), ('sirf mera face', S('s5'), E('s5')), ('silence', E('s5', .1), S('d1', -.6)), ('method', S('e1'), E('e3')), ('hand cream', S('r5'), E('s7')), ('wedding', S('h1'), E('h2')), ('last line', S('r7'), E('r7')), ('end', E('r7'), m.total - .6)): print(f'{n:18s}', m.level(a, b))
