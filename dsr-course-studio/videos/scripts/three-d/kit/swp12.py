# Selling Without Pressure, "Beauty: One Step in a Routine": every shot.   python swp12.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'one-step-routine'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera', 'swpkit'): exec(open(f'{HERE}/{q}.py').read())
src = open(f'{HERE}/swp7.py').read(); exec(src[src.index('def RG('):src.index('# ---- the places')])   # the engagement ring of lesson 7, and how a hand wears it
GOODS = 'beauty'
RI, SN = 'ritu', 'sneha'; GD = '#C79A4E'
LOOK['snehan'] = {**LOOK['sneha'], 'top': '#5F9AA0', 'trim': '#4D858B', 'leg': '#4D858B', 'shoe': '#EDEBE4', 'loose': 1, 'bangles': None}   # the nurse: no ring, no bangles on duty
LOOK['snehe'] = {**LOOK['sneha'], 'fit': 'kurti', 'top': '#1F7A74', 'trim': GD, 'print_': '#D9B36A', 'dupatta': '#E9C77E', 'bindi': 1, 'bangles': ['#D9A441', '#1F5F5A', '#D9A441']}   # the engagement
LOOK['snehv'] = {**LOOK['snehe'], 'top': '#A81F2D', 'print_': '#E3B866', 'dupatta': '#D8663A', 'bangles': ['#D9A441', '#A81F2D', '#D9A441', '#A81F2D']}   # the wedding
LOOK['snehw'] = {**LOOK['snehe'], 'top': '#3E6FA0', 'print_': '#DDE7EE', 'dupatta': '#EBD9C0', 'bangles': ['#D9A441', '#A81F2D', '#D9A441']}   # some weeks later
LOOK['arjune'] = {**{k: v for k, v in LOOK['arjun'].items() if k not in ('zip', 'inner')}, 'fit': 'kurta', 'top': '#33466E', 'trim': GD, 'leg': '#EFE7D8', 'shoe': '#6E4A3A'}
LOOK['arjunv'] = {**LOOK['arjune'], 'top': '#EFE3CB'}
HIDE = ((.16, .40, -.34), (-.95, .05, -.10), (0, 1, .1), 'relax')   # hands behind the back
SHOWR = ((.300, -.560, .420), (-.28, -.06, .96), (.10, -1, .06), 'flat')   # the back of her hand, and the ring, to the camera
def dryskin(h): # hands that are washed a hundred times a day: a little red, rough
    D = M('skdry', '#9E6650', .95, 0, sheen=.25, bumps=((34, 34, 34, .8, .030), (90, 90, 90, .6, .010)))
    for o in kids(h):
        if o.type in ('MESH', 'CURVE'):
            for i, m in enumerate(o.data.materials):
                if m and m.name.startswith('skp'): o.data.materials[i] = D
def wearp(a, P, s=1, i=2): # the ring on somebody's hand in a pose P
    wr, x, n, shp = P; wr = np.array(wr, float) * (s, 1, 1); return wear_(a['R'], wr, shp, i, np.array(x, float) * (s, 1, 1), np.array(n, float) * (s, 1, 1), s)
def wear_(R, wr, shape, i, x, n, side, u=.80, big=1.45): q, d, o, r = seg7(shape, i, u, x, n, side); g = ring7(R, r * 1.29 * big, k=.165); g.scale = (1 / 1.0,) * 3; z = Vector(o); y = Vector(d); xx = y.cross(z); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = __import__('mathutils').Matrix((xx, y, z)).transposed().to_quaternion(); g.location = Vector(q) + Vector(wr); return g
def garland_(a, W=.30, top=.90, deep=.86, seed=0): # a wedding garland of marigolds and white roses
    B = skinof(a)[0]; n = 34
    for i in range(n + 1):
        t = math.pi * i / n; x = W * math.cos(t); z = top - deep * math.sin(t) ** .8; q = B.at(x, z, .040)[0]; c = ('#E8871E', '#F2B632', '#F6EFE0')[i % 3]; blob(tuple(q), (.052, .046, .052), M('mg' + c, c, .95, sheen=.5, bumps=((44, 44, 44, .8, .05),)), a['R'], seg=16, rings=10)
