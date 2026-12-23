# Electronics: Explain It Simply, "Specs into Benefits": every shot.   python eis2.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'specs-into-benefits'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera', 'swpkit', 'eiskit'): exec(open(f'{HERE}/{q}.py').read())
RO, MA, SU = 'rohit', 'maa', 'sunita'
src4 = open(HERE + '/swp4.py').read(); i = src4.index('def kitchen()'); exec(src4[i:src4.index('# ---- the store', i)])   # Maa's kitchen from "Upselling Without Pushing"
def phn(): # a phone and everything he says about it
    s = S_(); counter_(); bphone((-.86, -.85, TOP), 'm2_0', 2.0, 10); L = [stand('f%d' % i, 's2_%d' % (i + 1), 1.36, .358, (.62 + .06 * (i % 2), -.80, .69 - .395 * i), 0, -6, .7) for i in range(4)]; look((0, -4.7, .74), (0, -1.0, .19), 41, (0, -1.0, .3), 3.2); s.background(1920); K = lambda *q: KS(*[o.parent for o in q]); s.gone = K(*L); showing(s, None, **{'n%d' % (i + 1): K(*L[i + 1:]) for i in range(4)}); s.run(ONLY)
def stv(): # four burners, four pots   k1..k4: the pots   a1..a4: also the phone with its apps
    s = S_(); kitchen(); box('ct', (12, 2.2, .09), (0, -.8, TOP - .045), oak('oakk', '#6E6A66', '#8E8983', '#7E7974'), .02); desk((0, -1.1, -.1), .9); g, P = stove((-.52, -.85, TOP), .80, 4); b, c = bphone((.98, -.95, TOP), 'm2_a1', 1.95, -12); look((0, -4.7, 1.75), (0, -.95, .02), 46, (0, -1.0, .1), 3.0); s.background(1920); K = KS
    s.gone = K(b, *P); showing(s, None, **{'k%d' % i: K(b, *P[i:]) for i in (1, 2, 3, 4)}); [s.state('a%d' % i, s.all(), (lambda i=i: (setattr(s, 'gone', set()), swap(MATS['phs'], 'm2_a%d' % i)))) for i in (1, 2, 3, 4)]; s.run(ONLY)
def b4(): cardset(['b2_1', 'b2_2', 'b2_3', 'b2_4'], .74, .81, 'abcd')
def c4(): cardset(['c2_1', 'c2_2', 'c2_3', 'c2_4'], .74, .81, 'abcd')
def skp(): s = S_(); counter_(); bphone((-.98, -.85, TOP), 'm2_0', 1.7, 10); c = stand('k2', 'k2_0', 1.75, .891, (.42, -.95, TOP), -8, -4, .7); look((0, -4.7, .74), (0, -1.0, .18), 42, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'k2', x='k2_1'); s.run(ONLY)
def ben(): # the same phone, in her words
    s = S_(); counter_(); bphone((-.86, -.85, TOP), 'm2_0', 2.0, 10); a = stand('v1', 'v2_1', 1.36, .544, (.62, -.80, .27), 0, -6, .7); b = stand('v2', 'v2_2', 1.36, .544, (.62, -.95, TOP + .02), -6, -6, .7); look((0, -4.7, .74), (0, -1.0, .19), 41, (0, -1.0, .3), 3.2); s.background(1920); K = lambda *q: KS(*[o.parent for o in q]); s.gone = K(a, b); showing(s, None, a=K(b), b=set()); s.run(ONLY)
def plan(): paper_('pl2_0', p1='pl2_3', p2='pl2_6', p3='pl2_8')
# ---- people
def saleR(): two_(RO, MA, ('warm', 'smile', 'calm', 'worry'), ('smile', 'warm', 'calm'), put=lambda: [phonebox((0, -.45, TOP), .62, 0)], tgt=.92, lens=60)
def saleU(): two_(RO, SU, ('warm', 'calm', 'smile'), ('warm', 'calm', 'smile'), put=lambda: [phonebox((0, -.45, TOP), .62, 0)])   # people from "Upselling Without Pushing", only bg is new
{f.__name__: f for f in (phn, stv, b4, c4, skp, ben, plan, saleR, saleU)}[ID]()
