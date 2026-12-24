# AI for Store Managers 6, "From Report to Three Actions": every shot. Store: store   python aib6.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'report-to-actions'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def doo6(): # Papa, aaj story?
    s = S_(); box('dw', (30, .2, 16), (0, 2.6, 1.5), M('dwm', '#58617C', .9), 0); mesh('fl', [(-14, -14, FLOOR), (14, -14, FLOOR), (14, 2.5, FLOOR), (-14, 2.5, FLOOR)], [(0, 1, 2, 3)], M('floorh', '#B58F6B', .5, .08), None, False); w_ = oak('dor', '#7A4A2A', '#9A6238', '#8A5530'); box('dr1', (2.5, .12, 5.0), (0, 2.46, .1), w_, .02); [box('dr2', (.95, .05, z1 - z0), (x, 2.39, (z0 + z1) / 2), oak('dor2', '#6B3F23', '#8A5530', '#7A4A2A'), .03) for x in (-.56, .56) for z0, z1 in ((-1.3, .10), (.35, 2.35))]; [box('drf', q, p, M('drfm', '#E9DFCF', .7), .02) for q, p in (((.20, .18, 5.3), (-1.38, 2.44, .1)), ((.20, .18, 5.3), (1.38, 2.44, .1)), ((2.96, .18, .20), (0, 2.44, 2.70)))]; lathe('dkn', [(0, 0), (.06, 0), (.05, .07), (.09, .12), (.10, .16), (0, .20)], M('dkm', '#D9B45A', .25, .4, metal=1), None, 28).__setattr__('rotation_euler', (math.radians(90), 0, 0)); [o.__setattr__('location', (1.02, 2.39, .12)) for o in col.objects if o.name.startswith('dkn')]; o0 = set(col.objects); c = card('cht', .92, .678, picture('chit', 'chit', .8), None, .004, .01); c.location = (-.02, 2.345, 1.18); c.rotation_euler = (0, math.radians(-3), 0); tp = box('chtp', (.30, .006, .09), (-.02, 2.335, 1.52), M('chtpm', '#E9E2C8', .6), .002); tp.rotation_euler = (0, math.radians(4), 0); X = set(col.objects) - o0; studio((0, 1.4, 1.0), .5); area((-1.6, -1.2, 3.0), (0, 2.4, 1.0), .8, 60, '#FFD49A'); world(.24); look((0, -2.6, 1.10), (0, 2.4, .98), 52, (0, 2.3, 1.0), 2.6); AL = [o for o in s.all()]; s.background(1920); s.state('no', AL, lambda: setattr(s, 'gone', set(X))); s.run(ONLY)
def tar6(): # he is home in time
    s = S_(); homeroom(2.7, night=True); light2(1.0, .34); a = person('vikram', (-1.25, 0, 0), 24, full=True, arms=('down', 'explain')); b = person('tara', (1.05, -.35, -.62), -24, scale=.64, full=True, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -10.8, 1.40), (0, 0, .80), 58, (0, -.3, 1.0), 2.0); s.background(1920); s.person(a, True, ('warm', 'smile')); s.person(b, True, ('smile', 'warm')); s.run(ONLY)
def off6(): # an hour, every night
    s = S_(); office(True); desk18(); light2(.95, .30); a = person('vikram', (-1.30, 0, 0), 18); a['look'] = .3; cam3(); s.background(1920); s.person(a, True, ('sad', 'worry', 'calm', 'smile', 'warm')); s.run(ONLY)
{f.__name__: f for f in (doo6, tar6, off6)}[ID]()