def party(c1='#7A2F45', c2='#5E2236'): # a hall with marigold garlands and small lights
    y = 3.0; box('pw', (26, .1, 14), (0, y + .05, 1.6), M('pw' + c1, c1, .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], M('pf', '#B08B66', .35, .2), None, False); O_ = [M('mg' + c, c, .95, sheen=.5, bumps=((44, 44, 44, .8, .05),)) for c in ('#E8871E', '#F2B632')]
    [box('pc', (1.5, .16, 9), (x, y - .06, 1.6), M('pc' + c2, c2, .85, sheen=.4), .06) for x in (-4.4, 4.4)]
    for j in range(5): # five garlands along the top
        x0, x1 = -3.9 + 1.56 * j, -3.9 + 1.56 * (j + 1); [blob((x0 + (x1 - x0) * u, y - .16, 3.02 - .46 * math.sin(math.pi * u)), (.082,) * 3, O_[i % 2], None, seg=16, rings=10) for i, u in enumerate([q / 13 for q in range(14)])]
    [[blob((-3.9 + 1.56 * j, y - .16, 2.86 - .145 * i), (.075,) * 3, O_[(i + j) % 2], None, seg=14, rings=8) for i in range(8 + 5 * (j % 2 == 0))] for j in range(6)]
    L = M('fly', '#FFE3A6', .5); glow(L, 7); [blob((-3.7 + .39 * i, y - .10, 1.95 - .55 * math.sin(math.pi * ((i * .39) % 1.95) / 1.95) - .55 * (i % 2)), (.026,) * 3, L, None, seg=10, rings=6) for i in range(20)]
    area((-2.4, -3.4, 3.4), (0, 0, 1.0), 2.4, 190, '#FFE3BC'); area((3.4, -3.2, 2.6), (0, 0, 1.0), 2.4, 90, '#FFD9C2'); area((0, .6, 4.6), (0, y, 1.4), 4, 170, '#FFD79C', 1.5); world(.30, '#EBD3C2')
def hospital(clock=True): # the ward at night
    y = 3.0; box('ow', (24, .1, 14), (0, y, 1.5), M('hsw', '#C4D3D2', .9), 0); box('owd', (24, .04, 3.2), (0, y - .06, FLOOR + 1.6), M('hsd', '#7FA5A6', .85), 0); box('owl', (24, .05, .07), (0, y - .08, FLOOR + 3.22), M('hsl', '#EDF2F0', .6), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], M('hsf', '#B9C4C1', .25, .3), None, False)
    box('hwi', (1.9, .06, 1.7), (-2.75, y - .06, 1.75), M('hwi', '#16233F', .3, .4), .02); [box('hwf', q, p, M('hsfr', '#E8EEEE', .6), .01) for q, p in (((2.04, .10, .08), (-2.75, y - .10, 2.61)), ((2.04, .10, .08), (-2.75, y - .10, .89)), ((.08, .10, 1.7), (-3.72, y - .10, 1.75)), ((.08, .10, 1.7), (-1.78, y - .10, 1.75)), ((.05, .08, 1.7), (-2.75, y - .10, 1.75)))]
    if clock: cuff(None, (2.55, y - .10, 1.95), (0, -1, 0), .52, .12, INK, .055); disc(None, (2.55, y - .06, 1.95), (0, -1, 0), .52, .02, WHITE); c = card('ck', .98, .98, picture('clk300', 'clk300', .4), None, .01, .489); c.location = (2.55, y - .13, 1.95)
    CU = M('hcu', '#DDE8E4', .85, sheen=.3); [tube([(.05 + .16 * i, y - .30 - .05 * (i % 2), 2.9), (.05 + .16 * i, y - .30 - .05 * (i % 2), -2.4)], .085, CU, None, res=3) for i in range(9)]; tube([(-.1, y - .30, 2.93), (1.6, y - .30, 2.93)], .03, STEEL, None, res=3)
    area((-1.9, -3.4, 2.9), (0, -.2, .8), 1.8, 170, '#FFE7C6'); area((3.0, -2.8, 3.0), (0, 0, 1.0), 2.0, 80, '#C9DBF5'); area((0, .6, 4.4), (0, 3.0, 1.0), 3, 130, '#CFDDF5', 1.5); world(.30, '#CBD6E2')
