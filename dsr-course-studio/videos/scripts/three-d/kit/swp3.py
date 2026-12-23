# Selling Without Pressure, "Add-ons and Cross-selling That Help": every shot.   python swp3.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'add-ons-that-help'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
def stand(name, file, w, h, loc, tilt=-10, yaw=0): g = empty(name); turn_(g, loc, yaw); c = card(name, w, h, picture(name, file, .6), g, .010, .012); c.rotation_euler = (math.radians(tilt), 0, 0); c.location = (0, 0, h / 2 * math.cos(math.radians(tilt))); return c
NK = 'nikhilstaff'
LOOK['pihu'] = dict(f=1, child=1, skin=2, hair='sleek', fit='kurti', top='#C8963A', trim='#B0364F', print_='#F3DFA6', leg='#B0364F', shoe='#6E4A3A', ears=1, bindi=1, bangles=['#D9A441', '#B0364F', '#D9A441'])   # Kavita's daughter, about 7, in her dance dress
LOOK['pihuh'] = LOOK['pihu']
def child(loc, yaw, k=.56, h=1.5, **q): # a small girl: the same body, smaller, with a bigger head; her feet stand on the floor
    a = person('pihu', (loc[0], loc[1], FLOOR + loc[2] - FLOOR * k), yaw, k, full=True, **q); a['H'].scale = (h,) * 3; G = [c for c in a['H'].children if c.type == 'EMPTY'][0]; hm = M('hf' + HAIRC, HAIRC, .42); rb = M('ribn', '#C23350', .6, sheen=.4)
    for s in (-1, 1): blob((s * .47, .10, 2.13), (.185, .175, .185), hm, G); tube([(s * .385 + .10 * math.cos(q) * .75, .08 + .115 * math.sin(q), 2.035 - s * .10 * math.cos(q) * .66 * s * s) for q in [2 * math.pi * i / 16 for i in range(16)]], .030, rb, G, True); [blob((s * .44 + d * .085, -.085, 2.03 + .02 * abs(d)), (.075, .030, .050), rb, G, rot=(0, math.radians(d * -18), 0)) for d in (-1, 1)]
    return a
