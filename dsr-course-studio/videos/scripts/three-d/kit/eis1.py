# Electronics: Explain It Simply, "Ask Before You Explain": every shot.   python eis1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'ask-before-you-explain'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera', 'swpkit', 'eiskit'): exec(open(f'{HERE}/{q}.py').read())
NI, ME, SU = 'nikhilstaff', 'meera', 'sunita'
LM_ = M('lm1', '#C6F24B', .5); glow(LM_, .7)
def floor_(): behind(poster=None); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 3.4, FLOOR), (-15, 3.4, FLOOR)], [(0, 1, 2, 3)], M('efl', '#B79A78', .35, .25), None, False); area((-3.0, -4.6, 3.0), (0, 0, .4), 2.2, 260, '#FFEBD0'); area((3.4, -4.2, 2.4), (0, 0, .4), 2.4, 120, '#E3ECFF'); area((0, -.6, 5.0), (0, 3.0, 1.0), 4, 260, '#FFEFD8', 2.); world(.36)
def frh(): # her hand in the fridge: how high?   k: a cake of the same height
    s = S_(); floor_(); g, Q, F = fridge((0, .55, -1.95), 1.18, 0, 112); c = cake((-.10, -.72, -.98), .90); box('tbl', (1.9, 1.0, .06), (-.10, -.75, -1.01), OAK, .015); t = [o for o in bpy.data.objects if o.name.startswith('tbl')]
    h = handrig(ME, 'flat', (-.06, .10, 1.), (0, -1, .1), -1, bend=(.35, -.55, -.25), length=1.9); h.scale = (1.42,) * 3; h.location = (.20, -.12, -.52); [tube(q, .020, LM_, None, res=4) for q in ([(.66, -1.0, -.92), (.66, -1.0, .27)], [(.56, -1.0, -.92), (.76, -1.0, -.92)], [(.56, -1.0, .27), (.76, -1.0, .27)])]; look((0, -7.4, .60), (.16, 0, .12), 58, (0, -.2, .2), 2.8); s.background(1920); s.gone = K_(c) | set(t); showing(s, None, k=K_(h)); s.run(ONLY)
def frf(): # everything he explains
    s = S_(); floor_(); g, Q, F = fridge((-.95, .55, -2.0), 1.12, 6, 0); L = [stand('f%d' % i, 'f1_%d' % (i + 1), 1.44, .379, (1.02 + .08 * (i % 2), -.3, .60 - .50 * i), 0, -8, .7) for i in range(4)]; look((0, -7.4, .60), (.10, 0, .02), 56, (0, -.2, .2), 2.8); s.background(1920); K = lambda *q: KS(*[o.parent for o in q]); s.gone = K(*L); showing(s, None, **{'n%d' % (i + 1): K(*L[i + 1:]) for i in range(4)}); s.run(ONLY)
def frx(): # it does not fit: the cake is higher than the space between two shelves
    s = S_(); floor_(); fridge((.78, .75, -1.95), 1.14, 0, 118); box('tbl', (1.9, 1.3, .06), (-1.15, -.6, -1.02), OAK, .015); box('tbf', (1.8, 1.2, 1.5), (-1.15, -.6, -1.80), INK, .02); cake((-1.15, -.6, -.99), 1.08, 14); look((0, -7.4, .60), (.10, 0, .02), 55, (0, -.2, .2), 2.8); s.background(1920); s.run(ONLY)
def frd(): # the biggest fridge of the store:  o: the shelves are out   k: a cake stays the night
    s = S_(); floor_(); g, Q, F = fridge((-.05, .55, -2.05), 1.30, 0, 116, c='#B9C0C6', shelves=(.86, 1.30, 1.74), food=False); c = cake((-.05, .42, -2.05 + 1.30 * .66), 1.0, 14); look((0, -7.4, .60), (.20, 0, .06), 56, (0, -.2, .2), 2.8); area((-.05, -1.9, .3), (-.05, .5, -.3), .7, 34, '#F2FAFF'); s.background(1920); s.gone = K_(c); showing(s, None, o=K_(c, *Q), k=K_(*Q)); s.run(ONLY)
