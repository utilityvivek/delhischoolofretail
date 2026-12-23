# Selling Without Pressure, "It's Too Expensive": every shot.   python swp5.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'its-too-expensive'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
GOODS = 'home'   # a flask is sold in a home and kitchen store
def draftstate(s, only=None, run=Shot.run): # ST=<state> with a draft: that state; without it: the set as the background shows it
    if s.draft:
        st = os.environ.get('ST'); [l[3]() for l in s.layers if l[0] == 'state' and l[1] == st]; s.id += '-' + st if st else ''
        for o in s.gone: o.hide_render = True
        T_ = [kids(l[2]) for l in s.layers if l[0] == 'thing']; st and [setattr(o, 'hide_render', True) for q in T_ for o in q]
    run(s, only)
Shot.run = draftstate
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
def stand(name, file, w, h, loc, tilt=-10, yaw=0): g = empty(name); turn_(g, loc, yaw); c = card(name, w, h, picture(name, file, .6), g, .010, .012); c.rotation_euler = (math.radians(tilt), 0, 0); c.location = (0, 0, h / 2 * math.cos(math.radians(tilt))); return c
RI = 'ritu'
NK = 'nikhilstaff'; MO = 'mohan'
LOOK[MO] = dict(f=0, skin=0, hair='short', haircolor='#77757A', stache=1, fit='shirt', top='#4A6288', trim='#3C5174', leg='#1F2A3D', shoe='#15171C', tie='#1B2436', watch=1)
def guard(loc, yaw, arms=('down', 'down'), **k): # Mohan ji: uniform, cap, name plate
    a = person(MO, loc, yaw, arms=arms, **k); G = [c for c in a['H'].children if c.type == 'EMPTY'][0]; m = M('capm', '#22304A', .75, sheen=.35, bumps=CLOTH)
    c = lathe('cap', [(.535, 1.915), (.550, 1.925), (.550, 2.06), (.655, 2.19), (.660, 2.225), (.60, 2.275), (.38, 2.36), (0, 2.39)], m, G, 72); c.scale = (1, .96, 1); b = lathe('capb', [(.552, 1.918), (.560, 1.925), (.560, 2.045), (.552, 2.052)], M('capb', '#10131A', .3, .4), G, 72); b.scale = (1, .96, 1); disc(G, (0, -.598, 2.135), (0, -1, .25), .066, .02, GOLD)
    V = []; n = 24
    for r, z in ((.52, 1.945), (.64, 1.915), (.755, 1.865)):
        for i in range(n + 1): t = math.radians(-62 + 124 * i / n); q = .52 + (r - .52) * math.cos(t * 1.42) ** .7 if abs(t * 1.42) < math.pi / 2 else .52; V.append((q * math.sin(t), -q * .96 * math.cos(t), 1.945 - (1.945 - z) * (q - .52) / max(1e-6, r - .52) if r > .52 else z))
    o = mesh('visor', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(2) for i in range(n)], M('visor', '#0D0E11', .18, .7), G); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = .022
    plate(a['R'], .175, .05, .40, -.305, picture('secb', 'secb', .35, .3), r=.012, th=.06, uv=True, x0=.315); return a
LOOK['veer'] = dict(f=0, child=1, skin=1, hair='short', fit='shirt', top='#F1F0EA', trim='#E4E2DA', leg='#3B4357', shoe='#15171C', knot='#8A2F3C')   # Sneha's brother, 9, in his school uniform
LOOK['veerh'] = dict(f=0, child=1, skin=1, hair='short', fit='tee', top='#E0A02E', trim='#C98B1F', leg='#3B4357', shoe='#EDEBE4')   # at home
LOOK['snehan'] = {**LOOK['sneha'], 'top': '#5F9AA0', 'trim': '#4D858B', 'leg': '#4D858B', 'shoe': '#EDEBE4', 'loose': 1}   # Sneha is a hospital nurse
for q in ('veer', 'veerh'): LOOK[q]['haircolor'] = '#140D0B'
def necktie(a, c): # a school tie: the knot closes the collar, and many points let the tie follow a child's round chest (people.py's own tie is for grown men)
    b = next(o for o in a['R'].children if o.name.startswith('body')); B = Skin([tuple(v.co) for v in b.data.vertices], [tuple(f.vertices) for f in b.data.polygons]); T = M('tie' + c, c, .5, sheen=.3); n = 26; V = []
    for i in range(n + 1):
        z = .775 - .80 * i / n; w = float(np.interp(z, (-.025, .09, .58, .775), (.004, .088, .058, .040)))
        for x in (-1, -.5, 0, .5, 1): V.append((x * w, min(B.at(x * w, z, .040)[0][1], float(np.interp(z, (.50, .66), (0, -.318)))) - .010 * (1 - abs(x)), z))
    o = mesh('tie', V, [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(n) for j in range(4)], T, a['R']); o.modifiers.new('so', 'SOLIDIFY').thickness = .014; blob((0, -.318, .805), (.066, .046, .062), T, a['R'])
