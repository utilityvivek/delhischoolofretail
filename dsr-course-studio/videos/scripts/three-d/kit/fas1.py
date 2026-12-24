# Fashion: Fitting Room to Billing, "The Fabric in Your Hand": every shot.   python fas1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "fabric-in-your-hand"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit"): exec(open(f"{HERE}/{q}.py").read())
NI, DS = "nikhilstaff", "desai"
def hold_(a, b): cane(b, 1); shutable(a)
def touch(): # his hand on the shirt
    s = S_(); topdown(.9); f = foldwear((.12, -1.30, TOP + .10), 'shirt', '#A9C6E0', 1.05, 8, -84); h = handrig(DS, 'flat', (-.80, .56, -.02), (.0, .0, 1.), -1, bend=(.0, .0, .10), length=1.5); h.scale = (1.25,) * 3; h.location = (.62, -1.30, TOP + .335); look((.0, -2.12, 1.30), (.02, -1.00, TOP), 44); s.background(1920); s.thing('hand', h); s.run(ONLY)
def shso(): # the soft one, chosen by hand
    s = S_(); topdown(.9); foldwear((.12, -1.30, TOP + .10), 'shirt', '#EFE3CC', 1.05, 8, -84); h = handrig('desai', 'flat', (-.80, .56, -.02), (.0, .0, 1.), -1, bend=(.0, .0, .10), length=1.5); h.scale = (1.25,) * 3; h.location = (.62, -1.30, TOP + .335); look((.0, -2.12, 1.30), (.02, -1.00, TOP), 44); s.background(1920); s.thing('hand', h); s.run(ONLY)
def saleD(): two_(NI, DS, ('warm', 'smile', 'calm', 'worry', 'shut'), ('calm', 'warm', 'smile'), put=lambda: [foldwear((.02, -.62, TOP + .06), 'shirt', '#A9C6E0', .62, 6, -80)], al=('down', 'counter'), ar=('down', CANE), hold=hold_, tgt=.70, lens=54)
def nikf(): staff_(NI, ('calm', 'warm', 'smile', 'worry', 'ask', 'shut'), poster=None, hold=shutable)
def desc(): close_(DS, ('calm', 'warm', 'smile', 'sad'))
def lab(): labelshot('fs1_lab0', 1.24, .694, 'cot', p='fs1_lab1')
def care(): labelshot('fs1_c0', 1.44, .486, 'ble', **{'s%d' % i: 'fs1_c%d' % i for i in (1, 2, 3, 4, 5)}, x='fs1_cx')
def shl(): labelshot('fs1_s0', 1.44, .486, 'lin', w1='fs1_s1', w2='fs1_s2', w3='fs1_s3')
def plan(): paper_('fs1_p0', p1='fs1_p2', p2='fs1_p5')
def fab_(k): # one fabric, what it feels like, and how to wash it
    s = S_(); counter_(); drape(k, (-.66, -.86, TOP)); c = stand('fcd', 'fs1_%s0' % k, .92, .92, (.86, -1.02, TOP), -7, -7, .7); h = handrig(NI, 'flat', (.62, .16, .77), (-.10, -1, .10), -1, bend=(.0, .0, -.12), length=1.6); h.scale = (1.15,) * 3; h.location = (-1.02, -1.20, -.06); look((0, -4.7, .74), (.0, -1.0, .30), 39, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'fcd', **{'l%d' % i: 'fs1_%s%d' % (k, i) for i in (1, 2, 3)}); s.thing('hand', h); s.run(ONLY)
def cot(): fab_('cot')
def linn(): fab_('lin')
def vis(): fab_('vis')
def pol(): fab_('pol')
def den(): fab_('den')
def ble(): fab_('ble')
def shr3(): # which colour?
    s = S_(); counter_(); [foldwear((x, -.98, TOP), 'shirt', c, .98, w) for x, c, w in ((-1.08, '#9DBFDD', 7), (0, '#EFE3CC', 0), (1.08, '#8FB39C', -7))]; look((0, -4.7, .74), (0, -1.0, .06), 42, (0, -1.0, .1), 3.2); s.background(1920); s.run(ONLY)
