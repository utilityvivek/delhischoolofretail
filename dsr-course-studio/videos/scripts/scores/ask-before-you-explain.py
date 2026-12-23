#!/usr/bin/env python3
"""Sound for "Ask Before You Explain": a hand in a fridge, and a cake at nine at night.
Music and effects: ElevenLabs. The eager tune of the explanation stops when the store closes. "Aapne, poocha nahi" has only the hum of the fridge.
When the shelves come out the piano opens into D major; the last tune belongs to her own four questions."""
from mixkit import Mix
m = Mix('ask-before-you-explain', 5.4, shared=('the-right-accessory', 'one-step-routine', 'loyalty-programme', 'customers-who-compare', 'its-too-expensive'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('electronicsstore', .2, S('c1', -.6), -47); bed('storenight', S('c1', -.7), S('e1', -.55), -46, fin=.5, fout=.5); bed('electronicsstore', S('e1', -.6), S('h1', -.6), -49, fin=.4); bed('electronicsstore', S('h1', -.7), m.total - .8, -48, fin=.4, fout=1.0)
# ---- the fridge
hit('fridgeopen', W('a1', 'fridge', -.10), -25); hit('fridgeclose', S('n1', -.40), -29)
for w in ('Three', 'Double', 'Inverter', 'convertible'): hit('put', W('n1', w, -.10), -28)
# ---- nine o'clock
hit('fridgeclose', E('c1', .15), -27); hit('cakeput', E('m2', .32), -26); hit('put', W('c2', 'delivery', -.10), -28)
hit('fridgeopen', S('d1', -.30), -28); hit('shelfout', W('d3', 'shelves', .05), -25); hit('shelfout', W('d3', 'निकाल', -.05), -27); hit('cakeput', S('d4', -.40), -25); hit('fridgeclose', E('d4', .15), -27)
# ---- the method
for w in ('कौन', 'किस', 'कहाँ', 'budget'): hit('put', W('e2', w, -.12), -27)
hit('put', W('e3', 'Fridge', -.10), -27); hit('tick', W('s1', 'top', -.05), -28); hit('tick', W('n4', 'cooling', -.35), -27)
for w, d in (('four', -.15), ('questions', .05), ('पूछिए', .0)): hit('tick', W('g1', w, d), -27)
hit('phonebuzz', W('h1', 'call', -.10), -31)
# ---- music
tune('fifteenminutes', .15, S('c1', -.45), -22.8, 0, fin=.25, fout=.8)
tune('threelayers', S('c1', -.1), E('m3', .3), -28, 0, fin=.5, fout=.9)
tune('cakenight', S('d1', -.2), S('e1', -.35), -28, 1.6, fin=.6, fout=.9)
tune('fourquestions', S('e1', -.4), S('g1', -.5), -26.5, 0, fin=.4, fout=.7); tune('fourquestions', S('g1', -.4), S('h1', -.75), -27.5, 12, fin=.4, fout=.7)
end = m.total - .05; tune('cakeorder', S('h1', -.55), end, -24.5, max(0, 32.5 - (end - S('h1', -.55))), fin=.4, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('sahi hi hoga', S('m1'), E('m1')), ('nine', S('c1'), E('c1')), ('nahi aa raha', S('m2'), E('m3')), ('bataya nahi', S('n2'), E('n2')), ('poocha nahi', S('m4'), E('m4')), ('silence', E('m4', .1), S('d1', -.4)), ('d', S('d1'), E('d4')), ('method', S('e1'), E('e3')), ('AC', S('n3'), E('n4')), ('last', S('m5'), E('m5')), ('end', E('m5'), m.total - .6)): print(f'{n:18s}', m.level(a, b))