def namebadge(a, x=.250, z=.590): # pinned to the cloth, high enough that the line at the bottom of the picture never covers it
    b = next(o for o in a['R'].children if o.name.startswith('body')); B = Skin([tuple(v.co) for v in b.data.vertices], [tuple(f.vertices) for f in b.data.polygons]); y = min(B.at(x + dx, z + dz, .030)[0][1] for dx in (-.14, 0, .14) for dz in (-.04, .04)); plate(a['R'], .150, .045, z, y, picture('snb', 'snb', .4, .2), r=.010, th=.034, uv=True, x0=x)
def boy(who, loc, yaw, k=.66, h=1.38, **q):
    a = person(who, (loc[0], loc[1], FLOOR + loc[2] - FLOOR * k), yaw, k, **q); a['H'].scale = (h,) * 3; m = MATS['hm#140D0B']; b = m.node_tree.nodes['Principled BSDF'].inputs; b['Roughness'].default_value = .68; b['Sheen Weight'].default_value = 0.; G = [c for c in a['H'].children if c.type == 'EMPTY'][0]
    for x, y, dx, dy, h_, w in ((.02, .10, .05, -.05, .200, .062), (-.075, .13, -.10, .02, .155, .052), (.115, .13, .14, .03, .150, .050)): tube([(x, y, 2.17), (x + dx * .3, y + dy * .3, 2.17 + h_ * .55), (x + dx, y + dy, 2.17 + h_)], [w, w * .72, .006], m, G, res=6)
    if LOOK[who].get('knot'): necktie(a, LOOK[who]['knot'])
    return a
# ---- the things
def contour(o=0., zt=.90): return [(0, o), (.148 - o, o), (.170 - o, .022 + o * .9), (.170 - o, .72 - o * .35), (.158 - o, .80 - o * .45), (.135 - o, .865 - o * .25), (.135 - o, zt)]
def flask(loc=(0, 0, 0), yaw=0, k=1., price=None, parent=None, label=None): # the flask and the steel bottle look the same from outside; only the price tag tells them apart
    g = empty('flk', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; T = M('mxst', '#C6CAD0', .22, .3, metal=1.); D = M('flkd', '#23262E', .4, .3)
    lathe('fl1', contour(), T, g, 72); lathe('fl2', [(.1712, .060), (.1735, .066), (.1735, .120), (.1712, .126)], D, g, 72); lathe('fl3', [(.142, .885), (.150, .893), (.150, 1.050), (.142, 1.064), (0, 1.066)], D, g, 64); lathe('fl5', [(.128, 1.066), (.126, 1.072), (0, 1.074)], T, g, 56); [lathe('fl4', [(.150, z - .009), (.155, z), (.150, z + .009)], D, g, 64) for z in (.93, .966, 1.002)]
    if price: tube([(.150 * math.cos(a), .150 * math.sin(a), .872) for a in [2 * math.pi * i / 20 for i in range(20)]], .006, M('strg', '#B5562E', .8), g, True, res=2); tube([(0, -.150, .872), (.004, -.176, .80), (.0, -.182, .715)], .006, M('strg', '#B5562E', .8), g, res=2); c = card('tg', .30, .150, picture('tg' + price, 'tg' + price, .6), g, .006, .012); c.location = (0, -.184, .640)
    if label: c = card('flb', .315, .224, picture(label, label, .85), g, .004, .004); c.location = (0, -.177, .40); c.rotation_euler = (0, math.radians(-3), 0)
    return g
def half(name, prof, m, parent, cut, n=40): # the back half of a turned thing: we look at its cut face
    k = len(prof); mesh(name, [(r * math.cos(a), r * math.sin(a), z) for a in [math.pi * i / n for i in range(n + 1)] for r, z in prof], [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n) for j in range(k)], m, parent)
    [mesh(name + 'c', [(s * r, -.0015, z) for r, z in prof], [tuple(range(k))[::s]], cut, parent, False) for s in (1, -1)]