# ---- the things
def camera3(loc=(0, 0, 0), yaw=0, k=1., file=None, parent=None): # a camera; its lens looks to -y, its screen to +y. About .72 wide
    g = empty('cam3', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; B = M('c3b', '#1B1D22', .62, .1, bumps=((90, 90, 90, .18, .004),)); T = M('c3t', '#C4C7CC', .28, .3, metal=.85)
    box('c3', (.70, .20, .34), (0, 0, .20), B, .035, g, 5); box('c3s', (.70, .19, .075), (0, 0, .405), T, .03, g, 5); box('c3h', (.22, .17, .10), (0, 0, .475), T, .04, g, 5); box('c3g', (.13, .11, .34), (-.285, -.105, .20), B, .045, g, 5)
    for r, y0, y1, m in ((.175, -.10, -.16, T), (.160, -.16, -.27, B), (.166, -.27, -.33, B), (.150, -.33, -.36, T)): o = lathe('c3l', [(0, 0), (r, 0), (r, y0 - y1), (r - .02, y0 - y1), (0, y0 - y1 - .001)], m, g, 72); o.rotation_euler = (math.radians(90), 0, 0); o.location = (.04, y0, .215)
    gl = M('c3gl', '#101A2C', .04, 1.); blob((.04, -.352, .215), (.118, .022, .118), gl, g); blob((.04, -.372, .215), (.052, .010, .052), M('c3gl2', '#2B3F6E', .04, 1.), g); blob((.005, -.375, .255), (.014, .006, .018), GLINT, g)
    lathe('c3b1', [(0, .02), (.032, .02), (.034, 0)], M('c3r', '#D9452F', .4, .3), g, 32).location = (-.27, -.02, .445); lathe('c3b2', [(0, .035), (.045, .035), (.047, 0)], B, g, 32).location = (.24, 0, .445); box('c3n', (.13, .006, .030), (.0, -.088, .478), WHITE, .003, g)
    if file: box('c3f', (.47, .012, .275), (-.05, .103, .205), BLACK, .012, g); c = card('c3c', .44, .2475, screen('c3c', file, 1.0), g, .004, .008); c.rotation_euler = (0, 0, math.pi); c.location = (-.05, .1115, .205); [lathe('c3k', [(0, .012), (r, .012), (r, 0)], T, g, 32).__setattr__('location', (.26, .112, z)) or None for r, z in ((.045, .20), (.022, .30), (.022, .10))]
    return g
def sdpack(loc, yaw=0, k=1., parent=None, tilt=-8): # a memory card in its packet, standing
    g = empty('sdp', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; c = card('sdp', .40, .54, picture('sdpack', 'sdpack', .45, .3), g, .014, .02); c.location = (0, 0, .27); g.rotation_euler = (math.radians(tilt), 0, math.radians(yaw)); return g
def camerabag(loc, yaw=0, k=1.): g = empty('cbg'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('cbm', '#4E5F54', .85, sheen=.3, bumps=((70, 70, 70, .2, .008),)); box('cb1', (.66, .36, .44), (0, 0, .22), m, .07, g, 6); box('cb2', (.68, .38, .20), (0, -.012, .39), M('cbm2', '#3E4C43', .85, sheen=.3), .07, g, 6); box('cb3', (.10, .03, .12), (0, -.21, .32), M('cbs', '#C49A4B', .35, metal=.8), .01, g); tube([(-.33, 0, .36), (-.30, .04, .66), (0, .06, .80), (.30, .04, .66), (.33, 0, .36)], .022, M('cbm2', '#3E4C43', .85), g); return g
def tripod(loc, yaw=0, k=1.): g = empty('trp'); turn_(g, loc, yaw); g.scale = (k,) * 3; [tube([(0, 0, .72), (.26 * math.cos(a), .26 * math.sin(a), .0)], .022, BLACK, g) for a in (-1.57, .52, 2.62)]; [blob((.26 * math.cos(a), .26 * math.sin(a), .02), (.032, .032, .024), DARK, g) for a in (-1.57, .52, 2.62)]; lathe('tr1', [(0, .70), (.050, .70), (.050, .80), (.03, .82), (.03, .92), (.11, .92), (.11, .95), (0, .95)], M('trm', '#C4C7CC', .28, .3, metal=.85), g); return g
def torch(loc, yaw=0, k=1., parent=None): # lies on the table, its light to +x
    g = empty('tor', parent); g.scale = (k,) * 3; m = M('tom', '#C9582F', .35, .4); o = lathe('to1', [(0, 0), (.080, 0), (.085, .02), (.085, .50), (.095, .54), (.135, .66), (.140, .78), (.125, .78), (.02, .70), (0, .70)], m, g, 56); o.rotation_euler = (0, math.radians(90), 0); o2 = lathe('to2', [(.1415, .74), (.146, .745), (.146, .785), (.128, .785)], STEEL, g, 56); o2.rotation_euler = (0, math.radians(90), 0); o3 = lathe('to3', [(0, .755), (.126, .755)], M('tog', '#F6F1DC', .08, .8), g, 48); o3.rotation_euler = (0, math.radians(90), 0); box('to4', (.09, .05, .03), (.32, 0, .088), BLACK, .012, g); turn_(g, (loc[0], loc[1], loc[2] + .142 * k), yaw); return g
# ---- the places
def hall(audience=True): # a small school stage, seen from the audience
    wd = oak('oakst', '#8A5F3E', '#BD8B5E', '#A97A50'); box('stg', (12, 5, .5), (0, 3.2, FLOOR - .25), wd, .02); box('stf', (12, .1, 1.2), (0, .72, FLOOR - .60), M('stfm', '#5C2A30', .8), .01); V, F = [], []; n = 260
    for i in range(n + 1): x = -6.5 + 13 * i / n; y = 5.4 + .16 * math.sin(x * 9) + .05 * math.sin(x * 23); V += [(x, y, FLOOR), (x, y, FLOOR + 7.5)]
    F = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]; mesh('curt', V, F, M('curtm', '#8E2536', .75, sheen=.5, bumps=CLOTH))
    for s in (-1, 1): mesh('cur2', [(s * (3.3 + .9 * i / 60), 2.4 + .16 * math.sin(i * .7), z) for i in range(61) for z in (FLOOR, FLOOR + 7.5)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) if s > 0 else (2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i) for i in range(60)], M('curtm2', '#6E1C2B', .75, sheen=.5, bumps=CLOTH))
    b = card('bnr', 3.6, .675, picture('annual', 'annual', .7)); b.location = (0, 5.1, FLOOR + 3.95); [tube([(-3.2 + 6.4 * i / 20 + .32 * q / 6, 5.0, FLOOR + 4.62 - .16 * math.sin(math.pi * q / 6)) for q in range(7)], .012, M('gar', '#E0B565', .5), None, res=2) for i in range(20)]
    [blob((-3.2 + .32 * i, 4.98, FLOOR + 4.62), (.055, .05, .055), M('gar' + c, c, .8), None, seg=16, rings=10) for i in range(21) for c in [('#E8A33A', '#D9582F')[i % 2]]]
    if audience:
        for i, (x, c, r) in enumerate(((-2.6, '#23252C', 0), (-1.55, '#35281F', 1), (1.55, '#1E2026', 0), (2.65, '#2B2622', 1))): blob((x, -3.2, -1.28), (.33, .30, .38), M('aud' + c, c, .8), None); blob((x, -3.2, -2.05), (.62, .34, .50), M('audb%d' % r, ('#2A3040', '#3A2E38')[r], .9), None)
def stagelight(k=1., front=True): front and area((0, -5.5, .8), (0, 2.6, -.6), 1.6, 260 * k, '#FFF0DC'); area((-1.2, -1.6, 4.2), (0, 2.6, -1.4), .8, 560 * k, '#FFE7C6'); area((2.2, -.8, 3.6), (0, 2.6, -1.4), 1.0, 150 * k, '#FFD9C4'); area((0, 3.6, 4.4), (0, 4.6, 0), 3, 120 * k, '#FFD9B0', 1.); world(.12 * k, '#B9BEDA')
def audseat(): # rows behind Kavita, dark
    box('aw', (18, .1, 10), (0, 6.5, 1.5), M('awm', '#3B3444', .9)); [box('adr', (1.7, .06, 3.4), (x, 6.42, .2), M('adrm', '#54465A', .7), .02) for x in (-3.6, 3.6)]; [glow(M('exl', '#E8D9A8', .6), 1.6), box('ex', (.6, .05, .18), (3.6, 6.36, 2.15), MATS['exl'], .02)]
    for j, y in enumerate((2.4, 4.2)): [(blob((x + .45 * j, y, 1.10 + .30 * j), (.34, .32, .42), M('aus%d' % (i % 3), ('#8A6750', '#7A5945', '#9A755C')[i % 3], .7), None), blob((x + .45 * j, y + .06, 1.24 + .30 * j), (.37, .34, .36), M('auh%d' % (i % 2), ('#1F1C1B', '#2C2320')[i % 2], .8), None), blob((x + .45 * j, y, .10 + .30 * j), (.66, .36, .62), M('aub%d' % (i % 4), ('#46526A', '#6B4350', '#4F6358', '#6A5A45')[i % 4], .9), None)) for i, x in enumerate((-4.2, -2.7, -1.3, 1.5, 2.9, 4.3))]
def home(): # Kavita's sitting room, evening
    box('hw', (16, .1, 10), (0, 3.4, 1.2), M('hw', '#C7A98A', .9)); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 12, FLOOR), (-15, 12, FLOOR)], [(0, 1, 2, 3)], oak('oakh', '#8A6444', '#B08660', '#9E7550'), None, False); box('rug', (5.2, 3.6, .03), (.4, .4, FLOOR + .015), M('rugm', '#8F4A46', .95, sheen=.5, bumps=CLOTH), .01); box('rug2', (4.8, 3.2, .034), (.4, .4, FLOOR + .017), M('rugm2', '#D9C3A0', .95, sheen=.5, bumps=CLOTH), .01)
    box('hwi', (1.7, .06, 2.1), (-2.9, 3.33, 1.10), M('hwi', '#22314F', .3, .4), .02); [box('hwf', q, p, M('hwf', '#EFE4D2', .6), .01) for q, p in (((1.84, .10, .08), (-2.9, 3.30, 2.16)), ((1.84, .10, .08), (-2.9, 3.30, .04)), ((.08, .10, 2.1), (-3.78, 3.30, 1.10)), ((.08, .10, 2.1), (-2.02, 3.30, 1.10)), ((.05, .08, 2.1), (-2.9, 3.30, 1.10)))]
    for i in range(17): x = 1.0 + .22 * i; z = 2.55 - .22 * math.sin(math.pi * i / 16); blob((x, 3.28, z), (.045, .045, .055), M('fairy', '#FFD98A', .4), None, seg=14, rings=8)
    glow(MATS['fairy'], 4.); box('sf1', (2.7, 1.0, .75), (2.5, 2.4, FLOOR + .55), M('sofa', '#5E7F6B', .9, sheen=.4, bumps=CLOTH), .14, None, 6); box('sf2', (2.7, .35, 1.3), (2.5, 2.85, FLOOR + 1.0), MATS['sofa'], .14, None, 6); framed(.9, .68, (1.2, 3.32, 1.35), picture('kids', 'drawing', .7))
    area((2.6, 1.2, 2.6), (.6, 0, -.6), 1.2, 120, '#FFD49A'); area((-3.2, -2.8, 3.8), (0, 0, 0), 2.4, 150, '#FFE3C0'); world(.30, '#E6D3C0')
