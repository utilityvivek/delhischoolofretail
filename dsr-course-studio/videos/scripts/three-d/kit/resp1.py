# Respect at Work 1, "What Respect Looks Like on the Floor": every shot. Store: department store   python resp1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'respect-floor'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def wa1(): # the team's group
    s = S_(); storefloor(-3); studio((0, 0, .4), .8); area((-1.4, -2.6, 1.6), (0, -1.1, .1), 1.2, 34, '#FFE3BC'); world(.30); look((.0, -3.4, .20), (.03, -1.1, .08), 66, (0, -1.2, .1), .7); h = phand('simran', 'wg0'); MATS['phs'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .42; s.background(1280); s.thing('phone', h, {q: (lambda q=q: swap(MATS['phs'], q)) for q in ('wg1', 'wg2', 'wg3', 'wp0')}, sharp=True); s.run(ONLY)
def team1(): # everybody laughs
    s = S_(); storefloor(-4); studio((0, 0, 1.0), 1.25); area((0, -7, 4), (0, 0, -.5), 6, 260, '#FFF3E0'); world(.40); s.background(1920)
    for n, x, y, yaw, arms in (('ritu', -1.92, 1.35, 6, ('down', 'down')), ('kiran', 1.84, 1.35, -6, ('down', 'down')), ('simran', -.98, .10, 8, ('clasp', 'clasp')), ('rohit', .90, .05, -8, ('down', 'explain')), ('priya', -2.78, 0, 16, ('clasp', 'clasp')), (NK, 2.72, 0, -16, ('down', 'down'))): s.person(person(n, (x, y, 0), yaw, full=y < 1, arms=arms, happy=.6), n == 'rohit', ('smile', 'calm', 'sad', 'worry'))
    look((0, -12.4, 1.55), (0, 0, 1.10), 62, (0, -.2, 1.4), 1.6); s.run(ONLY)
def fun1(): # Rohit and Simran
    s = S_(); storefloor(-4); demo(-.80, .80); [stock(-.45 + .30 * i, -1.15, TOP, 2, .40) for i in range(4)]; studio((0, 0, 1.0), 1.12); world(.36); o0 = set(col.objects); [stock(-.45 + .30 * i, -.92, TOP + .02, 1, .52) for i in range(4)]; box('dsh', (1.30, .26, .05), (0, -.80, TOP + .50), OAK, .01); [stock(-.36 + .36 * i, -.80, TOP + .53, 0, .46) for i in range(3)]; D = [o for o in col.objects if o not in o0]
    a = person('rohit', (-1.62, 0, 0), 26, full=True, arms=('down', 'explain')); b = person('simran', (1.62, 0, 0), -26, full=True, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -12.0, 1.45), (0, 0, 1.0), 60, (0, -.3, 1.3), 2.0); AL = [o for o in s.all()]; s.gone = set(D); s.background(1920); s.state('disp', AL, lambda: setattr(s, 'gone', set())); s.person(a, True, ('smile', 'calm', 'sad', 'warm')); s.person(b, True, ('smile', 'sad', 'calm', 'worry')); s.run(ONLY)
{f.__name__: f for f in (wa1, team1, fun1)}[ID]()