def cutflask(loc, k, two): # cut open: one wall, or two walls that meet at the neck; lime = the walls
    g = empty('cfl'); turn_(g, loc, 0); g.scale = (k,) * 3; T = M('mxst', '#C6CAD0', .22, .3, metal=1.); W_ = M('cutw', '#B9EA2B', .55); glow(W_, .35); CH = M('chc', '#A9642F', .5); glow(CH, .12); t = .024
    half('cf1', contour(0, .94) + contour(t, .94)[::-1], T, g, W_); i = t
    if two: half('cf2', contour(.058, .94) + contour(.058 + t, .94)[::-1], T, g, W_); half('cf3', [(.053, .915), (.135, .915), (.135, .940), (.053, .940)], T, g, W_); i = .058 + t
    P = [q for q in contour(i + .002) if q[1] < .60]; half('cf4', P + [(P[-1][0], .60), (0, .60)], CH, g, CH); return g
def sm(P, n=6): # a smooth line through the points of a profile
    Q = []
    for i in range(len(P) - 1):
        a, b, c, d = [np.array(P[max(0, min(len(P) - 1, j))], float) for j in (i - 1, i, i + 1, i + 2)]
        for q in range(n): u = q / n; Q.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    return Q + [tuple(P[-1])]
def gullak(loc, yaw=0, k=1., label='glab'): # a clay money bank with a lid; returns the pot and the lid
    g = empty('gul'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('gcl', '#B8623B', .82, bumps=((26, 26, 26, .18, .02),)); w = M('gcw', '#F0E2C4', .85)
    B_ = sm([(.205, .012), (.305, .110), (.348, .245), (.330, .375), (.250, .480), (.150, .540)]); rr = lambda z: float(np.interp(z, [q[1] for q in B_], [q[0] for q in B_])); lathe('gu1', [(0, 0), (.165, 0)] + B_ + [(.145, .562), (.128, .562), (.125, .530), (0, .500)], m, g, 72); lathe('gu2', [(rr(z) + .003, z) for z in np.linspace(.420, .450, 6)], w, g, 72); [blob(((rr(.385) + .002) * math.cos(a), (rr(.385) + .002) * math.sin(a), .385), (.012, .012, .012), w, g, seg=14, rings=8) for a in [2 * math.pi * i / 24 for i in range(24)]]
    b = box('gu3', (.150, .03, .024), (0, -.213, .506), M('gslt', '#1A100B', .9), .004, g); b.rotation_euler = (math.radians(-32), 0, 0); c = card('glb', .41, .2916, picture(label, label, .85), g, .004, .006); c.location = (0, -.351, .215); c.rotation_euler = (math.radians(2), math.radians(2.5), 0)
    l = empty('gll', g); lathe('gl1', [(.150, .560), (.158, .572), (.120, .622), (.050, .640), (.036, .668), (.056, .698), (.040, .722), (0, .728)], m, l, 56); return g, l
def money(x, y, yaw=0): return [notes(100, 9, (x, y, TOP), yaw), notes(50, 4, (x + .10, y + .22, TOP), yaw + 14)], coins((x + .40, y + .06, TOP + .002), 13)
def new_(fn): n0 = set(col.objects); fn(); return [o for o in col.objects if o not in n0]
# ---- the places
def cycle(loc, yaw=0, k=1., c='#C2282E'): # a child's bicycle; its front wheel towards +x
    g = empty('cyc'); turn_(g, loc, yaw); g.scale = (k,) * 3; F = M('cyf', c, .28, .6); R = .66; T = lambda p, r, m=F: tube(p, r, m, g, res=6)
    for x in (-1.05, 1.05): C = lambda r: [(x + r * math.cos(a), 0, R + r * math.sin(a)) for a in [2 * math.pi * i / 36 for i in range(36)]]; tube(C(R - .05), .050, BLACK, g, True); tube(C(R - .125), .020, STEEL, g, True); [tube([(x, 0, R), (x + (R - .13) * math.cos(a), 0, R + (R - .13) * math.sin(a))], .005, STEEL, g, res=2) for a in [2 * math.pi * i / 16 for i in range(16)]]; blob((x, 0, R), (.06, .07, .06), STEEL, g, seg=20, rings=10); tube([(x + .69 * math.cos(math.radians(a)), 0, R + .69 * math.sin(math.radians(a))) for a in range(20, 161, 10)], .030, F, g)
    B, S1, H1, H0 = (-.10, 0, .60), (-.40, 0, 1.36), (.68, 0, 1.56), (.76, 0, 1.24); T([B, S1], .042); T([(-.36, 0, 1.24), H1], .040); T([B, H0], .046); T([H1, H0], .050); [T([B, (-1.05, s * .07, R)], .024) for s in (-1, 1)]; [T([(-.37, 0, 1.28), (-1.05, s * .07, R)], .022) for s in (-1, 1)]; [T([H0, (.86, s * .075, .95), (1.05, s * .075, R)], .026) for s in (-1, 1)]
    T([S1, (-.43, 0, 1.50)], .026, STEEL); blob((-.45, 0, 1.545), (.23, .115, .060), BLACK, g); T([H1, (.655, 0, 1.76)], .026, STEEL); tube([(.50, -.42, 1.86), (.63, -.26, 1.88), (.655, 0, 1.80), (.63, .26, 1.88), (.50, .42, 1.86)], .026, STEEL, g, res=6); [tube([(.52, s * .40, 1.862), (.40, s * .46, 1.850)], .042, BLACK, g) for s in (-1, 1)]; blob((.63, -.17, 1.945), (.068, .068, .052), STEEL, g); o = disc(g, (-.10, -.07, .60), (0, -1, 0), .17, .02, STEEL); return g
def flat(bike=True): # Sneha and Veer's home, evening
    box('hw', (18, .1, 10), (0, 3.0, 1.2), M('fw', '#9DB0A6', .9)); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 12, FLOOR), (-15, 12, FLOOR)], [(0, 1, 2, 3)], oak('oakh', '#8A6444', '#B08660', '#9E7550'), None, False); box('hsk', (18, .06, .22), (0, 2.93, FLOOR + .11), M('skt', '#EFE7D8', .6), .01)
    box('hwi', (1.7, .06, 2.1), (-2.55, 2.94, 1.35), M('hwi', '#1D2B4A', .3, .4), .02); [box('hwf', q, p, M('hwf', '#EFE4D2', .6), .01) for q, p in (((1.84, .10, .08), (-2.55, 2.90, 2.41)), ((1.84, .10, .08), (-2.55, 2.90, .29)), ((.08, .10, 2.1), (-3.43, 2.90, 1.35)), ((.08, .10, 2.1), (-1.67, 2.90, 1.35)), ((.05, .08, 2.1), (-2.55, 2.90, 1.35)))]
    framed(.96, .725, (1.62, 2.93, 1.42), picture('vdr', 'vdr', .7)); bike and cycle((1.75, 2.15, FLOOR), 180, 1.12)
    area((2.6, 1.0, 2.8), (.6, 2.0, .2), 1.2, 55, '#FFD49A'); area((-3.2, -2.8, 3.8), (0, 0, 0), 2.4, 150, '#FFE3C0'); world(.30, '#E6D9C8')