def lowtable(x, y, z): box('lt', (1.3, .8, .08), (x, y, z), oak('oakl', '#7A5A41', '#9A7556', '#8A674B'), .02); [box('ll', (.08, .08, z - FLOOR), (x + sx * .55, y + sy * .3, (z + FLOOR) / 2), MATS['oakl'], .01) for sx in (-1, 1) for sy in (-1, 1)]
# ---- the camera
def camh(): # the camera, at home, unused
    s = S_(); box('hw', (12, .1, 8), (0, 1.6, 1.0), M('hwm', '#B79C86', .9)); box('ct', (8, 2.8, .09), (0, -.7, TOP - .045), oak('oakm', '#8A6444', '#B08660', '#9E7550'), .015); camera3((-.18, -1.0, TOP), 16, 1.35); f = empty('fr_'); turn_(f, (1.02, -.52, TOP), -14, -8); box('frb', (.86, .04, .68), (0, .02, .34), M('oakfr', '#A87C50', .45), .02, f); c = card('frc', .74, .56, picture('emptyph', 'emptyph', .5, .4), f); c.location = (0, -.015, .34)
    area((-2.4, -1.8, 2.0), (0, -.9, -.2), 1.1, 82, '#FFE4BC'); area((2.2, -2.4, 1.0), (0, -.9, -.2), 1.6, 22, '#CFE0FF'); world(.30, '#DDE0EE'); look((.12, -3.9, .42), (.22, -.95, -.17), 46, (0, -1.25, -.2), 2.8); s.background(1920); s.run(ONLY)
