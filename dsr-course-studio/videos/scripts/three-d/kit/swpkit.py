# Loaded after people.py, sets.py and camera.py by every kit file from lesson 8 of "Selling Without Pressure" on, and by the course "Electronics: Explain It Simply".
# What every lesson needs again: drafts, tables, papers, hands with a phone, two people at a counter, faces, and the guests who are not in people.py.
def draftstate(s, only=None, run=Shot.run): # ST=<state> with a draft: that state; without it: the set as the background shows it
    if s.draft:
        st = os.environ.get('ST'); [l[3]() for l in s.layers if l[0] == 'state' and l[1] == st]; [l[4](float(st.split('@')[1])) for l in s.layers if l[0] == 'seq' and st and '@' in st and l[1] == st.split('@')[0]]; s.id += '-' + st if st else ''
        for o in s.gone: o.hide_render = True
        T_ = [kids(l[2]) for l in s.layers if l[0] == 'thing']; st and st != 'hand' and [setattr(o, 'hide_render', True) for q in T_ for o in q]
    run(s, only)
Shot.run = draftstate
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
K_ = lambda *q: set(sum([kids(o) for o in q], []))   # everything that belongs to these things
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def showing(s, objs, **sets): [s.state(n, objs or s.all(), (lambda g=g: setattr(s, 'gone', g))) for n, g in sets.items()]   # name = the set of things that are NOT there
def penhand(who, at, HX=(-.66, .60, -.28), length=1.3): HN = (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22), length=length); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
def clockhands(g, HX=(-.66, .60, -.28), HN=(.10, -.12, .95), bend=(0, 0, .22), at=.10): # the watch on a writing hand is seen from close by: ten past ten
    A = -np.array(unit(np.array(unit(HX)) + np.array(bend))); o = np.array(unit(np.array(HN) - A * (np.array(HN) @ A))); v = np.cross(o, A); c = A * at + o * .113
    for deg, l, r in ((-55, .028, .0042), (62, .040, .0032)): d = A * math.cos(math.radians(deg)) + v * math.sin(math.radians(deg)); tube([tuple(c - d * .006), tuple(c + d * l)], [r, r], INK, g)
    return g
def stand(name, file, w, h, loc, tilt=-10, yaw=0, rough=.6): g = empty(name); turn_(g, loc, yaw); c = card(name, w, h, picture(name, file, rough), g, .010, .012); c.rotation_euler = (math.radians(tilt), 0, 0); c.location = (0, 0, h / 2 * math.cos(math.radians(tilt))); return c
def monitor(name, file, w, h, loc, tilt=-9, yaw=0): # a big screen on the counter; swap its picture by the material <name>
    g = empty(name + 'g'); turn_(g, loc, yaw); p = empty(name + 'p', g, (0, 0, h / 2 + .10)); p.rotation_euler = (math.radians(tilt), 0, 0); box('mnb', (w + .08, .06, h + .08), (0, .035, 0), BLACK, .02, p, 5); c = card(name, w, h, screen(name, file, .72), p, .006, .014); box('mnf', (w * .34, .30, .03), (0, .10, .015), DARK, .008, g); box('mns', (.16, .06, .26), (0, .10, .12), DARK, .01, g); return c
def counter_(k=.85): back(poster=None); counter(); desk((0, -1.1, -.1), k)
def sm(P, n=6): # a smooth line through the points of a profile
    Q = []
    for i in range(len(P) - 1):
        a, b, c, d = [np.array(P[max(0, min(len(P) - 1, j))], float) for j in (i - 1, i, i + 1, i + 2)]
        for q in range(n): u = q / n; Q.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    return Q + [tuple(P[-1])]
def spark(parent, loc, r, turn=0): # a glint: a thin four-pointed star
    m = M('spk7', '#FFFFFF', .5); glow(m, 9); V = []; k = 8
    for i in range(k): a = math.pi * 2 * i / k + math.radians(turn); q = r * (1 if i % 4 == 0 else .62) if i % 2 == 0 else r * .075; V.append((q * math.sin(a), 0, q * math.cos(a)))
    o = mesh('spk', V + [(0, -.004, 0)], [(i, (i + 1) % k, k) for i in range(k)], m, parent, False); o.location = loc; return o
