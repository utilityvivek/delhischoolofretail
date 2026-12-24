# Kit file for "Silver, Diamonds and Stones" (Jewellery: Sell With Trust, lesson 3). python3 jew3.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "silver-diamonds-stones"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit"): exec(open(f"{HERE}/{q}.py").read())
RP = ((.46, -.60, .16), (-.62, -.42, .52), (.42, -.12, -.88), 'hold'); LP = ((.46, -.60, .16), (-.62, -.42, .52), (.42, -.12, -.88), 'hold')
def paperin(a, w=.62, h=.58): g = empty('hpp', a['R'], (0, -.80, .40)); g.rotation_euler = (math.radians(32), 0, 0); c = card('hpc', w, h, M('hpw', '#FBF7EC', .85), g, .008, .010); d = card('hpd', w * .86, .05, M('hpl', '#C79A4E', .7), g, .010, .004); d.location = (0, .006, h * .36); return g   # both hands hold a certificate; we see its back
def rdm(): # he reads it to her
    two_('raghav', 'ragmaa', ('smile', 'calm', 'sad', 'warm'), ('smile', 'ask', 'calm', 'warm'), None, (LP, RP), ('clasp', 'clasp'), (True, True), place=lambda: sideh(homer, 1.1), hold=lambda a, b: paperin(a))
def certh(): # the certificate at home: a finger on the third line
    s = S_(); topt(1.05); c = lay(card('pl', 1.30, 1.216, picture('pl', 'jw3_c0', .7), None, .004, .006), -.14, -1.0, .004, 2); H, N = (-.93, .34, -.22), (.10, -.10, .98); h = handrig('raghav', 'point', H, N, -1, bend=(.05, .0, .05)); h.scale = (1.35,) * 3; t = Vector(tip('point') @ axes(H, N, -1).T) * 1.35; h.location = Vector((.02, -.985, TOP + .035)) - t; s.gone = set(kids(h)); look((-.02, -2.35, 1.42), (-.02, -1.02, TOP), 45); s.background(1920); s.state('f', kids(h) + [c], lambda: setattr(s, 'gone', set())); s.state('t', [c], lambda: (setattr(s, 'gone', set(kids(h))), swap(MATS['pl'], 'jw3_c3'))); s.run(ONLY)
def certs(): # the certificate in the store, line by line
    s = S_(); topdown(1.1); c = lay(card('pl', 1.30, 1.216, picture('pl', 'jw3_c0', .7), None, .004, .006), -.22, -1.0, .004, 1.5); haar = pendant_((.80, -1.02, TOP + .02), .82); look((-.02, -2.40, 1.44), (.0, -1.02, TOP), 41); s.background(1920); states(s, [c], 'pl', a='jw3_c3', b='jw3_c4', c='jw3_c5', d='jw3_c6', e='jw3_c7'); s.run(ONLY)
def pendant_(loc, k=1.): # the pendant lies there, its chain round it
    g = empty('pnd', None, loc); g.scale = (k,) * 3; S_1 = SV(); tube(sm([(-.03, .19, .012), (-.20, .32, .012), (-.26, .56, .012), (-.05, .72, .012), (.20, .62, .012), (.24, .38, .012), (.03, .19, .012)], 7), .013, S_1, g, res=5); torus(g, .040, .013, S_1, (0, .165, .028), (0, 90, 0), 5, 28); lathe('pn1', [(0, 0), (.150, 0), (.158, .02), (.150, .050), (0, .055)], S_1, g, 64); gem(g, (0, 0, .095), .112); [blob((.136 * math.cos(q), .136 * math.sin(q), .058), (.0175,) * 3, M('gm3', '#F3FAFD', .08, 1.), g, seg=12, rings=8) for q in [2 * math.pi * i / 20 for i in range(20)]]; return g
def pend(): # the pendant on its bust
    s = S_(); counter_(); haar_((0, -1.05, TOP), 'pend', 2.05, 0, '#3B2230'); [spk(p, r, None, 7) for p, r in (((.09, -1.62, .02), .095), ((-.10, -1.62, -.08), .055))]; look((0, -4.6, .62), (0, -1.0, .10), 60, (0, -1.4, .1), 4); s.background(1920); s.run(ONLY)
