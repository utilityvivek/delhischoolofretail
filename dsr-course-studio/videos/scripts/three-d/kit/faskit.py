# Loaded after swpkit.py and eiskit.py by every lesson of "Fashion: Fitting Room to Billing": its new people, the fitting rooms, the tailor's room, cloth, labels, scissors, socks.
GOODS = 'fashion'
KO = lambda *q: KS(*[o.parent for o in q])
# ---- people
LOOK['dev'] = dict(f=0, skin=1, hair='short', haircolor='#1B1614', fit='polo', top='#1C1E24', trim='#30333C', leg='#2B3445', shoe='#15171C', badge='Dev')
LOOK['tara'] = dict(f=1, skin=1, hair='bob', haircolor='#2A1B17', glasses=1, fit='polo', top='#1C1E24', trim='#30333C', leg='#3A3D45', shoe='#6E4A3A', badge='Tara', ears=1, bangles=['#C9785B'])   # new in the store: this is her first job
LOOK['desai'] = dict(f=0, skin=1, hair='side', haircolor='#D9D8D4', fit='shirt', top='#A9B8AE', trim='#97A79C', leg='#3A3D45', shoe='#3A2A20', watch=1)   # checked cloth in a textile mill for 30 years; he cannot see
LOOK['desaiw'] = {**LOOK['desai'], 'top': '#F1E7D3', 'trim': '#E2D5BC'}   # the soft shirt for the wedding
LOOK['master'] = dict(f=0, skin=0, hair='grey', haircolor='#8E8C8B', glasses=1, stache=1, fit='shirt', top='#54705F', trim='#486252', leg='#3A3D45', shoe='#3A2A20')   # Master ji, the tailor
LOOK['raghav'] = dict(f=0, skin=1, hair='side', haircolor='#231713', fit='shirt', top='#C9D8E4', trim='#B5C7D6', leg='#2B3445', shoe='#15171C')   # before his final interview
LOOK['raghavj'] = {**LOOK['raghav'], 'fit': 'jacket', 'top': '#2C3E66', 'trim': '#24345A', 'inner': '#F2F0EA'}
LOOK['bride'] = dict(f=1, skin=1, hair='long', haircolor='#1E1412', fit='kurti', top='#A3212F', trim='#D9A441', print_='#E3B45A', dupatta='#B5303C', leg='#A3212F', shoe='#6E4A3A', ears=1, bindi=1, bangles=['#D9A441', '#B52B25', '#D9A441'])   # Desai ji's daughter
def darkglasses(a): # round dark glasses, like people wear who cannot see. Each lens is one smooth dome in rings (a fan round one middle point looks like a cone)
    G = headtop(a); glass = M('dkg', '#15181D', .20, .0); rim = M('dkr', '#2B2622', .30, .55); N, R = 64, 10; Z = 1.612; r = .166
    for s in (-1, 1):
        gx = s * .180; ym = -head_front(gx, Z) - .058; Y = lambda x: ym + (x - gx) * s * .26; ring = lambda q: [(gx + q * math.cos(2 * math.pi * i / N), Z + q * math.sin(2 * math.pi * i / N)) for i in range(N)]
        V = [(gx, ym - .026, Z)] + [(x, Y(x) - .026 * (1 - (j / R) ** 2), z) for j in range(1, R + 1) for x, z in ring(r * j / R)]; at = lambda j, i: 1 + (j - 1) * N + i % N
        F = [(0, at(1, i), at(1, i + 1)) for i in range(N)] + [(at(j, i), at(j + 1, i), at(j + 1, i + 1), at(j, i + 1)) for j in range(1, R) for i in range(N)]
        o = mesh('dg', V, F, glass, G, True); [setattr(q, 'use_smooth', True) for q in o.data.polygons]
        tube([(x, Y(x), z) for x, z in ring(r + .003)], .0125, rim, G, True); tube([(s * .345, ym + .040, 1.630), (s * .43, -.30, 1.640), (s * .515, -.12, 1.640), (s * .535, .03, 1.625)], .0110, rim, G)
    ym = -head_front(.18, Z) - .058; tube(sm([(-.030, ym - .044, 1.640), (-.015, ym - .056, 1.656), (0, ym - .060, 1.660), (.015, ym - .056, 1.656), (.030, ym - .044, 1.640)], 4), .0115, rim, G); return a
def tapeneck(a, c='#E9C23A'): # a tailor's tape round the neck, both ends in front
    m = M('tpn', c, .6); d = M('tpk', '#2A2A2A', .6); S = skinof(a, ('body', 'jacket')); y = lambda x, z: min(q.at(x, z, .022)[0][1] for q in S)
    for s in (-1, 1): ribbon(sm([(s * .02, .30, .985), (s * .20, .20, 1.0), (s * .285, .02, .965)] + [(s * (.275 - .02 * u), y(s * (.275 - .02 * u), .90 - (1.05 + .12 * s) * u) - .004, .90 - (1.05 + .12 * s) * u) for u in (0, .15, .3, .5, .75, 1)], 5), .072, m, a['R'], .010); [box('tk', (.05 if i % 5 else .072, .004, .010), (s * .262, y(s * .262, .78 - .075 * i) - .014, .78 - .075 * i), d, 0, a['R']) for i in range(13)]
    return a
def tikka(a): # a bride's gold on the parting
    G = headtop(a); K = Skin(*iso(lambda P: head_sdf(P, 1), (-.6, -.6, 1.0), (.6, .1, 2.25), .02)); blob(K.at(0, 1.945, .012)[0], (.040, .016, .046), GOLD, G, seg=24, rings=12); blob(K.at(0, 1.945, .024)[0], (.017, .010, .020), RED, G, seg=18, rings=10); return a
BUILD.update(desai=lambda *q, **k: darkglasses(person('desai', *q, **k)), desaiw=lambda *q, **k: darkglasses(person('desaiw', *q, **k)), master=lambda *q, **k: tapeneck(person('master', *q, **k)), bride=lambda *q, **k: tikka(person('bride', *q, **k)))
MOOD['shut'] = (.1501, .10, .60)   # eyes closed, a small smile
def shutable(a): e0 = a['eyes']; a['eyes'] = lambda look=0., blink=0., brow=0., worry=0., down=0.: e0(look, 1. if abs(brow - .1501) < 1e-6 else blink, brow, worry, down); return a
CANE = ((.62, -.62, -.40), (-.10, -1, -.16), (0, -.10, 1), 'relax')   # a hand resting on the top of a cane
def cane(a, s=-1): # a white cane with a red end, under the resting hand (s=-1: the arm on the viewer's left)
    W_ = M('cnw', '#F6F5F0', .35, .3); x, y, z = s * .605, -.76, -.485; blob((x, y, z), (.062, .075, .050), M('cnk', '#2A2E36', .5), a['R'], seg=24, rings=14); tube([(x, y, z), (x, y - .03, -1.95)], .030, W_, a['R'], res=8); tube([(x, y - .03, -1.95), (x, y - .035, FLOOR + .02)], .031, RED, a['R'], res=8); return a
