# Difficult Customers and Returns 1, "What Do They Really Want?": every shot. Store: store   python dcb1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'real-want'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 8, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
LOOK['nehasup'] = {**LOOK['neha'], 'badge': 'NehaSup'}; NK = 'nikhilstaff' # Neha with her new badge
EAR = ((.60, -.30, 1.02), (-.10, .05, 1), (1, -.45, 0), 'hold')

LOOK['simran'] = {**{k: v for k, v in LOOK['ritu'].items() if k != 'watch'}, 'hair': 'braid', 'skin': 2, 'badge': 'Simran', 'bangles': ['#C9785B']}
LOOK['kiran'] = {**{k: v for k, v in LOOK['sneha'].items() if k != 'bangles'}, 'fit': 'polo', 'top': '#4B5D7C', 'trim': '#5F7396', 'leg': '#1C1E24', 'skin': 1, 'badge': 'Kiran', 'watch': 1}
LOOK['sunita'] = {**LOOK['maa'], 'haircolor': '#5B544E', 'glasses': 1, 'top': '#2F4A6B', 'trim': '#D9B25F', 'print_': '#B9CBE2', 'dupatta': '#E9E1D2', 'badge': 'Sunita'}
LOOK['stranger'] = {**{k: v for k, v in LOOK['arjun'].items() if k not in ('zip', 'inner')}, 'fit': 'tee', 'top': '#3A3040', 'trim': '#2A2230', 'skin': 1} # a back, never a face
def demo(x0=-.95, x1=.95): box('dmt', (x1 - x0, .95, .09), ((x0 + x1) / 2, -1.05, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02); box('dmb', (x1 - x0 - .16, .80, 1.9), ((x0 + x1) / 2, -1.05, TOP - 1.04), INK, .02)
def phand(who, file, at=(.19, -1.2, .02), k=1.28): h = handrig(who, 'grip', (-1, .08, .12), (0, 1, .05), -1, bend=(.30, .1, .8)); h.location = at; h.scale = (k,) * 3; ph, c = phone(file, h); ph.location = (-.175, -.085, .045); return h

def cam2(z=1.0, d=12.0, fov=60): look((0, -d, 1.45), (0, 0, z), fov, (0, -.3, 1.3), 2.0) # two people, full height to the knee
def light2(k=1.12, w=.38): studio((0, 0, 1.0), k); world(w, '#EAF2F4')

LOOK['ramesh'] = dict(f=0, skin=1, hair='grey', haircolor='#C6C8CC', stache=1, fit='polo', top='#1C1E24', trim='#30333C', leg='#4A4D57', shoe='#15171C', badge='Ramesh', watch=1) # twenty-two years in the store
LOOK['suraj'] = dict(f=0, skin=1, hair='short', fit='polo', top='#1C1E24', trim='#30333C', leg='#2B3445', shoe='#15171C', badge='Suraj', watch=1)
LOOK['tara'] = dict(f=1, skin=0, hair='ponytail', fit='tee', top='#E08A74', trim='#CF7762', leg='#4B5D7C', shoe='#6E4A3A', ears=0) # Vikram's daughter, seven years old
LOOK['sharmaain'] = {**LOOK['maa'], 'haircolor': '#B4AFA8', 'skin': 0, 'glasses': 1, 'top': '#8E3B4A', 'trim': '#E0B565', 'print_': '#E9C9A0', 'dupatta': '#F0DDB8'}
def cam3(z=.96, d=11.6, fov=59): look((0, -d, 1.50), (0, 0, z), fov, (0, -.3, 1.3), 2.0) # two people behind a desk

LOOK['cust5'] = dict(f=0, skin=1, hair='side', fit='shirt', top='#A9C0D6', trim='#B9CCDF', leg='#3A3D45', shoe='#15171C', watch=1) # a customer with a used shirt
LOOK['beti'] = {**{k: v for k, v in LOOK['anjali'].items()}, 'top': '#5F8FA8', 'trim': '#547F96', 'hair': 'long', 'skin': 0, 'glasses': 1} # Sharma ji's daughter
def wall_(sign='h_desk', k=1.): behind(y=3.4, poster=None); framed(1.12, 1.44, (0, 3.34, 1.74), picture('poster', 'poster', .4)); gsign(sign, 0, 3.34, 2.80, 2.2); counter(-5, 5, -1.72, -.62); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 240 * k, '#FFEFD8', 2.5)
def elec_(desk=True): electro(3.4, poster=0., tvs=((2.9, 'tv_hill'), (-2.9, 'tv_city'), (5.4, 'tv_sea'), (-5.4, 'tv_sea'))); desk and counter(-5, 5, -1.72, -.62)
def solo_(): electro(3.4, poster=-1.80, tvs=((2.4, 'tv_hill'), (-4.35, 'tv_city'), (4.95, 'tv_sea'))); counter(-5, 5, -1.72, -.62)
def cloth_(): fashion(poster=None); framed(1.12, 1.44, (0, 3.34, 1.74), picture('poster', 'poster', .4)); counter(-5, 5, -1.72, -.62); gsign('h_bill', 0, 3.34, 2.80, 1.5)
def pair_(s, a, b, ma, mb, ta=True, tb=True, la=.3, lb=-.3): a['look'] = la; b['look'] = lb; s.person(a, ta, ma); s.person(b, tb, mb)
def new_(fn): o0 = set(col.objects); r = fn(); return r, set(col.objects) - o0
def show_(s, AL, groups, **st): # states: which groups are there
    for n, keep in st.items(): s.state(n, AL, (lambda keep=keep: setattr(s, 'gone', set().union(*[g for k, g in groups.items() if k not in keep]) if any(k not in keep for k in groups) else set())))
