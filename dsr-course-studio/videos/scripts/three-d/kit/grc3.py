# Grocery 3, "Fresh Fruit and Vegetables": every shot. Store: supermarket   python grc3.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'fresh-display'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

ROWS = (('potato', 'onion', 'cabbage', 'potato', 'onion', 'cabbage'), ('tomato', 'carrot', 'capsicum', 'tomato', 'lemon', 'carrot'), ('orange', 'lemon', None, None, None, 'capsicum'))
def green3(tr=3.0): # two versions of three crates: with the wrong neighbours, and without
    produce(kinds=ROWS); near, far = set(), set()
    for S__, K in ((near, ('banana', 'spinold', 'apple')), (far, ('carrot', 'spinach', 'capsicum'))): o0 = set(col.objects); [crate(-3.15 + 1.02 * (i + .5), 3.0 - .46, FLOOR + 2.80, n, .99, .68, 24, seed=i + 40) for i, n in zip((2, 3, 4), K)]; S__.update(set(col.objects) - o0)
    return near, far
def veg3(): # who spoils the spinach?
    s = S_(); near, far = green3(); light2(); a = person('simran', (-1.95, 0, 0), 26, full=True, arms=('down', 'down')); b = person('vikram', (1.95, 0, 0), -26, full=True, arms=('explain', 'down')); a['look'] = .3; b['look'] = -.3; cam2(); AL = [o for o in s.all()]; s.gone = far; s.background(1920); s.state('far', AL, lambda: setattr(s, 'gone', set(near))); s.person(a, True, ('worry', 'sad', 'calm', 'smile')); s.person(b, True, ('calm', 'warm', 'smile')); s.run(ONLY)
def spi3(): # the neighbours
    s = S_(); box('w', (30, .2, 16), (0, 3.2, 1.5), M('smg', '#BFD3B4', .9), 0); box('pr', (4.4, 1.2, .5), (0, -.2, -.65), M('prb', '#5B4636', .6), .02); G_ = {}
    for key, K in (('eve', ('banana', 'spinach', 'apple')), ('old', ('banana', 'spinold', 'apple')), ('far', ('carrot', 'spinach', 'capsicum'))): o0 = set(col.objects); [crate(-1.02 + 1.02 * i, -.3, -.38, n, .99, .72, 26, seed=i + 3) for i, n in enumerate(K)]; G_[key] = set(col.objects) - o0
    area((-1.8, -3.0, 2.2), (0, -.3, -.2), 1.2, 95, '#FFF6E0'); studio((0, -.5, .3), .55); world(.40); look((0, -4.6, 1.15), (0, -.30, -.16), 50, (0, -.5, 0), 2.6); AL = [o for o in s.all()]; s.gone = G_['old'] | G_['far']; s.background(1920); s.state('old', AL, lambda: setattr(s, 'gone', G_['eve'] | G_['far'])); s.state('far', AL, lambda: setattr(s, 'gone', G_['eve'] | G_['old'])); s.run(ONLY)
def tom3(): # one bad tomato
    s = S_(); box('w', (30, .2, 16), (0, 3.2, 1.5), M('smg', '#BFD3B4', .9), 0); box('pr', (4.4, 1.2, .5), (0, -.2, -.65), M('prb', '#5B4636', .6), .02); crate(0, -.3, -.38, 'tomato', 1.7, .86, 28, seed=5, k=1.25); [crate(x, -.3, -.38, n, 1.2, .86, 28, seed=6) for x, n in ((-1.52, 'capsicum'), (1.52, 'lemon'))]; o0 = set(col.objects); q = empty('bad'); q.location = (.0, -.70, .045); blob((0, 0, 0), (.150, .140, .108), M('btm', '#7A3320', .8, 0), q); [blob((x, -.108, z), (r_, .035, r_ * .8), M('btm2', '#8E9079', .98), q) for x, z, r_ in ((.03, .02, .052), (-.04, -.02, .034), (.07, -.03, .026))]; [tube([(0, 0, .098), (.05 * math.cos(a), .05 * math.sin(a), .106)], .008, M('btm3', '#6B6A2E', .8), q, res=3) for a in np.arange(0, 6.2, 1.26)]; X = set(col.objects) - o0
    area((-1.8, -3.0, 2.2), (0, -.3, -.2), 1.2, 95, '#FFF6E0'); studio((0, -.5, .3), .55); world(.40); look((0, -4.4, 1.15), (0, -.35, -.10), 55, (0, -.6, 0), 2.6); AL = [o for o in s.all()]; s.background(1920); s.state('ok', AL, lambda: setattr(s, 'gone', X)); s.run(ONLY)
{f.__name__: f for f in (veg3, spi3, tom3)}[ID]()
