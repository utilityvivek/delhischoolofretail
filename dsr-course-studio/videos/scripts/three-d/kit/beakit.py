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
def scar_(a, s=1, col='#CF9C82', x0=.236): # a small healed line across the outer end of an eyebrow: flat on the skin, with a gap in the hair of the brow
    K = headskin(a); G = headtop(a); Q = []; n = 17
    for i in range(n):
        t = i / (n - 1); x = x0 - .022 + .046 * t; z = 1.748 + .118 * t; w = .0085 * math.sin(math.pi * min(1, max(0, .08 + .84 * t))) ** .7; up = .0165 * math.exp(-((z - 1.806) / .020) ** 4)
        for u, o in ((-1.5, -.004), (-1, .001 + up), (0, .0035 + up), (1, .001 + up), (1.5, -.004)): Q.append(tuple(K.at(s * (x + u * w * .93), z - u * w * .37, o)[0]))
    F_ = [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(n - 1) for j in range(4)]; mesh('scr', Q, F_ if s > 0 else [f[::-1] for f in F_], M('scar' + col, col, .45, .15), G); return a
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
src5 = open(HERE + '/swp5.py').read(); exec(src5[src5.index('def boy('):src5.index('# ---- the things')].replace("MATS['hm#140D0B']", "MATS['hm' + LOOK[who].get('haircolor', HAIRC)]"))   # a boy: the grown body, smaller, with a bigger head
src12 = open(HERE + '/swp12.py').read(); exec(src12[src12.index('def fwash('):src12.index('def row5(')])   # face wash, toner, serum, small jar, mask, hand cream
def wrap_(name, file, r, z0, z1, deg=150, parent=None, rough=.5, yaw=0.): # a label round a jar or a bottle; its middle looks towards the camera
    n = 36; A = [math.radians(-90 + yaw - deg / 2 + deg * i / n) for i in range(n + 1)]; V = [(r * math.cos(a), r * math.sin(a), z) for z in (z0, z1) for a in A]; o = mesh(name, V, [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], picture(name, file, rough), parent, True); l = o.data.uv_layers.new(name='UVMap'); UV = [(i / n, z) for z in (0, 1) for i in range(n + 1)]; [setattr(l.data[i], 'uv', UV[o.data.loops[i].vertex_index]) for i in range(len(o.data.loops))]; return o