def recolor(objs, name, m): [o.data.materials.clear() or o.data.materials.append(m) for o in objs if o.name.startswith(name)]
def earphone(p, handset=False): # a phone at the ear, in the hand on the viewer's right
    h = empty('kp', p['R']); box('phb', (.10, .11, .50) if handset else (.06, .30, .60), (0, 0, 0), BLACK, .03, h, 5); handset and [box('phe', (.15, .15, .15), (-.03, 0, z), BLACK, .045, h, 5) for z in (-.23, .23)]; h.location = (.575, -.34, 1.27); h.rotation_euler = (math.radians(-14), 0, math.radians(-8)); return h
def heater(loc, yaw=0, k=1., on=True): # a room heater with two rods
    g = empty('htr'); turn_(g, loc, yaw); g.scale = (k,) * 3; w = M('htw', '#ECEAE4', .4, .2); box('hb', (1.10, .24, .74), (0, .06, .43), w, .05, g, 5); box('hi', (.94, .10, .50), (0, -.03, .43), M('hti', '#B9BDC2', .22, .2, metal=.9), .02, g); [box('hf', (.10, .40, .06), (x, .04, .03), BLACK, .015, g) for x in (-.42, .42)]
    rm = M('htrod', '#F0E6DA', .4); [tube([(-.43, -.10, z), (.43, -.10, z)], .030, rm, g, res=6) for z in (.33, .53)]; [tube([(-.45 + .15 * i, -.135, .19), (-.45 + .15 * i, -.135, .67)], .008, STEEL, g, res=4) for i in range(7)]; blob((.49, -.075, .72), (.035, .02, .035), INK, g); heat_(on); return g
def heat_(on): q = MATS['htrod'].node_tree.nodes['Principled BSDF'].inputs; q['Base Color'].default_value = lin('#FF8A3C' if on else '#E9E4DB'); q['Emission Color'].default_value = lin('#FF6A1F'); q['Emission Strength'].default_value = 7. if on else 0
def saree(loc, yaw=0, k=1., tag=True):
    g = empty('sar'); turn_(g, loc, yaw); g.scale = (k,) * 3; m, gd = cloth('#9E2438'), M('zari', '#D9A441', .32, .3, metal=.8); [box('sl', (1.06 - .015 * (i % 2), .74 - .012 * (i % 2), .072), (0, 0, .038 + .068 * i), m, .034, g, 6) for i in range(4)]; [box('sz', (.10, .745, .076), (x, 0, .038 + .068 * 3), gd, .012, g) for x in (-.40,)]; box('sz2', (1.064, .09, .078), (0, -.325, .038 + .068 * 3), gd, .014, g); [blob((-.12 + .20 * i, -.05 + .17 * (j % 2), .281), (.026, .026, .006), gd, g, seg=16, rings=8) for i in range(4) for j in range(2)]
    if tag: t = card('stg', .21, .31, picture('ptag', 'ptag', .6), g, .006, .01); t.location = (.60, -.40, .17); t.rotation_euler = (math.radians(-8), math.radians(7), 0); tube([(.45, -.36, .27), (.53, -.39, .33), (.585, -.40, .315)], .005, WHITE, g, res=4)
    return g
def samosa(loc, yaw=0, k=1.):
    g = empty('smo'); turn_(g, loc, yaw); g.scale = (k,) * 3; r = .19; P = [(r * math.cos(a), r * math.sin(a), 0) for a in (math.radians(q) for q in (90, 210, 330))] + [(0, 0, .25)]; o = mesh('sm', P, [(0, 2, 1), (0, 1, 3), (1, 2, 3), (2, 0, 3)], M('smm', '#C98B3F', .55, .15, bumps=((40, 40, 40, .25, .012),)), g); b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 5; return g