def tray(): # between them: a steel trolley with cotton, a bandage and a bottle
    box('gtb', (1.35, 1.0, .06), (0, -.55, TOP - .03), STEEL, .015); [tube([(x, y, TOP - .05), (x, y, FLOOR)], .03, STEEL, None, res=3) for x in (-.6, .6) for y in (-.95, -.15)]; cuff(None, (-.18, -.72, TOP + .09), (0, 0, 1), .12, .17, M('bdg', '#F4ECDD', .9, bumps=((60, 60, 60, .3, .02),)), .03); lathe('dt1', [(0, 0), (.10, 0), (.10, .26), (.04, .31), (.04, .36), (0, .36)], M('dt1', '#8C5A3A', .25, .5), None, 36).location = (.24, -.62, TOP); [blob((.02 + .11 * i, -.92, TOP + .05), (.065, .06, .05), M('ctn', '#FBFBF8', .95, sheen=.6), None, seg=16, rings=10) for i in range(3)]
# ---- the five products of a long routine
def fwash(loc, k=1., yaw=0): g = empty('p1'); turn_(g, loc, yaw); g.scale = (k,) * 3; c = M('pr1', '#8FB3A6', .4, .3); n = 28; Z = ((.08, .115, .11), (.13, .13, .11), (.42, .135, .07), (.62, .14, .014)); mesh('pt1', [(a * math.cos(q), b * math.sin(q), z) for z, a, b in Z for q in [2 * math.pi * i / n for i in range(n)]], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(3) for j in range(n)] + [tuple(3 * n + i for i in range(n))], c, g); lathe('pt2', [(0, 0), (.10, 0), (.105, .08), (0, .085)], M('prw', '#F6F1E8', .4, .3), g, 36); return g
def toner(loc, k=1., yaw=0): g = empty('p2'); turn_(g, loc, yaw); g.scale = (k,) * 3; lathe('pn1', [(0, 0), (.115, 0), (.12, .02), (.12, .46), (.09, .50), (.05, .51), (0, .51)], M('pr2', '#9FC4D6', .12, .8), g, 44); lathe('pn2', [(.055, .50), (.055, .61), (0, .615)], M('bgg', '#D8B06A', .25, .4, metal=.9), g, 32); lathe('pn3', [(.123, .13), (.123, .33)], M('prw', '#F6F1E8', .4, .3), g, 44); return g
def serum(loc, k=1., yaw=0): g = empty('p3'); turn_(g, loc, yaw); g.scale = (k,) * 3; lathe('ps1', [(0, 0), (.095, 0), (.10, .015), (.10, .24), (.07, .275), (.04, .285), (0, .285)], M('pr3', '#A2602E', .10, .9), g, 44); lathe('ps2', [(.045, .28), (.045, .36), (0, .36)], M('bgg', '#D8B06A', .25, .4, metal=.9), g, 28); lathe('ps3', [(.034, .36), (.036, .46), (.02, .49), (0, .492)], M('pr3b', '#2A2228', .5), g, 24); lathe('ps4', [(.103, .06), (.103, .19)], M('prw', '#F6F1E8', .4, .3), g, 44); return g
def creamj(loc, k=1., yaw=0): g = empty('p4'); turn_(g, loc, yaw); g.scale = (k,) * 3; lathe('pc1', [(0, 0), (.165, 0), (.175, .02), (.175, .15), (0, .15)], M('pr4', '#E7A9A0', .3, .5), g, 56); lathe('pc2', [(.18, .15), (.18, .24), (.165, .255), (0, .255)], M('bgg', '#D8B06A', .25, .4, metal=.9), g, 56); return g
def maskp(loc, k=1., yaw=0): g = empty('p5'); turn_(g, loc, yaw); g.scale = (k,) * 3; b = box('pm1', (.40, .035, .52), (0, 0, .26), M('pr5', '#B98BB0', .45, .3), .015, g, 4); blob((0, -.022, .27), (.115, .012, .15), M('prw', '#F6F1E8', .4, .3), g); [blob((s * .045, -.034, .305), (.022, .006, .012), M('pr5', '#B98BB0', .45, .3), g, seg=14, rings=8) for s in (-1, 1)]; blob((0, -.034, .215), (.030, .006, .011), M('pr5', '#B98BB0', .45, .3), g, seg=14, rings=8); g.rotation_euler = (math.radians(-8), 0, math.radians(yaw)); return g
def handcream(loc, k=1., yaw=0): # the one product
    g = empty('hcm'); turn_(g, loc, yaw); g.scale = (k,) * 3; c = M('hc1', '#F3D9CF', .45, .3); n = 40; Z = ((.12, .165, .150), (.18, .190, .150), (.50, .200, .105), (.88, .210, .040), (.98, .212, .014)); mesh('hc1', [(a * math.cos(q), b * math.sin(q), z) for z, a, b in Z for q in [2 * math.pi * i / n for i in range(n)]], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(4) for j in range(n)] + [tuple(4 * n + i for i in range(n))], c, g); lathe('hc2', [(0, 0), (.15, 0), (.155, .12), (0, .125)], M('hc2', '#C08A78', .4, .3), g, 48)
    l = card('hcl', .30, .372, picture('lbh', 'lbh', .5), g, .002, .01); l.rotation_euler = (math.radians(-8.5), 0, 0); l.location = (0, -.138, .56); return g