# ---- a phone in a hand
SPK = ((.33, -.60, .30), (-.92, -.12, .20), (.10, -.97, .12), 'grip')   # held in front of the chest: we see its back
EAR = ((.60, -.34, .985), (-.10, -.14, .985), (.93, -.34, .05), 'grip')   # at the ear
def holdphone(p, P, file, at=(.175, .045, -.085)): wr, x, n = [np.array(q, float) * (-1, 1, 1) for q in P[:3]]; g, c = phone(file); inhand(g, wr, x, n, -1, at, p['R']); return g
def phonehand(who, file, k=1.28, at=(.19, -1.2, .02)): h = handrig(who, 'grip', (-1, .08, .12), (0, 1, .05), -1, bend=(.30, .1, .8)); h.location = at; h.scale = (k,) * 3; ph, c = phone(file, h); ph.location = (-.175, -.085, .045); return h, c   # we see its screen
def phoneshot(who, files, first, bg, k=1.28): # a phone in somebody's hand, close: files = state name -> picture
    s = S_(); bg(); area((-1.4, -2.6, 1.6), (0, -1.1, .1), 1.2, 40, '#FFE9CC'); area((1.8, -2.2, .9), (0, -1.1, .1), 1.4, 20, '#CFE0FF'); world(.26); look((.0, -3.4, .20), (.03, -1.1, .08), 66, (0, -1.2, .1), .7); h, c = phonehand(who, first, k); s.background(1920); states(s, [c], 'phs', **files); s.run(ONLY)
# ---- people
def skinof(a, names=('body',)): # the surface of somebody's clothes
    out = []
    for n in names: b = next((o for o in a['R'].children if o.name.startswith(n)), None); b and out.append(Skin([tuple(v.co) for v in b.data.vertices], [tuple(f.vertices) for f in b.data.polygons]))
    return out
def namebadge(a, file='snb', x=.250, z=.590): B = skinof(a)[0]; y = min(B.at(x + dx, z + dz, .030)[0][1] for dx in (-.14, 0, .14) for dz in (-.04, .04)); plate(a['R'], .150, .045, z, y, picture(file, file, .4, .2), r=.010, th=.034, uv=True, x0=x)
def headtop(a): return [c for c in a['H'].children if c.type == 'EMPTY'][0]
def cap_(G, c='#22304A', band='#10131A', visor='#0D0E11', badge=None): # a cap with a visor, in the axes of a head
    m = M('capm' + c, c, .75, sheen=.35, bumps=CLOTH); o = lathe('cap', [(.535, 1.915), (.550, 1.925), (.550, 2.06), (.655, 2.19), (.660, 2.225), (.60, 2.275), (.38, 2.36), (0, 2.39)], m, G, 72); o.scale = (1, .96, 1); b = lathe('capb', [(.552, 1.918), (.560, 1.925), (.560, 2.045), (.552, 2.052)], M('capb' + band, band, .4, .3), G, 72); b.scale = (1, .96, 1); disc(G, (0, -.598, 2.135), (0, -1, .25), .066, .02, badge or GOLD); V = []; n = 24
    for r, z in ((.52, 1.945), (.64, 1.915), (.755, 1.865)):
        for i in range(n + 1): t = math.radians(-62 + 124 * i / n); q = .52 + (r - .52) * math.cos(t * 1.42) ** .7 if abs(t * 1.42) < math.pi / 2 else .52; V.append((q * math.sin(t), -q * .96 * math.cos(t), 1.945 - (1.945 - z) * (q - .52) / max(1e-6, r - .52) if r > .52 else z))
    o = mesh('visor', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(2) for i in range(n)], M('visor' + visor, visor, .3, .5), G); o.modifiers.new('so', 'SOLIDIFY').thickness = .022