def fbottle(loc, shade, k=1., yaw=0, parent=None): # a bottle of foundation: its glass shows the shade
    g = empty('fbt', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; lathe('fb1', sm([(0, 0), (.088, 0), (.098, .014), (.098, .30), (.090, .335), (.052, .352), (.046, .375)], 5), M('fbs' + shade, shade, .14, .85), g, 48); lathe('fb2', [(.058, .366), (.061, .374), (.061, .555), (.055, .566), (0, .566)], M('fbc', '#1B1D23', .28, .5), g, 40); lathe('fb3', [(.0625, .380), (.0625, .398)], GOLD, g, 40); return g
SH10 = ('#F1D3B6', '#E4BD99', '#D3A17E', '#BE8763', '#AB7753', '#99684D', '#83553C', '#6C432E', '#573324', '#43261B')   # from light to deep
def jarc(loc, file, k=1., yaw=0, c='#F4E7DA', lid=True, name='jcl', parent=None, fill='#FBF4E8', lc=None, deep=False): # a jar of cream with a label round it; lid=False: open, one sees the cream
    g = empty('jrc', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; lathe('jc1', sm([(0, 0), (.270, 0), (.300, .022), (.306, .10), (.306, .27), (.296, .315), (.262, .335)], 5) + [(.262, .345), (.245, .345)] + ([(.245, .03), (0, .03)] if deep else [(.245, .20)]), M('jcb' + c, c, .22, .7), g, 72); wrap_(name, file, .3085, .058, .272, 168, g, .5)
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
def alive_(o): # is this thing still there? (the head is built again for every state)
    try: return bool(o.name)
    except ReferenceError: return False
def mix2(who, sets, place=day_, yaw=-34, cam=((0, -6.6, 1.22), (.075, 0, 1.225)), lens=232, extra=None): # the lower half of a face, very close: what is painted on it changes. sets: name -> paint
    global iso, STK
    i0 = iso; iso = lambda fn, lo, hi, step: i0(fn, lo, hi, .0062 if step == .0125 else step); STK = 13.   # so close, the skin needs four times as many points
    s = S_(); place(); LOOK[who]['makeup'] = None; a = folk(who, (0, 0, 0), yaw); keep = [o for o in kids(a['R']) if not o.name.startswith('head')]
    def do(f): LOOK[who]['makeup'] = f; a['talk'](0., 0., .45)
    do(None); keep = [o for o in keep if alive_(o)]; look(*cam, lens, (.12, -.42, 1.2), 2.2); extra and extra(s, a); s.background(1920); [s.state(n, keep, (lambda f=f: do(f))) for n, f in sets.items()]; s.run(ONLY)
def gripped(a, o, P, s=1, at=(.095, .0, -.030)): wr, x, n = [np.array(q, float) * (s, 1, 1) for q in P[:3]]; inhand(o, wr, x, n, s, at, a['R']); return o   # a thing with a handle (it stands along z) in a closed hand
HM = ((.430, -.610, .200), (-.62, -.62, .20), (.10, .20, .97), 'fist')   # a hand mirror held up
def ontop(h, pts, cols, size=(.036, .088)): # swipes of foundation on the back of a hand that lies on the table: exactly on the skin
    bpy.context.view_layer.update(); o = max((q for q in kids(h) if q.type == 'MESH'), key=lambda q: len(q.data.vertices)); w = o.matrix_world; B = Skin([(p.x, -p.z, p.y) for p in (w @ v.co for v in o.data.vertices)], [tuple(f.vertices) for f in o.data.polygons])
    for (x, y), c in zip(pts, cols):
        U = np.linspace(-1, 1, 9); W_ = np.linspace(-1, 1, 13); Q = [[B.at(x + size[0] * u * (1 - .35 * abs(w_) ** 3), y + size[1] * w_, .0035 * (1 - abs(u) ** 4) * (1 - abs(w_) ** 6) - .0006)[0] for u in U] for w_ in W_]
        mesh('hst', [(q[0], q[2], -q[1]) for l in Q for q in l], [(i * 9 + j, i * 9 + j + 1, i * 9 + j + 10, i * 9 + j + 9) for i in range(12) for j in range(8)], M('hst' + c, c, .5, .2), None)
# ---- lesson 3: a boxer
HINT = [None]; el0 = elbow   # HINT[0] = where the elbows point, for arms held close to the body
def elbow(sh, wr, a=.74, b=.70, hint=(.80, .45, -.70)): return el0(sh, wr, a, b, HINT[0] or hint)
GUARD = (((.300, -.700, .640), (-.10, -.30, .95), (-.62, .60, .20), 'fist'), ((.330, -.560, .560), (-.10, -.30, .95), (-.62, .60, .20), 'fist'))
RAISE = ((1.02, -.16, 1.62), (.16, -.06, .98), (-.40, -.90, .05), 'fist')   # an arm high up
def glove(a, P, s=1, c='#C8232E', k=1.): # a boxing glove on the hand of a pose
    w, x, n = [np.array(q, float) * (s, 1, 1) for q in P[:3]]; X = np.array(unit(x)); N_ = np.array(unit(n - X * (np.array(n) @ X))); T_ = np.cross(N_, X); g = empty('glv', a['R']); m = M('glv' + c, c, .24, .7); W_ = M('glvw', '#F4F1E8', .45, .3)
    Q = __import__('mathutils').Matrix([list(q) for q in np.stack([T_, N_, X], 1)]); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = Q.to_quaternion(); g.location = tuple(w); g.scale = (k,) * 3
    f = lambda P_: smin(smin(ell(P_, (0, .02, .265), (.205, .180, .215)), ell(P_, (0, .075, .355), (.190, .150, .150)), .10), smin(cone(P_, (0, 0, -.02), (0, .005, .16), .152, .176), cone(P_, (-.19, .05, .16), (-.165, .125, .31), .072, .080), .035), .05); v, t = iso(f, (-.34, -.28, -.16), (.34, .34, .58), .014); soft(mesh('glv', v, t, m, g), 4); lathe('glc', [(.148, -.15), (.162, -.14), (.174, .025), (.164, .040), (.140, .042)], W_, g, 48); return g
def plaster(a, x, z, turn=0, k=1., c='#E9C9A4'): # a small plaster on a face
    K = headskin(a); p, n = K.at(x, z, .004); g = empty('pls', headtop(a)); g.location = tuple(p); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = (-Vector(n)).to_track_quat('Y', 'Z'); e = empty('ple', g); e.rotation_euler = (0, math.radians(turn), 0); box('pl1', (.150 * k, .010, .052 * k), (0, 0, 0), M('pls' + c, c, .8), .004, e, 4).modifiers['b'].width = .0048; box('pl2', (.050 * k, .012, .046 * k), (0, -.001, 0), M('pls2', '#F6E6D2', .9), .003, e); return g
def medal(a, c='#D9A441', z=.10): B = skinof(a)[0]; [ribbon([B.at(s * (.225 - .205 * k), .800 - (.800 - z - .12) * k, .026)[0] for k in np.linspace(0, 1, 14)], .060, M('mdr', '#2C5FA8', .7, sheen=.3), a['R'], .010) for s in (-1, 1)]; y = B.at(0, z, .03)[0][1]; disc(a['R'], (0, y - .02, z), (0, -1, 0), .115, .034, GOLD, 56); disc(a['R'], (0, y - .040, z), (0, -1, 0), .085, .006, M('mdg', '#F2CB6E', .3, .5, metal=.8), 48)
def tiltg(a, deg=9.): # glasses that sit a little crooked
    e0 = a['eyes']; R_ = __import__('mathutils').Matrix; c = Vector((0, 0, 1.615)); X = R_.Translation(c) @ R_.Rotation(math.radians(deg), 4, 'Y') @ R_.Translation(-c)
    def eyes(*q, **k): e0(*q, **k); [setattr(o, 'matrix_basis', X) for o in headtop(a).children if o.type == 'CURVE' and o.data.materials and o.data.materials[0] == FRAME]
    a['eyes'] = eyes; eyes(); return a
def sbag(loc, k=1., yaw=0, c='#23507E', open_=False): # a sports bag
    g = empty('sbg'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('sbg' + c, c, .75, sheen=.3, bumps=CLOTH); W_ = M('sbw', '#F2F0EA', .7); f = lambda P_: smax(ell(P_, (0, 0, .30), (.86, .40, .36)) if False else smax(smax(np.sqrt((P_[..., 1] / .36) ** 2 + ((P_[..., 2] - .31) / .33) ** 2) - 1, np.abs(P_[..., 0]) / .74 - 1, .08) * .34, -(P_[..., 2] - .0), .05), -9., .01); v, t = iso(f, (-.86, -.46, -.06), (.86, .46, .74), .020); soft(mesh('sbg', v, t, m, g), 6); [cuff(g, (x, 0, .31), (1, 0, 0), .352, .050, W_, .010) if False else None for x in (-.45, .45)]
    for y in (-.30, .30): tube([(-.36, y, .44), (-.33, y * .8, .72), (-.20, y * .5, .90), (0, y * .4, .94), (.20, y * .5, .90), (.33, y * .8, .72), (.36, y, .44)], .022, W_, g, res=8)
    box('sbz', (1.06, .035, .014), (0, 0, .637), W_, .004, g); lg = card('sbl', .20, .20, LIME, g, .006, .05); lg.location = (0, -.352, .34); return g
def pumpb(loc, file, k=1., yaw=0, c='#CFE0EC', r=.20, h=.66, name='pbl', small=False): # a pump bottle; small: the small tube-like pack with a flip top
    g = empty('pmb'); turn_(g, loc, yaw); g.scale = (k,) * 3; lathe('pm1', sm([(0, 0), (r - .02, 0), (r, .022), (r, h - .07), (r * .86, h - .02), (r * .42, h), (r * .36, h + .03)], 5), M('pmb' + c, c, .28, .6), g, 60); z0, z1 = (h * .38, h * .84) if not small else (h * .32, h * .76); wrap_(name, file, r + .006, z0, z1, math.degrees(1.406 * (z1 - z0) / r), g, .5); W_ = M('prw', '#F6F1E8', .4, .3)
    if small: lathe('pm2', [(r * .44, h - .01), (r * .46, h + .13), (r * .40, h + .15), (0, h + .15)], W_, g, 44)
    else: lathe('pm2', [(r * .40, h + .01), (r * .42, h + .09), (r * .20, h + .10), (0, h + .10)], W_, g, 40); tube([(0, 0, h + .08), (0, 0, h + .20)], .024, W_, g, res=4); tube([(0, .03, h + .215), (0, -.10, h + .220), (0, -.18, h + .190)], .034, W_, g, res=6)
    return g
def front_(k=1.): # our store, seen from the corridor of the mall
    y = 2.4; PW = M('frw', '#E9E2D4', .8); [box('fw', q, p, PW, .02) for q, p in (((3.4, .3, 7), (-5.55, y, .9)), ((3.0, .3, 7), (5.75, y, .9)), ((16, .3, 2.6), (0, y, 5.05)))]; box('fsg', (9.2, .24, .98), (.20, y - .20, 3.28), M('fsg', '#17191E', .4, .3), .03); c = card('fsc', 5.9, .885, picture('be3_sign', 'be3_sign', .5)); c.location = (.20, y - .335, 3.28)
    fr = M('mfr', '#23262E', .35, .4); [box('ff', (.10, .16, 5.2), (x, y - .06, FLOOR + 2.6), fr, .015) for x in (-3.85, -1.05, .95, 4.25)]; box('ffb', (8.1, .16, .12), (.20, y - .06, FLOOR + .06), fr, .01); box('ffb', (8.1, .16, .12), (.20, y - .06, FLOOR + 5.2), fr, .01)
    mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 14, FLOOR), (-15, 14, FLOOR)], [(0, 1, 2, 3)], M('mfl', '#D8D1C4', .16, .4), None, False); [box('mtl', (26, .03, .004), (0, y - 1.3 - 1.7 * i, FLOOR + .003), M('mtl', '#BDB5A6', .5), 0) for i in range(5)]
    box('iw', (12, .2, 8), (1.5, y + 3.6, 1.2), M('pnwb', '#C98F8C', .85), 0); [box('ish', (3.0, .60, .08), (2.6, y + 2.9, z), M('bshf', '#F6EEE6', .5, .2), .01) for z in (-1.0, .15, 1.30)]; [bgoods((1.55 + .70 * i, y + 2.85, z + .04), i * 2 + j, 1.25) for j, z in enumerate((-1.0, .15, 1.30)) for i in range(4)]; box('iwd', (3.0, 1.0, .10), (2.6, y + 1.2, -.95), OAK, .02); [bgoods((1.75 + .85 * i, y + 1.1, -.90), i * 3 + 1, 1.3) for i in range(3)]
    area((1.6, y + .8, 3.4), (2.0, y + 3.0, .2), 3, 300 * k, '#FFF0DC'); area((0, -2.4, 5.2), (0, y, 1.4), 5, 330 * k, '#FFF6EA', 2.4); world(.44 * k, '#ECE8E2')