def counter_(): back(poster=None); counter(); desk((0, -1.1, -.1), .85)
# ---- the store
def flsk(): # morning: the flask on its shelf, and beside it a bottle that looks the same
    s = S_(); box('rw', (12, .1, 8), (0, .75, .8), M('rwm', '#D8C9B2', .85)); box('rs', (7, 1.7, .09), (0, -.45, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .015); box('rs2', (7, .5, .08), (0, .45, 1.22), OAK, .012); area((-1.7, -2.6, 2.2), (0, -.4, 0), 1.2, 80, '#FFEFD6'); area((2.2, -2.4, .9), (0, -.4, 0), 1.6, 26, '#DCE8FF'); world(.32)
    [hgoods((x, y, TOP), q, 1.3, w) for x, y, q, w in ((-1.82, .20, 0, 8), (-1.05, .36, 3, 0), (.10, .38, 4, 0), (1.25, .34, 7, 0), (2.02, .20, 1, -8))]; [hgoods((x, .42, 1.27), q, 1.1) for x, q in ((-1.7, 2), (-.9, 5), (-.1, 0), (.7, 3), (1.5, 6), (2.3, 4))]; flask((-.42, -.70, TOP), 6, 1.28, '1199'); flask((.52, -.42, TOP), -6, 1.28, '399')
    look((.12, -4.5, .52), (.08, -.5, .15), 43, (0, -.75, .1), 2.6); s.background(1920); s.run(ONLY)
def twoR(who, things, m1, m2, arm='down'): # Ritu and a customer, the product between them
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (1.45, 5., .09), (0, 1.2, TOP - .045), OAK, .015); box('cf', (1.32, 4.9, 2.0), (0, 1.2, TOP - 1.09), INK, .02); box('cl', (1.33, 4.91, .05), (0, 1.2, TOP - .30), LIME, 0); area((0, -4.4, 1.6), (0, -.8, -.3), 1.2, 26, '#FFF3E0'); things(s)
    a = person(RI, (-1.52, .1, -.08), 38, arms=('down', arm), full=True); b = guard((1.52, .1, -.08), -36, arms=('clasp', 'clasp'), full=True) if who == 'mohan' else person(who, (1.52, .1, -.10), -36, arms=('clasp', 'clasp'), full=True); a['look'] = .3; b['look'] = -.3; look((0, -10.2, 1.35), (.0, 0, .84), 62, (0, -.4, 1.2), 1.3); s.background(1280); s.person(a, False, m1); s.person(b, False, m2); s.run(ONLY)