def capon(a, *q, **k): cap_(headtop(a), *q, **k); return a
def caphung(loc, k=1., yaw=0, tilt=0, *q, **kk): g = empty('chg'); turn_(g, loc, yaw, tilt); i = empty('chi', g, (0, 0, -1.9 * k)); i.scale = (k,) * 3; cap_(i, *q, **kk); return g   # the same cap on a hook
LOOK['sunita'] = {**LOOK['maa'], 'skin': 2, 'haircolor': '#5E5852', 'glasses': 1, 'top': '#6E4560', 'trim': '#D9B27A', 'print_': '#C9A0B4', 'dupatta': '#E8D8DC', 'leg': '#EDE4DA', 'bangles': ['#D9A441', '#6E2F4A', '#D9A441']}   # Sunita ji, a grandmother
LOOK['mohan'] = dict(f=0, skin=0, hair='short', haircolor='#77757A', stache=1, fit='shirt', top='#4A6288', trim='#3C5174', leg='#1F2A3D', shoe='#15171C', tie='#1B2436', watch=1)
LOOK['snehan'] = {**LOOK['sneha'], 'top': '#5F9AA0', 'trim': '#4D858B', 'leg': '#4D858B', 'shoe': '#EDEBE4', 'loose': 1}   # Sneha is a hospital nurse
def guard(loc, yaw, **k): a = capon(person('mohan', loc, yaw, **k)); plate(a['R'], .175, .05, .40, -.305, picture('secb', 'secb', .35, .3), r=.012, th=.06, uv=True, x0=.315); return a   # Mohan ji
def sneha(loc, yaw, **k): a = person('snehan', loc, yaw, **k); namebadge(a); return a
LOOK['pihu'] = dict(f=1, child=1, skin=2, hair='sleek', fit='kurti', top='#C8963A', trim='#B0364F', print_='#F3DFA6', leg='#B0364F', shoe='#6E4A3A', ears=1, bindi=1, bangles=['#D9A441', '#B0364F', '#D9A441'])   # Kavita's daughter, about 7, in her dance dress
def child(loc, yaw, k=.56, h=1.5, **q): # a small girl: the same body, smaller, with a bigger head; her feet stand on the floor
    a = person('pihu', (loc[0], loc[1], FLOOR + loc[2] - FLOOR * k), yaw, k, full=True, **q); a['H'].scale = (h,) * 3; G = [c for c in a['H'].children if c.type == 'EMPTY'][0]; hm = M('hf' + HAIRC, HAIRC, .42); rb = M('ribn', '#C23350', .6, sheen=.4)
    for s in (-1, 1): blob((s * .47, .10, 2.13), (.185, .175, .185), hm, G); tube([(s * .385 + .10 * math.cos(q) * .75, .08 + .115 * math.sin(q), 2.035 - s * .10 * math.cos(q) * .66 * s * s) for q in [2 * math.pi * i / 16 for i in range(16)]], .030, rb, G, True); [blob((s * .44 + d * .085, -.085, 2.03 + .02 * abs(d)), (.075, .030, .050), rb, G, rot=(0, math.radians(d * -18), 0)) for d in (-1, 1)]
    return a
BUILD = {'mohan': guard, 'snehan': sneha, 'pihu': child}   # people who need more than person(): name -> function
def folk(who, loc, yaw, **k): return BUILD[who](loc, yaw, **k) if who in BUILD else person(who, loc, yaw, **k)
def side_(x=0., w=1.45): # the counter between two people, seen from the side
    storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (w, 5., .09), (x, 1.2, TOP - .045), OAK, .015); box('cf', (w - .13, 4.9, 2.0), (x, 1.2, TOP - 1.09), INK, .02); box('cl', (w - .12, 4.91, .05), (x, 1.2, TOP - .30), LIME, 0); area((0, -4.4, 1.6), (0, -.8, -.3), 1.2, 26, '#FFF3E0')