def poster_(loc, w=2.05, yaw=0, name='hps', file='be3_pos'): # the big poster in its lit frame
    h = w * 4 / 3; g = empty('hpg'); turn_(g, loc, yaw); box('hpf', (w + .16, .12, h + .16), (0, .05, 0), M('mfr', '#23262E', .35, .4), .02, g); c = card(name, w, h, screen(name, file, .34), g, .01, .02); c.location = (0, -.022, 0); [setattr(q.inputs['Specular IOR Level'], 'default_value', .1) for q in MATS[name].node_tree.nodes if q.type == 'BSDF_PRINCIPLED']; return c
# ---- lesson 4: the store in the dark
def night_(k=1., face=False): # lights off: only the small blue lamp. Everything that shines goes out, except the training powder
    [bpy.data.objects.remove(o, do_unlink=True) for o in list(bpy.data.objects) if o.type == 'LIGHT']
    for n, m in MATS.items():
        if n != 'glw' and n != 'uvl' and m.use_nodes:
            for q in m.node_tree.nodes:
                if q.type != 'BSDF_PRINCIPLED': continue
                q.inputs['Emission Strength'].default_value = 0.
                if q.inputs['Emission Color'].is_linked:   # a screen that is switched off
                    for l in list(q.inputs['Base Color'].links): m.node_tree.links.remove(l)
                    q.inputs['Base Color'].default_value = lin('#0D1018')
    if face: area((-2.6, -4.0, 2.4), (0, 0, 1.3), 1.4, 120 * k, '#6C7BFF'); area((3.0, -3.4, 1.0), (0, 0, 1.2), 2.0, 46 * k, '#B48CFF'); area((1.6, 2.4, 3.2), (0, 0, 1.6), 1.0, 90 * k, '#5C8CFF'); area((0, -.6, 5.0), (0, 3.2, 1.2), 4, 40 * k, '#3F4FC8', 2.); world(.10 * k, '#39459A')
    else: area((-2.4, -4.4, 2.8), (0, -.6, 0), 1.6, 70 * k, '#6C7BFF'); area((3.0, -2.6, 2.6), (0, 0, 0), 2.4, 34 * k, '#8C7CFF'); area((0, -.6, 5.0), (0, 3.2, .8), 4, 46 * k, '#3F4FC8', 2.); world(.10 * k, '#39459A')
def uvlamp(a=None, P=None, s=1): # the small blue lamp, in a hand
    g = empty('uvg', a['R'] if a else None); D = M('uvd', '#22252D', .35, .5); lathe('uv1', [(0, -.20), (.050, -.20), (.054, -.19), (.054, .16), (.078, .22), (.084, .30), (.074, .30), (.066, .25), (0, .25)], D, g, 44); m = M('uvl', '#7F6BFF', .4); glow(m, 9.); lathe('uv2', [(.0800, .222), (.0880, .235), (.0900, .285), (.0835, .292)], m, g, 44); disc(g, (0, 0, .272), (0, 0, 1), .070, .012, m, 36); P and gripped(a, g, P, s, (.095, .0, .02)); return g
def doorway_(): # the glass door of our store, seen from inside; outside lies the corridor of the mall
    y = 2.6; PW = M('pnwb', '#C98F8C', .85); [box('w', (8.2, .24, 9), (q * 5.95, y + .12, 1.2), WALL if q < 0 else PW, 0) for q in (-1, 1)]; box('w', (3.7, .24, 4), (0, y + .12, 4.35), WALL, 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 14, FLOOR), (-15, 14, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False)
    fr = M('gfr', '#23262E', .35, .4); [box('gd', (.10, .12, 4.8), (x, y, FLOOR + 2.4), fr, .015) for x in (-1.82, -.055, .055, 1.82)]; [box('gd', (3.74, .12, .12), (0, y, z), fr, .015) for z in (FLOOR + .06, 2.31)]; [box('gh', (.05, .10, 1.0), (x, y - .13, .05), STEEL, .02) for x in (-.22, .22)]
    G = M('gls4', '#BFD0D6', .06, .5); G.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .16; [box('gpn', (1.66, .012, 4.6), (q * .94, y, FLOOR + 2.4), G, 0) for q in (-1, 1)]
    box('cbk', (26, .1, 10), (0, y + 6.5, 1.5), M('cbk', '#DCD3C4', .9), 0); box('csh', (5.4, .1, 3.6), (.4, y + 6.4, -.5), M('csh', '#9FA6AE', .6, .3), .02); [box('csl', (5.3, .04, .03), (.4, y + 6.32, -2.1 + .30 * i), M('csl', '#868D96', .6), 0) for i in range(12)]; box('csg', (5.4, .16, .62), (.4, y + 6.3, 1.72), M('csg', '#33465E', .6), .02); area((0, y + 3.0, 5.0), (0, y + 5.6, 0), 4, 420, '#FFF6E8', 2.)
    for q in (-1, 1): [box('ish', (2.7, .60, .08), (q * 3.72, y - .30, z), OAK if q < 0 else M('bshf', '#F6EEE6', .5, .2), .01) for z in (-1.25, -.25, .75, 1.75)]; [bgoods((q * 3.72 - 1.02 + .68 * i, y - .32, z + .04), i * 2 + j * 3 + (q > 0), 1.15) for j, z in enumerate((-1.25, -.25, .75, 1.75)) for i in range(4)]
    framed(.72, .927, (0, y - .02, 2.95), picture('poster', 'poster', .4)) if False else None