LOOK['desaiy'] = {**LOOK['desai'], 'hair': 'side', 'haircolor': '#2A211D', 'top': '#C2B28E', 'trim': '#B0A07C'}   # when he could still see
def mill_(who, moods, look_):
    s = S_(); box('mw', (30, .2, 16), (0, 5.4, 1.5), M('mlw', '#A9937A', .92, bumps=((5, 5, 5, .2, .03),)), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 6, FLOOR), (-15, 6, FLOOR)], [(0, 1, 2, 3)], M('mlf', '#8B8072', .7), None, False); COL = ('#B0573A', '#3C567E', '#E0C48A', '#5E7F6B', '#D9D2C2', '#8E3B46')
    def roll(x, y, z, c, r=.30, L_=1.5, ax='y'): g = empty('rl'); g.location = (x, y, z); g.rotation_euler = (math.radians(90), 0, 0) if ax == 'y' else (0, math.radians(90), 0); lathe('r1', [(0, -L_ / 2), (r, -L_ / 2), (r, L_ / 2), (0, L_ / 2)], M('rl' + c, c, .92, sheen=.4, bumps=CLOTH), g, 44); lathe('r2', [(0, -L_ / 2 - .03), (.06, -L_ / 2 - .03), (.06, L_ / 2 + .03), (0, L_ / 2 + .03)], M('rlc', '#C9A57A', .8), g, 24); return g
    [roll(-4.3 + .66 * i + .33 * (j % 2), 4.5, .45 + .57 * j, COL[(i * 2 + j) % 6]) for j in range(4) for i in range(5 - j % 2)]; box('rsh', (3.6, 1.5, .08), (-3.0, 4.5, .10), OAK)
    st = M('lmf', '#4B5A52', .5, .3)
    for q, x in enumerate((1.15, 3.55)): [box('lm1', (.12, 1.3, 2.9), (x + s_ * .95, 3.6, FLOOR + 1.45), st, .02) for s_ in (-1, 1)]; [roll(x, 3.0 + .5 * j, z, c, r, 1.75, 'x') for j, (z, r, c) in enumerate(((-.65, .22, COL[(q * 2) % 6]), (.40, .11, '#E9E0CF')))]; mesh('lm2', [(x - .85, 3.0, -.45), (x + .85, 3.0, -.45), (x + .85, 3.5, .48), (x - .85, 3.5, .48)], [(0, 1, 2, 3)], M('rl' + COL[(q * 2) % 6], COL[(q * 2) % 6], .92), None, False); [tube([(x - .82 + .068 * i, 3.52, .50), (x - .82 + .068 * i, 3.9, 1.5)], .006, M('thr', '#F3EAD8', .8), None, res=2) for i in range(25)]; box('lm3', (2.0, .12, .16), (x, 3.95, 1.52), st, .02)
    box('tb', (6.4, 1.25, .10), (0, -.98, TOP - .06), OAK, .02); CK['ins'] = (.92, 0, .6); m = clothm('cot'); grid('ins', lambda u, v: ((u - .5) * 3.0, -1.50 + v * .98, TOP + .012 + .012 * math.sin(u * 9) * math.sin(v * 5)), 60, 20, m, None, 2.0); [roll(s_ * 1.62, -1.0, TOP + .22, '#A9C6E0', .22, 1.05) for s_ in (-1, 1)]
    studio((0, 0, 1.3), .9); area((0, 1.2, 5.6), (0, 4, .5), 4, 420, '#FFEBCB'); area((.4, -2.2, 2.4), (0, -1, TOP), .8, 50, '#FFF6E2'); world(.36); H_ = lambda s_: ((.36, -.86, -.355), (-.18, -.98, .0), (0, 0, 1), 'flat'); a = folk(who, (0, .1, .04), 0, arms=(H_(1), H_(1))); a['down'] = look_; look((0, -8.8, 1.70), (0, 0, .80), 54, (0, -.5, 1.0), 1.8); s.background(1920); s.person(a, False, moods); s.run(ONLY)
def mil1(): mill_('desaiy', ('calm', 'warm'), 1.)
def mil2(): mill_('desai', ('calm', 'warm'), 0.)
def bid_(extra=0): # evening, the door of the house: she goes to her new home
    s = S_(); box('hw', (18, .2, 10), (0, 2.6, 1.5), M('hwa', '#E3B98A', .92), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 12, FLOOR), (-15, 12, FLOOR)], [(0, 1, 2, 3)], M('hfl', '#B98C66', .5), None, False); box('dr', (2.5, .12, 5.4), (.2, 2.50, .25), M('hdr', '#6E3F2A', .55, .2), .02); box('dri', (2.1, .06, 5.0), (.2, 2.42, .2), M('hdr2', '#8A5236', .55, .2), .02); garland(-1.45, 1.85, 3.05, 2.25, .22, 24, 1.15); [garlandv(x, 3.0, z, 2.25, 1.1) for x, z in ((-1.45, -.4), (1.85, -.4), (-1.15, 1.7), (1.55, 1.7))]; fairy(-6, -1.5, 3.4, 2.3, .5); fairy(1.9, 6.4, 3.4, 2.3, .5); fairy(-6, -1.5, 2.5, 2.3, .5); fairy(1.9, 6.4, 2.5, 2.3, .5)
    studio((0, 0, 1.2), .85); area((-2.6, 1.4, 3.0), (0, 0, 1.2), 1.4, 130, '#FFC878'); area((2.8, 1.4, 3.0), (0, 0, 1.2), 1.4, 110, '#FFC878'); area((0, -.5, 4.6), (0, 2.6, 1.0), 2.5, 170, '#FFD9A0'); world(.34, '#EBD6C0')
    b = folk('desaiw', (.40, .20, .0), -14, full=True, arms=(((.55, -.66, .06), (.86, -.42, .10), (-.35, -.80, .45), 'flat'), 'down'), head=(9, -6, 0)); a = shutable(folk('bride', (-.30, -.30, -.70), 26, full=True, arms=('down', ((.30, -.62, .62), (.10, -.10, .98), (.0, -1, -.05), 'flat')), head=(2, 15, 0))); look((0, -9.4, 1.35), (.02, 0, 1.02), 72, (-.2, -.4, 1.1), 1.5); s.background(1920); s.person(b, False, ('warm', 'sad', 'smile')); s.person(a, True, ('shut', 'smile', 'warm')); s.run(ONLY)
def bid(): bid_()
{f.__name__: f for f in (touch, shso, saleD, nikf, desc, lab, care, shl, plan, cot, linn, vis, pol, den, ble, shr3, mil1, mil2, bid)}[ID]()
