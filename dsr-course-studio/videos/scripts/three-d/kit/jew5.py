# Kit file for "Old Gold Exchange" (Jewellery: Sell With Trust, lesson 5). python3 jew5.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "old-gold-exchange"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit"): exec(open(f"{HERE}/{q}.py").read())
OG = lambda: M('ogd', '#C99B4C', .34, .25, metal=1., bumps=((40, 40, 40, .15, .004),))   # old gold, a little dull
def rng5(): # the old ring: something is written in it, too dark to read
    s = S_(); counter_(); band_((0, -.70, TOP + .02), .66, .42, .085, 'jw5_dim', th=101); look((0, -3.7, 1.85), (0, -.70, -.21), 46, (0, -.2, -.2), 4); s.background(1920); s.run(ONLY)
def eng5(): # and now it can be read
    s = S_(); counter_(); band_((0, -.70, TOP + .02), .66, .42, .085, 'jw5_msg', th=101); spk((.60, -1.15, .10), .10, None, 8); look((0, -3.7, 1.85), (0, -.70, -.21), 50, (0, -.2, -.2), 4); s.background(1920); s.run(ONLY)
def furn(): # the small gas furnace of the back room
    s = S_(); counter_(); F = M('ffb', '#8A8F96', .6, .2, metal=.4, bumps=((60, 60, 60, .15, .004),)); I = M('ffi', '#F08A1A', .5); glow(I, .42); g = empty('fur', None, (0, -1.0, TOP)); lathe('fu1', [(0, 0), (.66, 0), (.68, .03), (.68, .62), (.64, .70), (.46, .72), (.46, .66), (0, .66)], F, g, 90); disc(g, (0, 0, .664), (0, 0, 1), .455, .01, I, 80); [torus(g, .682, .020, STEEL, (0, 0, z)) for z in (.10, .56)]; crucible((0, 0, .50), .92, 0, True, g); [lathe('ffl%d' % i, [(0, 0), (.060, .03), (.045, .11), (0, .24)], M('fl1', '#FF9414', .4), g, 20).location.__setitem__(slice(0, 3), (.40 * math.cos(a), .40 * math.sin(a), .68)) for i, a in enumerate([2 * math.pi * i / 14 for i in range(14)])]; glow(MATS['fl1'], .34); [lathe('ffm%d' % i, [(0, 0), (.036, .02), (.026, .07), (0, .15)], M('fl2', '#FFB000', .3), g, 16).location.__setitem__(slice(0, 3), (.425 * math.cos(a), .425 * math.sin(a), .675)) for i, a in enumerate([2 * math.pi * i / 14 for i in range(14)])]; glow(MATS['fl2'], .9)
    torch((.52, -1.45, .02), (1.75, -2.05, .20)); area((0, -1.1, 1.2), (0, -1.0, .2), .5, 26, '#FFB060'); r_ = band_((0, -1.02, .74), .20, .17, .040, 'jw5_msg', th=101, tilt=24, name='bns'); rg = kids(r_); s.gone = set(rg); look((0, -4.6, 1.25), (.06, -1.0, .16), 40, (0, -1.2, .2), 4); s.background(1920); s.state('r', rg, lambda: setattr(s, 'gone', set())); s.run(ONLY)