def camb(): # its screen, held up in the dark hall
    s = S_(); hall(False); stagelight(.8, False); g = camera3((.0, -4.9, -.52), 180, 1.32, 'cs_live'); H = []
    for sd, wx in ((1, .62), (-1, -.62)): X, N = (-.30 * sd, -.10, .94), (.92 * sd, -.34, .10); h = handrig('kavita', 'grip', X, N, sd, bend=(.18 * sd, -.05, .0)); h.location = (wx, -5.02, -.62); H.append(h)
    area((-1.6, -7.2, 1.2), (0, -4.9, -.3), 1.4, 85, '#FFE2C8'); area((1.8, -7.0, .8), (0, -4.9, -.3), 1.4, 24, '#D5DEFF'); look((0, -7.7, -.16), (0, -4.9, -.24), 48, (0, -5.05, -.25), 1.6); s.background(1920); c = [o for o in s.all() if o.name.startswith('c3c')]; states(s, c, 'c3c', rec='cs_rec', no='cs_no'); s.run(ONLY)
def camrec(): # at home: it records, on its own, on the table
    s = S_(); home(); lowtable(0, -4.9, -.62); camera3((0, -4.9, -.58), 180, 1.32, 'ch_rec0'); area((-1.6, -7.2, 1.4), (0, -4.9, -.3), 1.4, 40, '#FFE0BC'); area((1.8, -7.0, .8), (0, -4.9, -.3), 1.4, 12, '#CFE0FF'); look((0, -7.7, .02), (0, -4.9, -.28), 48, (0, -5.05, -.25), 1.6); s.background(1920); c = [o for o in s.all() if o.name.startswith('c3c')]; states(s, c, 'c3c', r1='ch_rec1'); s.run(ONLY)