def two_(l, r, ml, mr, put=None, al=('down', 'down'), ar=('clasp', 'clasp'), speak=(True, True), place=side_, extra=None, hold=None, tgt=.84, dx=1.52, yaw=(38, -36), zl=0., zr=-.02, lens=62): # two people, half turned to each other; put() lays the goods on the counter
    s = S_(); place(); q = put() if put else None; a = folk(l, (-dx, .1, zl), yaw[0], arms=al, full=True); b = folk(r, (dx, .1, zr), yaw[1], arms=ar, full=True); hold and hold(a, b); a['look'] = .3; b['look'] = -.3; look((0, -10.2, 1.35), (.0, 0, tgt), lens, (0, -.4, 1.2), 1.3); s.background(1280); s.person(a, speak[0], ml); s.person(b, speak[1], mr); extra and extra(s, a, b, q); s.run(ONLY)
def close_(who, moods, place=None, arms=('down', 'down'), z=1.38, lens=100, hold=None, speak=True, x=.10, yaw=-11, width=1280, extra=None): # one face, on the customer's side
    s = S_(); (place or (lambda: (storefloor(-3), world(.34))))(); studio((0, 0, 1.4)); a = folk(who, (x, 0, 0), yaw, arms=arms); hold and hold(a); look((0, -8.6, 1.42), (x * .7, 0, z), lens, (.1, -.45, 1.5), 1.1); s.background(width); s.person(a, speak, moods); extra and extra(s, a); s.run(ONLY)
def staff_(who, moods, z=1.44, poster=-1.05, arms=('down', 'down'), lens=100, hold=None, speak=True): # one face, behind the counter (Rohit and Nikhil: z=1.44, Ritu with her bun: z=1.50)
    s = S_(); back(poster=poster); studio((0, 0, 1.4)); a = folk(who, (.14, 0, 0), -9, arms=arms); hold and hold(a); look((0, -8.6, 1.45), (.10, 0, z), lens, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, speak, moods); s.run(ONLY)
# ---- outside
def tree(x, y, z, k=1., seed=0): # a round tree
    tube([(x, y, FLOOR), (x + .05 * k, y, z - .6 * k)], [.13 * k, .09 * k], M('trk', '#7A5236', .9), None, res=4); [blob((x + a * k, y + b * k, z + c * k), (r * k,) * 3, M('tre%d' % (i % 3), ('#5E8F55', '#7BAA62', '#4F7F52')[i % 3], .95, sheen=.3, bumps=((9, 9, 9, .55, .10),)), None, seg=28, rings=16) for i, (a, b, c, r) in enumerate([(0, 0, 0, .92), (-.62, -.1, -.25, .62), (.64, -.05, -.18, .66), (.1, -.2, .60, .62), (-.30, .2, .35, .60)])]