def cupmarks(loc, k=1.): return [blob((loc[0] + .100 * k * math.sin(a), loc[1] - .100 * k * math.cos(a), loc[2] + z * k), (.021 * k, .010 * k, .026 * k), glm_(), None, rot=(0, 0, a), seg=16, rings=10) for a, z in ((-.75, .10), (-.35, .118), (.05, .112), (.45, .094))]
def capmarks(g, k=1.): return [blob((.0745 * math.sin(a), -.0745 * math.cos(a), z), (.017 * r, .006, .024 * r), glm_(), g, rot=(0, 0, a), seg=16, rings=10) for a, z, r in ((-1.0, .30, 1.), (-.55, .40, 1.25), (-.15, .27, 1.), (.10, .415, 1.1), (.42, .33, 1.35), (.85, .41, 1.), (1.05, .28, .9), (-.35, .335, .9), (.30, .245, .8))] + [blob((.02, -.01, .474), (.040, .034, .004), glm_(), g, seg=20, rings=8)]
def powbrush(parent, tip_='#F7F2EA'): # a soft powder brush along +z, its hair ends at 0
    g = empty('pbr', parent); lathe('pb1', sm([(0, 0), (.040, .012), (.066, .060), (.064, .130), (.036, .200)], 5), M('pbh' + tip_, tip_, .95, sheen=.8), g, 40); lathe('pb2', [(.038, .19), (.040, .20), (.036, .33), (.030, .34)], GOLD, g, 36); lathe('pb3', [(.030, .33), (.034, .42), (.026, .78), (.018, .84), (0, .85)], M('pbd', '#22242B', .3, .6), g, 36); return g
def toolhand(who, at, make, HX=(-.66, .60, -.28), ax=(-.62, .10, .78), length=1.3, back=.135): # like penhand, with another tool: its tip is at `at`
    HN = (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit(ax); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22), length=length); t = make(h); t.rotation_mode = 'QUATERNION'; t.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); t.location = Vector((pt - ax * back) @ m.T); h.location = Vector(at) - Vector(t.location); return h
def standup(o, parent): e = empty('stu', parent); o.parent = e; return e
def lipbrush(parent, tip_='#F6F1E8'): g = empty('lbr', parent); blob((0, 0, .085), (.020, .020, .085), M('apt' + tip_, tip_, .85, sheen=.4), g, seg=24, rings=12); tube([(0, 0, .15), (0, 0, .80)], .0135, M('aps', '#F3F1EA', .35, .4), g, res=8); return g
def fbrushes(loc, k=1., n=7): # a glass full of fresh applicators
    g = empty('fbg'); g.location = loc; g.scale = (k,) * 3; lathe('fg1', [(0, 0), (.150, 0), (.158, .010), (.158, .34), (.146, .34), (.146, .02), (0, .02)], M('fgc', '#F4EDE2', .35, .4), g, 56); c = card('fgl', .19, .12, picture('fgl', 'be4_fr', .6), g, .003, .008); c.location = (0, -.160, .17)
    for i in range(n): a = 2 * math.pi * i / n + .4; r = .075; q = empty('fgq', g); q.location = (r * math.cos(a), r * math.sin(a), .03); q.rotation_euler = (-.16 * math.sin(a), .16 * math.cos(a), 0); tube([(0, 0, 0), (0, 0, .50)], .0135, M('aps', '#F3F1EA', .35, .4), q, res=8); blob((0, 0, .565), (.021, .021, .080), M('apt#F6F1E8', '#F6F1E8', .85, sheen=.4), q, seg=24, rings=12)
    return g
