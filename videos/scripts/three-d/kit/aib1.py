# AI for Store Managers 1, "What AI Can and Can't Do": every shot. Store: store   python aib1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'ai-can-cannot'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def night1(): # the store from the street, twenty to ten
    W_ = M('nw', '#3B4354', .85); [box('nw', q, p, W_) for q, p in (((12.4, .3, 12), (-8.75, 0, 1.4)), ((12.4, .3, 12), (8.75, 0, 1.4)), ((5.2, .3, 6), (0, 0, 5.62)))]; mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 0, FLOOR), (-15, 0, FLOOR)], [(0, 1, 2, 3)], M('nfl', '#565C66', .35, .3), None, False); box('nfa', (5.6, .20, .82), (0, -.16, 3.02), M('nfam', '#23262E', .5), .02); c = card('fas', 5.2, .751, glow('fas_shoe', 'fas_shoe', .75)); c.location = (0, -.27, 3.02); framed(.86, 1.107, (-3.22, -.17, 1.80), picture('poster', 'poster', .4)); area((-3.2, -2.2, 3.6), (-3.0, 0, 1.6), .8, 40, '#FFD9A0'); area((0, -3.4, 5.4), (0, -.4, 1.2), 3.5, 95, '#C9D8F2')
def shu1(): # she came for shoes
    s = S_(); night1(); shoestore(4.2, poster=None, spans=((-6.4, 6.4),), sign=False, k=.0); area((0, .8, 2.5), (0, 4.0, .5), 2.6, 190, '#FFE6C0', 3.); X = shutter(); light2(.62, .20); a = person('meera', (-1.66, -1.2, 0), 26, full=True, arms=('clasp', 'clasp')); b = person('vikram', (1.66, -1.2, 0), -26, full=True, arms=('down', 'down')); a['look'] = .3; b['look'] = -.3; look((0, -13.4, 1.55), (0, -1.2, 1.24), 60, (0, -1.4, 1.3), 2.0); AL = [o for o in s.all()]; s.background(1920); s.state('up', AL, lambda: setattr(s, 'gone', set(X))); s.person(a, True, ('sad', 'calm', 'smile', 'warm')); s.person(b, True, ('worry', 'sad', 'warm')); s.run(ONLY)
def pho1(): # the message on her phone
    s = S_(); night1(); shutter(); studio((0, 0, .4), .5); area((-1.4, -2.6, 1.6), (0, -1.1, .1), 1.2, 30, '#FFE3BC'); world(.26); look((.0, -3.4, .20), (.03, -1.1, .08), 66, (0, -1.2, .1), .7); h = phand('meera', 'pm0'); MATS['phs'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .42; s.background(1280); s.spp = 16; s.thing('phone', h, {}, sharp=True); s.run(ONLY)
{f.__name__: f for f in (shu1, pho1)}[ID]()
