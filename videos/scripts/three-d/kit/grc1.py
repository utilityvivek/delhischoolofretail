# Grocery 1, "Date First": every shot. Store: supermarket   python grc1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'date-first'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def dai1(): # Sharma ji and the milk
    s = S_(); dairywall(); light2(); o0 = set(col.objects); demo(-.46, .46); gput('milk', (.0, -1.12, TOP), .80, -8); D = set(col.objects) - o0; a = person('rohit', (-1.66, 0, 0), 26, full=True, arms=('down', 'explain')); b = person('sharmaji', (1.66, 0, 0), -26, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; cam2(); AL = [o for o in s.all()]; s.gone = D; s.background(1920); s.state('pk', AL, lambda: setattr(s, 'gone', set())); s.person(a, True, ('calm', 'sad', 'warm', 'smile')); s.person(b, True, ('calm', 'sad', 'warm', 'smile')); s.run(ONLY)
def she1(): # who stands in front?
    s = S_(); dairywall(-6, 6, 3.4, poster=None, k=.8); box('shb', (4.6, 2.6, .07), (0, -.55, TOP - .035), M('dsh', '#F6FAFA', .3, .4), .02); P = []
    for i, f in enumerate(('29', '29', '27', '24')):
        o0 = set(col.objects); m = M('mkw', '#F7F8F6', .4, .3); k = 1.45; g = empty('mp'); g.location = (-1.02 + .66 * i, -1.42 + .52 * i, TOP); g.scale = (k,) * 3; g.rotation_euler = (0, 0, math.radians(-6)); box('mb', (.34, .30, .56), (0, 0, .28), m, .02, g, 4); mesh('mt', [(-.17, -.15, .555), (.17, -.15, .555), (.17, .15, .555), (-.17, .15, .555), (-.17, 0, .70), (.17, 0, .70)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], M('mkb', '#2F6FB5', .4, .3), g, False); box('mr', (.34, .03, .07), (0, 0, .725), m, .008, g); c = card('mc', .325, .50, picture(f'ms{i}', 'gd_' + f, .4, .3), g, .003, .008); c.location = (0, -.153, .285)
    area((-1.8, -3.0, 1.9), (0, -1.0, TOP), 1.2, 70, '#FFF6E8'); studio((0, -1, .4), .5); world(.40, '#EAF2F4'); look((-.35, -5.6, 1.25), (.02, -.75, .02), 50, (-.2, -1.0, .2), 2.4); C = [o for o in s.all()]; s.background(1920); s.state('ok', C, lambda: [swap(MATS[f'ms{i}'], 'gd_' + f) for i, f in enumerate(('27', '29', '29', '29'))]); s.run(ONLY)
def pac1(): # four things on one packet
    s = S_(); dairywall(-6, 6, 3.4, poster=None, k=.8); counter(-5, 5, -2.0, .2); g = empty('mpk'); g.location = (0, -.95, TOP); g.rotation_euler = (0, 0, math.radians(-5)); box('mb', (.98, .60, 1.24), (0, 0, .62), M('mkw', '#F7F8F6', .4, .3), .04, g, 5); mesh('mt', [(-.49, -.30, 1.23), (.49, -.30, 1.23), (.49, .30, 1.23), (-.49, .30, 1.23), (-.49, 0, 1.55), (.49, 0, 1.55)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], M('mkb', '#2F6FB5', .4, .3), g, False); c = card('mc', .92, 1.145, picture('lb', 'lb0', .4, .3), g, .004, .02); c.location = (0, -.305, .62); area((-1.8, -3.2, 1.6), (0, -1.0, .3), 1.2, 60, '#FFF6E8'); studio((0, -1, .5), .5); world(.40, '#EAF2F4'); look((-.12, -4.9, .62), (.0, -.95, .22), 47, (0, -1.2, .4), 2.0); s.background(1920); states(s, [c], 'lb', lb1='lb1', lb2='lb2', lb3='lb3', lb4='lb4', lb5='lb5'); s.run(ONLY)
{f.__name__: f for f in (dai1, she1, pac1)}[ID]()