def toffee(loc, k=1., yaw=0, c='#D8392B', parent=None): # a sweet in its paper
    g = empty('tof', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('tfp' + c, c, .28, .5); blob((0, 0, 0), (.088, .062, .058), m, g, seg=30, rings=18); [lathe('tfe', [(.016, 0), (.030, .018), (.052, .060), (.066, .094), (.060, .094), (.024, .02)], m, g, 18).__setattr__('rotation_euler', (0, math.radians(90 * s), 0)) for s in (1, -1)]
    for o in g.children:
        if o.name.startswith('tfe'): s = 1 if o.rotation_euler[1] > 0 else -1; o.location = (s * .078, 0, 0)
    [ribbon([(x, -.063 * math.cos(q), .059 * math.sin(q)) for q in np.linspace(-1.3, 1.3, 9)], .014, M('tfg', '#F2CB6E', .3, .5), g, .003) for x in (-.034, .034)]; return g
# ---- lesson 5: New Year's Eve in the mall
def crowd_(P, y0=0., seed=5, k=1.): # people seen from behind: (x, y, height)
    r_ = np.random.RandomState(seed); C = ['#B5473C', '#2F6F8F', '#D79A3C', '#6A4C8C', '#3F7F5F', '#C46A8A', '#40506E', '#8A5A3C']; H_ = ['#17110E', '#241814', '#0F0D0E', '#3A2A22']; S_K = [M('skin%d' % i, SKINS[i], .47, .06, sss=.25, blend=1) for i in (0, 1, 2, 4)]
    for i, (x, y, z) in enumerate(P):
        c = M('crb' + C[(i * 3 + seed) % 8], C[(i * 3 + seed) % 8], .85, sheen=.3, bumps=CLOTH); h = M('crh' + H_[i % 4], H_[i % 4], .5, sheen=.25, bumps=((60, 60, 10, .35, .02),)); q = S_K[(i * 2 + 1) % 4]; w = .92 + .16 * r_.rand()
        blob((x, y, z - 1.62 * k), (.60 * w * k, .36 * k, 1.02 * k), c, None, seg=32, rings=20); tube([(x, y, z - .78 * k), (x, y - .01, z - .45 * k)], .16 * k, q, None, res=6); blob((x, y - .05 * k, z), (.440 * k, .420 * k, .480 * k), h, None, seg=36, rings=24); [blob((x + s_ * .435 * k, y, z - .08 * k), (.060 * k, .085 * k, .110 * k), q, None, seg=16, rings=10) for s_ in (-1, 1)]
        if i % 3 == 1: blob((x, y - .20 * k, z + .46 * k), (.19 * k,) * 3, h, None, seg=24, rings=16)   # a bun
        if i % 3 == 2: blob((x, y - .10 * k, z - .46 * k), (.40 * k, .33 * k, .52 * k), h, None, seg=30, rings=18)   # long hair
def bunch(loc, k=1., seed=1): # balloons
    r_ = np.random.RandomState(seed); [(blob((loc[0] + dx * k, loc[1] + dy * k, loc[2] + dz * k), (.26 * k, .26 * k, .31 * k), M('bln' + c, c, .18, .6), None, seg=30, rings=20), tube([(loc[0] + dx * k, loc[1] + dy * k, loc[2] + (dz - .30) * k), (loc[0], loc[1], loc[2] - 1.5 * k)], .006, M('blt', '#E9E2D4', .6), None, res=2)) for c, dx, dy, dz in (('#D8392B', -.26, 0, .0), ('#F2B632', .22, .1, .10), ('#3E8FC0', .0, -.05, .42), ('#CCF958', -.02, -.18, -.14))]
def mall_(file='be5_s10pm', night=1.): # the big hall of the mall: a stage, a screen, a clock
    y = 7.2; mesh('fl', [(-20, -14, FLOOR), (20, -14, FLOOR), (20, y + 3, FLOOR), (-20, y + 3, FLOOR)], [(0, 1, 2, 3)], M('mfn', '#8C86A8', .18, .4), None, False); box('mb', (40, .2, 22), (0, y + 2.4, 5), M('mbn', '#2C2750', .9), 0)
    for q in (-1, 1): # two floors with shops
        for z in (1.2, 4.6): box('mfl', (6.6, 5.0, .34), (q * 9.6, y - 1.2, z), M('mfe', '#D9CDE6', .6), .02); [box('mrl', (6.6, .04, .05), (q * 9.6, y - 3.72, z + h_), M('mrs', '#C9CDD8', .3, .5, metal=.8), 0) for h_ in (.42, .74, 1.05)]; m = M('msh', '#FFD9A0', .6); glow(m, 1.5); box('msw', (5.6, .1, 1.9), (q * 9.6, y + 1.2, z + 1.45), m, 0); m2 = M('msh2', '#8FB8FF', .6); glow(m2, 1.1); box('msw', (2.0, .1, 1.7), (q * 8.2, y + 1.1, z + 1.40), m2, 0)
        lm_ = M('mls', '#FFE2A0', .4); glow(lm_, 7); [blob((q * (6.4 + .55 * i), y - 3.75, z - .22 - .10 * math.sin(i * 1.4) ** 2), (.05,) * 3, lm_, None, seg=10, rings=6) for z in (1.2, 4.6) for i in range(12)]
    box('stf', (9.4, 3.4, .9), (0, y, FLOOR + .45), M('stf', '#3B2F63', .5, .3), .04); m = M('stl', '#FF7FA0', .5); glow(m, 4.); box('stl', (9.42, .06, .09), (0, y - 1.72, FLOOR + .80), m, 0); c = card('scr', 6.4, 3.2, screen('scr', file, .95), None, .02, .05); c.location = (0, y + .8, 2.75); [setattr(q.inputs['Specular IOR Level'], 'default_value', .06) for q in MATS['scr'].node_tree.nodes if q.type == 'BSDF_PRINCIPLED']; box('scf', (6.62, .12, 3.42), (0, y + .88, 2.75), BLACK, .03)
    tr = M('trs', '#4A4470', .4, .4); [box('trs', q, p, tr, .02) for q, p in (((9.8, .16, .16), (0, y - .2, 5.05)), ((.16, .16, 7.4), (-4.85, y - .2, 1.35)), ((.16, .16, 7.4), (4.85, y - .2, 1.35)))]
    for i, (x, c_) in enumerate(((-3.9, '#FF7FA0'), (-2.3, '#7FE0FF'), (-.75, '#FFD76A'), (.75, '#CCF958'), (2.3, '#FF7FA0'), (3.9, '#7FE0FF'))): m = M('spt' + c_, c_, .4); glow(m, 9.); o = lathe('spt', [(.10, .22), (.20, 0), (0, 0)], M('spb', '#1B1A2C', .4), None, 28); o.location = (x, y - .3, 4.78); blob((x, y - .32, 4.76), (.17, .17, .05), m, None, seg=20, rings=8); area((x, y - .5, 4.6), (x * .5, y - .4, FLOOR + 1), .5, 60 * night, c_)
    bunch((-4.1, y - 1.6, .55), 1.25, 1); bunch((4.1, y - 1.6, .55), 1.25, 2); area((-3.4, -4.4, 5.2), (0, 1.0, 0), 3.0, 330 * night, '#C9B8FF'); area((4.0, -3.6, 3.4), (0, 0, 0), 2.6, 170 * night, '#FFC79A'); area((0, y - 2.4, 3.2), (0, 0, .4), 4., 260 * night, '#8E9CFF', 2.4); world(.26, '#8E86C8')
RUNA = ((.565, -.70, .30), (-.20, -.50, .84), (.95, -.16, .10), 'fist'); RUNB = ((.660, .10, -.06), (.10, -.46, -.88), (.98, .0, .10), 'fist')
def runner(who, loc, yaw, jar=None, lean=7., st=.98, bob=.10, PA=None, PB=None): # somebody who runs: fn(u) for s.seq, u goes 0..1 (from one step to the other)
    R0 = folk(who, loc, yaw, arms=('down', 'down'), full=True); R = R0['R']; L = LOOK[who]; R.rotation_mode = 'XYZ'; J = [None]
    def fn(u):
        k = -math.cos(math.pi * u); [bpy.data.objects.remove(o, do_unlink=True) for o in list(R.children) if o.name.split('.')[0] in ('leg', 'shoe', 'sole')]; legs(R, L, st * k, 0.); R.location = (loc[0], loc[1], loc[2] + bob * (1 - k * k)); R.rotation_euler = (math.radians(lean), 0, math.radians(yaw + 3.5 * k)); t = (1 + k) / 2; A_, B_ = PA or RUNA, PB or RUNB; R0['pose'](*[tuple(tuple(np.array(a) + (np.array(b) - np.array(a)) * q) for a, b in zip(A_[:3], B_[:3])) + (A_[3],) for q in (1 - t, t)])
        R0['H'].rotation_euler = (math.radians(-lean * .8), 0, math.radians(-3 * k))
    fn(0.); return R0, fn
def green_(clock=(10, 0), jar=None): # the green room behind the stage: a mirror with bulbs, a table
    y = 2.6; box('w', (26, .1, 14), (0, y + .05, 1.6), M('grw', '#A9707C', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], M('grf', '#7A5A52', .4, .2), None, False); box('mrf', (3.5, .10, 2.5), (.55, y - .05, 1.35), M('mrfr', '#F4EAD9', .5, .2), .06); box('mrg', (3.0, .04, 2.0), (.55, y - .12, 1.35), M('vmir2', '#C9B4BE', .15, .6, metal=.35), .02); m = M('vbl', '#FFE9BE', .4); glow(m, 6.)
    [blob(p, (.095,) * 3, m, None, seg=20, rings=12) for p in [(.55 - 1.62 + .54 * i, y - .16, 1.35 + q * 1.12) for i in range(7) for q in (-1, 1)] + [(.55 + q * 1.62, y - .16, .55 + .53 * i) for i in range(4) for q in (-1, 1)]]
    box('gtb', (5.2, 1.0, .10), (.55, y - .62, -.18), OAK, .02); [box('gtl', (.10, .8, 2.2), (.55 + q * 2.4, y - .60, -1.30), OAK, .01) for q in (-1, 1)]; clock and wclock((-2.55, y - .08, 1.95), 1.05, 0, *clock); [lipt((-.95 + .22 * i, y - .55, -.13), c_, .9) for i, c_ in enumerate(('#B5303C', '#D9707A'))]; vase_((2.4, y - .60, -.13), .9)
    box('rk1', (1.9, .05, .05), (-3.3, y - .55, 1.05) if not clock else (3.9, y - .55, 1.45), STEEL, .01) if False else None
    area((-2.6, -4.2, 3.0), (0, 0, 1.2), 1.9, 235, '#FFEBD0'); area((3.4, -3.4, 1.6), (0, 0, 1.0), 2.4, 85, '#FFD2C4'); area((.55, 2.0, 1.7), (0, 0, 1.3), 1.8, 90, '#FFE3B4'); area((0, -1.0, 5.2), (0, 2.6, 1.0), 4, 210, '#FFE9D0', 2.2); world(.34, '#F0DCD4')
def vase_(loc, k=1.): # flowers in a glass
    g = empty('vas'); g.location = loc; g.scale = (k,) * 3; lathe('vs1', sm([(0, 0), (.13, 0), (.17, .10), (.13, .30), (.10, .42), (.13, .47)], 5), M('vsm', '#E9E2F2', .15, .7), g, 48); O_ = [M('mg%d' % i, c, .8, sheen=.5, bumps=((40, 40, 40, .6, .02),)) for i, c in enumerate(('#F2A7B8', '#F7E3D2', '#D9566E'))]; [tube([(0, 0, .30), (dx * .6, dy, z - .06), (dx, dy, z)], .012, M('stm', '#5E8A54', .7), g, res=4) and None or blob((dx, dy, z), (.125, .115, .11), O_[i % 3], g, seg=20, rings=12) for i, (dx, dy, z) in enumerate(((-.20, 0, .72), (.02, -.06, .86), (.22, .02, .70), (-.08, .06, .98), (.14, .08, .92)))]; return g
WALKA = ((.555, -.52, -.300), (-.16, -.52, -.84), (.98, -.12, -.06), 'relax'); WALKB = ((.590, .20, -.420), (.02, .22, -.98), (.99, .0, .0), 'relax')
def walker(who, loc, yaw): return runner(who, loc, yaw, lean=1.5, st=.55, bob=.035, PA=WALKA, PB=WALKB)
# ---- lesson 6: a promise on a calendar
LOOK['khushio'] = {**LOOK['khushi'], 'top': '#E3A33B', 'trim': '#CF8E2B'}   # weeks later: outside again, in sunny yellow
LOOK['doctor'] = dict(f=1, skin=1, hair='bun', haircolor='#2A1C16', fit='jacket', top='#F4F6F4', trim='#DCE4E3', inner='#8FBCCB', leg='#3A4756', shoe='#EDEBE4', glasses=1)   # the skin doctor
LOOK['frnd'] = dict(f=1, skin=0, hair='curly', haircolor='#15100E', fit='kurti', top='#D9486A', trim='#F6D79A', print_='#F6D79A', leg='#EFE6D2', shoe='#6E4A3A', ears=1, bangles=['#D9A441'])   # it is her birthday
LOOK['frn2'] = dict(f=0, skin=1, hair='short', haircolor='#17100E', fit='tee', top='#3E8FC0', trim='#2F78A6', leg='#2B3445', shoe='#EDEBE4')
LOOK['frn3'] = dict(f=1, skin=4, hair='bob', haircolor='#2E1C16', fit='tee', top='#8E7FB8', trim='#7C6DA8', leg='#46587A', shoe='#EDEBE4')
LOOK['frn4'] = dict(f=0, skin=2, hair='short', haircolor='#120C0A', fit='shirt', top='#EDEBE4', trim='#D9D4C8', leg='#46587A', shoe='#15171C', glasses=1)
def steth_(a): # a stethoscope round the neck
    B = skinof(a)[0]; m = M('ste', '#2F3A46', .4, .3); L = [tuple(B.at(.225 * math.cos(math.pi * (i / 16)), .97 - .52 * math.sin(math.pi * (i / 16)) ** .75, .080)[0]) for i in range(17)]; tube(L, .0155, m, a['R'], res=6); q = B.at(.0, .45, .080)[0]; r = B.at(.03, .30, .084)[0]; tube([tuple(q), tuple(r)], .0155, m, a['R'], res=6); disc(a['R'], tuple(r), tuple(B.at(.03, .30, 0)[1]), .062, .026, STEEL); return a
def tears_(a): # two drops on each cheek
    K = headskin(a); G = headtop(a); m = M('tear', '#BFE2F6', .04, .9); glow(m, .10); [blob(tuple(K.at(x, z, .004)[0]), (r * .72, .012, r * 1.35), m, G, seg=20, rings=14) for x, z, r in ((-.188, 1.490, .024), (-.205, 1.385, .019), (.186, 1.475, .024), (.206, 1.360, .017))]; return a
BUILD.update(khushio=khushi_('khushio'), khushit=lambda *q, **k: tears_(khushi_('khushi')(*q, **k)), doctor=lambda *q, **k: steth_(person('doctor', *q, **k))); LOOK['khushit'] = LOOK['khushi']
def kroom(k=1.): # Khushi's room: seven days with the curtains closed
    y = 2.7; box('kw', (26, .1, 14), (0, y + .05, 1.6), M('krw', '#7E8DB4', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], oak('oakh', '#8A6444', '#B08660', '#9E7550'), None, False)
    m = M('slit', '#FFE9BE', .5); glow(m, 5.); box('sl', (.10, .02, 3.9), (-1.62, y - .06, .72), m, 0); C = M('kcu', '#4B5C93', .92, sheen=.4, bumps=CLOTH)
    for x0, x1 in ((-3.45, -1.68), (-1.56, .20)): # two curtains, not quite closed: a line of daylight
        n = 60; V = [(x0 + (x1 - x0) * i / n, y - .20 - .07 * math.sin(i * .95), z_) for z_ in (2.75, -1.45) for i in range(n + 1)]; mesh('kc', V, [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], C, None)
    tube([(-3.7, y - .20, 2.80), (.45, y - .20, 2.80)], .035, M('kro', '#C9A25E', .3, .4, metal=.8), None, res=3); framed(.72, .54, (1.55, y - .02, 1.95), picture('kids', 'drawing', .7)); box('kbs', (3.4, 2.3, .55), (3.3, y - 1.2, FLOOR + .30), M('kbd', '#8A6444', .5), .06); box('kbm', (3.3, 2.2, .34), (3.3, y - 1.2, FLOOR + .72), M('kbk', '#C9B7D8', .95, sheen=.4, bumps=CLOTH), .12, None, 5); box('kbp', (.9, 1.0, .30), (4.0, y - .75, FLOOR + 1.02), M('kbq', '#EFE8F2', .95, sheen=.4, bumps=CLOTH), .13, None, 5)
    area((-2.6, -4.0, 2.6), (0, 0, 1.1), 2.2, 150 * k, '#C3D2FF'); area((3.0, -3.4, 1.4), (0, 0, 1.), 2.4, 45 * k, '#AFC0F5'); area((-1.6, 1.4, 1.6), (0, -.2, 1.1), 1.0, 70 * k, '#FFE2AE'); world(.26 * k, '#A8B6E0')
def clinic(): # a skin clinic: calm, bright
    y = 2.8; box('cw', (26, .1, 14), (0, y + .05, 1.6), M('clw', '#DCEBE6', .9), 0); box('cwd', (26, .06, 3.3), (0, y - .01, FLOOR + 1.65), M('cld', '#A9CDC4', .85), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], M('clf', '#D9DDD8', .25, .3), None, False); box('csb', (2.32, .08, .76), (0, y - .06, 2.02), WHITE, .03); c = card('csg', 2.2, .66, picture('csg', 'be6_cln', .5), None, .01, .02); c.location = (0, y - .11, 2.02)
    [framed(.52, .68, (x, y - .02, 1.35), M('crt', '#F6F1E2', .6), 'cfr') for x in (-3.05, 3.05)]; box('cds', (1.65, 1.25, .10), (0, -.35, TOP - .05), OAK, .03); box('cdf', (1.45, .08, 1.7), (0, -.85, TOP - .95), M('cdd', '#EFEDE6', .5), .02); vase_((-.42, -.30, TOP), .55); box('cnp', (.46, .34, .035), (.30, -.62, TOP + .02), M('cnb', '#2F6F8F', .5), .01); studio((0, 0, 1.1), 1.05); area((0, .4, 4.8), (0, 2.8, 1.2), 4, 170, '#EAF6F2', 2.); world(.38, '#E3EEEA')