def row5(): return [fwash((-.40, -.70, TOP), .74, 8), toner((-.16, -.80, TOP), .74), serum((.04, -.96, TOP), .80), creamj((.24, -.78, TOP), .74), maskp((.44, -.70, TOP), .70, -10)]
# ---- pictures of things
def five():
    s = S_(); counter_(); Q = []
    for i, (x, f, k) in enumerate(((-1.34, fwash, 1.22), (-.78, toner, 1.26), (-.24, serum, 1.40), (.30, creamj, 1.18), (.84, maskp, 1.26))): g = f((x, -.86, TOP), k); l = stand('sn%d' % (i + 1), 'st12_%d' % (i + 1), .47, .185, (x, -1.24, TOP), -14, 0, .7); Q.append([g, l.parent])
    b = stand('bl', 'bl12', .62, .816, (1.46, -.80, TOP), -9, -10, .7); look((0, -4.7, .74), (.03, -1.0, .10), 38.5, (0, -1.0, .1), 3.2); s.background(1920); K = lambda *q: set(sum([kids(o) for o in q], [])); s.gone = K(*[o for q in Q for o in q]) | K(b.parent)
    showing(s, None, **{'n%d' % (i + 1): K(*[o for q in Q[i + 1:] for o in q]) | K(b.parent) for i in range(5)}, z=set()); s.run(ONLY)
def crem(): # one product
    s = S_(); counter_(); handcream((-.62, -.98, TOP), 1.30, 8); c = stand('hw', 'hw12', 1.02, .635, (.62, -.95, TOP), -9, -6, .7); look((0, -4.7, .76), (-.02, -1.0, .27), 45, (0, -1.0, .3), 3.0); s.background(1920); K = lambda *q: set(sum([kids(o) for o in q], [])); s.gone = K(c.parent); showing(s, None, w=set()); s.run(ONLY)
def cq(): # three questions about one concern
    s = S_(); counter_(); C_ = [stand('q%d' % i, 'q12_%d' % (i + 1),   .92, 1.114, (-1.02 + 1.02 * i, -.95, TOP), -8, 6 - 6 * i, .7) for i in range(3)]; look((0, -4.7, .74), (0, -1.0, .24), 41, (0, -1.0, .3), 3.2); s.background(1920); K = lambda *q: set(sum([kids(o.parent) for o in q], [])); s.gone = K(*C_); showing(s, None, a=K(*C_[1:]), b=K(C_[2]), c=set()); s.run(ONLY)
def stp(): # five steps, then one
    s = S_(); counter_(); c = stand('rr', 'r12_0', 1.46, 1.237, (.38, -.95, TOP), -8, -4, .7); L5 = row5_(); h = handcream((-.98, -1.02, TOP), .98, 8); K = lambda *q: set(sum([kids(o) for o in q], [])); look((0, -4.7, .74), (-.02, -1.0, .27), 43, (0, -1.0, .3), 3.0); s.background(1920); s.gone = K(h)
    s.state('one', s.all(), lambda: (swap(MATS['rr'], 'r12_1'), setattr(s, 'gone', K(*L5)))); s.state('two', s.all(), lambda: (swap(MATS['rr'], 'r12_2'), setattr(s, 'gone', K(*L5)))); s.run(ONLY)