def bush(x, y, k=1., i=0): blob((x, y, FLOOR + .5 * k), (1.1 * k, .7 * k, .78 * k), M('tre%d' % (i % 3), ('#5E8F55', '#7BAA62', '#4F7F52')[i % 3], .95, sheen=.3, bumps=((9, 9, 9, .55, .10),)), None, seg=28, rings=16)
def sky(c='#F7D9B4', k=.85, y=22): S0 = M('sky' + c, c, 1.); glow(S0, k); box('sky', (60, .1, 40), (0, y, 6), S0, 0)
def ground(c='#8FAE6C', y=24): mesh('gr', [(-40, -14, FLOOR), (40, -14, FLOOR), (40, y, FLOOR), (-40, y, FLOOR)], [(0, 1, 2, 3)], M('grs' + c, c, .95, sheen=.3, bumps=((14, 14, 14, .5, .05),)), None, False)
def sunlight(c=(0, 0, 1.2), k=1.): area((c[0] - 3.4, c[1] - 3.4, c[2] + 1.9), c, 2.0, 285 * k, '#FFDDAE'); area((c[0] + 3.6, c[1] - 3.6, c[2] + .6), c, 2.8, 88 * k, '#DDE9FF'); area((c[0] - 2.2, c[1] + 3.0, c[2] + 2.0), c, 1.4, 170 * k, '#FFD79C'); area((c[0] + 3.0, c[1] + 2.4, c[2] + 1.6), c, 1.4, 60 * k, '#FFE9C8'); world(.46, '#EFE3D4')
def cycle(loc, yaw=0, k=1., c='#1E2026'): # a bicycle; its front wheel towards +x
    g = empty('cyc'); turn_(g, loc, yaw); g.scale = (k,) * 3; F = M('cyf' + c, c, .28, .6); R = .66; T = lambda p, r, m=F: tube(p, r, m, g, res=6)
    for x in (-1.05, 1.05): C = lambda r: [(x + r * math.cos(a), 0, R + r * math.sin(a)) for a in [2 * math.pi * i / 36 for i in range(36)]]; tube(C(R - .05), .050, BLACK, g, True); tube(C(R - .125), .020, STEEL, g, True); [tube([(x, 0, R), (x + (R - .13) * math.cos(a), 0, R + (R - .13) * math.sin(a))], .005, STEEL, g, res=2) for a in [2 * math.pi * i / 16 for i in range(16)]]; blob((x, 0, R), (.06, .07, .06), STEEL, g, seg=20, rings=10); tube([(x + .69 * math.cos(math.radians(a)), 0, R + .69 * math.sin(math.radians(a))) for a in range(20, 161, 10)], .030, F, g)
    B, S1, H1, H0 = (-.10, 0, .60), (-.40, 0, 1.36), (.68, 0, 1.56), (.76, 0, 1.24); T([B, S1], .042); T([(-.36, 0, 1.24), H1], .040); T([B, H0], .046); T([H1, H0], .050); [T([B, (-1.05, s * .07, R)], .024) for s in (-1, 1)]; [T([(-.37, 0, 1.28), (-1.05, s * .07, R)], .022) for s in (-1, 1)]; [T([H0, (.86, s * .075, .95), (1.05, s * .075, R)], .026) for s in (-1, 1)]
    T([S1, (-.43, 0, 1.50)], .026, STEEL); blob((-.45, 0, 1.545), (.23, .115, .060), BLACK, g); T([H1, (.655, 0, 1.76)], .026, STEEL); tube([(.50, -.42, 1.86), (.63, -.26, 1.88), (.655, 0, 1.80), (.63, .26, 1.88), (.50, .42, 1.86)], .026, STEEL, g, res=6); [tube([(.52, s * .40, 1.862), (.40, s * .46, 1.850)], .042, BLACK, g) for s in (-1, 1)]; blob((.63, -.17, 1.945), (.068, .068, .052), STEEL, g); disc(g, (-.10, -.07, .60), (0, -1, 0), .17, .02, STEEL); return g
