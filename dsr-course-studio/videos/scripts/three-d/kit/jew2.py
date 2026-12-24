# Kit file for "Show the Hallmark" (Jewellery: Sell With Trust, lesson 2). python3 jew2.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "show-the-hallmark"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit"): exec(open(f"{HERE}/{q}.py").read())
def signs(s, **D): # name = sign: each comes on its own, over somebody's head
    A_ = set().union(*[set(kids(g)) for g in D.values()]); s.gone = set(A_); [s.state(n, [o for o in kids(g) if not o.name.startswith('tube')], lambda g=g: setattr(s, 'gone', A_ - set(kids(g)))) for n, g in D.items()]
def floor3(): # three customers, and all of them think the same
    s = S_(); floor_(-3.5); studio((0, 0, 1.2), 1.15); P = [folk('sharmaji', (-2.35, .25, 0), 14, arms=('down', 'think'), full=True), folk('kavita', (0, .45, 0), 0, arms=('clasp', 'clasp'), full=True), folk('anjali', (2.35, .20, 0), -14, arms=('hips', 'down'), full=True)]; look((0, -10.4, 1.45), (0, 0, 1.28), 47, (0, .2, 1.5), 1.5); s.background(1920); [s.person(p, False, ('calm', 'ask')) for p in P]
    signs(s, s1=sign_('sq1', 'jw2_q', 1.50, .549, (-2.35, .25, 2.70), 3), s2=sign_('sq2', 'jw2_q', 1.50, .549, (0, .45, 2.86)), s3=sign_('sq3', 'jw2_q', 1.50, .549, (2.35, .20, 2.76), -3)); s.run(ONLY)
def stand_(x=0, y=-1.05, n=4, R=.42, z=0., k=1.): # gold bangles on their velvet bar
    g = empty('bst'); g.location = (x, y, TOP + z); g.scale = (k,) * 3; P = M('jgpl', '#5E3444', .9, sheen=.5); box('bs1', (1.35, .52, .09), (0, 0, .045), P, .035, g, 6); box('bs2', (1.362, .532, .024), (0, 0, .020), RG(), .008, g); [box('bs3', (.055, .055, .74), (q * .56, 0, .44), RG(), .012, g) for q in (-1, 1)]; tube([(-.62, 0, .83), (.62, 0, .83)], .105, P, g, res=12)
    for i in range(n): b = empty('bb%d' % i, g, (-.36 + .72 * i / max(1, n - 1), 0, .83 + .105 - R)); b.rotation_euler = (0, 0, math.radians(90 + 14)); torus(b, R, .042, RG(), rot=(90, 0, 0)); [blob((R * 1.0 * math.cos(a), -.0, R * 1.0 * math.sin(a)), (.050, .048, .050), RG(), b, seg=12, rings=8) for a in [2 * math.pi * j / 16 for j in range(16)]] if i % 2 else None
    return g
def banm(): s = S_(); counter_(); stand_(0, -1.05); [spk(p, r, None, 7) for p, r in (((-.42, -1.50, .30), .085), ((.33, -1.46, .16), .060))]; look((0, -4.6, .95), (0, -1.0, .02), 56, (0, -1.1, .2), 4); s.background(1920); s.run(ONLY)
def saleM(): # what both of them think
    def ex(s, a, b, q): signs(s, m=sign_('sm', 'jw2_m', 1.72, .803, (1.46, .10, 3.02), -3), m2=sign_('sm2', 'jw2_m2', 1.72, .803, (1.46, .10, 3.02), -3), r=sign_('sr', 'jw2_r', 1.72, .803, (-1.46, .10, 3.12), 3), ok=sign_('so', 'jw2_ok', 1.72, .574, (1.46, .10, 2.92), -3))
    two_('ritu', 'meera', ('smile', 'worry', 'calm', 'warm'), ('smile', 'worry', 'calm', 'warm'), lambda: stand_(-.02, -.70, 4, .42, 0, .50), ('down', 'offer'), ('clasp', 'clasp'), (True, True), extra=ex, tgt=1.34, lens=46)