def bday_(): # her best friend's birthday
    y = 3.0; box('bw', (26, .1, 14), (0, y + .05, 1.6), M('bdw', '#F0C6A0', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], oak('oakh', '#8A6444', '#B08660', '#9E7550'), None, False); C = ('#D9486A', '#F2B632', '#3E8FC0', '#7FBF6A', '#8E7FB8')
    for j in range(2): # bunting: small flags on a string
        x0, x1 = (-4.4, 0.) if j == 0 else (0., 4.4); f = lambda u: (x0 + (x1 - x0) * u, y - .10, 2.95 - .55 * math.sin(math.pi * u)); tube([f(q / 12) for q in range(13)], .012, M('bst', '#FFF6E6', .7), None, res=3)
        for i in range(9): u = (i + .5) / 9; p = f(u); mesh('bfl', [(p[0] - .17, p[1] - .02, p[2]), (p[0] + .17, p[1] - .02, p[2]), (p[0], p[1] - .02, p[2] - .38)], [(0, 1, 2)], M('bf' + C[(i + j) % 5], C[(i + j) % 5], .85, sheen=.3), None, False)
    fairy(-4.4, 4.4, 2.05, y - .08, .35, 26); bunch((-3.35, y - .9, 1.75), 1.35, 1); bunch((3.35, y - .9, 1.75), 1.35, 2); area((-2.4, -4.0, 3.4), (0, 0, .8), 2.4, 235, '#FFE3BC'); area((3.4, -3.4, 2.4), (0, 0, .8), 2.4, 95, '#FFD9C2'); area((0, .8, 4.8), (0, y, 1.2), 4, 190, '#FFE0B0', 1.6); world(.34, '#F2DCCB')