def dor5(open_=0): # the door of the back room
    s = S_(); W_ = M('d5w', '#5E3444', .9); [box('dw', (6, .3, 9), (q * 4.05, 1.6, 1.5), W_, .02) for q in (-1, 1)]; box('dw', (2.2, .3, 4), (0, 1.6, 5.05), W_, .02); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 14, FLOOR), (-15, 14, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False); D_ = oak('oakd', '#6B4630', '#8A6046', '#7C5540'); BR = M('jgbr', '#C79A4E', .3, .3, metal=1.); [box('df', s_, l, BR, .012) for s_, l in (((.10, .34, 5.5), (-1.07, 1.58, .30)), ((.10, .34, 5.5), (1.07, 1.58, .30)), ((2.24, .34, .10), (0, 1.58, 3.05)))]
    g = empty('dr5', None, (-1.02, 1.52, FLOOR)); box('dr', (2.04, .12, 5.44), (1.02, 0, 2.74), D_, .015, g); [box('dr', (1.52, .04, h), (1.02, -.07, z), oak('oakd2', '#7C5540', '#9A6E4C', '#8A6046'), .03, g, 5) for h, z in ((1.7, 1.25), (1.9, 3.95))]; disc(g, (1.84, -.13, 2.45), (0, -1, 0), .085, .10, BR, 40); c = card('dsg', 1.40, .462, picture('dsg', 'jw5_door', .6), g, .02, .03); c.location = (1.02, -.115, 3.92)
    framed(1.0, 1.29, (2.05, 1.38, 1.15), picture('poster', 'poster', .4)); [box('sh', (1.5, .5, .07), (-2.15, 1.30, z), BR, .01) for z in (.05, 1.15)]; [jgoods((-2.55 + .8 * i, 1.30, z + .035), (0, 2, 1, 0)[i + 2 * j], 1.15) for j, z in enumerate((.05, 1.15)) for i in range(2)]; area((-2.6, -3.0, 4.0), (0, 1.4, .8), 2.4, 230, '#FFEBD0'); area((2.8, -2.4, 3.0), (0, 1.4, .6), 2.2, 90, '#F3EEFF'); world(.40); look((.30, -7.2, 1.25), (0, 1.4, .92), 48, (0, 1.4, 1.2), 3); s.background(1920); s.run(ONLY)
def saleU(): two_('vikram', 'sunita', ('calm', 'worry', 'smile', 'sad'), ('smile', 'ask', 'sad', 'calm'), lambda: (lay(card('wp', .52, .42, picture('wp', 'jw5_pap', .7), None, .004, .004), .02, -.74, .006, 8)), ('down', 'offer'), ('clasp', 'clasp'), (True, True))
def bng5(): # the wedding bangles of Sunita ji
    s = S_(); topdown(1.); box('ocl', (2.4, 1.5, .03), (0, -1.02, TOP + .012), M('ocl', '#7C2438', .95, sheen=.5, bumps=CLOTH), .01).rotation_euler = (0, 0, math.radians(-4))
    for i, (x, y, z, r, b) in enumerate(((-.52, -1.02, .075, 0, 0), (.20, -1.20, .075, 0, 12), (-.12, -.86, .165, 8, 12), (.56, -.92, .080, 0, 0))): e = empty('ob%d' % i, None, (x, y, TOP + z)); e.rotation_euler = (math.radians(r), 0, .5 * i); bangle_((0, 0, 0), .36, .042, e, (0, 0, 0), b)
    spk((-.50, -1.34, TOP + .30), .080, None, 7); spk((.60, -1.18, TOP + .28), .055, None, 7); look((.0, -3.0, 1.35), (0, -1.0, TOP + .04), 45, (0, -1.0, TOP), 5); s.background(1920); s.run(ONLY)
def pap5(): # only a paper is left
    s = S_(); topdown(1.05); lay(card('pl', 1.36, 1.10, picture('pl', 'jw5_pap', .7), None, .004, .006), -.10, -1.0, .004, 2); look((-.02, -2.35, 1.46), (-.04, -1.02, TOP), 45); s.background(1920); s.run(ONLY)
def sunc(): close_('sunita', ('ask', 'smile', 'sad', 'calm', 'warm'))
def vikc(): staff_('vikram', ('smile', 'calm', 'worry', 'sad', 'warm'))
def josc(): close_('joshi', ('smile', 'calm', 'sad', 'warm', 'up'))
def saleJ(): # today everything happens before his eyes: balance and machine stand on the counter
    two_('vikram', 'joshi', ('smile', 'calm', 'worry', 'warm'), ('smile', 'calm', 'sad', 'warm'), lambda: scale_((0, -.72, TOP), 'jw5_s0', .44, 0), ('down', 'offer'), ('clasp', 'clasp'), (True, True))
