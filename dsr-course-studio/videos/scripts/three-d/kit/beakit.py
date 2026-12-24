# Loaded after swpkit.py, eiskit.py, faskit.py and jewkit.py by every lesson of "Beauty: Match, Don't Push": its new people, what can be painted on a face, testers, jars and packs, and the places.
GOODS = 'beauty'
# ---- paint on a face: LOOK[..]['makeup'] = one of these functions (v: the points of the head, c: their colours)
def ss_(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def found_(col, k=.92): # a foundation which does not match: all over the face, down to the jaw, never on the neck and the ears
    def f(v, c, rgb): m = ss_(.10, -.06, v[:, 1]) * ss_(1.050, 1.110, v[:, 2]) * ss_(.545, .470, np.abs(v[:, 0])) * k; c += (rgb(col) - c) * m[:, None]
    return f
STK = 7.   # how sharp the edges of a swipe are
def stripes_(cols, s=1, phis=(5, 23, 41), h=.20, k=.94, dz=0.): # swipes of foundation next to each other on the jawline; None: this one has disappeared. s=1: the cheek on the viewer's right
    def f(v, c, rgb):
        ph = np.degrees(np.arctan2(s * v[:, 0], -(v[:, 1] + .045)))
        for p, col in zip(phis, cols):
            if not col: continue
            zc = float(np.interp(p, (0, 22, 45, 70), (1.165, 1.185, 1.240, 1.335))) + dz; u = (ph - p - (v[:, 2] - zc) * 42) / 5.6; t = (v[:, 2] - zc) / (h / 2); m = 1 / (1 + np.exp(np.clip((np.abs(u) - 1) * STK, -30, 30))) / (1 + np.exp(np.clip((np.abs(t) - 1) * STK * 1.3, -30, 30))); c += (rgb(col) - c) * (m * k)[:, None]
    return f
def rash_(k=.62, seed=3, n=13, col='#B23A30'): # soft red patches on both cheeks
    def f(v, c, rgb):
        rnd = np.random.RandomState(seed); m = np.zeros(len(v))
        for s in (-1, 1):
            m = np.maximum(m, .42 * np.exp(-(((s * v[:, 0] - .30) / .13) ** 2 + ((v[:, 2] - 1.39) / .115) ** 2)))
            for i in range(n): x, z, r, q = s * (.17 + .24 * rnd.rand()), 1.27 + .25 * rnd.rand(), .016 + .024 * rnd.rand(), .65 + .35 * rnd.rand(); m = np.maximum(m, q * np.exp(-(((v[:, 0] - x) ** 2 + (v[:, 2] - z) ** 2) / r ** 2) ** 1.4))
        c += (rgb(col) - c) * (np.clip(m, 0, 1) * k * (v[:, 1] < 0))[:, None]
    return f
def coats_(*fs):
    def f(v, c, rgb): [q(v, c, rgb) for q in fs]
    return f
def headskin(a): f = a['L']['f']; return Skin(*iso(lambda P: head_sdf(P, f), (-.6, -.6, 1.0), (.6, .1, 2.25), .02))
def dots_(a, pts, col='#A8473A', k=1.): K = headskin(a); G = headtop(a); m = M('pim' + col, col, .45, .15); [blob(tuple(K.at(x, z, .0015)[0]), (r * k, .0065, r * k), m, G, seg=20, rings=10) for x, z, r in pts]; return a   # pimples: small, a little red, never ugly
PIM = ((-.255, 1.455, .0150), (-.318, 1.385, .0125), (-.215, 1.345, .0105), (.270, 1.430, .0135), (.335, 1.480, .0110), (.232, 1.352, .0120), (.055, 1.905, .0115), (-.085, 1.885, .0095), (.030, 1.185, .0120))
def scar_(a, s=1, col='#CF9C82', x0=.236): K = headskin(a); G = headtop(a); tube([tuple(K.at(s * (x0 + dx), z, o)[0]) for dx, z, o in ((-.020, 1.752, .002), (-.010, 1.780, .007), (.002, 1.808, .013), (.012, 1.836, .007), (.020, 1.862, .002))], [.004, .0080, .0090, .0080, .004], M('scar' + col, col, .40, .15), G); return a   # a small line across the outer end of an eyebrow
def streak_(a, s=1, col='#D3CEC6'): # one grey streak, from the hairline to the top of the head, painted into the hair itself
    h = next(o for o in headtop(a).children if o.name.startswith('hair')); hc = a['L'].get('haircolor', HAIRC); v = np.array([tuple(q.co) for q in h.data.vertices]); rgb = lambda q: np.array(lin(q)[:3]); c = np.tile(rgb(hc), (len(v), 1))
    u = np.clip((v[:, 1] + .46) / .56, 0, 1); xc = s * (.185 - .150 * u); m = np.exp(-(((v[:, 0] - xc) / (.052 - .022 * u)) ** 2) ** 2) * (v[:, 2] > 1.80) * (v[:, 1] < .12) * (.80 + .20 * np.sin(v[:, 0] * 190)); c += (rgb(col) - c) * m[:, None]
    t = h.data.color_attributes.new('tint', 'FLOAT_COLOR', 'POINT'); t.data.foreach_set('color', np.c_[c, np.ones(len(c))].astype(np.float32).ravel()); h.data.materials[0] = M('hfstrk' + hc, hc, .42, sheen=.25, bumps=((60, 10, 10, .35, .02),), blend=1); return a
def nosepin(a, s=1): K = headskin(a); blob(tuple(K.at(s * .040, 1.503, .003)[0]), (.0105, .008, .0105), GOLD, headtop(a), seg=18, rings=10); return a
# ---- people
LOOK['kajal'] = dict(f=1, skin=1, hair='braid', haircolor='#17100E', fit='polo', top='#1C1E24', trim='#30333C', leg='#3A3D45', shoe='#15171C', badge='Kajal', ears=1, bangles=['#B0364F', '#D9A441'])   # new in the beauty store; when it is silent, she talks
LOOK['ishani'] = dict(f=1, skin=4, hair='curly', haircolor='#120C0A', fit='kurti', top='#D9962B', trim='#F2E3BE', print_='#F6E2B0', leg='#EFE6D2', shoe='#6E4A3A', ears=1, bangles=['#D9A441', '#F2E3BE'])   # reads the news on TV
LOOK['ishl'] = {**LOOK['ishani'], 'makeup': found_('#A98672')}   # with the foundation of Tara, two shades too light
LOOK['ishn'] = {**{k: v for k, v in LOOK['ishani'].items() if k not in ('print_', 'bangles')}, 'fit': 'jacket', 'top': '#B8432F', 'trim': '#9E3625', 'inner': '#F6F1E6', 'leg': '#1C1E24', 'shoe': '#15171C', 'watch': 1}   # in the studio
LOOK['ishnl'] = {**LOOK['ishn'], 'makeup': found_('#A98672')}
LOOK['taral'] = {**LOOK['tara'], 'makeup': found_('#CBA184', .86)}   # she too has always bought a lighter shade
LOOK['tarak'] = dict(f=1, child=1, skin=1, hair='bob', haircolor='#2A1B17', fit='tee', top='#7FB0C4', trim='#6A9BB0', leg='#46587A', shoe='#EDEBE4')   # Tara, about 8
LOOK['shruti'] = dict(f=1, skin=0, hair='bun', haircolor='#2A1C18', fit='kurti', top='#7B2338', trim='#D9A441', print_='#E3B45A', dupatta='#E9C77E', leg='#EFE3CB', shoe='#6E4A3A', ears=1, bindi=1, bangles=['#D9A441', '#7B2338', '#D9A441'])   # Shruti ji, a classical singer, about 55
LOOK['shrutis'] = {**LOOK['shruti'], 'top': '#1F5F5A', 'print_': '#D9B36A', 'dupatta': '#D8663A', 'bangles': ['#D9A441', '#1F5F5A', '#D9A441']}   # New Year's night, on the stage
LOOK['himani'] = dict(f=1, skin=1, hair='ponytail', haircolor='#17100E', fit='jacket', top='#23507E', trim='#1A3D63', inner='#F2F0EA', zip=1, leg='#23507E', shoe='#EDEBE4', watch=1)   # Himani, national boxing champion, in her tracksuit
LOOK['himanib'] = {**{k: v for k, v in LOOK['himani'].items() if k not in ('zip', 'inner', 'watch')}, 'fit': 'tee', 'top': '#B32B34', 'trim': '#F2F0EA', 'leg': '#B32B34'}   # in the ring
LOOK['khushi'] = dict(f=1, skin=2, hair='long', haircolor='#2E1C16', fit='tee', top='#8E7FB8', trim='#7C6DA8', leg='#46587A', shoe='#EDEBE4', bangles=['#E7A9A0'])   # 17 years old
LOOK['khuship'] = {**LOOK['khushi'], 'fit': 'kurti', 'top': '#2F7F86', 'trim': '#F0D2A6', 'print_': '#CFE6E2', 'leg': '#E6DCCB', 'ears': 1}   # for the party
LOOK['meerar'] = {**LOOK['meera'], 'makeup': rash_(.62, 5)}; LOOK['kavitar'] = {**LOOK['kavita'], 'makeup': rash_(.66, 3)}
def shruti_(who): return lambda *q, **k: streak_(gajra(person(who, *q, **k)))
def himani_(who): return lambda *q, **k: scar_(person(who, *q, **k))
def khushi_(who): return lambda *q, **k: dots_(person(who, *q, **k), PIM)
def little(who, loc, yaw, k=.60, h=1.42, **q): a = person(who, (loc[0], loc[1], FLOOR + loc[2] - FLOOR * k), yaw, k, **q); a['H'].scale = (h,) * 3; return a
BUILD.update(kajal=lambda *q, **k: nosepin(person('kajal', *q, **k)), shruti=shruti_('shruti'), shrutis=shruti_('shrutis'), himani=himani_('himani'), himanib=himani_('himanib'), khushi=khushi_('khushi'), khuship=khushi_('khuship'), tarak=lambda loc, yaw, **k: little('tarak', loc, yaw, **k))
# ---- things of a beauty store
src12 = open(HERE + '/swp12.py').read(); exec(src12[src12.index('def fwash('):src12.index('def row5(')])   # face wash, toner, serum, small jar, mask, hand cream
def wrap_(name, file, r, z0, z1, deg=150, parent=None, rough=.5, yaw=0.): # a label round a jar or a bottle; its middle looks towards the camera
    n = 36; A = [math.radians(-90 + yaw - deg / 2 + deg * i / n) for i in range(n + 1)]; V = [(r * math.cos(a), r * math.sin(a), z) for z in (z0, z1) for a in A]; o = mesh(name, V, [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], picture(name, file, rough), parent, True); l = o.data.uv_layers.new(name='UVMap'); UV = [(i / n, z) for z in (0, 1) for i in range(n + 1)]; [setattr(l.data[i], 'uv', UV[o.data.loops[i].vertex_index]) for i in range(len(o.data.loops))]; return o
def fbottle(loc, shade, k=1., yaw=0, parent=None): # a bottle of foundation: its glass shows the shade
    g = empty('fbt', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; lathe('fb1', sm([(0, 0), (.088, 0), (.098, .014), (.098, .30), (.090, .335), (.052, .352), (.046, .375)], 5), M('fbs' + shade, shade, .14, .85), g, 48); lathe('fb2', [(.058, .366), (.061, .374), (.061, .555), (.055, .566), (0, .566)], M('fbc', '#1B1D23', .28, .5), g, 40); lathe('fb3', [(.0625, .380), (.0625, .398)], GOLD, g, 40); return g
SH10 = ('#F1D3B6', '#E4BD99', '#D3A17E', '#BE8763', '#AB7753', '#99684D', '#83553C', '#6C432E', '#573324', '#43261B')   # from light to deep
def jarc(loc, file, k=1., yaw=0, c='#F4E7DA', lid=True, name='jcl', parent=None, fill='#FBF4E8', lc=None): # a jar of cream with a label round it; lid=False: open, one sees the cream
    g = empty('jrc', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; lathe('jc1', sm([(0, 0), (.270, 0), (.300, .022), (.306, .10), (.306, .27), (.296, .315), (.262, .335)], 5) + [(.262, .345), (.245, .345), (.245, .20)], M('jcb' + c, c, .22, .7), g, 72); wrap_(name, file, .3085, .058, .272, 168, g, .5)
    if fill: lathe('jc3', sm([(0, .322), (.10, .330), (.19, .318), (.244, .312)], 4)[::-1], M('jcf' + fill, fill, .45, .3), g, 60)
    if lid: jlid(g, lc=lc)
    return g
def jlid(parent=None, loc=(0, 0, .335), k=1., lc=None): g = empty('jld', parent); g.location = loc; g.scale = (k,) * 3; m = M('jlm' + lc, lc, .3, .4) if lc else M('bgg', '#D8B06A', .25, .4, metal=.9); lathe('jl1', sm([(.300, 0), (.312, .012), (.312, .125), (.296, .152), (.10, .158), (0, .158)], 5), m, g, 72); return g
def lipt(loc, c='#B5303C', k=1., cap=False, yaw=0, parent=None, up=.115, used=False): # a lipstick, open; cap=True: closed. The parts of the cap are called lpcap
    g = empty('lpt', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; D = M('lpd2', '#22242B', .22, .7); lathe('lp1', [(0, 0), (.068, 0), (.070, .008), (.070, .190), (0, .190)], D, g, 44); lathe('lp2', [(.058, .19), (.058, .262), (.050, .266), (0, .266)], GOLD, g, 44)
    if cap: q = empty('lpcg', g); lathe('lpcap', [(.0725, .190), (.0725, .462), (.066, .472), (0, .472)], D, q, 44); lathe('lpcapr', [(.0735, .200), (.0735, .222)], GOLD, q, 44)
    else:
        n = 36; P = [(.047, .262), (.047, .262 + up)]; V = [(r * math.cos(a), r * math.sin(a), z) for r, z in P for a in [2 * math.pi * i / n for i in range(n)]] + [(.047 * math.cos(a), .047 * math.sin(a), .262 + up + .045 + .046 * math.cos(a) * (0 if used else 1)) for a in [2 * math.pi * i / n for i in range(n)]] + [(0, 0, .262 + up + .049)]
        mesh('lp3', V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(2) for j in range(n)] + [(2 * n + j, 2 * n + (j + 1) % n, 3 * n) for j in range(n)], M('lpb' + c, c, .36, .4), g)
    return g
def tstand(loc, k=1., yaw=0, sign='be4_tst', date=False, cap0=True): # the tester stand: two steps with lipsticks, creams and a sign. Returns it and the first lipstick
    g = empty('tst'); turn_(g, loc, yaw); g.scale = (k,) * 3; W_ = M('tsw', '#F4EDE2', .35, .4); box('ts1', (1.70, .62, .10), (0, 0, .05), W_, .03, g, 5); box('ts2', (1.70, .30, .26), (0, .16, .13), W_, .03, g, 5); q = None
    for i, c in enumerate(('#B5303C', '#D9707A', '#8E3B46', '#C75B62', '#7A2F45', '#E08A78')): o = lipt((-.68 + .165 * i, .16, .26), c, .92, cap=(i == 0 and cap0) or i in (3,), parent=g); q = q or o
    for i, (c, f) in enumerate((('#E7A9A0', '#FBF4E8'), ('#8FB3A6', '#F4F0E4'))): o = empty('tsj', g); o.location = (.42 + .27 * i, .16, .26); lathe('tj1', [(0, 0), (.105, 0), (.112, .012), (.112, .10), (.098, .10), (.098, .06), (0, .06)], M('tsj' + c, c, .25, .5), o, 40); lathe('tj2', [(0, .085), (.06, .090), (.096, .082)][::-1], M('jcf' + f, f, .45, .3), o, 36)
    for i, c in enumerate(SH10[1:9:1]): o = lathe('tsw', [(0, 0), (.066, 0), (.070, .008), (.070, .030), (0, .030)], M('fbs' + c, c, .5, .1), g, 32); o.location = (-.70 + .20 * i, -.15, .10)
    if sign: c = card('tss', .92, .24, picture('tss', sign, .6), g, .012, .02); c.rotation_euler = (math.radians(-12), 0, 0); c.location = (0, -.330, .115)
    if date: [disc(g, (-.68 + .165 * i, .16 - .067, .26 + .075), (0, -1, 0), .034, .006, M('dst', '#F6D14A', .6), 28) for i in range(6)]
    return g, q
def applic(loc, k=1., yaw=0, tip_='#F6F1E8', parent=None, used=None): # a small one-time lip brush, lying along x
    g = empty('apl', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; tube([(-.42, 0, 0), (.24, 0, 0)], .0135, M('aps', '#F3F1EA', .35, .4), g, res=8); blob((.30, 0, 0), (.085, .020, .020), M('apt' + (used or tip_), used or tip_, .85, sheen=.4), g, seg=24, rings=12); return g
def cotton(loc, k=1., parent=None): o = lathe('cpd', sm([(0, 0), (.15, 0), (.168, .018), (.15, .038), (0, .042)], 3), M('ctn', '#FBFBF8', .95, sheen=.6), parent, 40); o.location = loc; o.scale = (k,) * 3; return o
def mirh(loc, k=1., yaw=0, tilt=0, c='#C98F8C', parent=None, back=False): # a hand mirror; back=True: we see its back
    g = empty('mrh', parent); turn_(g, loc, yaw, tilt); g.scale = (k,) * 3; R_ = M('mrr' + c, c, .35, .4); e = empty('mre', g); e.rotation_euler = (math.radians(90), 0, 0); lathe('mr1', sm([(0, -.028), (.30, -.028), (.342, 0), (.30, .028), (0, .028)], 4), R_, e, 72); tube([(0, 0, -.32), (0, 0, -.44), (0, 0, -.86)], [.040, .044, .054], R_, g, res=10); blob((0, 0, -.87), (.060, .050, .040), R_, g)
    if not back: disc(g, (0, -.030, 0), (0, -1, 0), .296, .004, M('vmir', '#DCE4E6', .12, .6, metal=.55), 72)
    return g
def npad(file, w=.92, h=1.10, loc=(0, 0, 0), yaw=0, tilt=0, name='npd', parent=None): # a small notepad with a spiral at the top; its page is the material <name>; the middle of its lower edge is at 0
    g = empty('npg', parent); turn_(g, loc, yaw, tilt); box('npb', (w + .02, .030, h + .02), (0, .020, h / 2), M('npb', '#7B2338', .55), .012, g); c = card(name, w, h, picture(name, file, .75), g, .008, .016); c.location = (0, -.002, h / 2); S = M('nps', '#8C9098', .30, .5, metal=.9); n = int(w / .085)
    for i in range(n): x = (i - (n - 1) / 2) * .085; tube([(x, .012 + .034 * math.cos(a), h + .004 + .034 * math.sin(a)) for a in [2 * math.pi * j / 14 for j in range(14)]], .0065, S, g, True)
    return g, c
def pack_(loc, file, w=1.16, h=1.46, d=.52, yaw=0, name='pck', c='#EBD9CC', parent=None, tilt=0): # a carton of cream: its front (or its back with all the small print) is the material <name>
    g = empty('pkg', parent); turn_(g, loc, yaw, tilt); box('pkb', (w, d, h), (0, 0, h / 2), M('pkb' + c, c, .55, .15), .010, g, 3); o = card(name, w - .012, h - .012, picture(name, file, .5), g, .003, .008); o.location = (0, -d / 2 - .002, h / 2); return g, o
GLOWC = '#7DFFC0'
def glm_(k=5.): m = M('glw', GLOWC, .5); glow(m, k); return m
def palm_(loc, k=1., up='y', turn=0., parent=None, m=None, th=.006, small=True): # the print of a hand; up='y': on glass (we look at it along +y), 'z': on a table
    g = empty('plm', parent); g.location = loc; g.scale = (k,) * 3; g.rotation_euler = ((0, math.radians(turn), 0) if up == 'y' else (math.radians(-90), 0, math.radians(turn))); m = m or glm_(); F = (((-.115, .15), 14, .115), ((-.040, .20), 4, .130), ((.036, .195), -4, .122), ((.105, .145), -13, .096), ((-.175, -.015), 48, .090))
    blob((0, 0, 0), (.128, th, .118), m, g, seg=36, rings=16); [blob((x, 0, z), (.036, th, l), m, g, rot=(0, math.radians(-a), 0), seg=20, rings=12) for (x, z), a, l in F]; return g
def dabs_(pts, k=1., m=None, parent=None, n=(0, -1, 0)): m = m or glm_(); return [blob(p, tuple((r * k if abs(n[j]) < .5 else .0045) for j in range(3)), m, parent, seg=18, rings=10) for *p, r in pts]   # finger marks
# ---- the places
def paving(c='#D8CEBC', y=24): mesh('pv', [(-40, -14, FLOOR), (40, -14, FLOOR), (40, y, FLOOR), (-40, y, FLOOR)], [(0, 1, 2, 3)], M('pvm' + c, c, .85, bumps=((5, 5, 5, .15, .02),)), None, False)
def day_(k=1., tr=True): # daylight, one step in front of the store
    sky('#CFE4F4', 1.05); paving(); LF = ('#8DB56B', '#A6C97C', '#7BA860'); lm = [M('dlf%d' % i, c, .95, sheen=.4, bumps=((7, 7, 7, .5, .10),)) for i, c in enumerate(LF)]; [glow(q, .10) for q in lm]
    [blob((-8.4 + 1.5 * i, 9.6 + .4 * (i % 2), FLOOR + .62), (1.10, .8, .84 + .08 * (i % 3)), lm[i % 3], None, seg=28, rings=16) for i in range(12)]; box('dwl', (40, .4, .5), (0, 8.4, FLOOR + .25), M('dwl', '#E9DFCC', .85), .04)
    for i, (x, y, z, q) in enumerate(((-6.9, 15., 1.75, 1.35), (-3.1, 17., 2.1, 1.5), (3.6, 16., 1.9, 1.45), (7.6, 15., 1.6, 1.3)) if tr else ()): tube([(x, y, FLOOR), (x, y, z - .5 * q)], [.13 * q, .09 * q], M('trk', '#7A5236', .9), None, res=4); [blob((x + a * q, y + b * q, z + c * q), (r_ * q,) * 3, lm[(i + j) % 3], None, seg=28, rings=16) for j, (a, b, c, r_) in enumerate(((0, 0, 0, .80), (-.62, -.1, -.22, .55), (.64, -.05, -.16, .58), (.1, -.2, .55, .55)))]
    area((-3.2, -3.8, 3.0), (0, 0, 1.3), 1.9, 300 * k, '#FFF8EC'); area((3.6, -3.4, 1.8), (0, 0, 1.2), 2.8, 105 * k, '#E6F0FF'); area((1.6, 3.0, 3.6), (0, 0, 1.4), 1.6, 140 * k, '#FFF4DE'); world(.62, '#E6EEF4')
def news_(sign='be1_on'): # the news studio; the lamp over the camera is the material onair
    y = 3.0; box('nwl', (26, .1, 14), (0, y + .06, 1.6), M('nwl', '#101A33', .7), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], M('nwf', '#1A2440', .3, .3), None, False)
    c = card('nws', 6.6, 3.7125, screen('nws', 'be1_city', .62), None, .02, .05); c.location = (0, y - .10, 1.10); [setattr(q.inputs['Specular IOR Level'], 'default_value', .06) for q in MATS['nws'].node_tree.nodes if q.type == 'BSDF_PRINCIPLED']; box('nwfr', (6.8, .06, 3.91), (0, y - .04, 1.10), BLACK, .03)
    for x, q, w in ((-3.85, '#4F8DE0', .10), (3.85, '#4F8DE0', .10), (-4.30, '#C23A3A', .10), (4.30, '#C23A3A', .10)): m = M('nst' + q, q, .5); glow(m, 2.2); box('nst', (w, .06, 4.6), (x, y - .06, 1.4), m, .02)
    top = M('nwt', '#EDEFF4', .18, .6); box('ndt', (4.8, 1.30, .09), (0, -.62, TOP - .045), top, .03, None, 5); box('ndf', (4.5, .10, 1.9), (0, -1.10, TOP - 1.04), M('ndf', '#16234A', .4, .3), .03); m = M('ndr', '#D23B3B', .5); glow(m, 1.6); box('ndl', (4.52, .11, .07), (0, -1.105, TOP - .20), m, 0)
    area((-2.6, -4.2, 3.2), (0, 0, 1.3), 1.8, 210, '#FFF6EA'); area((3.2, -3.8, 2.4), (0, 0, 1.3), 2.2, 90, '#EAF1FF'); area((-2.6, 2.2, 3.0), (0, 0, 1.4), 1.2, 95, '#7FB0FF'); area((2.8, 2.2, 2.6), (0, 0, 1.4), 1.2, 80, '#FF9C8A'); world(.24, '#C4CFE6')
def onair(loc, file, k=1.): box('oab', (.98 * k, .10, .36 * k), (loc[0], loc[1] + .06, loc[2]), BLACK, .02); c = card('onair', .92 * k, .30 * k, screen('onair', file, 1.0), None, .006, .02); c.location = loc; return c
# ---- how the shots are put together
def signs(s, **D): # name = sign: each comes on its own, over somebody's head
    A_ = set().union(*[set(kids(g)) for g in D.values()]); s.gone = set(A_); [s.state(n, [o for o in kids(g) if not o.name.startswith('tube')], lambda g=g: setattr(s, 'gone', A_ - set(kids(g)))) for n, g in D.items()]
def one_(who, moods, place, arms=('down', 'down'), z=1.38, lens=100, hold=None, speak=True, x=.10, yaw=-11, width=1280, extra=None, cam_y=-8.6, full=False, look_=None, tx=None): # one face anywhere: place() brings its own light
    s = S_(); place(); a = folk(who, (x, 0, 0), yaw, arms=arms, full=full); hold and hold(a); a['look'] = look_ or 0.; look((0, cam_y, 1.42), (x * .7 if tx is None else tx, 0, z), lens, (.1, -.45, 1.5), 1.1); s.background(width); s.person(a, speak, moods); extra and extra(s, a); s.run(ONLY)
def daym(who, moods, **k): one_(who, moods, day_, **k)   # one face in daylight
def day2(l, r, ml, mr, **k): two_(l, r, ml, mr, place=lambda: (day_(),), **{**dict(tgt=.98, lens=70, dx=1.02, yaw=(26, -26), al=('down', 'down'), ar=('down', 'down')), **k})
def mix2(who, sets, place=day_, yaw=-34, cam=((0, -6.6, 1.22), (.075, 0, 1.225)), lens=232, extra=None): # the lower half of a face, very close: what is painted on it changes. sets: name -> paint
    global iso, STK
    i0 = iso; iso = lambda fn, lo, hi, step: i0(fn, lo, hi, .0062 if step == .0125 else step); STK = 13.   # so close, the skin needs four times as many points
    s = S_(); place(); LOOK[who]['makeup'] = None; a = folk(who, (0, 0, 0), yaw); keep = [o for o in kids(a['R']) if not o.name.startswith('head')]
    def do(f): LOOK[who]['makeup'] = f; a['talk'](0., 0., .45)
    do(None); look(*cam, lens, (.12, -.42, 1.2), 2.2); extra and extra(s, a); s.background(1920); [s.state(n, keep, (lambda f=f: do(f))) for n, f in sets.items()]; s.run(ONLY)
def gripped(a, o, P, s=1, at=(.095, .0, -.030)): wr, x, n = [np.array(q, float) * (s, 1, 1) for q in P[:3]]; inhand(o, wr, x, n, s, at, a['R']); return o   # a thing with a handle (it stands along z) in a closed hand
HM = ((.430, -.610, .200), (-.62, -.62, .20), (.10, .20, .97), 'fist')   # a hand mirror held up
def ontop(h, pts, cols, size=(.036, .088)): # swipes of foundation on the back of a hand that lies on the table: exactly on the skin
    bpy.context.view_layer.update(); o = max((q for q in kids(h) if q.type == 'MESH'), key=lambda q: len(q.data.vertices)); w = o.matrix_world; B = Skin([(p.x, -p.z, p.y) for p in (w @ v.co for v in o.data.vertices)], [tuple(f.vertices) for f in o.data.polygons])
    for (x, y), c in zip(pts, cols):
        U = np.linspace(-1, 1, 9); W_ = np.linspace(-1, 1, 13); Q = [[B.at(x + size[0] * u * (1 - .35 * abs(w_) ** 3), y + size[1] * w_, .0035 * (1 - abs(u) ** 4) * (1 - abs(w_) ** 6) - .0006)[0] for u in U] for w_ in W_]
        mesh('hst', [(q[0], q[2], -q[1]) for l in Q for q in l], [(i * 9 + j, i * 9 + j + 1, i * 9 + j + 10, i * 9 + j + 9) for i in range(12) for j in range(8)], M('hst' + c, c, .5, .2), None)