def cak(): # the order
    s = S_(); counter_(); cake((-.72, -.90, TOP), 1.02, 10); stand('od', 'od1', .84, .995, (.78, -.95, TOP), -8, -8, .7); look((0, -4.7, .78), (.0, -1.0, .22), 42, (0, -1.0, .3), 3.0); s.background(1920); s.run(ONLY)
def q4(): # four questions
    s = S_(); counter_(); C_ = [stand('q%d' % i, 'q1_%d' % (i + 1), .74, .876, (-1.215 + .81 * i, -.95, TOP), -8, 6 - 4 * i, .7) for i in range(4)]; look((0, -4.7, .74), (0, -1.0, .17), 40, (0, -1.0, .3), 3.2); s.background(1920); K = lambda *q: KS(*[o.parent for o in q]); s.gone = K(*C_); showing(s, None, **{'abcd'[i]: K(*C_[i + 1:]) for i in range(4)}); s.run(ONLY)
def siz(): # an AC and a fridge: what to ask
    s = S_(); counter_(); A_ = ac_((-.90, -.72, .58), .66); a = stand('z1', 'z1_1', 1.24, .496, (-.90, -1.0, TOP), -9, 4, .7); f = fridge((.70, -.55, TOP), .40, -10, 0)[0]; b = stand('z2', 'z1_2', 1.10, .44, (.82, -1.24, TOP), -9, -5, .7); look((0, -4.7, .74), (0, -1.0, .20), 41, (0, -1.0, .3), 3.2); s.background(1920); s.gone = K_(f, b.parent); showing(s, None, b=set()); s.run(ONLY)
def act(): # one room, one top floor
    s = S_(); counter_(); ac_((-.90, -.72, .56), .62); c = stand('t1', 't1_0', 1.36, .99, (.62, -.95, TOP), -8, -6, .7); look((0, -4.7, .74), (0, -1.0, .20), 41, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 't1', a='t1_1', b='t1_2', c='t1_3'); s.run(ONLY)
def plan(): s = S_(); topdown(); c = lay(card('pl', 1.50, .92, picture('pl', 'pl1_0', .7), None, .004, .006), 0, -1.02, .004, 1.0); look((.0, -1.94, 1.36), (.0, -1.06, TOP), 45); s.background(1920); states(s, [c], 'pl', p1='pl1_1', p2='pl1_2', p3='pl1_3'); s.run(ONLY)
# ---- people
def saleM(): two_(NI, ME, ('smile', 'warm', 'calm'), ('calm', 'warm', 'ask'), put=lambda: [fridge((0, 1.3, FLOOR), 1.0, 0, 0)[0]], tgt=.92, lens=60, place=lambda: (storefloor(-3.5), studio((0, 0, 1.2), 1.1), world(.36)))
def nite(): two_(NI, ME, ('worry', 'calm', 'sad', 'warm'), ('worry', 'sad', 'calm', 'warm'), put=lambda: [cake((0, -.55, TOP), .82, 10)], tgt=.92, lens=60)
def saleS(): two_(NI, SU, ('warm', 'calm', 'smile'), ('calm', 'warm', 'smile'), extra=None, put=lambda: [ac_((.0, -.55, TOP + .30), .44)], tgt=.92, lens=60)
def nikp(): staff_(NI, ('warm', 'smile', 'calm'), arms=(EAR, 'down'), hold=lambda a: holdphone(a, EAR, 'm8_t'))   # he calls Meera
def meen(): close_(ME, ('calm', 'ask', 'sad', 'warm'))   # loyalty-programme/meera, in the electronics store
{f.__name__: f for f in (frh, frf, frx, frd, cak, q4, siz, act, plan, saleM, nite, saleS, meen, nikp)}[ID]()
