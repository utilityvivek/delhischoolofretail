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
def darkglasses(a): # round dark glasses, like people wear who cannot see
    G = headtop(a); m = M('dkg', '#121417', .42, .25); K = lambda gx, dx, dz: None
    for s in (-1, 1):
        gx = s * .180; r = .172; pts = [(gx + r * math.cos(t), 1.612 + r * math.sin(t)) for t in [2 * math.pi * i / 40 for i in range(40)]]; ym = -head_front(gx, 1.612) - .062; Y = lambda x: ym + (x - gx) * s * .26; n = len(pts)
        mesh('dg', [(x, Y(x), z) for x, z in pts] + [(gx, ym - .012, 1.612)], [(i, (i + 1) % n, n) for i in range(n)][::1], m, G, False).modifiers.new('so', 'SOLIDIFY').thickness = .012
        tube([(x, Y(x), z) for x, z in pts], .015, m, G, True); tube([(s * .345, ym + .040, 1.630), (s * .43, -.30, 1.640), (s * .515, -.12, 1.640), (s * .535, .03, 1.625)], .0125, m, G)
    ym = -head_front(.18, 1.612) - .062; tube([(-.034, ym - .046, 1.632), (-.012, ym - .056, 1.645), (.012, ym - .056, 1.645), (.034, ym - .046, 1.632)], .014, m, G); return a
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
def asarjun(s, src, dst): # a second photograph of the same set, in the colours Arjun sees
    from PIL import Image; f = s.out + src + '.webp'; im = np.asarray(Image.open(f).convert('RGB'), float) / 255; L = np.where(im <= .04045, im / 12.92, ((im + .055) / 1.055) ** 2.4); L = np.clip(L @ DEUT.T, 0, 1); o = np.where(L <= .0031308, L * 12.92, 1.055 * L ** (1 / 2.4) - .055); Image.fromarray((o * 255 + .5).astype(np.uint8)).save(s.out + dst + '.webp', quality=92); s.m['rects'][dst] = [0, 0, 1, 9 / 16]; s.save()
def hall_(ban='fs5_ban', bw=3.9, bh=1.026, bz=2.62): # a small function hall: a stage curtain, a banner, warm light
    mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 8, FLOOR), (-15, 8, FLOOR)], [(0, 1, 2, 3)], M('hlf', '#8A5F42', .35, .2), None, False); curtain(-9, 9, 3.4, '#7A2E3A', 7.5); c = card('ban', bw, bh, picture('ban', ban, .5), None, .04, .04); c.location = (0, 3.0, bz); [tube([(s * bw * .42, 3.0, bz + bh / 2), (s * bw * .42, 3.0, 7)], .015, STEEL, None, res=3) for s in (-1, 1)]; [garland(x0, x1, 4.35, 2.95, .30, 18, 1.2) for x0, x1 in ((-6.4, -2.9), (2.9, 6.4))]
    area((0, .6, 6.0), (0, 3.4, 2.2), 4, 420, '#FFE7C2'); [area((s * 3.4, 1.6, 4.6), (0, 0, 1.2), 1.3, 130, '#FFD79C') for s in (-1, 1)]; world(.34, '#EBDCCB')
def trophy(loc, k=1.): # a golden cup on a dark foot
    g = empty('tro'); g.location = loc; g.scale = (k,) * 3; m = M('trg', '#E2B04A', .18, .4, metal=.9); lathe('tr1', [(0, 0), (.19, 0), (.19, .14), (0, .14)], M('trf', '#2A211D', .4, .4), g, 4 * 12); lathe('tr2', sm([(.0, .14), (.13, .145), (.05, .22), (.045, .32), (.12, .42), (.215, .60), (.225, .80), (.205, .80), (.10, .50), (0, .46)], 5), m, g, 56); [tube(sm([(s * .21, 0, .74), (s * .33, 0, .72), (s * .30, 0, .55), (s * .17, 0, .50)], 5), .020, m, g, res=6) for s in (-1, 1)]; return g
def mir5(who, moods, arms=('down', 'down')): # in front of the mirror of the store
    s = S_(); floor_(-4.2); F = M('mrf', '#C79A4E', .35, .4, metal=.6); X = 1.72; [box('mrf', q, p, F, .03) for q, p in (((.17, .16, 6.2), (-X, -.95, .30)), ((.17, .16, 6.2), (X, -.95, .30)), ((2 * X + .17, .16, .17), (0, -.95, 3.32)), ((2 * X + .17, .16, .17), (0, -.95, -2.72)))]; W_ = M('mrw', '#CDBBA2', .9); [box('mrw', (9, .10, 14), (s_ * (X + 4.5), -.90, 1.), W_, 0) for s_ in (-1, 1)]; box('mrw', (2 * X, .10, 6), (0, -.90, 6.36), W_, 0)
    [garment((s_ * (2.62 + .46 * i), -1.25, 2.30), (i + (s_ > 0) * 2) % 6, 2.3, 62) for s_ in (-1, 1) for i in range(4)]; [tube([(s_ * 2.2, -1.25, 2.52), (s_ * 5.4, -1.25, 2.52)], .035, GOLD, None) for s_ in (-1, 1)]
    area((-2.8, -4.4, 3.2), (-2.6, -.9, .6), 1.6, 90, '#FFE9CC'); area((3.0, -4.2, 2.8), (3, -.9, .6), 1.6, 50, '#FFF3E2'); area((0, .4, 5.8), (0, 4.5, 0), 3.2, 420, '#FFF1DC', 1.2); studio((0, 0, 1.0), 1.0); a = folk(who, (.0, .15, .0), 0, arms=arms, full=True); look((0, -10.2, 1.05), (.0, 0, .66), 56, (0, -.3, 1.0), 1.9); s.background(1920); s.person(a, False, moods); s.run(ONLY)