def row5_(): return [fwash((-1.52, -.78, TOP), .92, 8), toner((-1.22, -.90, TOP), .92), serum((-.96, -1.10, TOP), 1.0), creamj((-1.46, -1.20, TOP), .84), maskp((-.80, -.76, TOP), .90, -10)]
def tim(): s = S_(); counter_(); c = stand('tt', 't12_0', 2.10, 1.12, (.0, -.95, TOP), -9, 0, .7); look((0, -4.7, .72), (0, -1.0, .13), 44, (0, -1.0, .2), 3.2); s.background(1920); states(s, [c], 'tt', a='t12_1', b='t12_2'); s.run(ONLY)
def plan(): s = S_(); topdown(); c = lay(card('pl', 1.50, .92, picture('pl', 'pl12_0', .7), None, .004, .006), 0, -1.02, .004, 1.0); look((.0, -1.94, 1.36), (.0, -1.06, TOP), 45); s.background(1920); states(s, [c], 'pl', p1='pl12_1', p2='pl12_2', p3='pl12_3'); s.run(ONLY)
def pho(): # three photos: her smile, and never her ring
    s = S_(); topdown(); P = []
    for i, (x, y, a) in enumerate(((-.62, -.98, 6), (.0, -1.04, -3), (.62, -.97, 5))): g = empty('ph%d' % i); f = card('pw%d' % i, .60, .74, M('phw', '#FBFAF5', .6), g, .006, .012); c = card('pp%d' % i, .53, .53, picture('en%d' % i, 'en12_%d' % i, .35, .3), g, .002, .004); c.location = (0, -.005, .165); [setattr(q, 'location', q.location) for q in ()]; P.append(lay(g, x, y - .30, .006 + .004 * i, a))
    look((.0, -1.94, 1.36), (.0, -1.02, TOP), 44); s.background(1920); K = lambda *q: set(sum([kids(o) for o in q], [])); s.gone = K(*P); showing(s, None, a=K(*P[1:]), b=K(P[2]), c=set()); s.run(ONLY)
def cart(): # a carton, a cutter
    s = S_(); counter_(); cb = M('ctb', '#B98A58', .9, bumps=((60, 4, 60, .15, .01),)); g = empty('ctn'); turn_(g, (-.30, -.86, TOP), 10); w, d, h = 1.25, .80, .62; [box('ct_', q, r, cb, .008, g) for q, r in (((w, d, .02), (0, 0, .01)), ((w, .02, h), (0, -d / 2, h / 2)), ((w, .02, h), (0, d / 2, h / 2)), ((.02, d, h), (-w / 2, 0, h / 2)), ((.02, d, h), (w / 2, 0, h / 2)))]; [box('ctf', (.02, d, .40), (sx * (w / 2 + .15), 0, h + .10), cb, .006, g).__setattr__('rotation_euler', (0, sx * math.radians(52), 0)) for sx in (-1, 1)]; box('ctt', (.14, .006, h), (0, -d / 2 - .012, h / 2), M('ctt', '#E2CDA2', .5), .001, g)
    [bgoods((-.62 + .34 * i, -.84 + .06 * (i % 2), TOP + .16), (0, 5, 0)[i], 1.05) for i in range(3)]; q = empty('ctr'); turn_(q, (.98, -1.12, TOP + .035), 28); box('cu1', (.50, .11, .07), (0, 0, 0), M('cu1', '#E2A22B', .4, .3), .022, q, 4); box('cu2', (.20, .06, .012), (-.33, 0, 0), STEEL, .002, q); look((0, -4.7, .86), (.06, -1.0, .15), 46, (0, -1.0, .2), 3.0); s.background(1920); s.run(ONLY)