def saleT(): two_('tara', 'raghav', ('smile', 'worry', 'calm', 'warm'), ('smile', 'up', 'calm', 'warm'), lambda: haar_((.0, -.66, TOP), 'pend', .82, 0, '#3B2230'), ('down', 'offer'), ('down', 'down'), (True, True))
def ragp(): # he calls her from the store
    s = S_(); storefloor(-3); world(.34); studio((0, 0, 1.4)); a = folk('raghav', (.10, 0, 0), -11, arms=(EAR, 'down')); holdphone(a, EAR, 'm8_t'); look((0, -8.6, 1.42), (.06, 0, 1.38), 92, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('smile', 'up', 'warm')); s.run(ONLY)
def tarc(): staff_('tara', ('smile', 'worry', 'calm', 'warm', 'sad', 'ask'))
def tagl(): # what the tag says, and what it says in very small letters
    s = S_(); topdown(1.05); c = lay(card('pl', 1.36, .907, picture('pl', 'jw3_t0', .7), None, .006, .03), -.16, -1.0, .004, -3); disc(None, (-.80, -.62, TOP + .008), (0, 0, 1), .030, .006, INK, 24); tube(sm([(-.80, -.62, TOP + .015), (-.88, -.45, TOP + .02), (-.70, -.28, TOP + .02), (-.50, -.10, TOP + .02)], 6), .008, M('strg', '#E3D8C2', .9), None, res=4); pendant_((.78, -1.02, TOP + .01), .72); look((-.02, -2.45, 1.36), (.02, -1.0, TOP), 45); s.background(1920); states(s, [c], 'pl', b='jw3_t1'); s.run(ONLY)
def silv(): # the marks on the silver, through the 10x glass
    s = S_(); counter_(); g = loupe((-.50, -1.20, .24), 'jw3_s0', .64, 'lup', 4); H, N = (-.94, -.12, .30), (.06, -1, .06); h = handrig('tara', 'hold', H, N, -1, bend=(.0, .05, -.30)); h.scale = (1.6,) * 3; h.location = (1.36, -1.34, .02); look((0, -4.9, .72), (.16, -1.1, .20), 43, (-.6, -1.3, .3), 4); s.background(1920); states(s, kids(g), 'lup', a='jw3_s1', b='jw3_s2'); s.run(ONLY)
def tell(): cardset(('jw3_y1', 'jw3_y2'), .98, 1.10, 'ab', .08, 42, h=.893)
def ragh(): close_('raghav', ('calm', 'sad', 'worry', 'warm', 'smile'), place=homer)
def maac(): close_('ragmaa', ('ask', 'calm', 'warm', 'smile'), place=homer)
def ragq(): # in the evening he calls the store
    s = S_(); homer(); studio((0, 0, 1.3), .80); a = folk('raghav', (.10, 0, 0), -11, arms=(EAR, 'down')); holdphone(a, EAR, 'm8_t'); look((0, -8.6, 1.42), (.06, 0, 1.38), 92, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('sad', 'ask', 'calm', 'warm')); s.run(ONLY)