def trolley(loc, yaw=0, k=1., fill=()): # a supermarket trolley, its handle towards -x. fill = kinds of ggoods() in the basket
    g = empty('trl'); turn_(g, loc, yaw); g.scale = (k,) * 3; W_ = M('trw', '#C9CED4', .28, .6, metal=.8); H = M('trh', '#2F6F5E', .4, .3); L = lambda a, b, u: tuple(np.array(a) * (1 - u) + np.array(b) * u); T = lambda p, r, m=W_: tube(p, r, m, g, res=4)
    top = [(-1.15, -.68, 2.45), (1.22, -.56, 2.14), (1.22, .56, 2.14), (-1.15, .68, 2.45)]; bot = [(-1.00, -.56, 1.40), (1.00, -.47, 1.48), (1.00, .47, 1.48), (-1.00, .56, 1.40)]
    for a in range(4):
        b = (a + 1) % 4; n = 13 if a % 2 == 0 else 8; [T([L(top[a], top[b], i / n), L(bot[a], bot[b], i / n)], .013) for i in range(n + 1)]; [T([L(top[a], bot[a], v), L(top[b], bot[b], v)], .024 if v in (0, 1) else .013) for v in (0, .25, .5, .75, 1)]
    [T([L(bot[0], bot[1], i / 8), L(bot[3], bot[2], i / 8)], .013) for i in range(9)]; [T([(-1.0, s * .56, 1.40), (-1.15, s * .66, 2.45), (-1.42, s * .66, 2.66)], .034) for s in (-1, 1)]; T([(-1.42, -.70, 2.66), (-1.42, .70, 2.66)], .062, H)
    [T([(-1.0, s * .56, 1.40), (-.70, s * .58, .62), (-1.05, s * .60, .36), (1.12, s * .44, .36)], .034) for s in (-1, 1)]; T([(1.12, -.44, .36), (1.12, .44, .36)], .034); T([(-1.05, -.60, .36), (-1.05, .60, .36)], .034)
    for x, y in ((-1.02, -.60), (-1.02, .60), (1.06, -.44), (1.06, .44)): o = lathe('trr', [(0, -.05), (.145, -.05), (.155, 0), (.145, .05), (0, .05)], BLACK, g, 28); o.rotation_euler = (math.radians(90), 0, 0); o.location = (x, y, .155)
    for i, n in enumerate(fill): o = ggoods((-.62 + .62 * (i % 3), -.20 + .42 * (i // 3), 1.50), n, 1.25, 14 * (-1) ** i); o.parent = g
    return g
def plate_(a, file, x=.250, z=.590): namebadge(a, file, x, z); return a   # a small name plate on somebody's shirt
# ---- figures without a face
def muffler(a, c='#D9A441'): # a warm muffler around somebody's neck, one end in front
    m = M('muf' + c, c, .95, sheen=.5, bumps=CLOTH); S = skinof(a, ('body', 'jacket')); [tube([(r * math.cos(t), .03 + r * .92 * math.sin(t), z + .035 * math.sin(t)) for t in [2 * math.pi * i / 28 for i in range(28)]], th, m, a['R'], True) for r, z, th in ((.375, .875, .120), (.315, 1.000, .100))]; P = []
    for i in range(12): u = i / 11; x = .20 + .06 * u; z = .84 - 1.10 * u; P.append((x, min(q.at(x, z, .045)[0][1] for q in S) - .10 * (1 - u) ** 2, z))
    ribbon(P, .250, m, a['R'], .055); return a
def faceless(a, neck=True): # a mannequin: a smooth head without a face; neck=False: only a bust
    for o in [q for q in kids(a['H']) if q.type != 'EMPTY']: bpy.data.objects.remove(o, do_unlink=True)
    G = empty('mqh', a['H'], (0, 0, 0)); m = M('mqs', SKINS[3], .35, .25); neck and lathe('mqe', sm([(0, .02), (.17, .04), (.30, .13), (.42, .34), (.455, .56), (.42, .80), (.30, .98), (.15, 1.06), (0, 1.075)], 8), m, G, 64); neck or lathe('mqn', sm([(.02, -.06), (.165, -.05), (.165, .05), (.10, .085), (0, .09)], 5), OAK, G, 40); return a
def foldwear(loc, kind, c, k=1., yaw=0, tilt=-24): # folded clothes on a stand, turned to us: 'shirt', 'sweater', 'coat', 'muffler'. About .95 wide
    g = empty('fw'); turn_(g, loc, yaw); p = empty('fwp', g); p.rotation_euler = (math.radians(tilt), 0, 0); g.scale = (k,) * 3; C = M('fw' + c, c, .92, sheen=.45, bumps=CLOTH); D = tuple(q * .72 for q in lin(c)[:3]); S = M('fwd' + c, '#%02X%02X%02X' % tuple(int(int(c[i:i + 2], 16) * .82) for i in (1, 3, 5)), .92, sheen=.4); B = M('fwb', '#F6F1E6', .4, .3)
    if kind == 'muffler': [box('m%d' % i, (.92 - .03 * i, .16, .20), (0, 0, .11 + .205 * i), C, .085, p, 6) for i in range(3)]; [box('mf', (.028, .03, .16), (-.40 + .066 * i, -.10, .02), S, .008, p) for i in range(13)]; return g
    box('fw1', (.95, .15, 1.10), (0, 0, .55), C, .065, p, 6); q = lambda n, P, y, m=C, th=.022: setattr(mesh(n, [(x, y, z) for x, z in P], [tuple(range(len(P)))], m, p, False).modifiers.new('s', 'SOLIDIFY'), 'thickness', th)
    if kind == 'shirt': box('fw2', (.115, .02, .92), (0, -.080, .46), S, .006, p); [disc(p, (0, -.094, .16 + .20 * i), (0, -1, 0), .020, .012, B, 20) for i in range(4)]; [q('fwc', [(0, .93), (s * .30, .80), (s * .34, 1.06), (s * .16, 1.13), (0, 1.06)][::s], -.098, S, .034) for s in (-1, 1)]; box('fwp2', (.24, .02, .24), (.26, -.080, .52), S, .012, p)
    if kind == 'sweater': tube([(.20 * math.cos(a), -.085, 1.07 + .16 * math.sin(a)) for a in [math.pi + math.pi * i / 16 for i in range(17)]], .030, S, p); [box('fws', (.95, .012, .018), (0, -.078, .12 + .055 * i), S, .003, p) for i in range(3)]
    if kind == 'coat': [q('fwl', [(s * .02, .40), (s * .30, .78), (s * .24, .90), (s * .36, .98), (s * .22, 1.12), (0, 1.02)][::s], -.095, S, .030) for s in (-1, 1)]; box('fw2', (.02, .02, .42), (0, -.080, .21), S, .004, p); [disc(p, (s * .11, -.090, .14 + .17 * i), (0, -1, 0), .034, .018, GOLD, 24) for s in (-1, 1) for i in range(2)]
    return g
def still_(s, *people): return [o for o in s.all() if o not in set(sum([kids(p['R']) for p in people], []))]   # everything but the people: their mouths are made anew while they talk, so they cannot be in a state's list
# ---- the mall gate, homes, accessories (lesson 11)
def gate_(ev=False, y=2.6): # the glass doors of the mall
    k = .55 if ev else 1.; st = M('gst', '#A79C8B' if not ev else '#5E6072', .8, bumps=((7, 7, 7, .10, .02),)); [box('gw', (6, .4, 9), (s * 5.35, y, 1.5), st, .02) for s in (-1, 1)]; box('gt', (4.8, .4, 3), (0, y, 4.55), st, .02); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 12, FLOOR), (-15, 12, FLOOR)], [(0, 1, 2, 3)], M('gfl', '#B9AF9F', .35, .15), None, False); box('gbk', (12, .1, 9), (0, y + 5, 1.5), M('gbk', '#E9D3A8', .9)); glow(MATS['gbk'], .55 if ev else .32)
    fr = M('gfr', '#23262E', .35, .4); [box('gd', (.09, .10, 5.5), (x, y - .02, .30), fr, .015) for x in (-2.33, -.06, .06, 2.33)]; [box('gd', (4.75, .10, .10), (0, y - .02, z), fr, .015) for z in (3.0, -2.38)]; [box('gh', (.05, .10, 1.1), (x, y - .14, .45), STEEL, .02) for x in (-.26, .26)]; [box('gsh', (1.5, .5, .06), (x, y + 3.6, z), OAK) for x in (-1.35, 1.35) for z in (-.3, .7, 1.7)]; [egoods((x + .74 * i - .37, y + 3.55, z + .03), i + 2 * j + (3 if x > 0 else 0), .86) for x in (-1.35, 1.35) for j, z in enumerate((-.3, .7, 1.7)) for i in range(2)] if GOODS == 'electronics' else [stock(x + .22 * i - .5, y + 3.55, z + .03, i % 4, .42) for x in (-1.35, 1.35) for z in (-.3, .7, 1.7) for i in range(5)]