def plate_(loc, n=5, k=1.): g = empty('plt'); g.location = loc; g.scale = (k,) * 3; lathe('pl', [(0, .012), (.40, .012), (.47, .05), (.48, .05), (.42, .0), (0, .0)], WHITE, g, 56); [setattr(samosa(p, a, 1.), 'parent', g) for p, a in (((-.20, -.08, .02), 10), ((.20, -.10, .02), 50), ((.0, .20, .02), 80), ((.0, -.02, .22), 25), ((.0, -.26, .02), 130))[:n]]; return g
def shoes_(loc, c='#3C567E', k=1.): [gi('shp' + c, sneaker(c), (loc[0] + dx, loc[1] + dy, loc[2]), k, a) for dx, dy, a in ((-.10, -.14, -14), (.14, .16, -8))]
def ks1(): # a new kettle in one minute
    s = S_(); wall_(); light2(1.1, .38); a = person('sharmaji', (-1.66, 0, 0), 26, arms=('clasp', 'clasp')); b = person('kiran', (1.66, 0, 0), -26, arms=('explain', 'down')); q = kettle(); turn_(q, (-.44, -1.14, TOP), 160); q.scale = (1.15,) * 3; g, N = new_(kettle); turn_(g, (.40, -1.08, TOP), 16); g.scale = (1.15,) * 3; recolor(N, 'ktb', M('ktn', '#5FA89B', .3, .5)); cam3(); AL = s.all(); s.gone = set(N); s.background(1920); s.state('nw', AL, lambda: setattr(s, 'gone', set())); pair_(s, a, b, ('stern', 'sad', 'worry', 'calm', 'warm', 'smile'), ('calm', 'worry', 'sad', 'warm', 'smile')); s.run(ONLY)
def kk1(): # an umbrella that will not open
    s = S_(); wall_(); light2(1.1, .38); a = person('kavita', (-1.66, 0, 0), 26, arms=('clasp', 'clasp')); b = person('kiran', (1.66, 0, 0), -26, arms=('explain', 'down')); u = umbrella('#3C567E', None, False, .84); u.rotation_euler = (0, math.radians(90), math.radians(6)); u.location = (-.98, -1.34, TOP + .11); g, N = new_(lambda: umbrella('#C2503A', None, False, .84)); g.rotation_euler = (0, math.radians(90), math.radians(-4)); g.location = (.14, -1.06, TOP + .11); cam3(); AL = s.all(); s.gone = set(N); s.background(1920); s.state('nu', AL, lambda: setattr(s, 'gone', set())); pair_(s, a, b, ('stern', 'worry', 'sad', 'calm', 'smile'), ('worry', 'sad', 'calm', 'smile')); s.run(ONLY)
def km1(): # the cab is waiting
    s = S_(); wall_(); light2(1.1, .38); a = person('meera', (-1.66, 0, 0), 26, arms=('clasp', 'clasp')); b = person('kiran', (1.66, 0, 0), -26, arms=('explain', 'down')); g = printer((.02, -1.02, TOP), 0); o = slip(g); swap(MATS['slip'], 'dslip'); feed(o, 1.); N = set(kids(o)) if hasattr(o, 'children') else {o}; cam3(); AL = s.all(); s.gone = N; s.background(1920); s.state('bl', AL, lambda: setattr(s, 'gone', set())); pair_(s, a, b, ('stern', 'worry', 'calm', 'smile'), ('calm', 'worry', 'sad', 'smile'), la=-.45); s.run(ONLY)
def ne1(): # one sentence from Neha
    s = S_(); breakroom(poster=0., lock=((2.7, 5),), board=-3.1); light2(1.05, .36); a = person('nehasup', (-1.70, 0, 0), 26, full=True, arms=('down', 'explain')); b = person('kiran', (1.70, 0, 0), -26, full=True, arms=('clasp', 'clasp')); cam2(); s.background(1920); pair_(s, a, b, ('calm', 'warm', 'smile'), ('worry', 'sad', 'calm', 'smile')); s.run(ONLY)
def tea1(): # tea with his daughter, every evening
    s = S_(); homeroom(2.7, night=True); table(-1.10, 1.1, 6.); light2(1.0, .34); a = person('sharmaji', (-1.02, .10, 0), 24, arms=('counter', 'down')); tablet((1.10, -1.08, TOP), 'beti1', -24, -12, 1.5); q = kettle(); turn_(q, (.10, -.98, TOP), 200); q.scale = (1.2,) * 3; cup((-.42, -1.32, TOP), '#F1EDE2', 1.6); look((0, -10.2, 1.55), (.05, 0, .88), 57, (0, -.4, 1.3), 1.9); a['look'] = .35; s.background(1920); s.person(a, False, ('smile', 'warm')); s.run(ONLY)
{f.__name__: f for f in (ks1, kk1, km1, ne1, tea1)}[ID]()