def sink(): # a steel basin and a tap
    box('ct', (14, 1.9, .09), (0, -.65, TOP - .045), M('hst', '#E6E2D8', .5, .2), .02); lathe('bs1', [(.98, .012), (.95, .030), (.84, .012), (.70, -.02)], STEEL, None, 72).location = (0, -.92, TOP); lathe('bs2', [(.84, .013), (.60, .010), (0, .008)], M('bsn', '#AEB6BA', .22, .5, metal=.8), None, 72).location = (0, -.92, TOP); tube(sm([(0, -.10, TOP), (0, -.10, TOP + .95), (0, -.20, TOP + 1.18), (0, -.52, TOP + 1.24), (0, -.76, TOP + 1.12), (0, -.80, TOP + 1.00)], 8), .062, STEEL, None, res=8); disc(None, (0, -.10, TOP), (0, 0, 1), .14, .05, STEEL)
    w = M('wtr', '#DDF0F6', .05, 1.); b = w.node_tree.nodes['Principled BSDF'].inputs; b['Transmission Weight'].default_value = .75; b['Alpha'].default_value = .72; tube([(0, -.80, TOP + 1.0), (.004, -.81, TOP + .70), (-.004, -.82, TOP + .44)], [.044, .038, .040], w, None, res=6)
    lathe('sp1', [(0, 0), (.17, 0), (.18, .02), (.18, .46), (.14, .52), (.06, .54), (.06, .62), (0, .62)], M('sp1', '#F4EFE4', .4, .3), None, 48).location = (1.15, -.62, TOP); tube([(1.15, -.62, TOP + .60), (1.15, -.62, TOP + .72), (1.12, -.66, TOP + .75), (1.06, -.80, TOP + .73)], .030, STEEL, None, res=5); l = card('spl', .27, .175, picture('lbs', 'lbs', .5), None, .002, .01); l.location = (1.15, -.806, TOP + .26)
def wash(): # hands under the tap: before, and after
    s = S_(); hospital(False); sink(); Q = []
    for sd, at, X, N in ((-1, (.50, -.90, TOP + .40), (-.94, .02, -.04), (.10, -.42, .90)), (1, (-.52, -.80, TOP + .30), (.94, -.04, .02), (.05, -.50, .86))): h = handrig('snehan', 'relax', X, N, sd, bend=(0, .10, .30), length=1.6); h.scale = (1.55,) * 3; h.location = at; dryskin(h); Q.append(h)
    fo = M('foam', '#FFFFFF', .7, sheen=.5); rnd = np.random.default_rng(3); [blob((.0 + a * .30, -.98 + b * .16, TOP + .50 + c * .06), (r, r, r * .8), fo, None, seg=14, rings=8) for a, b, c, r in [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(.022, .050)) for _ in range(26)]]
    studio((0, -.8, .6), .7); look((0, -4.6, 1.30), (.06, -.9, .20), 47, (0, -.95, .3), 2.8); s.background(1920); s.run(ONLY)
def band(): # Ritu's finger with a bandage
    s = S_(); hospital(False); box('ct', (14, 1.9, .09), (0, -.65, TOP - .045), M('hst', '#E6E2D8', .5, .2), .02); box('tow', (1.7, .95, .04), (-.05, -1.0, TOP + .02), M('tow', '#B9D3D6', .95, sheen=.5, bumps=((70, 70, 70, .4, .02),)), .015); X, N = (-.96, .05, .02), (.10, -.42, .90); h = handrig(RI, 'point', X, N, -1, bend=(0, .06, .16), length=1.7); h.scale = (2.2,) * 3; h.location = (.62, -.98, TOP + .24)
    q, d, o, r = seg7('point', 0, 1.25, X, N, -1); W_ = M('bdg', '#F4ECDD', .9, bumps=((60, 60, 60, .3, .02),)); [cuff(h, tuple(np.array(q) + np.array(d) * k), tuple(d), r * 1.10, .055, W_, .010) for k in (-.045, 0, .045)]
    cuff(None, (1.30, -.62, TOP + .15), (0, 0, 1), .17, .28, W_, .045); studio((0, -.8, .6), .7); look((0, -4.5, 1.30), (.05, -.98, .06), 52, (0, -1.0, .1), 2.8); s.background(1920); s.run(ONLY)
def hnd(): # Sneha's hands: dry, rough
    s = S_(); hospital(False); X, N = (-.86, .06, .50), (.10, -1., .20); h = handrig('snehan', 'flat', X, N, 1, bend=(-.05, .10, .10), length=1.7); h.scale = (3.0,) * 3; h.location = (.66, -.9, -.44); dryskin(h); studio((0, -.6, .2), .62); look((.0, -4.6, .35), (.0, -.8, .12), 46, (0, -1.0, .1), 2.4); s.background(1920); s.run(ONLY)