def saleS(): twoR('sneha', lambda s: flask((0, -.80, TOP), 0, .92, '1199'), ('warm', 'calm', 'worry'), ('calm', 'warm', 'worry'))
def saleG(): twoR('mohan', lambda s: flask((0, -.80, TOP), 0, .92, '399'), ('warm', 'smile'), ('warm', 'smile'), 'offer')
def close_(who, moods): s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person(who, (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, moods); s.run(ONLY)
def snec(): close_('sneha', ('calm', 'warm', 'smile'))   # its face comes from add-ons-that-help/snec
def arjc(): close_('arjun', ('calm', 'worry', 'warm'))   # its face comes from add-ons-that-help/arjc
def ritu(): s = S_(); back(poster=-1.05); studio((0, 0, 1.4)); a = person(RI, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.50), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'worry', 'stern', 'sad')); s.run(ONLY)   # its face comes from trust-your-own-screen/ritu
def veep(): # what Ritu sees: a money bank, a flask, and between them a boy who is just tall enough
    s = S_(); storefloor(-3.2); studio((0, 0, .5), .9); world(.34); box('ct', (12, 1.40, .09), (0, -1.05, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02); box('cf', (12, 1.28, 2.0), (0, -1.05, TOP - 1.09), INK, .02); desk((0, -1.1, -.1), .5); g, l = gullak((-.88, -.98, TOP), 9, 1.12); flask((.90, -.98, TOP), -7, 1.02, '1199')
    l2 = empty('gl2'); turn_(l2, (-1.34, -1.34, TOP + .17), 0, 0); l2.rotation_euler = (math.radians(196), math.radians(14), 0); l2.scale = (1.12,) * 3; [setattr(q, 'location', (0, 0, -.64)) for q in [link(bpy.data.objects.new('gl1b', c.data), l2) for c in l.children]]; mo = new_(lambda: money(-.42, -1.44, 6)); mo = [o for o in mo if o.type in ('MESH', 'CURVE')]
    a = boy('veer', (0, .30, 0), 0); L_ = skin2(LOOK['veer']); [blob((sx * (.285 + .066 * i), -.372, TOP + .010), (.030, .062, .026), L_, None, seg=24, rings=14) for sx in (-1, 1) for i in range(4)]
    look((0, -7.4, 1.05), (0, 0, .16), 60, (0, -.2, .3), 1.6); s.background(1920); s.gone = set(kids(l2)) | set(mo); s.state('open', s.all(), lambda: setattr(s, 'gone', set(kids(l)))); s.person(a, True, ('calm', 'warm', 'worry', 'smile')); s.run(ONLY)
def veec(): # Veer, close
    s = S_(); storefloor(-3); studio((0, 0, .45), .9); world(.34); a = boy('veer', (.07, 0, 0), -9); look((0, -8.6, .62), (.05, 0, .19), 104, (0, -.35, .2), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile', 'worry')); s.run(ONLY)
def offr(): # the same table without the money bank: only bg, the hand is the one of gulc
    s = S_(); counter_(); flask((.10, -.94, TOP), 3, 1.0, '1199'); look((.05, -4.5, .80), (.05, -1.05, .07), 41, (0, -1.15, -.1), 3.2); s.background(1920); s.run(ONLY)
def gulc(): # the money bank; Ritu's hand puts the cheaper bottle beside the flask
    s = S_(); counter_(); g, l = gullak((-.90, -.92, TOP), 8, 1.24); flask((.10, -.94, TOP), 3, 1.0, '1199'); X, N = (-.86, .30, -.30), (-.14, .25, .95); h = handrig(RI, 'pinch', X, N, -1, bend=(.0, .05, .26)); aim(h, 'pinch', X, N, -1, (.98, -1.10, TOP + 1.03)); b = flask((0, 0, 0), -4, 1.0, '399'); b.parent = h; b.location = Vector((.90, -1.02, TOP + .003)) - h.location
    l2 = empty('gl2'); l2.location = (-1.44, -1.36, TOP + .19); l2.rotation_euler = (math.radians(196), math.radians(14), 0); l2.scale = (1.24,) * 3; [setattr(q, 'location', (0, 0, -.64)) for q in [link(bpy.data.objects.new('gl1b', c.data), l2) for c in l.children]]; mo = [o for o in new_(lambda: money(-.52, -1.42, 5)) if o.type in ('MESH', 'CURVE')]
    A_ = [o for o in s.all() if o not in set(kids(h))]; C = [o for o in A_ if o not in set(kids(l2)) | set(mo)]; b2 = flask((.90, -1.02, TOP), -4, 1.0, '399'); look((.05, -4.5, .80), (.05, -1.05, .07), 41, (0, -1.15, -.1), 3.2); hid = set(kids(l2)) | set(mo)
    s.background(1920); s.gone = hid | set(kids(b2)); s.thing('put', h, catch=C, sharp=True, full=True); s.state('on', A_ + kids(b2), lambda: setattr(s, 'gone', hid)); s.state('open', A_ + kids(b2), lambda: setattr(s, 'gone', set(kids(l)))); s.run(ONLY)
def samw(): # they look the same from outside. Inside: one wall, two walls
    s = S_(); counter_(); y, k = -1.0, 1.14; a = flask((-.42, y, TOP), 0, k, '399'); b = flask((.42, y, TOP), 0, k, '1199'); ca = cutflask((-.42, y, TOP), k, False); cb = cutflask((.42, y, TOP), k, True); la = stand('w1', 'w1', .62, .292, (-1.10, -1.05, TOP), -10, 7); lb = stand('w2', 'w2', .62, .292, (1.10, -1.05, TOP), -10, -7); st = set(steam((.42, y, TOP + .92 * k), 18, .58, 3, k=.10, drift=-.08))
    look((0, -4.6, .74), (0, -1.0, .13), 42, (0, -1.05, .1), 3.4); G = lambda *q: set(sum([kids(o) for o in q], [])); s.background(1920); s.gone = G(ca, cb, la, lb) | st; s.state('c1', s.all(), lambda: setattr(s, 'gone', G(a, cb, lb) | st)); s.state('c2', s.all(), lambda: setattr(s, 'gone', G(a, b) | st)); s.state('hot', s.all(), lambda: setattr(s, 'gone', G(a, b))); s.run(ONLY)
def cards(): # three reasons, three answers
    s = S_(); counter_(); C = [stand(n, n + '0', .90, .70, (x, -1.0, TOP), -12, w) for n, x, w in (('ca', -1.00, 7), ('cb', 0, 0), ('cc', 1.00, -7))]; look((0, -4.6, .66), (0, -1.02, -.03), 39, (0, -1.1, -.1), 3.2); s.background(1920)
    for i, n in enumerate(('ca', 'cb', 'cc')): s.state(f'k{i + 1}', s.all(), lambda i=i: [swap(MATS[q], q + str(int(j == i))) for j, q in enumerate(('ca', 'cb', 'cc'))])
    s.run(ONLY)
def cmp(): # his phone and her flask, side by side
    s = S_(); counter_(); flask((-1.00, -.98, TOP), 5, 1.12, None); c = stand('lit', 'lit0', .74, .51, (-.34, -1.06, TOP), -12, 3); h = handrig('arjun', 'grip', (-1, .08, .12), (0, 1, .05), -1, bend=(.30, .1, .8)); h.scale = (1.75,) * 3; h.location = (1.00, -1.52, -.02); ph, p = phone('onl0', h); ph.location = (-.175, -.085, .045); look((.02, -4.5, .64), (.02, -1.05, .05), 42, (0, -1.35, .0), 3.2); s.background(1920); s.state('ml', s.all(), lambda: (swap(MATS['phs'], 'onl1'), swap(MATS['lit'], 'lit1'))); s.run(ONLY)
def plan(): # the practice
    s = S_(); topdown(); c = lay(card('p5', 1.10, .90, picture('p5', 'p5_0', .7), None, .004, .006), 0, -1.02, .004, -1.2); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); s.background(1920); states(s, [c], 'p5', p1='p5_1', p2='p5_2', p3='p5_3', p4='p5_4'); s.run(ONLY)
# ---- home, and the hospital
def bagf(): # her bag, from above: her card, and a flask with a paper on it
    s = S_(); box('tb', (9, 6, .1), (0, -1.0, TOP - .05), oak('oakh', '#8A6444', '#B08660', '#9E7550'), .01); m = M('bgc', '#35566B', .9, sheen=.3, bumps=CLOTH); m2 = M('bgi', '#D3C6AC', .95, sheen=.2, bumps=CLOTH); W, D, H = 1.74, 1.12, .52; g = empty('bg'); turn_(g, (0, -1.02, TOP), 3)
    [box('bgw', (W + .10, .085, H), (0, sy * D / 2, H / 2), m, .038, g, 5) for sy in (-1, 1)]; [box('bgw', (.085, D, H), (sx * W / 2, 0, H / 2), m, .038, g, 5) for sx in (-1, 1)]; box('bgb', (W, D, .03), (0, 0, .10), m2, .01, g); [box('bgl', q, p, m2, .008, g) for q, p in (((W - .06, .02, H - .06), (0, D / 2 - .05, H / 2)), ((W - .06, .02, H - .06), (0, -D / 2 + .05, H / 2)), ((.02, D - .06, H - .06), (W / 2 - .05, 0, H / 2)), ((.02, D - .06, H - .06), (-W / 2 + .05, 0, H / 2)))]
    [tube([(-.34, sy * (D / 2 + .01), H - .06), (-.36, sy * (D / 2 + .11), H - .02), (-.26, sy * (D / 2 + .27), .14), (0, sy * (D / 2 + .35), .06), (.26, sy * (D / 2 + .27), .14), (.36, sy * (D / 2 + .11), H - .02), (.34, sy * (D / 2 + .01), H - .06)], .034, M('bgh', '#A8713F', .6), g) for sy in (-1, 1)]
    f = flask((0, 0, 0), 0, 1.30, None, g); f.rotation_euler = (math.radians(-90), 0, math.radians(-97)); f.location = (-.76, .27, .345); c = card('gl2c', .60, .427, picture('glab2', 'glab2', .85), g, .004, .004); c.rotation_euler = (math.radians(-90), 0, math.radians(-7)); c.location = (-.19, .205, .575)
    box('bgs', (.72, .50, .20), (.40, -.28, .215), cloth('#C8973C'), .06, g, 5); i = card('nid', .255, .3655, picture('nid', 'nid', .4, .3), g, .010, .016); i.rotation_euler = (math.radians(-88), 0, math.radians(9)); i.location = (.42, -.265, .335); tube([(.395, -.09, .335), (.28, -.11, .335), (.14, -.24, .330), (.02, -.36, .27), (-.14, -.34, .15), (-.34, -.26, .14), (-.55, -.36, .14), (-.70, -.22, .14)], .013, M('lny', '#2F7F86', .7), g)
    area((-1.3, -2.3, 2.0), (0, -1.0, TOP), .9, 62, '#FFE0B4'); area((1.6, -1.4, 1.8), (0, -1.0, TOP), 1.2, 20, '#CFE0FF'); world(.30, '#DCDDE4'); look((.0, -2.42, 2.26), (.0, -1.04, TOP + .22), 40, (0, -1.02, TOP + .5), 3.2); s.background(1920); s.run(ONLY)
def sneh(): # Sneha, dressed for the hospital, at home
    s = S_(); flat(); studio((0, 0, 1.4), 1.05); a = person('snehan', (-.08, 0, 0), 9); namebadge(a); a['look'] = .2; look((0, -8.6, 1.40), (-.05, 0, 1.28), 88, (.1, -.45, 1.4), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'sad', 'smile')); s.run(ONLY)