# ---- cloth
CK = dict(cot=(.92, 0., .55), lin=(.95, 0., 1.2), vis=(.50, .10, .15), pol=(.24, .35, .08), den=(.92, 0., .12), ble=(.92, 0., .6))   # roughness, coat, relief
def clothm(k, file=None): # a woven cloth from a small repeating picture (needs a UV map)
    n = 'cl_' + k
    if n in MATS: return MATS[n]
    r, c, b_ = CK[k]; m = picture(n, file or 'fs1_t' + k, r, c); N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; i = [q for q in N if q.type == 'TEX_IMAGE'][0]; p.inputs['Sheen Weight'].default_value = .25 if k != 'pol' else .05; q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = min(1, b_ * .5); q.inputs['Distance'].default_value = .006; L.new(i.outputs[0], q.inputs['Height']); L.new(q.outputs[0], p.inputs['Normal']); return m
def grid(name, F, nu, nv, m, parent=None, rep=2.2, th=.012): # a sheet: F(u, v) -> point; u, v from 0 to 1; UV in real size
    P = np.array([[F(i / nu, j / nv) for j in range(nv + 1)] for i in range(nu + 1)], float); V = P.reshape(-1, 3); k = nv + 1; o = mesh(name, V, [(i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1) for i in range(nu) for j in range(nv)], m, parent)
    du = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, nv // 2], axis=0), axis=1))]; dv = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[nu // 2], axis=0), axis=1))]; UV = np.array([(du[i] * rep, dv[j] * rep) for i in range(nu + 1) for j in range(k)]); l = o.data.uv_layers.new(name='UVMap'); idx = [q.vertex_index for q in o.data.loops]; l.data.foreach_set('uv', UV[idx].astype(np.float32).ravel()); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = th; return o
def drape(kind, loc, w=1.55, drop=1.42): # a piece of cloth over a wooden bar: every fabric falls in its own way. Its foot stands on the counter
    g = empty('drp', None, loc); A_ = dict(cot=(.050, 11, .010), lin=(.030, 7, .020), vis=(.105, 15, 0), pol=(.070, 10, 0), den=(.020, 5, .006), ble=(.045, 10, .006))[kind]; rs = np.random.RandomState(4); fr = rs.uniform(3, 17, (9, 2)); ph = rs.uniform(0, 6, 9); r = .055; H = drop + .16; Z0 = H
    [tube([(s * (w / 2 + .10), .02, 0), (s * (w / 2 + .10), .02, H)], .030, OAK, g, res=8) for s in (-1, 1)]; [box('dft', (.12, .62, .05), (s * (w / 2 + .10), .02, .025), OAK, .015, g) for s in (-1, 1)]; tube([(-w / 2 - .14, .02, H), (w / 2 + .14, .02, H)], .036, OAK, g, res=8); lens_ = drop * 1.35
    def F(u, v):
        x = (u - .5) * w; s = v * lens_ - .32; crease = sum(abs(math.sin(fr[i][0] * x + fr[i][1] * s * .8 + ph[i])) ** 6 for i in range(9)) / 9
        if s < 0: y, z, t = .02 + r, Z0 + s, 0.
        elif s < math.pi * r: a = s / r; y, z, t = .02 + r * math.cos(a), Z0 + r * math.sin(a), 0.
        else: d = s - math.pi * r; y, z, t = .02 - r, Z0 - d, min(1, d / .9)
        am, f, cr = A_; pinch = 1 - (.16 if kind == 'vis' else .05 if kind != 'den' else 0) * t; wave_ = math.sin(f * x + .7 * math.sin(3.1 * x + ph[0]) + .5 * t) * am * (.18 + .82 * t); return (x * pinch, y + (-1 if s >= 0 else 0) * (wave_ + am * .8 * t) - cr * crease * 3 * (s > .1), max(z, .012 + .02 * (1 + math.sin(f * x)) * (z < .02)))
    o = grid('drc', F, 150, 96, clothm(kind), g, 2.0 if kind != 'vis' else 1.6, .012 if kind != 'den' else .026)
    if kind == 'den': th = M('sth', '#E08A2C', .7); [[tube([(x_, F((x_ / w) + .5, v)[1] - .024, F((x_ / w) + .5, v)[2]) for v in np.linspace(a, a + .012, 3)], .0058, th, g, res=3) for a in np.arange(.33, .97, .024)] for x_ in (-w / 2 + .07, -w / 2 + .12)]
    return g
def sheet_(kind, w=3.4, d=2.2, loc=(0, -1.05, TOP), a=.035, seed=3): # cloth lying on the counter, softly wrinkled
    R_ = np.random.RandomState(seed); fr = R_.uniform(1.0, 4.6, (7, 2)) * R_.choice((-1, 1), (7, 2)); ph = R_.uniform(0, 6, 7); g = empty('shg', None, loc); grid('sht', lambda u, v: ((u - .5) * w, (v - .5) * d, .03 + a * (1 + sum(math.sin(fr[i][0] * (u - .5) * w + fr[i][1] * (v - .5) * d + ph[i]) for i in range(7)) / 3.2)), 90, 60, clothm(kind), g, 2.0); return g
def labelshot(first, w, h, kind, keys=(), z=.10, cam_=(.0, -1.92, 1.30), yaw=-1.5, **files): # a sewn label, very close
    s = S_(); topdown(); sheet_(kind); c = lay(card('lbw', w, h, picture('lbw', first, .55), None, .010, .02), 0, -1.03, z, yaw); look(cam_, (.0, -1.04, TOP), 46); s.background(1920); states(s, [c], 'lbw', **files); s.run(ONLY)
def garland(x0, x1, z, y, sag=.35, n=26, k=1.): # marigolds on a string
    O_ = [M('mg%d' % i, c, .8, sheen=.5, bumps=((40, 40, 40, .6, .02),)) for i, c in enumerate(('#E8862A', '#F2B632', '#D9591F'))]; [blob((x0 + (x1 - x0) * i / n, y, z - sag * (1 - (2 * i / n - 1) ** 2)), (.105 * k, .095 * k, .100 * k), O_[i % 3], None, seg=16, rings=10) for i in range(n + 1)]