def chainr(): # what he has brought: an old chain and one ring
    s = S_(); topdown(1.); h = box('hk', (1.5, 1.1, .02), (0, -1.0, TOP + .010), M('hk', '#F4F0E6', .95, bumps=CLOTH), .006); h.rotation_euler = (0, 0, math.radians(6)); G_ = OG(); pts = sm([(-.62, -1.10, 0), (-.50, -.78, 0), (-.20, -.70, 0), (-.05, -.92, 0), (-.28, -1.12, 0), (-.50, -1.22, 0), (-.20, -1.36, 0), (.12, -1.28, 0), (.16, -1.04, 0)], 9); L_ = 0; last = None; i = 0
    for p, q in zip(pts, pts[1:]):
        v = np.array(q) - np.array(p); n = max(1, int(np.linalg.norm(v) / .012))
        for t in range(n):
            u = np.array(p) + v * t / n
            if last is None or np.linalg.norm(u - last) > .050: e = empty('ln', None, (u[0], u[1], TOP + .040)); e.rotation_euler = (math.radians(90 * (i % 2)), 0, math.atan2(v[1], v[0])); o = torus(e, .030, .0085, G_, n=20, res=5); o.scale = (1.25, .82, 1); last = u; i += 1
    ch = [o for o in bpy.data.objects if o.parent and o.parent.name.startswith('ln')]; e = empty('rg', None, (.46, -1.0, TOP + .022)); band_((0, 0, 0), .125, .100, .022, 'jw5_dim', th=101, parent=e, name='bns'); look((.0, -2.7, 1.45), (-.04, -1.02, TOP + .02), 57, (0, -1.0, TOP), 5); s.background(1920); s.state('r', s.all(), lambda: setattr(s, 'gone', set(ch))); s.run(ONLY)
def scl5(): # zero first; then the weight, in front of the customer
    s = S_(); counter_(); g, c = scale_((-.05, -1.02, TOP), 'jw5_s0', 1.45, 0); G_ = OG(); q = empty('pch', g, (0, .10, .30)); al = []
    for r, z, n in ((.26, .030, 30), (.19, .058, 22), (.12, .085, 14)):
        for i in range(n): a = 2 * math.pi * i / n; e = empty('ln', q, (r * math.cos(a), r * .86 * math.sin(a), z)); e.rotation_euler = (math.radians(90 * (i % 2)), 0, a + math.pi / 2); o = torus(e, .030, .0085, G_, n=18, res=5); o.scale = (1.2, .82, 1)
    al = kids(q); s.gone = set(al); look((0, -4.6, 1.10), (0, -1.05, -.06), 52, (0, -1.5, -.2), 4); s.background(1920); s.state('w', al + [c], lambda: (setattr(s, 'gone', set()), swap(MATS['scd'], 'jw5_s20'))); s.run(ONLY)
def sht5(): # written at once
    s = S_(); topdown(1.08); c = lay(card('pl', 1.50, 1.165, picture('pl', 'jw5_e0', .7), None, .004, .006), -.10, -1.0, .004, 0); look((-.02, -2.35, 1.48), (-.04, -1.02, TOP), 41); s.background(1920); states(s, [c], 'pl', a='jw5_e1', b='jw5_e2', c='jw5_e3', d='jw5_e4', e='jw5_e5', f='jw5_e6', n='jw5_e4n'); s.run(ONLY)
def mach(): # the machine's screen looks at the customer
    s = S_(); counter_(); g, c = xrf_((0, -.95, TOP), 'jw5_x0', 1.18, 0); look((0, -4.7, .95), (0, -1.0, .11), 45, (0, -1.3, .1), 4); s.background(1920); states(s, [c], 'xrs', b='jw5_x1'); s.run(ONLY)
def sep5(): # stones and filling are weighed on their own
    s = S_(); counter_(); g, c = scale_((.52, -1.0, TOP), 'jw5_s3', 1.05, -5); R_ = M('rub', '#C2223B', .08, .9); W_ = M('wax', '#6B4A33', .8)
    for i in range(6): q = 2 * math.pi * i / 6; e = empty('rb%d' % i, g, (.16 * math.cos(q) - .10, .10 + .14 * math.sin(q), .335)); e.rotation_euler = (.12 * math.cos(q), .1, q); o = lathe('rbz', [(0, -.034), (.038, -.022), (.062, .004), (.044, .034), (0, .038)], R_, e, 10); [setattr(p, 'use_smooth', False) for p in o.data.polygons]
    [blob((.20 + .06 * i, .06 + .07 * (i % 2), .325), (.045, .036, .026), W_, g, seg=16, rings=10) for i in range(3)]
    V_ = M('jgpl', '#5E3444', .9, sheen=.5); d = empty('pd', None, (-.80, -1.0, TOP)); lathe('pp1', [(0, 0), (.48, 0), (.49, .02), (.49, .16), (.46, .18), (0, .18)], V_, d, 80); coil_(d, (0, 0, .18), 1.05, False); look((0, -4.6, 1.30), (0, -1.05, -.05), 47, (0, -1.3, -.2), 4); s.background(1920); s.run(ONLY)