# ---- the stage
UP = ((.42, -.30, 1.30), (-.10, -.10, 1), (.2, -1, .1), 'open'); SIDE = ((.98, -.36, .52), (.92, -.20, .34), (.1, -.5, .85), 'open'); HIP = ((.60, -.18, -.36), (-.75, -.45, -.45), (.35, -.8, .3), 'relax')
def girl_on(a): return {'d': (12, lambda k: a['pose'](UP, SIDE, k, k, SIDE, UP)), 'n': (8, lambda k: a['pose'](UP, SIDE, k, k, 'namaste', 'namaste'))}
def stagew(): # Pihu dances
    s = S_(); hall(); stagelight(); a = child((0, 2.6, 0), 0, arms=(UP, SIDE)); look((0, -8.6, .35), (0, 2.6, -.42), 50, (0, 2.6, -1.0), 2.4); s.background(1920); s.person(a, False, ('smile', 'warm'), seqs=girl_on(a)); s.run(ONLY)
def stagec(): # closer
    s = S_(); hall(False); stagelight(); a = child((0, 2.6, 0), 0, arms=(UP, SIDE)); look((0, -5.2, -.25), (0, 2.6, -.33), 84, (0, 2.4, -.4), 1.8); s.background(1280); s.person(a, False, ('smile', 'warm', 'calm'), seqs=girl_on(a)); s.run(ONLY)
def kava(): # Kavita in the audience
    s = S_(); audseat(); area((-2.2, -4.6, 2.2), (0, 0, 1.2), 1.6, 250, '#FFE2C0'); area((2.8, -3.0, 1.2), (0, 0, 1.2), 1.8, 50, '#C2CEFF'); area((1.4, 2.0, 3.0), (0, 0, 1.4), 1.2, 60, '#FFB79C'); world(.22, '#AEB0CC'); a = person('kavita', (.06, 0, 0), -9); look((0, -8.6, 1.42), (.05, 0, 1.22), 88, (.1, -.45, 1.5), 1.3); s.background(1280); s.person(a, False, ('warm', 'smile', 'worry', 'sad')); s.run(ONLY)
# ---- the store
def niks():
    s = S_(); back(poster=-1.05); studio((0, 0, 1.4)); a = person(NK, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.44), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('sad', 'worry')); s.run(ONLY)
