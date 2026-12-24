# Grocery 2, "Cold Stays Cold": every shot. Store: supermarket   python grc2.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'cold-stays-cold'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def doors2(y=2.94, x0=-3.1, x1=3.1): # two sliding glass doors, closed
    f = M('dof', '#17303A', .35, .4); g = M('dog', '#DDEBEE', .3, .3)
    for a, b, yy in ((x0, .05, y - 1.00), (-.05, x1, y - 1.05)): [box('do', (.07, .05, 3.30), (x, yy, .44), f, .01) for x in (a + .035, b - .035)]; [box('do', (b - a, .05, .07), ((a + b) / 2, yy, z), f, .01) for z in (-1.18, 2.05)]
    [tube([(x, y - 1.06, .02), (x, y - 1.15, .06), (x, y - 1.15, .82), (x, y - 1.06, .86)], .028, STEEL, None, res=8) for x in (-.26, .26)]
def fridge2(over=True, temp='t_11', doors=True): # the milk fridge; what stands above the load line can go away
    doors and doors2(); c = dairywall(temp=temp); o0 = set(col.objects); [grow(n, a, b_, 2.94 - .56, zz, .92, 1, 3) for n, a, b_, zz in (('paneer', -3.0, 0.0, 1.30 + .255), ('curd', 0.0, 3.0, 1.30 + .272), ('paneer', -2.4, -.6, 1.30 + .51))] if over else None; return c, set(col.objects) - o0

def fri2(): # eleven degrees
    s = S_(); c, X = fridge2(); light2(); a = person(NK, (-1.70, 0, 0), 26, full=True, arms=('down', 'down')); b = person('priya', (1.70, 0, 0), -26, full=True, arms=('explain', 'down')); a['look'] = .3; b['look'] = -.3; cam2(); AL = [o for o in s.all()]; s.background(1920); s.state('t4', AL, lambda: (setattr(s, 'gone', set(X)), swap(MATS['tmp'], 't_4'))); s.person(a, True, ('worry', 'calm', 'smile')); s.person(b, True, ('smile', 'worry', 'sad', 'calm')); s.run(ONLY)
def tri2(): # three hands say: cold
    s = S_(); fridge2(); light2(1.2, .40)
    for n, x, y, yaw, arms in (('rohit', -2.0, 0, 12, ('down', 'thumb')), ('ritu', .0, .35, 0, ('down', 'thumb')), ('priya', 2.0, 0, -12, ('thumb', 'down'))): s.layers or s.background(1920); s.person(person(n, (x, y, 0), yaw, full=True, arms=arms, happy=.6), False, ('smile', 'calm'))
    cam2(1.04); s.run(ONLY)
def har2(): # the air cannot get in
    s = S_(); c, X = fridge2(); light2(); a = person('harpreet', (-1.70, 0, 0), 24, full=True, arms=('down', 'explain')); b = person('priya', (1.70, 0, 0), -26, full=True, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; cam2(); s.background(1920); s.person(a, True, ('calm', 'warm')); s.person(b, False, ('worry', 'sad', 'calm')); s.run(ONLY)
def dis2(): # the line nobody looked at
    s = S_(); c, X = fridge2(doors=False); l = card('ldl', 6.0, .15, picture('ldl', 'ldl', .5), None, .004, .002); l.location = (0, 2.12, 1.625); studio((0, 1.4, 1.4), .5); world(.46, '#EAF2F4'); look((.45, -2.6, 1.66), (.56, 2.2, 1.70), 48, (.5, 2.2, 1.6), 3.2); AL = [o for o in s.all()]; s.background(1920); s.state('ok', AL, lambda: (setattr(s, 'gone', set(X)), swap(MATS['tmp'], 't_4'))); s.run(ONLY)
{f.__name__: f for f in (fri2, tri2, har2, dis2)}[ID]()