def candles_(loc, n=5, r=.17, k=1.): # thin candles in a ring, with their flames -> the flames
    F = []; fm = M('flm', '#FFC55A', .4); glow(fm, 14.)
    for i in range(n): a_ = 2 * math.pi * i / n + .3; x, y_ = loc[0] + r * math.cos(a_), loc[1] + r * math.sin(a_); tube([(x, y_, loc[2]), (x, y_, loc[2] + .20 * k)], .014 * k, M('cdl%d' % (i % 3), ('#D9486A', '#3E8FC0', '#F2B632')[i % 3], .5), None, res=4); F.append(blob((x, y_, loc[2] + .255 * k), (.020 * k, .020 * k, .046 * k), fm, None, seg=16, rings=12))
    return F
# ---- lesson 7: a doll's house with a number on its wall
src3 = open(HERE + '/swp3.py').read(); exec(src3[src3.index('def home():'):src3.index('def lowtable(')])   # Kavita's sitting room
def doll_(loc, k=1., yaw=0): # Pihu's rag doll, .66 high
    g = empty('dol'); turn_(g, loc, yaw); g.scale = (k,) * 3; S_1 = M('dls', '#F0C7A6', .95, sheen=.4, bumps=CLOTH); H_ = M('dlh', '#3A2320', .95, sheen=.6, bumps=((60, 60, 60, .8, .03),)); D_ = M('dld', '#D9486A', .95, sheen=.4, bumps=CLOTH); W_ = M('dlw', '#FFF3DC', .9); K_ = M('dlk', '#17120F', .25, .5)
    lathe('dl1', sm([(0, .10), (.150, .10), (.140, .17), (.075, .33), (.050, .39), (0, .40)], 5), D_, g, 48); lathe('dl2', [(.152, .098), (.158, .112), (.152, .126)], W_, g, 48); blob((0, 0, .50), (.120, .110, .118), S_1, g, seg=30, rings=20); blob((0, .022, .528), (.130, .112, .112), H_, g, seg=30, rings=20); [blob((q * .120, .01, .585), (.052, .050, .052), H_, g, seg=18, rings=12) for q in (-1, 1)]
    [blob((q * .043, -.106, .505), (.0135, .008, .0165), K_, g, seg=14, rings=10) for q in (-1, 1)]; tube([(-.036, -.110, .462), (0, -.114, .450), (.036, -.110, .462)], .0055, M('dlm', '#B5303C', .7), g, res=4); [tube([(q * .062, 0, .350), (q * .135, -.02, .285), (q * .165, -.03, .235)], .0235, S_1, g, res=4) for q in (-1, 1)]; [tube([(q * .055, 0, .12), (q * .058, -.01, .0)], .026, S_1, g, res=4) for q in (-1, 1)]; [blob((q * .060, -.022, .016), (.030, .046, .020), K_, g, seg=14, rings=8) for q in (-1, 1)]; [blob((x, -.128 + .0 * z, z), (.013, .006, .013), W_, g, seg=10, rings=6) for x, z in ((-.05, .17), (.03, .20), (.075, .145), (-.015, .135))]; return g