def kavs(): # Kavita, close
    s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person('kavita', (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile', 'sad')); s.run(ONLY)
def arjc():
    s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person('arjun', (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'worry', 'warm')); s.run(ONLY)
def snec():
    s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person('sneha', (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile')); s.run(ONLY)
def two(who, things, m1, m2): # Nikhil and a customer, the product between them
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (1.45, 5., .09), (0, 1.2, TOP - .045), OAK, .015); box('cf', (1.32, 4.9, 2.0), (0, 1.2, TOP - 1.09), INK, .02); box('cl', (1.33, 4.91, .05), (0, 1.2, TOP - .30), LIME, 0); area((0, -4.4, 1.6), (0, -.8, -.3), 1.2, 26, '#FFF3E0'); things(s); a = person(NK, (-1.46, .1, 0), 38); b = person(who, (1.46, .1, -.10 if LOOK[who]['f'] else -.02), -36, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -10.2, 1.35), (.0, 0, .84), 62, (0, -.4, 1.2), 1.3); s.background(1280); s.person(a, True, m1); s.person(b, True, m2); s.run(ONLY)
def saleK(): two('kavita', lambda s: camera3((0, -.85, TOP), 12, .92), ('calm', 'warm', 'smile', 'worry', 'sad'), ('calm', 'warm', 'smile', 'sad'))
def saleA(): # three things at once
    def t(s):
        camera3((-.12, -1.0, TOP), 12, .80); b = camerabag((.38, -.62, TOP), -12, .72); tr = tripod((-.45, -.35, TOP), 0, 1.0); c = pack('cleank', .30, .34, .14, M('clm', '#7FA6B8', .5)); turn_(c, (.32, -1.12, TOP), -10); s.gone = set(kids(b) + kids(tr) + kids(c)); s.state('b1', kids(b), lambda: setattr(s, 'gone', set(kids(tr) + kids(c)))); s.state('b2', kids(b) + kids(tr), lambda: setattr(s, 'gone', set(kids(c)))); s.state('b3', kids(b) + kids(tr) + kids(c), lambda: setattr(s, 'gone', set()))
    two('arjun', t, ('warm', 'smile', 'worry', 'calm'), ('warm', 'calm', 'worry'))
def saleS(): two('sneha', lambda s: torch((-.22, -.95, TOP), -14, .78).__setattr__('rotation_euler', (0, math.radians(-5.6), math.radians(-14))), ('calm', 'warm', 'smile'), ('calm', 'warm', 'smile'))
def counter_(): back(poster=None); counter(); desk((0, -1.1, -.1), .85)
def rackm(): # memory cards hang behind the counter: he saw them
    s = S_(); box('rw', (8, .1, 6), (0, .4, .6), M('rwm', '#D8C9B2', .85)); area((-1.8, -2.6, 2.2), (0, 0, .1), 1.2, 80, '#FFEFD6'); area((2.2, -2.4, .8), (0, 0, 0), 1.6, 18, '#DCE8FF'); world(.32); box('rs', (3.6, .4, .06), (0, .2, -.42), OAK, .01); c = card('rh', 1.7, .30, picture('rackh', 'rackh', .6), None, .012, .01); c.location = (0, .32, .72)
    for i, x in enumerate((-1.02, -.34, .34, 1.02)): g = sdpack((x, .10, -.10), (2, -2, 1, -1)[i], 1.12, None, 0); tube([(x, .35, .53), (x, -.02, .53)], .010, STEEL, None)
    look((.30, -3.6, .30), (.0, .1, .16), 52, (0, .1, .2), 2.6); s.background(1920); s.run(ONLY)
def pick(): # the camera and the one thing it needs, laid beside it
    s = S_(); counter_(); camera3((-.76, -1.0, TOP), 16, 1.06); t = stand('okc', 'okc', .66, .363, (.12, -1.36, TOP), -14, 0); X, N = (-.86, .30, -.10), (-.10, .25, .95); h = handrig(NK, 'pinch', X, N, -1, bend=(.0, .05, .22)); aim(h, 'pinch', X, N, -1, (1.14, -1.12, TOP + .42)); g = sdpack((0, 0, 0), -8, 1.0, None, -6); g.parent = h; g.location = Vector((.90, -1.08, TOP + .003)) - h.location; C = [o for o in s.all() if o not in set(kids(h))]; look((.05, -4.1, .55), (.05, -1.05, -.16), 45, (0, -1.15, -.2), 3.2); s.background(1920); s.gone = {t}; s.thing('pk', h, catch=C, sharp=True, full=True); s.state('ok', [t], lambda: setattr(s, 'gone', set())); s.run(ONLY)
def ques(): # the one question
    s = S_(); topdown(); c = lay(card('qc', 1.10, .90, picture('qa', 'qa0', .7), None, .004, .010), 0, -1.02, .004, -1.5); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); s.background(1920); states(s, [c], 'qa', q1='qa1'); s.run(ONLY)
def offer(): # one add-on, one reason, one time
    s = S_(); topdown(); c = lay(card('of', 1.10, .90, picture('of', 'of0', .7), None, .004, .010), 0, -1.02, .004, 1.2); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); s.background(1920); states(s, [c], 'of', o1='of1', o2='of2', o3='of3'); s.run(ONLY)