def hndw(): # the same hand on her wedding day, with the ring
    s = S_(); party(); X, N = (-.86, .06, .50), (.10, -1., .20); h = handrig('snehv', 'flat', X, N, 1, bend=(-.05, .10, .10), length=1.7); h.scale = (3.0,) * 3; wear(h, 'flat', 2, X, N, 1); h.location = (.66, -.9, -.44); dryskin(h); studio((0, -.6, .2), .55); look((.0, -4.6, .35), (.0, -.8, .12), 46, (0, -1.0, .1), 2.4); s.background(1920); s.run(ONLY)
# ---- people
def eng(): # the engagement: he shows her to the camera, she hides her hands
    two_('arjune', 'snehe', ('smile', 'warm', 'calm'), ('smile', 'warm', 'worry'), al=('down', 'down'), ar=(HIDE, HIDE), speak=(True, False), place=lambda: (party(), studio((0, 0, 1.2), .55)), tgt=.98, dx=1.02, yaw=(16, -10), lens=66)
def wedp(): # the wedding photo: her hand is in front
    def ex(s, a, b, q): garland_(a, .33, .88, .84); garland_(b, .28, .84, .80); wearp(b, SHOWR)
    two_('arjunv', 'snehv', ('smile', 'warm'), ('smile', 'warm'), al=('down', 'down'), ar=('down', SHOWR), speak=(False, False), place=lambda: (party('#8A5A2E', '#6E4322'), studio((0, 0, 1.2), .6)), hold=lambda a, b: ex(None, a, b, None), tgt=.98, dx=1.02, yaw=(14, -12), lens=66)
def saleB(): two_(RI, SN, ('warm', 'smile', 'calm', 'worry'), ('calm', 'warm', 'worry', 'smile'), put=row5, ar=(HIDE, HIDE), tgt=.92, lens=60)
def saleC(): two_(RI, SN, ('warm', 'calm', 'smile'), ('warm', 'calm', 'smile'), put=lambda: [handcream((0, -.86, TOP), .66, 6)], tgt=.92, lens=60, hold=lambda a, b: wearp(b, POSE(.55)['clasp'], -1))
def saleD(): two_(RI, 'snehw', ('warm', 'smile', 'calm'), ('smile', 'warm', 'calm'), put=lambda: [handcream((0, -.86, TOP), .66, 6)], tgt=.92, lens=60, hold=lambda a, b: wearp(b, POSE(.55)['clasp'], -1))
def hosP(): two_(RI, 'snehan', ('calm', 'warm', 'sad', 'worry'), ('calm', 'warm', 'sad', 'smile'), place=lambda: (hospital(), tray(), studio((0, 0, 1.2), .55)), al=('down', 'counter'), tgt=.92, lens=60)
# faces from earlier lessons: only a new place behind them
def ritb(): staff_(RI, ('calm', 'warm', 'worry', 'stern', 'sad'), z=1.50)   # loyalty-programme/ritu
def ritv(): staff_(RI, ('warm', 'smile', 'calm'), z=1.50)   # loyalty-programme/ritw
def rith(): # loyalty-programme/ritu in the hospital
    s = S_(); hospital(False); studio((0, 0, 1.4), .8); a = folk(RI, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.50), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'worry', 'stern', 'sad')); s.run(ONLY)
def sneb(): close_(SN, ('calm', 'warm', 'smile'))   # its-too-expensive/snec
def snen(): # soft-closing/benS in the hospital at night
    s = S_(); hospital(False); studio((0, 0, 1.4), .8); a = sneha((.10, 0, 0), -12); a['look'] = -.3; look((0, -8.6, 1.42), (.07, 0, 1.28), 93, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('warm', 'calm', 'sad', 'smile')); s.run(ONLY)
{f.__name__: f for f in (five, crem, cq, stp, tim, plan, pho, cart, wash, band, hnd, hndw, eng, wedp, saleB, saleC, saleD, hosP, ritb, ritv, rith, sneb, snen)}[ID]()