def dhouse(loc, file, k=1., yaw=0, wall='#F4DFCF', roof='#C9473F', open_=True): # a carton that has become a house: its printed side is the wall -> group, picture
    g = empty('dhs'); turn_(g, loc, yaw); g.scale = (k,) * 3; W_ = M('dhw' + wall, wall, .85); R_ = M('dhr' + roof, roof, .9, sheen=.3); E_ = M('dhe', '#B98A5E', .95, bumps=((3, 220, 3, .3, .01),))
    box('dh1', (2.06, .92, .98), (0, 0, .49), W_, .008, g); c = card('dhc', 1.30, .953, picture('dhc', file, .6), g, .004, .006); c.location = (-.36, -.466, .487); x = .66
    box('dhd', (.44, .02, .66), (x, -.462, .33), M('dhk', '#3B2A26', .9), 0, g); lathe('dha', [(0, 0), (.22, 0)], M('dhk', '#3B2A26', .9), g, 40).rotation_euler = (math.radians(90), 0, 0); bpy.data.objects[[o.name for o in g.children if o.name.startswith('dha')][-1]].location = (x, -.472, .66); o = box('dhf', (.40, .02, .64), (0, 0, 0), E_, .004, g); o.location = (x + .37, -.62, .32); o.rotation_euler = (0, 0, math.radians(-58)); blob((x + .47, -.77, .33), (.018,) * 3, M('bgg', '#D8B06A', .25, .4, metal=.9), g, seg=12, rings=8)
    z0, z1, d = .97, 1.50, .60; V = [(-1.16, -d, z0 - .03), (1.16, -d, z0 - .03), (1.16, 0, z1), (-1.16, 0, z1), (-1.16, d, z0 - .03), (1.16, d, z0 - .03)]; mesh('dhq', V, [(0, 1, 2, 3), (3, 2, 5, 4)], R_, g, False); mesh('dht', [(q * 1.03, y, z) for q in (-1, 1) for y, z in ((-.46, .97), (.46, .97), (0, 1.43))], [(0, 1, 2), (3, 5, 4)], W_, g, False)
    for r_ in range(4): u = (r_ + .5) / 4; [tube([(-1.12 + .28 * i, -d + d * u - .004, z0 - .03 + (z1 - z0 + .03) * u + .012), (-1.12 + .28 * i + .14, -d + d * u - .034, z0 - .03 + (z1 - z0 + .03) * u - .014), (-1.12 + .28 * i + .28, -d + d * u - .004, z0 - .03 + (z1 - z0 + .03) * u + .012)], .012, M('dhl', '#F6E9D8', .9), g, res=3) for i in range(8)]
    box('dhm', (.17, .17, .42), (.62, .02, 1.60), M('dhz', '#F2B632', .8), .01, g); return g, c
def play_(): # a low table in Kavita's room, for the doll's house
    home(); box('ptb', (4.6, 1.9, .10), (0, -.75, TOP - .05), oak('oakl', '#7A5A41', '#9A7556', '#8A674B'), .03); area((-1.9, -3.4, 1.9), (0, -1.0, 0), 1.5, 80, '#FFE6C4'); area((2.4, -3.0, 1.2), (0, -1.0, 0), 1.6, 26, '#FFE9D6')
def crayon_(loc, c, yaw=0): g = empty('cry'); turn_(g, loc, yaw); o = lathe('cr1', [(0, 0), (.026, 0), (.026, .30), (.010, .355), (0, .355)], M('cr' + c, c, .6, .1), g, 20); o.rotation_euler = (0, math.radians(90), 0); o.location = (0, 0, .026); return g
def bin_(loc, k=1.): # a waste bin, open at the top
    g = empty('bin'); g.location = loc; g.scale = (k,) * 3; S1 = M('bn1', '#5C6674', .45, .4, metal=.3); lathe('bn1', [(0, 0), (.40, 0), (.43, .02), (.52, 1.02), (.55, 1.04), (.55, 1.08), (.50, 1.08), (.49, 1.02), (.40, .05), (0, .05)], S1, g, 72); [blob((x, y, z), (.17, .15, .13), M('bnp', '#EDE7DA', .95, bumps=((9, 9, 9, .8, .05),)), g, seg=16, rings=10) for x, y, z in ((-.18, .05, .50), (.15, .12, .54), (.02, -.17, .47), (.25, -.10, .45), (-.10, .24, .52))]; return g
def widething(s, name, only=None, k=1.7): # photographs a moving hand on a canvas k times as big around the same picture: it can then go in every direction and never shows a cut edge
    if s.draft or (only and name not in only and 'wide' not in only): return   # <kit>.py full 2 <shot> wide = only this one
    l = next(l for l in s.layers if l[0] == 'thing' and l[1] == name); T_ = set(); [T_.update(kids(q[2])) for q in s.layers if q[0] == 'thing']; c = cam.data; L_, F_, W_ = c.lens, c.dof.aperture_fstop, s.W; c.lens, c.dof.aperture_fstop, s.W = L_ / k, F_ / k, round(W_ * k); bpy.context.view_layer.update(); R = kids(l[2])
    s.shoot(name, R, crop=s.rect(R), hide=[o for o in T_ if o not in set(R)]); c.lens, c.dof.aperture_fstop, s.W = L_, F_, W_; b = (k - 1) / 2; q = s.m['rects'][name]; s.m['rects'][name] = [q[0] * k - b, q[1] * k - b * 9 / 16, q[2] * k - b, q[3] * k - b * 9 / 16]; s.m['wide'] = sorted(set(s.m.get('wide', [])) | {name}); s.save()
def sink_(): # a steel basin and a tap
    box('ct', (14, 1.9, .09), (0, -.65, TOP - .045), M('hst', '#E6E2D8', .5, .2), .02); lathe('bs1', [(.98, .012), (.95, .030), (.84, .012), (.70, -.02)], STEEL, None, 72).location = (0, -.92, TOP); lathe('bs2', [(.84, .013), (.60, .010), (0, .008)], M('bsn', '#AEB6BA', .22, .5, metal=.8), None, 72).location = (0, -.92, TOP); tube(sm([(0, -.10, TOP), (0, -.10, TOP + .95), (0, -.20, TOP + 1.18), (0, -.52, TOP + 1.24), (0, -.76, TOP + 1.12), (0, -.80, TOP + 1.00)], 8), .062, STEEL, None, res=8); disc(None, (0, -.10, TOP), (0, 0, 1), .14, .05, STEEL)
    w = M('wtr', '#DDF0F6', .05, 1.); b = w.node_tree.nodes['Principled BSDF'].inputs; b['Transmission Weight'].default_value = .75; b['Alpha'].default_value = .72; tube([(0, -.80, TOP + 1.0), (.004, -.81, TOP + .70), (-.004, -.82, TOP + .44)], [.044, .038, .040], w, None, res=6)
    lathe('sp1', [(0, 0), (.17, 0), (.18, .02), (.18, .46), (.14, .52), (.06, .54), (.06, .62), (0, .62)], M('sp1', '#F4EFE4', .4, .3), None, 48).location = (1.15, -.62, TOP); tube([(1.15, -.62, TOP + .60), (1.15, -.62, TOP + .72), (1.12, -.66, TOP + .75), (1.06, -.80, TOP + .73)], .030, STEEL, None, res=5); l = card('spl', .27, .175, picture('lbs', 'lbs', .5), None, .002, .01); l.location = (1.15, -.806, TOP + .26)

class live(list):   # the pieces of a person that is built again for every frame (legs, arms): always the ones that exist now, for s.seq
    def __init__(s, f): super().__init__(); s.f = f
    def __iter__(s): return iter(s.f())