def carholder(loc, k=1., yaw=0, file=None, parent=None): # a phone holder for a car: suction foot, arm, clamp; with a phone in it if file is given
    g = empty('chd', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; D = M('chd', '#23262D', .45, .3); lathe('ch1', [(0, 0), (.17, 0), (.175, .02), (.13, .055), (.07, .075), (.055, .12), (0, .12)], D, g, 48); tube([(0, 0, .10), (0, .02, .26), (0, .05, .40), (0, .05, .52)], .032, D, g, res=8); blob((0, .03, .53), (.055, .055, .055), LIME, g); box('ch2', (.17, .05, .30), (0, -.01, .60), D, .02, g); [box('ch3', (.035, .11, .22), (s_ * (.150 if file else .115), -.06, .60), D, .012, g) for s_ in (-1, 1)]; [box('ch4', (.30 if file else .23, .03, .05), (0, -.012, z), D, .01, g) for z in (.52, .68)]; box('ch5', (.12, .10, .03), (0, -.055, .355 if file else .44), D, .01, g)
    if file: ph, c = phone(file, g); ph.location = (0, -.062, .64); return g, c
    return g, None
def charger(loc, k=1., yaw=0, c='#F4F1EA', w=.20, h=.24, port=True): # a wall charger lying on its back edge: two round pins to the left, the port to us
    g = empty('chg'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('chg' + c, c, .35, .3); box('cg1', (w, .15, h), (0, 0, h / 2), m, .03, g, 5); [tube([(-w / 2, 0, h / 2 + s_ * .045), (-w / 2 - .09, 0, h / 2 + s_ * .045)], .014, STEEL, g, res=8) for s_ in (-1, 1)]; port and box('cg2', (.075, .012, .026), (0, -.076, h * .5), DARK, .010, g); return g
def cable(P, r=.013, c='#F4F1EA'): tube(P, r, M('cbl' + c, c, .5), None, res=8)
def phonebox(loc, k=1., yaw=0, file='pb11'): g = empty('pbx'); turn_(g, loc, yaw); g.scale = (k,) * 3; box('pb1', (.40, .17, .70), (0, 0, .35), M('pbx', '#F5F1E8', .5, .2), .012, g); c = card('pb2', .39, .69, picture('pb11', file, .45, .2), g, .002, .010); c.location = (0, -.086, .35); return g
def openbox(loc, k=1., yaw=0): # an opened phone box seen from above: a place for the phone, the cable, and an empty place
    g = empty('obx'); turn_(g, loc, yaw); g.scale = (k,) * 3; W_ = M('obw', '#F5F1E8', .55, .2); D = M('obd', '#D8D1C2', .8); box('ob1', (.96, .74, .10), (0, 0, .05), W_, .015, g); [box('ob2', q, r, W_, .008, g) for q, r in (((.96, .035, .20), (0, .355, .10)), ((.96, .035, .20), (0, -.355, .10)), ((.035, .676, .199), (-.4625, 0, .0995)), ((.035, .676, .199), (.4625, 0, .0995)))]
    box('ob3', (.36, .60, .012), (-.24, 0, .106), D, .03, g); box('ob4', (.40, .27, .012), (.21, .165, .106), D, .03, g); box('ob5', (.30, .27, .012), (.21, -.155, .106), D, .03, g); q_ = card('obq', .24, .22, picture('obq', 'obq', .8), g, .002, .02); q_.rotation_euler = (math.radians(-90), 0, 0); q_.location = (.21, -.155, .114); C = M('cblw', '#FBFAF5', .5); [tube([(.21 + (.135 + .016 * j) * math.cos(a), .165 + (.075 + .012 * j) * math.sin(a), .128 + .018 * j) for a in [2 * math.pi * i / 28 for i in range(28)]], .014, C, g, True) for j in (0, 1, 0.5)]; box('ob6', (.085, .034, .030), (.36, .10, .150), C, .008, g); return g