def veeh(): # Veer at home, his red bicycle behind him
    s = S_(); flat(); studio((0, 0, .35), 1.1); a = boy('veerh', (-.42, 0, 0), 10); look((0, -8.6, .48), (.06, 0, -.02), 82, (-.3, -.35, .2), 1.6); s.background(1280); s.person(a, True, ('warm', 'calm', 'smile')); s.run(ONLY)
def hosp(): # three in the morning
    s = S_(); y = 3.0; box('ow', (24, .1, 14), (0, y, 1.5), M('hsw', '#C4D3D2', .9), 0); box('owd', (24, .04, 3.2), (0, y - .06, FLOOR + 1.6), M('hsd', '#7FA5A6', .85), 0); box('owl', (24, .05, .07), (0, y - .08, FLOOR + 3.22), M('hsl', '#EDF2F0', .6), 0)
    box('hwi', (1.9, .06, 1.7), (-2.75, y - .06, 1.75), M('hwi', '#16233F', .3, .4), .02); [box('hwf', q, p, M('hsf', '#E8EEEE', .6), .01) for q, p in (((2.04, .10, .08), (-2.75, y - .10, 2.61)), ((2.04, .10, .08), (-2.75, y - .10, .89)), ((.08, .10, 1.7), (-3.72, y - .10, 1.75)), ((.08, .10, 1.7), (-1.78, y - .10, 1.75)), ((.05, .08, 1.7), (-2.75, y - .10, 1.75)))]
    cuff(None, (1.95, y - .10, 1.95), (0, -1, 0), .52, .12, INK, .055); disc(None, (1.95, y - .06, 1.95), (0, -1, 0), .52, .02, WHITE); c = card('ck', .98, .98, picture('clk300', 'clk300', .4), None, .01, .489); c.location = (1.95, y - .13, 1.95)
    box('ct', (12, 1.2, .09), (0, -1.0, TOP - .045), M('hst', '#E6E2D8', .5, .2), .02); box('kf', (12, .06, 2.4), (0, -1.55, TOP - 1.29), M('hsd', '#7FA5A6', .85), .01); flask((1.10, -1.02, TOP), -8, 1.10, None, None, 'glab2'); cup((-.98, -1.12, TOP), '#F1EDE2', 1.7); st = steam((-.98, -1.12, TOP + .24), 20, .62, 4, k=.10, drift=.10); q = card('clb', .62, .82, M('hpp', '#FBFAF5', .7), None, .010, .02); lay(q, .28, -1.22, .012, -9)
    area((-1.9, -3.4, 2.6), (0, -.2, .8), 1.5, 150, '#FFE3BC'); area((3.0, -2.6, 3.0), (0, 0, 1.0), 2.0, 60, '#BBD0F2'); area((0, .6, 4.4), (0, 3.0, 1.0), 3, 110, '#C9DAF5', 1.5); world(.24, '#C3D0E2')
    a = person('snehan', (-.02, 0, 0), -3); namebadge(a); a['look'] = .3; a['down'] = .6; look((0, -8.6, 1.35), (.06, 0, .66), 51, (0, -.6, .9), 1.5); s.background(1920)
    if os.environ.get('BODY'): s.gone = set(st) # steam in front of a sleeve leaves speckles in her layer: photograph the body on its own with BODY=1
    s.person(a, False, ('warm', 'smile')); s.run(ONLY)
{f.__name__: f for f in (flsk, saleS, saleG, snec, arjc, ritu, veep, veec, offr, gulc, samw, cards, cmp, plan, bagf, sneh, veeh, hosp)}[ID]()