def garlandv(x, z0, z1, y, k=1.): n = int((z0 - z1) / (.17 * k)); O_ = [M('mg%d' % i, c, .8, sheen=.5, bumps=((40, 40, 40, .6, .02),)) for i, c in enumerate(('#E8862A', '#F2B632', '#D9591F'))]; [blob((x, y, z0 - .17 * k * i), (.100 * k, .09 * k, .095 * k), O_[(i // 2) % 3], None, seg=16, rings=10) for i in range(n)]
def fairy(x0, x1, z, y, sag=.4, n=22): L_ = M('fry', '#FFE2A0', .4); glow(L_, 5); [blob((x0 + (x1 - x0) * i / n, y, z - sag * (1 - (2 * i / n - 1) ** 2)), (.028,) * 3, L_, None, seg=10, rings=6) for i in range(n + 1)]
# ---- tools
TAPE = lambda: M('tpe', '#F0C62F', .55)
def tapeband(P, w=.075, up=(0, 0, 1), parent=None, side=1.): # a measuring tape along the points P with its marks
    P = [np.array(p, float) for p in P]; o = ribbon([tuple(p) for p in P], w, TAPE(), parent, .008, side=up) if True else None; K_ = M('tpk', '#2A2A2A', .6); L_ = np.r_[0, np.cumsum([np.linalg.norm(b - a) for a, b in zip(P, P[1:])])]; n = int(L_[-1] / .055)
    for i in range(1, n): d = i * .055; j = max(0, min(len(P) - 2, int(np.searchsorted(L_, d)) - 1)); t = unit(P[j + 1] - P[j]); p = P[j] + t * (d - L_[j]); u = np.array(up, float); nn = np.cross(t, u); nn = unit(nn) * side; h = w * (.80 if i % 4 == 0 else .42); q = p + u * (w / 2 - h / 2) * -1 + nn * .009; e = .0045 if i % 4 else .007; mesh('tkm', [tuple(q + t * a * e + u * b * h / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], K_, parent, False)
    return o
FORM = [(0, 1.16), (.13, 1.15), (.150, 1.06), (.165, .93), (.24, .83), (.44, .72), (.52, .55), (.545, .30), (.50, .08), (.405, -.16), (.42, -.32), (.52, -.55), (.585, -.80), (.575, -.98), (.50, -1.06), (0, -1.07)]
def formr(z): P = sorted((b, a) for a, b in FORM[2:-2]); return float(np.interp(z, [p[0] for p in P], [p[1] for p in P]))
def dressform(loc, k=1.): # a tailor's form on its foot; the tape belongs at z .30 (chest), -.17 (waist), -.80 (hip)
    g = empty('dfm', None, loc); g.scale = (k,) * 3; o = lathe('df1', sm(FORM, 5), M('dfc', '#E9DCC3', .92, sheen=.4, bumps=CLOTH), g, 96); o.scale = (1, .70, 1); lathe('df2', [(0, 1.14), (.140, 1.14), (.145, 1.19), (.07, 1.24), (.05, 1.30), (0, 1.32)], OAK, g, 40).scale = (1, .8, 1); tube([(0, 0, -1.0), (0, 0, (FLOOR - loc[2]) / k + .10)], .045, OAK, g, res=8); lathe('df3', [(0, 0), (.44, 0), (.45, .03), (.12, .10), (.05, .15), (0, .15)], OAK, g, 56).location = (0, 0, (FLOOR - loc[2]) / k); return g
def formtape(g, z): R_ = formr(z) + .012; P = [(R_ * math.sin(a), -R_ * .70 * math.cos(a), z) for a in np.linspace(-math.pi, math.pi, 73)]; e = empty('ftp', g); tapeband(P, .095, (0, 0, 1), e, 1.); tapeband([(.10, -R_ * .70 - .022, z + .02 - q) for q in np.linspace(0, .42, 8)], .095, (1, 0, 0), e, 1.); return e
def trousers(loc, k=1., c='#3E5B86'): # trousers lying flat, seen from above
    g = empty('trs', None, loc); g.scale = (k,) * 3; P = [(-.50, 1.05), (.50, 1.05), (.62, .30), (.60, -1.25), (.20, -1.25), (.045, .22), (-.045, .22), (-.20, -1.25), (-.60, -1.25), (-.62, .30)]; n = len(P); m = M('trs' + c, c, .92, sheen=.4, bumps=CLOTH); o = mesh('trs', [(x, y, 0) for x, y in P] + [(x, y, .09) for x, y in P], [tuple(range(n))[::1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], m, g, False); b = o.modifiers.new('b', 'BEVEL'); b.width = .045; b.segments = 5
    D_ = M('trd', '#33507A', .9); box('trw', (1.02, .13, .03), (0, .985, .088), D_, .012, g); disc(g, (0, .985, .10), (0, 0, 1), .032, .02, GOLD); tube([(0, .90, .094), (0, .24, .094)], .006, D_, g, res=3); return g
def scissors(loc, yaw=0, k=1., open_=16, z=None): # they lie flat; the blades point along +y
    g = empty('sci'); turn_(g, loc, yaw); g.scale = (k,) * 3; S1 = M('scb', '#D3D8DD', .18, .4, metal=.95); H_ = M('sch', '#20242B', .4, .4)
    for s in (-1, 1): e = empty('sce', g, (0, 0, .012 * (1 + s))); e.rotation_euler = (0, 0, math.radians(s * open_ / 2)); n = [(-.035 * s, -.10), (.040 * s, -.10), (.046 * s, .10), (.030 * s, .40), (0, .62), (-.012 * s, .60), (-.022 * s, .10)]; n = n if s > 0 else n[::-1]; q = len(n); mesh('scx', [(x, y, 0) for x, y in n] + [(x, y, .016) for x, y in n], [tuple(range(q))[::-1], tuple(range(q, 2 * q))] + [(i, (i + 1) % q, (i + 1) % q + q, i + q) for i in range(q)], S1, e, False); tube([(0, -.08, .010), (-s * .05, -.26, .012)], .026, H_, e, res=6); tube([(-s * .115 + .085 * math.cos(a), -.375 + .125 * math.sin(a), .014) for a in [2 * math.pi * i / 24 for i in range(24)]], .026, H_, e, True, res=6)
    disc(g, (0, 0, .040), (0, 0, 1), .024, .014, STEEL); return g
def kurtah(loc, c, k=1., yaw=0, emb='#E0B565', L_=2.55): # a kurta on its hanger, seen from the front; its neck is trimmed
    pr = [(-.44, 0), (-.78, -.86), (-.60, -.95), (-.45, -.52), (-.47, -1.1), (-.62, -L_), (.62, -L_), (.47, -1.1), (.45, -.52), (.60, -.95), (.78, -.86), (.44, 0), (.19, .10), (.13, -.10), (0, -.19), (-.13, -.10), (-.19, .10)]; n = len(pr); g = empty('krt'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('krt' + c, c, .9, sheen=.4, bumps=CLOTH); o = mesh('krt', [(a, -.075, b) for a, b in pr] + [(a, .075, b) for a, b in pr], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], m, g, False); b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 4
    E_ = cloth(emb); tube([(a, -.082, b) for a, b in ((-.21, .07), (-.155, -.11), (0, -.215), (.155, -.11), (.21, .07))], .020, E_, g); box('krp', (.075, .02, .52), (0, -.085, -.47), E_, .008, g); box('krh', (1.20, .02, .075), (0, -.085, -L_ + .08), E_, .008, g); tube([(0, 0, -.02), (0, 0, .20), (.05, 0, .27), (.10, 0, .22)], .018, STEEL, g, res=4); return g
# ---- rooms
def cabin(num='fs3_no', closed=False): # the fitting rooms of the store
    y = 1.9; box('cw', (30, .2, 16), (0, y + 1.6, 1.5), M('cbw', '#D9CBB6', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 8, FLOOR), (-15, 8, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False); W_ = M('cbp', '#6E5A48', .7); [box('cp', (.34, 1.7, 6.4), (x, y + .75, FLOOR + 3.2), W_, .02) for x in (-4.6, -1.35, 1.9, 5.15)]; box('ch', (30, .36, 1.5), (0, y + .05, 3.55), W_, .02); tube([(-4.6, y + .02, 2.62), (5.2, y + .02, 2.62)], .035, GOLD, None)
    disc(None, (.275, y - .16, 3.35), (0, -1, 0), .34, .03, INK); c = card('rno', .56, .56, picture('rno', 'rno', .5), None, .002, .27); c.location = (.275, y - .185, 3.35); area((-2.4, -2.6, 4.6), (0, y, 1.2), 2.4, 200, '#FFEBD0'); area((3.0, -2.0, 3.6), (.6, y, .6), 2.2, 90, '#FFF6EA'); world(.36)
def curtain(x0, x1, y=1.92, c='#8C4A52', z1=2.55): # heavy folds from the rail to the floor
    n, V = 90, []; [V.append((x0 + (x1 - x0) * i / n, y + .085 * math.sin(i / n * (x1 - x0) * 15) * (1 if z < 1 else .55), z)) for z in (z1, 1.4, 0., -1.2, FLOOR + .10) for i in range(n + 1)]; return mesh('crt', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(4) for i in range(n)], M('crt' + c, c, .95, sheen=.5, bumps=CLOTH))
def cab_(): cabin(); curtain(-4.42, -3.4); curtain(2.0, 2.9); world(.34)   # two rooms are open
def cabs_(): cabin(); curtain(-4.42, -3.2); curtain(-1.18, 1.73); curtain(2.05, 3.1); studio((0, 0, 1.1), .85); world(.36)   # room 3 is closed; for two people
def floor_(y=-3.5): storefloor(y); world(.36)
def fstore(): floor_(-3.5); studio((0, 0, 1.2), 1.1)
# ---- the trial room from inside
def hook_(loc, k=1., lens_=False, parent=None): # a round clothes hook on the wall; lens_: a small black dot in its middle
    g = empty('hok', parent); g.location = loc; g.scale = (k,) * 3; S1 = M('hks', '#C9A45E', .28, .4, metal=.85); disc(g, (0, 0, 0), (0, -1, 0), .150, .045, S1); disc(g, (0, -.044, 0), (0, -1, 0), .105, .016, S1); tube(sm([(0, -.05, -.02), (0, -.17, -.06), (0, -.24, -.17), (0, -.33, -.18), (0, -.39, -.08)], 5), .030, S1, g, res=8); blob((0, -.395, -.055), (.050, .050, .050), S1, g, seg=24, rings=14)
    if lens_: disc(g, (0, -.058, .052), (0, -1, 0), .021, .010, M('lns', '#050608', .08, .9)); disc(g, (0, -.066, .052), (0, -1, 0), .011, .004, M('lns2', '#1B2A44', .05, 1.))
    return g
def rail_(y=1.9): box('hkr', (2.5, .07, .30), (0, y - .035, 0), oak('oakr', '#8A6A4A', '#B08C64', '#9E7B56'), .02)
def room_(y=1.9, mirror=True): # three walls, a mirror, a stool; the hooks hang on the board at z 1.55
    W_ = M('rmw', '#DCCDB6', .92); box('rw', (5.4, .1, 8), (0, y + .05, 1.2), W_, 0); [box('rw2', (.1, 6, 8), (s * 2.55, y - 3, 1.2), M('rmw2', '#CBB99F', .92), 0) for s in (-1, 1)]; mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 8, FLOOR), (-15, 8, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False); box('rsk', (5.4, .06, .26), (0, y - .03, FLOOR + .13), M('rsk', '#F1EADC', .6), .01)
    st = empty('stl', None, (1.35, y - .85, FLOOR)); lathe('st1', [(0, .92), (.42, .92), (.46, .97), (.46, 1.06), (.42, 1.12), (0, 1.13)], M('stc', '#8C4A52', .9, sheen=.4, bumps=CLOTH), st, 56); [tube([(.30 * math.cos(a), .30 * math.sin(a), .93), (.40 * math.cos(a), .40 * math.sin(a), .02)], .035, OAK, st, res=6) for a in [math.pi / 4 + math.pi / 2 * i for i in range(4)]]
    area((-1.6, -2.8, 3.8), (0, y, .8), 1.8, 170, '#FFEBD0'); area((1.8, -2.2, 2.6), (.6, y, .2), 1.6, 60, '#FFF6EA'); world(.40)
def bagh(loc, k=1., yaw=0, c='#8A5A3C'): g = empty('hbg'); turn_(g, loc, yaw); g.scale = (k,) * 3; B = M('hb' + c, c, .5, .2); box('hb1', (.72, .30, .52), (0, 0, .26), B, .08, g, 6); box('hb2', (.74, .05, .27), (0, -.155, .385), M('hb2', '#6E452C', .5, .2), .04, g, 5); box('hb3', (.11, .03, .07), (0, -.19, .27), GOLD, .012, g); tube(sm([(-.24, 0, .50), (-.20, 0, .78), (0, 0, .88), (.20, 0, .78), (.24, 0, .50)], 5), .028, B, g, res=8); return g
LOOK['sunitas'] = {**LOOK['sunita'], 'fit': 'jacket', 'top': '#8E3B46', 'trim': '#73303A', 'inner': '#E9DCC3', 'print_': None, 'dupatta': None, 'leg': '#6E4560', 'loose': 1}   # Sunita ji in the maroon cardigan
LOOK['sunitao'] = LOOK['sunitas']
def shawl(a, open_=False, c='#E8D8DC', hem='#D9B27A'): # a warm shawl round both shoulders; open_: the cardigan shows
    L = a['L']; w = .55; sh = np.array((w - .07, .03, .66)); e = np.array((w + .02, .10, -.02)); T0 = torso(L, .085)
    def fn(P, off=0.):
        A = P.copy(); A[..., 0] = np.abs(A[..., 0]); th = np.arctan2(P[..., 1], P[..., 0]); z = P[..., 2]; d = smin(T0(P), cone(A, sh, e, .255, .270), .14); d = smin(d, cone(A, (0, .06, .86), (.34, .04, .74), .27, .24), .10) + .012 * np.sin(th * 26) * np.clip((.5 - z) / .8, 0, 1) - off
        d = smax(d, -cone(P, (0, -.03, .74), (0, -.10, 1.5), .225, .42), .03); d = smax(d, (-.52 + .05 * np.cos(th * 2) + .03 * np.sin(A[..., 0] * 5)) - z, .02); d = smax(d, z - 1.02, .02)
        hw = (.185 + .20 * np.clip((.95 - z) / 1.2, 0, 1)) if open_ else -1. + 0. * z; return smax(d, np.minimum(hw - np.abs(P[..., 0] - (0 if open_ else -.05)), .02 - P[..., 1]), .025)
    v, t = iso(fn, (-1.0, -.75, -.72), (1.0, .72, 1.10), .021); soft(mesh('shawl', v, t, M('shl' + c, c, .92, sheen=.5, bumps=CLOTH), a['R']), 5); H_ = cloth(hem)
    v2, t2 = iso(lambda P: smax(fn(P, .012), np.abs(P[..., 2] - (-.47 + .05 * np.cos(np.arctan2(P[..., 1], P[..., 0]) * 2) + .03 * np.sin(np.abs(P[..., 0]) * 5))) - .035, .006), (-1.0, -.78, -.66), (1.0, .75, -.30), .018); soft(mesh('shawlh', v2, t2, H_, a['R']), 2); open_ or [bpy.data.objects.remove(o, do_unlink=True) for o in list(a['R'].children) if o.name.startswith('lapel')]; return a
LOOK['sunitap'] = {**LOOK['sunita'], 'dupatta': None}   # before the trial: her plum kurti under the shawl
BUILD.update(sunitap=lambda *q, **k: shawl(person('sunitap', *q, **k)), sunitas=lambda *q, **k: shawl(person('sunitas', *q, **k)), sunitao=lambda *q, **k: shawl(person('sunitao', *q, **k), True))
# ---- lesson 5: Arjun sees red and green alike
LOOK['arjunw'] = {**LOOK['arjun'], 'fit': 'shirt', 'top': '#F4F2EC', 'trim': '#E2DFD6', 'zip': 0, 'leg': '#46587A'}   # one of his nine white shirts
LOOK['arjunj'] = {**LOOK['arjun'], 'fit': 'jacket', 'top': '#2C3E66', 'trim': '#24345A', 'inner': '#F4F2EC', 'zip': 0, 'leg': '#2B2E36', 'shoe': '#15171C'}   # white shirt, navy jacket
LOOK['snehaa'] = {**LOOK['sneha'], 'fit': 'kurti', 'top': '#2F7F86', 'trim': '#D9A441', 'print_': '#CFE6E2', 'leg': '#E6DCCB'}   # the evening of the award
LOOK['rohitc'] = {**{k: v for k, v in LOOK['rohit'].items() if k != 'badge'}, 'fit': 'shirt', 'top': '#C9A46A', 'trim': '#B8935A', 'leg': '#3A3D45'}   # Rohit after work
FCOL += ('#F4F2EC',)   # 6: a white shirt
RED5, GRN5 = '#C4513F', '#7F8F3A'   # to Arjun both look the same yellowish brown
def feet_(x, y, c1, c2, leg='#46587A', shoe='#EDEBE4', yaw=0): # two feet from the trouser hem down, a sock on each
    g = empty('fts', None, (x, y, FLOOR)); g.rotation_euler = (0, 0, math.radians(yaw)); T = cloth(leg); SH = M('fsh' + shoe, shoe, .40, .25); SO = M('fso' + shoe, '#F4F2EC' if shoe == '#EDEBE4' else '#0F1013', .6)
    for s, c in ((-1, c1), (1, c2)):
        hx = s * .34; q = M('sock' + c, c, .95, sheen=.4, bumps=((90, 90, 14, .5, .02),)); lathe('fs0', [(.175, .30), (.165, .50), (.180, .80), (.185, 1.02), (0, 1.02)], q, g, 48).location = (hx, .10, 0); [lathe('fsr', [(.182, .86 + .055 * i), (.192, .875 + .055 * i), (.182, .89 + .055 * i)], q, g, 48).__setattr__('location', (hx, .10, 0)) for i in range(3)]
        lathe('ft', [(.235, .98), (.250, 1.0), (.255, 1.10), (.265, 1.6), (.285, 2.6), (0, 2.6)], T, g, 56).location = (hx, .10, 0)
        fn = lambda P: smax(smin(ell(P, (hx, -.30, .17), (.235, .40, .20)), ell(P, (hx, .10, .22), (.215, .30, .26)), .14), .065 - P[..., 2], .012); v, t = iso(fn, (hx - .32, -.80, .0), (hx + .32, .50, .56), .018); soft(mesh('fsh', v, t, SH, g), 3); blob((hx, -.13, .070), (.250, .575, .075), SO, g, seg=44, rings=16); [tube([(hx - .10, -.24 + .10 * i, .355 + .045 * i), (hx + .10, -.24 + .10 * i, .355 + .045 * i)], .016, M('lace' + shoe, '#FFFFFF' if shoe != '#EDEBE4' else '#C9C4B6', .8), g, res=5) for i in range(3)]
    return g
DEUT = np.array(((.367322, .860646, -.227968), (.280085, .672501, .047413), (-.011820, .042940, .968881)))   # Machado 2009: how somebody without green cones sees (in linear light)
def asarjun(s, src, dst): # a second photograph of the same set, in the colours Arjun sees: the state src laid on the background, then the colour matrix
    from PIL import Image; bg = Image.open(s.out + 'bg.webp').convert('RGB'); W_, H_ = bg.size; r = s.m['rects'][src]; f = Image.open(s.out + src + '.webp').convert('RGB'); bg.paste(f.resize((max(1, round((r[2] - r[0]) * W_)), max(1, round((r[3] - r[1]) * W_))), Image.LANCZOS), (round(r[0] * W_), round(r[1] * W_)))
    im = np.asarray(bg, float) / 255; L = np.where(im <= .04045, im / 12.92, ((im + .055) / 1.055) ** 2.4); L = np.clip(L @ DEUT.T, 0, 1); o = np.where(L <= .0031308, L * 12.92, 1.055 * L ** (1 / 2.4) - .055); Image.fromarray((o * 255 + .5).astype(np.uint8)).save(s.out + dst + '.webp', quality=92); s.m['rects'][dst] = [0, 0, 1, H_ / W_]; s.save()
def hall_(ban='fs5_ban', bw=3.9, bh=1.026, bz=2.62): # a small function hall: a stage curtain, a banner, warm light
    mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 8, FLOOR), (-15, 8, FLOOR)], [(0, 1, 2, 3)], M('hlf', '#8A5F42', .35, .2), None, False); curtain(-9, 9, 3.4, '#7A2E3A', 7.5); c = card('ban', bw, bh, picture('ban', ban, .5), None, .04, .04); c.location = (0, 3.0, bz); [tube([(s * bw * .42, 3.0, bz + bh / 2), (s * bw * .42, 3.0, 7)], .015, STEEL, None, res=3) for s in (-1, 1)]; [garland(x0, x1, 4.35, 2.95, .30, 18, 1.2) for x0, x1 in ((-6.4, -2.9), (2.9, 6.4))]
    area((0, .6, 6.0), (0, 3.4, 2.2), 4, 420, '#FFE7C2'); [area((s * 3.4, 1.6, 4.6), (0, 0, 1.2), 1.3, 130, '#FFD79C') for s in (-1, 1)]; world(.34, '#EBDCCB')
def trophy(loc, k=1.): # a golden cup on a dark foot
    g = empty('tro'); g.location = loc; g.scale = (k,) * 3; m = M('trg', '#E2B04A', .18, .4, metal=.9); lathe('tr1', [(0, 0), (.19, 0), (.19, .14), (0, .14)], M('trf', '#2A211D', .4, .4), g, 4 * 12); lathe('tr2', sm([(.0, .14), (.13, .145), (.05, .22), (.045, .32), (.12, .42), (.215, .60), (.225, .80), (.205, .80), (.10, .50), (0, .46)], 5), m, g, 56); [tube(sm([(s * .21, 0, .74), (s * .33, 0, .72), (s * .30, 0, .55), (s * .17, 0, .50)], 5), .020, m, g, res=6) for s in (-1, 1)]; return g
def mir5(who, moods, arms=('down', 'down')): # in front of the mirror of the store
    s = S_(); floor_(-4.2); F = M('mrf', '#C79A4E', .35, .4, metal=.6); X = 1.72; [box('mrf', q, p, F, .03) for q, p in (((.17, .16, 6.2), (-X, -.95, .30)), ((.17, .16, 6.2), (X, -.95, .30)), ((2 * X + .17, .16, .17), (0, -.95, 3.32)), ((2 * X + .17, .16, .17), (0, -.95, -2.72)))]; W_ = M('mrw', '#CDBBA2', .9); [box('mrw', (9, .10, 14), (s_ * (X + 4.5), -.90, 1.), W_, 0) for s_ in (-1, 1)]; box('mrw', (2 * X, .10, 6), (0, -.90, 6.36), W_, 0)
    [garment((s_ * (2.62 + .46 * i), -1.25, 2.30), (i + (s_ > 0) * 2) % 6, 2.3, 62) for s_ in (-1, 1) for i in range(4)]; [tube([(s_ * 2.2, -1.25, 2.52), (s_ * 5.4, -1.25, 2.52)], .035, GOLD, None) for s_ in (-1, 1)]
    area((-2.8, -4.4, 3.2), (-2.6, -.9, .6), 1.6, 90, '#FFE9CC'); area((3.0, -4.2, 2.8), (3, -.9, .6), 1.6, 50, '#FFF3E2'); area((0, .4, 5.8), (0, 4.5, 0), 3.2, 420, '#FFF1DC', 1.2); studio((0, 0, 1.0), 1.0); a = folk(who, (.0, .15, .0), 0, arms=arms, full=True); look((0, -10.2, 1.05), (.0, 0, .66), 56, (0, -.3, 1.0), 1.9); s.background(1920); s.person(a, False, moods); s.run(ONLY)
# ---- lesson 6: the tailor's room, Joshi ji and his coat
KH = ('#A98B55', '#5A3B2A', '#3A2A20')
COAT6 = '#5B6B86'
LOOK['joshif'] = {**LOOK['joshi'], 'fit': 'jacket', 'top': COAT6, 'trim': '#4C5A73', 'inner': '#F2EEE2'} if 'joshi' in LOOK else dict(f=0, skin=1, hair='side', haircolor='#ECE9E2', glasses=1, fit='jacket', top=COAT6, trim='#4C5A73', inner='#F2EEE2', leg='#3E4452', shoe='#3A2A20', watch=1)   # Joshi ji in the coat for the function
def spool(loc, c, k=1.): g = empty('spl', None, loc); g.scale = (k,) * 3; lathe('sp1', [(0, 0), (.075, 0), (.075, .02), (.028, .03), (.028, .17), (.075, .18), (.075, .20), (0, .20)], OAK, g, 32); lathe('sp2', [(.03, .032), (.064, .036), (.066, .10), (.064, .164), (.03, .168)], M('spc' + c, c, .7, sheen=.3, bumps=((3, 3, 120, .5, .01),)), g, 40); return g
def sewm(loc, k=1., yaw=0): # an old black sewing machine; returns the needle up and the needle down
    g = empty('swm'); turn_(g, loc, yaw); g.scale = (k,) * 3; B = M('swb', '#17191E', .22, .6); G_ = M('swg', '#D9A94A', .3, .4, metal=.7); box('sw1', (1.55, .62, .11), (0, 0, .055), oak('oaks', '#7A4A2C', '#9C6640', '#8C5836'), .02, g); box('sw2', (1.44, .54, .06), (0, 0, .135), B, .025, g, 5); box('sw3', (.30, .27, .72), (.50, 0, .50), B, .10, g, 7); box('sw4', (1.12, .24, .24), (.03, 0, .80), B, .10, g, 7); box('sw5', (.22, .25, .42), (-.52, 0, .70), B, .08, g, 7)
    [box('sw6', (.62, .006, .014), (.02, -.122, z), G_, .002, g) for z in (.745, .855)]; [box('sw7', (.90, .006, .012), (0, -.272, z), G_, .002, g) for z in (.128, .150)]; disc(g, (-.52, -.128, .74), (0, -1, 0), .060, .012, STEEL); disc(g, (.50, -.138, .52), (0, -1, 0), .075, .008, G_)
    w = empty('sww', g, (.70, 0, .74)); lathe('sw8', [(.05, -.03), (.20, -.035), (.215, 0), (.20, .035), (.05, .03)], STEEL, w, 56).rotation_euler = (0, math.pi / 2, 0); o = []
    s1 = spool((0, 0, 0), '#4F6FA8', .95); s1.parent = g; s1.location = (.14, 0, .92); tube(sm([(.14, -.04, 1.03), (-.10, -.10, .99), (-.46, -.135, .92), (-.53, -.150, .76)], 5), .005, M('thr', '#6F8FC8', .7), g, res=3); blob((.655, 0, .74), (.02, .10, .10), B, g, seg=24, rings=12)
    for dz, a in ((0, 0), (-.085, 70)): e = empty('swn', g); tube([(-.52, -.02, .50 + dz), (-.52, -.02, .36 + dz)], .022, STEEL, e, res=8); tube([(-.52, -.02, .36 + dz), (-.52, -.02, .245 + dz)], .008, STEEL, e, res=6); t = math.radians(a); tube([(.755, .12 * math.cos(t), .74 + .12 * math.sin(t)), (.86, .12 * math.cos(t), .74 + .12 * math.sin(t))], .022, OAK, e, res=8); o.append(e)
    box('swf', (.10, .13, .012), (-.52, -.03, .185), STEEL, .004, g); tube([(-.50, .02, .60), (-.50, .02, .19)], .014, STEEL, g, res=6); return g, o[0], o[1]
def tlamp(loc, k=1.): # a table lamp that is on
    g = empty('tlm', None, loc); g.scale = (k,) * 3; L_ = M('tlb', '#D9A94A', .35, .4, metal=.6); lathe('tl1', [(0, 0), (.20, 0), (.20, .03), (.05, .06), (0, .06)], L_, g, 48); tube([(0, 0, .05), (0, 0, .70)], .020, L_, g, res=8); S1 = M('tls', '#F7DFA8', .8); glow(S1, 2.4); lathe('tl2', [(.33, .58), (.20, .95), (.185, .95), (.315, .58)], S1, g, 64); return g
def troom(night=False): # the tailor's room behind the store
    y = 2.6; box('tw', (26, .1, 14), (0, y + .05, 1.6), M('twl', '#C9B391', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], oak('oakt', '#7E5A3E', '#A27A56', '#906A4A'), None, False); p = M('twn' + str(night), '#16233F' if night else '#CFE6F0', .4, .3); night or glow(p, 1.0); box('tww', (1.7, .05, 1.9), (-2.45, y - .02, 1.75), p, 0); fm = M('twf', '#8A6648', .6)
    [box('twf', q, r, fm, .012) for q, r in (((1.9, .12, .10), (-2.45, y - .05, 2.72)), ((2.0, .22, .10), (-2.45, y - .09, .78)), ((.10, .12, 1.9), (-3.33, y - .05, 1.75)), ((.10, .12, 1.9), (-1.57, y - .05, 1.75)), ((.06, .10, 1.9), (-2.45, y - .05, 1.75)), ((1.7, .10, .06), (-2.45, y - .05, 1.75)))]; night and [blob((x, y - .06, z), (.016, .01, .016), GLOWM, None, seg=10, rings=6) for x, z in ((-3.0, 2.4), (-2.7, 2.05), (-2.1, 2.5), (-1.8, 2.15), (-2.2, 1.4), (-2.95, 1.3))]
    box('trs', (1.6, .24, .05), (.05, y - .14, 1.32), OAK, .01); [spool((-.62 + .19 * i, y - .15, 1.345), c, 1.05) for i, c in enumerate(('#B5362E', '#E0A93A', '#3E7C93', '#F1EADB', '#5E7F4A', '#2C3E66', '#C06B8A', '#23262D'))]; tube([(1.35, y - .3, 2.52), (4.6, y - .3, 2.52)], .035, STEEL, None, res=8); [garment((1.65 + .42 * i, y - .3, 2.28), (1, 5, 2, 0, 3, 4)[i], 2.2, 56, .95) for i in range(6)]
    if night: area((.2, .8, 4.4), (0, y, 1.2), 2.4, 46, '#6F86B8', 1.4); area((-1.7, -.2, 1.6), (-.4, 1.8, .9), .8, 130, '#FFC777'); world(.11, '#4A5C88')
    else: area((-3.4, -2.4, 3.4), (0, y, 1.0), 2.2, 220, '#FFEBCB'); area((2.4, .2, 4.4), (1.8, y, 1.2), 2.2, 110, '#FFF3E0', 1.2); world(.40, '#EFE4D2')
def troomd(): troom(); studio((0, 0, 1.2), 1.0)
def coath(loc, k=1., c=COAT6): # his coat on a hanger, seen from the front. HIS left sleeve is on the right side of the picture. Returns the parts whose length changes
    g = empty('cth', None, loc); g.scale = (k,) * 3; m = M('cth' + c, c, .9, sheen=.4, bumps=CLOTH); D_ = M('ctd' + c, '#4A5770', .9, sheen=.4, bumps=CLOTH); LN = M('ctl', '#B9A98C', .85)
    def plate6(n, P, y0, y1, mt, par, bw=.04): q = len(P); o = mesh(n, [(a, y0, b) for a, b in P] + [(a, y1, b) for a, b in P], [tuple(range(q)), tuple(range(q, 2 * q))[::-1]] + [(i, i + q, (i + 1) % q + q, (i + 1) % q) for i in range(q)], mt, par, False); b = o.modifiers.new('b', 'BEVEL'); b.width = bw; b.segments = 4; return o
    plate6('ct1', [(-.50, 0), (-.50, -.45), (-.45, -1.0), (-.54, -1.95), (.54, -1.95), (.45, -1.0), (.50, -.45), (.50, 0), (.20, .12), (.0, .04), (-.20, .12)], -.11, .11, m, g, .06); plate6('ct2', [(-.13, .10), (0, -.62), (.13, .10), (.0, .04)], -.125, -.105, M('ct2', '#F2EEE2', .9), g, .004); [plate6('ct3', [(s * .13, .12), (s * .01, -.68), (s * .22, -.30), (s * .15, -.24), (s * .26, -.16), (s * .21, .10)][::s], -.160, -.120, D_, g, .012) for s in (-1, 1)]; box('ct4', (.012, .02, 1.22), (.0, -.118, -1.31), D_, .003, g); [disc(g, (-.055, -.130, z), (0, -1, 0), .034, .018, GOLD, 24) for z in (-.86, -1.12)]; [box('ct5', (.24, .02, .06), (s * .30, -.122, -1.22), D_, .01, g) for s in (-1, 1)]; tube([(0, 0, .02), (0, 0, .22), (.05, 0, .29), (.10, 0, .24)], .018, STEEL, g, res=4)
    out = {}
    for s, n in ((-1, 'R'), (1, 'L')):
        A, B, C_, D1 = [np.array(q, float) for q in ((.40, .02), (.95, -1.50), (.70, -1.56), (.40, -.42))]; f = lambda t: [tuple(q * (s, 1)) for q in (A, A + (.10, -.10), A + (B - A) * t, D1 + (C_ - D1) * t, D1)]; ax = unit(B - A)
        for i, t in (('0', 1.), ('1', .885)):
            e = empty('ct' + n + i, g); P = f(t); plate6('ct6', P[::1] if s < 0 else P[::-1], -.09, .09, m, e, .045); b1, c1 = np.array(P[2]), np.array(P[3]); mid = (b1 + c1) / 2; u = unit(b1 - c1); v_ = np.array((-u[1], u[0])); v_ = v_ if v_[1] > 0 else -v_; [disc(e, (mid[0] + u[0] * .07 + v_[0] * (.07 + .075 * j), -.100, mid[1] + u[1] * .07 + v_[1] * (.07 + .075 * j)), (0, -1, 0), .022, .014, GOLD, 20) for j in range(3)]; out[n + i] = e
            if i == '0' and s < 0: mz = empty('ctm', g); Q = [np.array(q) for q in (f(.90)[2], f(1.)[2], f(1.)[3], f(.90)[3])]; LQ = M('lmo', '#CDF85A', .4); glow(LQ, 1.6); tube([(q[0], -.06, q[1]) for q in Q], .014, LQ, mz, res=6); out['miss'] = mz
            if i == '0': cz = empty('ct' + n + 'c', g); q0, q1 = [np.array(q) for q in f(.885)[2:4]]; W_ = M('chl', '#F6F1E6', .9); [tube([tuple(np.r_[(q0 + (q1 - q0) * a)[0], -.100, (q0 + (q1 - q0) * a)[1]]), tuple(np.r_[(q0 + (q1 - q0) * (a + .09))[0], -.100, (q0 + (q1 - q0) * (a + .09))[1]])], .008, W_, cz, res=4) for a in np.linspace(.04, .86, 6)]; out[n + 'c'] = cz
            if i == '0' and s > 0: # two pins, and a tape along the last bit of the sleeve
                pn = empty('ctp', g); [(tube([(q0[0] + (q1 - q0)[0] * a - .03, -.115, q0[1] + (q1 - q0)[1] * a + .07), (q0[0] + (q1 - q0)[0] * a + .03, -.115, q0[1] + (q1 - q0)[1] * a - .09)], .007, STEEL, pn, res=5), blob((q0[0] + (q1 - q0)[0] * a - .035, -.118, q0[1] + (q1 - q0)[1] * a + .085), (.030, .030, .030), M('pnh', '#D8412F', .3, .4), pn, seg=20, rings=12)) for a in (.28, .72)]; out['pin'] = pn; tp = empty('ctt', g); d = np.array((.10, .0)) * 1.; tapeband([(q[0] - .10, -.13, q[1] + .0) for q in [A + (.12, -.16) + (B - A - (.12, -.16)) * u for u in np.linspace(0, 1, 14)]], .085, (ax[1] * -1, 0, ax[0]), tp, 1.); out['tape'] = tp
    return g, out
def sleeve6(): # the end of a sleeve inside out: the cloth was folded in, not cut. Returns (folded, let down)
    m = M('cth' + COAT6, COAT6, .9, sheen=.4, bumps=CLOTH); LN = M('sll', '#8794AB', .92, sheen=.3, bumps=CLOTH); E_ = M('sst', '#F1EADB', .8); o = []
    for i in range(2):
        e = empty('slv%d' % i); x1 = .30 if not i else .66; box('sl1', (1.9 + x1, .86, .10), (-.95 + (x1 - 0) / 2 - .0, -1.02, TOP + .05), m, .045, e, 6)
        if not i: box('sl2', (.36, .84, .045), (x1 - .19, -1.02, TOP + .122), LN, .018, e, 4); [box('sl3', (.012, .045, .006), (x1 - .36, -1.40 + .085 * j, TOP + .148), E_, .001, e).__setattr__('rotation_euler', (0, 0, .5)) for j in range(10)]
        else: [box('sl4', (.010, .050, .004), (.30, -1.40 + .085 * j, TOP + .102), M('chl', '#F6F1E6', .9), .001, e) for j in range(10)]; tapeband([(x, -1.53, TOP + .012) for x in (.30, .48, .66)], .12, (0, 1, 0), e, 1.)
        o.append(e)
    return o
# ---- lesson 7: the jacket that was not new
NAVY7 = '#2C3E66'
def jackf(loc, k=1., yaw=0, tag=True, letter=True, stain=False, c=NAVY7): # the navy jacket on its hanger, from the waist up to the collar; a letter looks out of the breast pocket. Returns (jacket, letter, tag)
    g = empty('jk7'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('jk' + c, c, .9, sheen=.4, bumps=CLOTH); D_ = M('jd' + c, '#233254', .9, sheen=.4, bumps=CLOTH)
    def pl(n, P, y0, y1, mt, par, bw=.04): q = len(P); o = mesh(n, [(a, y0, b) for a, b in P] + [(a, y1, b) for a, b in P], [tuple(range(q)), tuple(range(q, 2 * q))[::-1]] + [(i, i + q, (i + 1) % q + q, (i + 1) % q) for i in range(q)], mt, par, False); b = o.modifiers.new('b', 'BEVEL'); b.width = bw; b.segments = 4; return o
    pl('j1', [(-.52, 0), (-.52, -.45), (-.48, -1.0), (-.54, -1.80), (.54, -1.80), (.48, -1.0), (.52, -.45), (.52, 0), (.20, .12), (0, .04), (-.20, .12)], -.11, .11, m, g, .06); pl('j2', [(-.13, .10), (0, -.60), (.13, .10), (0, .04)], -.125, -.105, M('j2', '#E9E4D6', .9), g, .004); [pl('j3', [(s * .13, .12), (s * .01, -.66), (s * .22, -.30), (s * .15, -.24), (s * .26, -.16), (s * .21, .10)][::s], -.160, -.120, D_, g, .012) for s in (-1, 1)]; box('j4', (.012, .02, 1.10), (0, -.118, -1.23), D_, .003, g); [disc(g, (-.055, -.130, z), (0, -1, 0), .034, .018, M('jbt', '#14171E', .3, .5), 24) for z in (-.84, -1.10)]
    [pl('j5', [(s * .42, .02), (s * .54, -.08), (s * .92, -1.40), (s * .66, -1.46), (s * .42, -.42)][::-s], -.09, .09, m, g, .045) for s in (-1, 1)]; tube([(0, 0, .02), (0, 0, .22), (.05, 0, .29), (.10, 0, .24)], .018, STEEL, g, res=4)
    box('jp1', (.36, .030, .40), (.27, -.128, -.78), m, .012, g); box('jp2', (.38, .040, .07), (.27, -.134, -.60), D_, .012, g); L = T_ = None
    if letter: L = empty('jl', g); e = card('jl1', .30, .42, picture('jlt', 'fs7_let0', .7), L, .006, .004); box('jl0', (.31, .010, .40), (.27, -.112, -.46), M('jenv', '#F4F0E4', .85), .003, L); [box('jl2', (w, .004, .014), (.27 - (.22 - w) / 2, -.119, z), M('jln', '#8E97A8', .9), 0, L) for w, z in ((.20, -.34), (.22, -.40), (.16, -.46))]; bpy.data.objects.remove(e, do_unlink=True) if not e.children else [bpy.data.objects.remove(o, do_unlink=True) for o in list(e.children) + [e]]
    if tag: T_ = empty('jt', g); tube([(-.30, -.13, -.62), (-.33, -.15, -.80)], .007, INK, T_, res=3); q = card('jt1', .34, .461, picture('jtg', 'fs7_tag', .6), T_, .008, .02); q.location = (-.33, -.155, -1.02)
    return g, L, T_
def cuff7(): # a sleeve's end on the table, a dried tea stain on it
    m = M('jk' + NAVY7, NAVY7, .9, sheen=.4, bumps=CLOTH); box('cf1', (2.2, .84, .11), (-.62, -1.02, TOP + .055), m, .05, None, 6); [disc(None, (.30, -1.30 + .13 * i, TOP + .112), (0, 0, 1), .040, .022, M('jbt', '#14171E', .3, .5), 32) for i in range(3)]; tube([(-1.7, -.70, TOP + .112), (.40, -.70, TOP + .112)], .004, M('jst', '#5B6E98', .9), None, res=3); e = empty('stn'); rnd = random.Random(4); N = 40
    for r, h, c in ((.125, .1125, '#8D6A45'), (.106, .1130, '#A98560')): mesh('stn', [(-.22 + (r + .016 * math.sin(3 * a + 1) + .010 * math.sin(7 * a)) * math.cos(a) * 1.18, -1.00 + (r + .016 * math.sin(3 * a + 1) + .010 * math.sin(7 * a)) * math.sin(a), TOP + h) for a in [2 * math.pi * i / N for i in range(N)]], [tuple(range(N))], M('tea' + c, c, .85, sheen=.3, bumps=CLOTH), e, False)
    [disc(e, (-.22 + x, -1.00 + y, TOP + .1128), (0, 0, 1), r, .001, M('tea#8D6A45', '#8D6A45', .85), 20) for x, y, r in ((.19, .08, .018), (.21, .01, .010), (-.18, -.10, .014))]; return e
