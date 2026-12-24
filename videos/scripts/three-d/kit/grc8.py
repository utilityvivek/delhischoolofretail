# Grocery 8, "When a Customer Complains About Food": every shot. Store: supermarket   python grc8.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'food-complaint'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def desk8(milk=True): # customer service, nine at night
    box('w', (30, .2, 16), (0, 3.1, 1.5), M('sdw', '#B9CBD0', .9), 0); smfloor(3.0); framed(1.12, 1.44, (0, 2.94, 1.50), picture('poster', 'poster', .4)); gsign('h_desk', 0, 2.94, 2.66, 2.8); [box('dsf', (1.4, .30, .05), (x, 2.78, z), OAK, .01) for x in (3.4,) for z in (.9, 1.7)]; [box('dfi', (.14, .26, .40), (2.9 + .17 * i, 2.76, z + .23), cloth(('#3C567E', '#5E7F6B', '#C8973C', '#8F5C7A', '#B0573A')[i % 5]), .01) for i in range(6) for z in (.9, 1.7)]; counter(-5, 5, -1.72, -.62); pos((2.9, -1.05, TOP), 14); area((0, -1.2, 5.6), (0, 3, 1.0), 5, 190, '#FFEFD8', 2.5); o0 = set(col.objects); milk and gput('milk', (.0, -1.12, TOP), .95, -6); return set(col.objects) - o0
def des8(): # two minutes, and everybody is happy
    s = S_(); X = desk8(); light2(1.0, .30); a = person('kavita', (-1.62, 0, 0), 26, arms=('clasp', 'clasp')); b = person('priya', (1.62, 0, 0), -26, arms=('explain', 'down')); a['look'] = .3; b['look'] = -.3; look((0, -11.6, 1.50), (0, 0, .96), 59, (0, -.3, 1.3), 2.0); AL = [o for o in s.all()]; s.background(1920); s.state('nomilk', AL, lambda: setattr(s, 'gone', X)); s.person(a, True, ('worry', 'sad', 'calm', 'smile')); s.person(b, True, ('worry', 'warm', 'smile', 'calm')); s.run(ONLY)
def vik8(): # where is that packet?
    s = S_(); desk8(False); light2(1.0, .30); a = person('vikram', (-1.62, 0, 0), 26); b = person('priya', (1.62, 0, 0), -26, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -11.6, 1.50), (0, 0, .96), 59, (0, -.3, 1.3), 2.0); s.background(1920); s.person(a, True, ('calm', 'worry', 'warm')); s.person(b, True, ('calm', 'worry', 'sad', 'warm')); s.run(ONLY)
def bin8(): # a small number, thrown away
    s = S_(); box('w', (30, .2, 16), (0, 1.6, 1.5), M('sdw', '#B9CBD0', .9), 0); mesh('fl', [(-9, -9, -1.05), (9, -9, -1.05), (9, 1.6, -1.05), (-9, 1.6, -1.05)], [(0, 1, 2, 3)], M('smf', '#CFCBBE', .25, .3), None, False); m = M('bin', '#5E6A70', .5, .2); lathe('bn', [(0, -1.0), (.62, -1.0), (.78, .12), (.82, .15), (.80, .18), (.74, .14), (.58, -.94), (0, -.94)], m, None, 56).location = (0, -.4, 0); r = np.random.RandomState(4); [box('ppr', (r.uniform(.26, .40), r.uniform(.20, .30), .012), (r.uniform(-.40, .40), -.4 + r.uniform(-.36, .36), -.16 + .012 * i), M('ppr' + str(i % 4), ('#F1EDE2', '#D9C9A8', '#C9D6DC', '#E3B98A')[i % 4], .95), .003).__setattr__('rotation_euler', (r.uniform(-.7, .7), r.uniform(-.7, .7), r.uniform(0, 3))) for i in range(20)]; e = gput('milk', (.05, -.62, -.18), 1.05, -14, -22, 12); area((-1.8, -3.0, 2.2), (0, -.5, .0), 1.2, 85, '#FFF1DC'); studio((0, -.5, .3), .45); world(.32); look((0, -4.2, 2.15), (0, -.45, -.04), 47, (0, -.6, .1), 2.4); s.background(1920); s.run(ONLY)
{f.__name__: f for f in (des8, vik8, bin8)}[ID]()