def melt5(): # after the melting: weighed again
    s = S_(); counter_(); crucible((-.92, -.98, TOP), 1.05, 10); g, c = scale_((.42, -1.0, TOP), 'jw5_s168', 1.18, -4); b = box('nug', (.40, .22, .085), (0, .10, .345), RG(), .035, g, 7); area((-.9, -1.6, .8), (-.9, -1.0, -.1), .4, 14, '#FFB060'); look((0, -4.6, 1.20), (0, -1.05, -.05), 47, (0, -1.3, -.2), 4); s.background(1920); s.run(ONLY)
def vikl(): # Vikram, the glass at one eye
    s = S_(); floor_(-3); world(.34); studio((0, 0, 1.4)); P = ((.36, -.50, 1.36), (-.52, -.34, .78), (.30, -.92, -.10), 'pinch'); a = folk('vikram', (.05, 0, 0), -8, arms=(P, 'down')); g = empty('lpk', a['H'], (-.165, -.47, .56)); e = empty('lpj', g); e.rotation_euler = (math.radians(90), 0, 0); D = M('lpd', '#23262D', .28, .5); S_1 = M('lps', '#C9CDD3', .20, .5, metal=1.); lathe('lk1', [(.085, -.05), (.115, -.05), (.125, .05), (.095, .05), (.085, -.05)], D, e, 64); lathe('lk2', [(.095, .045), (.128, .045), (.128, .065), (.095, .065)], S_1, e, 64); disc(e, (0, 0, .03), (0, 0, 1), .092, .008, M('lkg', '#BFE0EA', .05, .9), 48)
    look((0, -8.6, 1.42), (.06, 0, 1.44), 100, (.1, -.45, 1.5), 1.6); s.background(1280); s.person(a, False, ('calm', 'worry', 'warm')); s.run(ONLY)
def lup5(): # what he sees through the 10x glass
    s = S_(); counter_(); g = loupe((-.50, -1.20, .24), 'jw5_l0', .64, 'lup', 4); H, N = (-.94, -.12, .30), (.06, -1, .06); h = handrig('vikram', 'hold', H, N, -1, bend=(.0, .05, -.30)); h.scale = (1.6,) * 3; h.location = (1.36, -1.34, .02); look((0, -4.9, .72), (.16, -1.1, .20), 43, (-.6, -1.3, .3), 4); s.background(1920); states(s, kids(g), 'lup', b='jw5_l1'); s.run(ONLY)
def plan(): paper_('jw5_p0', a='jw5_p1', b='jw5_p2', c='jw5_p3')
def josr(): # the ring is on his finger, for the first time
    s = S_(); floor_(-3); studio((0, -.6, .3), .9); world(.36); H, N = (-1, -.06, .10), (.04, -.62, .78); h = handrig('joshi', 'relax', H, N, 1, bend=(.0, .06, .10)); h.scale = (1.95,) * 3; h.location = (.80, -1.0, -.12)
    p, d, b, r_ = seg7('relax', 2, .72, H, N, 1); e = empty('rj', h, tuple(p)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y'); lathe('rj1', [(r_ * a, b_) for a, b_ in ((1.02, -.016), (1.24, -.016), (1.32, 0), (1.24, .016), (1.02, .016), (.98, 0), (1.02, -.016))], RG(), e, 64); bpy.context.view_layer.update(); q = h.matrix_basis @ Vector(p); spk((q[0] - .02, q[1] - .22, q[2] + .15), .085); look((0, -4.3, .62), (.06, -1.0, .0), 58, tuple(q), 2.6); s.background(1920); s.run(ONLY)
{f.__name__: f for f in (rng5, eng5, furn, dor5, saleU, bng5, pap5, sunc, vikc, josc, saleJ, chainr, scl5, sht5, mach, sep5, melt5, vikl, lup5, plan, josr)}[ID]()