def merc(): close_('meera', ('smile', 'calm', 'worry', 'sad', 'warm'))
def ritc(): staff_('ritu', ('smile', 'calm', 'worry', 'warm', 'sad', 'ask'), z=1.50)
def harc(): staff_('harpreet', ('calm', 'ask', 'smile', 'warm', 'stern'), z=1.46)
def exit_(): # the door of the store, seen from inside: bright day outside
    W_ = M('exw', '#5E3444', .85); [box('ew', (6, .3, 9), (q * 4.55, 3.0, 1.5), W_, .02) for q in (-1, 1)]; box('et', (3.2, .3, 3), (0, 3.0, 4.75), W_, .02); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 14, FLOOR), (-15, 14, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False); BR = M('jgbr', '#C79A4E', .3, .3, metal=1.); [box('ef', (.10, .16, 5.75), (x, 2.86, .42), BR, .015) for x in (-1.55, -.05, .05, 1.55)]; [box('ef', (3.2, .16, .10), (0, 2.86, z), BR, .015) for z in (3.28, FLOOR + .06)]; [tube([(q * .22, 2.72, -.10), (q * .22, 2.72, .85)], .035, BR, None) for q in (-1, 1)]
    K_ = M('exs', '#FBE9C8', .9); glow(K_, .95); box('ek', (16, .1, 12), (0, 12, 2.4), K_, 0); tree(-2.3, 10.2, .9, 1.15); tree(2.5, 10.4, 1.0, 1.2); framed(1.10, 1.42, (2.62, 2.80, 1.35), picture('poster', 'poster', .4)); [box('esh', (1.7, .55, .08), (-2.80, 2.62, z), BR, .01) for z in (-.2, 1.0)]; [jgoods((-3.25 + .85 * i, 2.62, z + .04), (0, 1, 2, 0)[i + 2 * j], 1.25) for j, z in enumerate((-.2, 1.0)) for i in range(2)]
    area((-3.0, -3.0, 4.2), (0, 1.5, .8), 2.4, 260, '#FFEBD0'); area((0, 6.5, 4.4), (0, 1.0, -1.5), 3.0, 420, '#FFF1D8'); area((3.0, -2.4, 3.2), (.5, 1.5, .8), 2.2, 110, '#F3EEFF'); world(.40)
def leav(): # she goes, and takes her thought with her
    s = S_(); exit_(); folk('meera', (-.10, 1.05, 0), 176, arms=('down', 'down'), full=True, step=.55); sign_('sl', 'jw2_m', 1.72, .803, (-.10, 1.05, 2.98)); look((.35, -9.4, 1.45), (0, 1.0, 1.22), 46, (-.1, 1.0, 1.0), 2.4); s.background(1920); s.run(ONLY)
def lens(): # the 10x glass: the BIS mark, the purity, the six signs
    s = S_(); counter_(); g = loupe((-.50, -1.20, .24), 'jw2_l0', .64, 'lup', 4); b = bangle_((-.55, -.62, TOP + .56), .50, .055, rot=(90, 0, 10)); H, N = (-.94, -.12, .30), (.06, -1, .06); h = handrig('meera', 'hold', H, N, -1, bend=(.0, .05, -.30)); h.scale = (1.6,) * 3; h.location = (1.36, -1.34, .02); look((0, -4.9, .72), (.16, -1.1, .20), 43, (-.6, -1.3, .3), 4); s.background(1920); c = [o for o in kids(g) if o.name.startswith('lup')]; states(s, kids(g), 'lup', a='jw2_l1', b='jw2_l2', c='jw2_l3'); s.run(ONLY)
def appa(): # the same code in the app, together with the customer
    s = S_(); counter_(); g, c = bphone((-.48, -1.05, TOP), 'jw2_a0', 2.95, 5, -7); stand_(.92, -1.02, 3, .40, 0, .92); look((0, -4.7, .74), (.12, -1.0, .24), 43, (0, -1.1, .3), 4); s.background(1920); states(s, [c], 'phs', a='jw2_a1', b='jw2_a2', c='jw2_a3', d='jw2_a4', e='jw2_a5', x='jw2_a6'); s.run(ONLY)
def oldb(): # Maa's bangles, twenty years later
    s = S_(); topt(.85); lay(box('ocl', (2.5, 1.7, .03), (0, 0, 0), M('ocl', '#7C2438', .95, sheen=.5, bumps=CLOTH), .01), 0, -1.0, .014).rotation_euler = (0, 0, math.radians(-5)); O_ = M('obg', '#B08A45', .36, .2, metal=.9, bumps=((14, 14, 14, .25, .03),)); B = []
    for x, y, z, r in ((-.42, -1.02, .070, 0), (.22, -1.16, .070, 0), (-.06, -.92, .155, 9)): e = empty('ob', None, (x, y, TOP + z)); e.rotation_euler = (math.radians(r), 0, 0); B.append(torus(e, .38, .046, RG()))
    look((.0, -3.0, 1.25), (-.05, -1.0, TOP + .06), 56, (0, -1.0, TOP), 5); s.background(1920); s.state('d', B, lambda: paint(B, O_)); s.run(ONLY)
def cds(): cardset(('jw2_c1', 'jw2_c2'), .98, 1.10, 'ab', .08, 42, h=.893)
def saleH(): # he says little; his sign says it
    def ex(s, a, b, q): signs(s, h=sign_('sh', 'jw2_h', 1.72, .803, (-1.42, .10, 3.10), 3))
    two_('harpreet', 'ritu', ('calm', 'stern', 'warm', 'smile'), ('calm', 'worry', 'smile', 'warm'), lambda: stand_(-.02, -.70, 4, .42, 0, .50), ('clasp', 'clasp'), ('clasp', 'clasp'), (True, True), extra=ex, tgt=1.34, lens=46)
def plan(): paper_('jw2_p0', a='jw2_p1', b='jw2_p2', c='jw2_p3')
{f.__name__: f for f in (floor3, banm, saleM, merc, ritc, harc, leav, lens, appa, oldb, cds, saleH, plan)}[ID]()