def list5(): # the practice
    s = S_(); topdown(); c = lay(card('ls', 1.10, .90, picture('ls', 'ls0', .7), None, .004, .006), 0, -1.02, .004, 1.5); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'ls', **{f'l{i}': f'ls{i}' for i in range(1, 6)}); s.thing('pen', penhand(NK, (.40, -.86)), catch=C, full=True); s.run(ONLY)
def torchc(): # the torch, and the batteries it does not have
    s = S_(); counter_(); q = torch((-.62, -1.10, TOP), 14, 1.35); q.rotation_euler = (0, math.radians(-5.6), math.radians(14)); q.location.z = TOP + .085 * 1.35; p = pack('batt', .40, .50, .12, M('btm', '#3C567E', .5)); turn_(p, (.86, -.92, TOP), -12); look((.05, -4.1, .55), (.05, -1.05, -.16), 45, (0, -1.15, -.2), 3.2); s.background(1920); s.run(ONLY)
# ---- home
def homew(): # she dances again
    s = S_(); home(); studio((0, 0, .8), .7); a = person('kavita', (-1.75, .3, 0), 44, arms=('clasp', 'clasp'), full=True); b = child((.95, .1, .03), -14, arms=(UP, SIDE)); a['look'] = .5; lowtable(-.42, -1.5, -1.30); camera3((-.42, -1.5, -1.26), 160, .72); look((.1, -10.8, .55), (-.30, 0, -.10), 46, (0, -.2, -.4), 1.6); s.background(1920); s.person(a, False, ('warm', 'smile')); s.person(b, False, ('smile', 'warm'), seqs={'d': girl_on(b)['d']}); s.run(ONLY)
def homek(): # Kavita, close
    s = S_(); home(); studio((0, 0, 1.4), 1.15); a = person('kavita', (-.10, 0, 0), 11); a['look'] = .2; look((0, -8.6, 1.42), (-.07, 0, 1.38), 98, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('warm', 'smile', 'calm')); s.run(ONLY)
def homep(): # Pihu, close
    s = S_(); home(); studio((0, 0, .1), .75); a = child((.06, 0, 0), -8, arms=('down', 'down')); look((0, -8.6, .02), (.04, 0, -.14), 112, (0, -.3, 0), 1.2); s.background(1280); s.person(a, True, ('warm', 'smile', 'calm')); s.run(ONLY)
{f.__name__: f for f in (camh, camb, camrec, stagew, stagec, kava, niks, kavs, arjc, snec, saleK, saleA, saleS, rackm, pick, ques, offer, list5, torchc, homew, homek, homep)}[ID]()