def tarq(): calls_('tara', ('worry', 'calm', 'sad', 'warm'))
def natl(): # out of the earth, or out of a laboratory: the same sparkle, another price
    s = S_(); counter_(); R_ = np.random.RandomState(4); E_ = M('ear', '#6B4630', .95, bumps=((7, 7, 7, .9, .08), (22, 22, 22, .5, .03))); X_ = .74; g = empty('mnd', None, (-X_, -.95, TOP)); g.scale = (.86,) * 3; lathe('mn', sm([(.62, 0), (.58, .10), (.46, .26), (.27, .37), (0, .40)], 5), E_, g, 60); [blob((.52 * math.cos(a), .52 * math.sin(a), .05 + z), (r, r * .9, r * .8), E_, g, seg=16, rings=10) for a, z, r in [(q, R_.uniform(0, .05), R_.uniform(.05, .10)) for q in R_.uniform(.2, 2.9, 9)]]; gem(g, (0, -.04, .525), .215)
    d = empty('lab', None, (X_, -.95, TOP)); d.scale = (.86,) * 3; lathe('lb1', [(0, 0), (.44, 0), (.46, .03), (.46, .20), (.40, .24), (0, .24)], STEEL, d, 72); lathe('lb2', [(0, .24), (.30, .24), (.30, .36), (0, .36)], M('lb2', '#2A2E36', .4, .4), d, 60); gl = M('lbg', '#D6ECF4', .04, .9); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .16; lathe('lb3', [(.385, .24), (.385, .98), (.395, .98), (.395, .24)], gl, d, 72); lathe('lb4', [(0, .98), (.42, .98), (.44, 1.0), (.44, 1.08), (.38, 1.11), (0, 1.11)], STEEL, d, 72); m = M('lbl', '#7FD0FF', .4); glow(m, 3.0); torus(d, .355, .016, m, (0, 0, .29)); gem(d, (0, 0, .525), .215)
    a = stand('za', 'jw3_z1', 1.12, .4032, (-X_, -1.62, TOP), -10, 3, .7); b = stand('zb', 'jw3_z2', 1.12, .4032, (X_, -1.62, TOP), -10, -3, .7); p1, p2 = [spk(p, r, None, 7) for p, r in (((-.60, -1.36, .10), .075), ((.88, -1.44, .10), .075))]; look((0, -5.0, 1.02), (0, -1.1, .12), 45, (0, -1.3, 0), 4); s.background(1920); al = kids(d) + kids(b.parent) + (kids(p2) if p2 else []); s.gone = set(al)
    s.state('b', al, lambda: setattr(s, 'gone', set())); s.state('p', [a, b] + al, lambda: (setattr(s, 'gone', set()), swap(MATS['za'], 'jw3_z3'), swap(MATS['zb'], 'jw3_z4'))); s.run(ONLY)
def nam(): s = S_(); counter_(); c = stand('say', 'jw3_n0', 1.86, 1.116, (0, -.95, TOP), -9, 0, .7); look((0, -4.7, .80), (0, -.95, .09), 49, (0, -1.0, .1), 4); s.background(1920); states(s, [c], 'say', b='jw3_n1'); s.run(ONLY)
def ckk(): cardset(('jw3_ca', 'jw3_ka'), .98, 1.10, 'ab', .13, 40, h=1.067)
def ccc(): cardset(('jw3_x1', 'jw3_x2', 'jw3_x3'), .84, .92, 'abc', .09, 40, h=.915)
def plan(): paper_('jw3_p0', a='jw3_p1', b='jw3_p2', c='jw3_p3', d='jw3_p4')
def lane_(): # in front of the houses, a sunny afternoon
    sky('#F9E3C4', .95); ground('#B9A68A'); [box('hs%d' % i, (w, 3, 7), (x, 9, 1.0), M('hsw%d' % i, c, .9), .04) for i, (x, w, c) in enumerate(((-6.2, 5.0, '#C98F6B'), (-.6, 5.4, '#E4D2AE'), (5.4, 5.6, '#8FA88C')))]; [box('dr', (1.2, .1, 3.0), (x, 7.45, FLOOR + 1.5), oak('oakd', '#5E3E2A', '#7C563C', '#6E4A33'), .02) for x in (-6.0, -.9, 5.2)]; [(box('wn', (1.1, .1, 1.0), (x, 7.45, .9), M('wnd', '#F3E6C4', .4, .3), .02), box('wf', (1.24, .06, 1.14), (x, 7.48, .9), M('wnf', '#6E4A33', .7), .02)) for x in (-4.4, 1.0, 3.5, 6.9)]; bush(-3.3, 6.4, .9, 0); bush(2.6, 6.2, .8, 1); tree(-3.1, 6.6, 1.3, .9)
def sideo(): lane_(); sunlight((0, 0, 1.1), 1.05)
def maan(): # a neighbour asks
    two_('sunita', 'ragmaap', ('ask', 'smile', 'warm'), ('smile', 'warm', 'up'), None, ('clasp', 'clasp'), ('down', 'chest'), (False, True), place=sideo, dx=1.18)
def maap(): # she says its full name
    s = S_(); lane_(); sunlight((0, 0, 1.4)); a = folk('ragmaap', (.06, 0, 0), -9, arms=('chest', 'down')); look((0, -8.6, 1.42), (.04, 0, 1.12), 74, (.1, -.45, 1.4), 1.3); s.background(1280); s.person(a, True, ('smile', 'up', 'warm')); s.run(ONLY)
{f.__name__: f for f in (rdm, certh, certs, pend, saleT, ragp, tarc, tagl, silv, tell, ragh, maac, ragq, tarq, natl, nam, ckk, ccc, plan, maan, maap)}[ID]()
