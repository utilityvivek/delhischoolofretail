# Respect at Work 5, "If You See It": every shot. Store: department store   python resp5.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'if-you-see'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

W5 = ((.46, -.66, -.12), (-.40, -.88, .05), (.62, .10, -.75), 'hold')
LOOK['vendor'] = {**LOOK['stranger'], 'top': '#5A4A3A', 'trim': '#4A3C2E'}
def ven5(): # one step back, one step closer
    s = S_(); storefloor(-4); studio((0, 0, 1.0), 1.10); world(.34); b = person('vendor', (-1.32, -2.35, .10), 156, badge=False); a = person('simran', (.30, .15, 0), -10, full=True, arms=('clasp', 'clasp')); a['look'] = -.35; c = person(NK, (2.28, -.10, 0), -20, full=True, arms=(W5, W5)); c['look'] = -.35; carton((0, -.98, -.16), .92, .56, .50, 0, c['R']); look((0, -11.6, 1.50), (.22, 0, 1.04), 60, (.4, -.3, 1.3), 1.7); AL = [o for o in s.all()]; s.gone = set(kids(c['R'])); s.background(1920); s.state('two', AL, lambda: setattr(s, 'gone', set())); s.person(a, False, ('worry', 'sad', 'calm')); s.person(c, True, ('calm', 'worry', 'warm')); s.thing('man', b['R'], full=True); s.run(ONLY)
def two5(): # five minutes, not alone
    s = S_(); breakroom(poster=.02, lock=((2.4, 4),), board=-2.9); table(); [cup((x, -1.18, TOP), c, 1.3) for x, c in ((-.46, '#F1EDE2'), (.46, '#5FA89B'))]; studio((0, 0, 1.1), 1.1); area((-1.6, -3.0, 2.0), (0, -1.1, TOP), 1.4, 30, '#FFEBCB'); world(.36); a = person(NK, (-1.30, .10, 0), 20); b = person('simran', (1.30, .10, 0), -20, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -10.4, 1.55), (0, 0, .92), 57, (0, -.3, 1.4), 1.9); s.background(1920); s.person(a, True, ('stern', 'worry', 'calm', 'warm')); s.person(b, True, ('sad', 'worry', 'calm', 'warm')); s.run(ONLY)
def four5(): # four small excuses
    s = S_(); storefloor(-4); studio((0, 0, 1.0), 1.25); area((0, -7, 4), (0, 0, -.5), 6, 240, '#FFF3E0'); world(.40); b = person('stranger', (-2.55, -2.35, .10), 152, badge=False); P = []
    for n, x, y, yaw, arms in (('rohit', -.42, 1.35, -4, ('down', 'down')), ('priya', 1.32, 1.35, -8, ('clasp', 'clasp')), ('ritu', .32, .05, -8, ('clasp', 'clasp')), ('simran', 2.95, .30, -20, ('down', 'down')), (NK, 1.98, -.55, -18, (W5, W5))): p = person(n, (x, y, 0), yaw, full=True, arms=arms, happy=.5); p['look'] = -.35; P.append((n, p))
    carton((0, -.98, -.16), .92, .56, .50, 0, P[-1][1]['R']); look((0, -12.4, 1.58), (.20, 0, 1.10), 61, (.6, -.2, 1.4), 1.8); AL = [o for o in s.all()]; s.gone = set().union(*[set(kids(p['R'])) for n, p in P if n != 'ritu']); s.background(1920); s.state('all', AL, lambda: setattr(s, 'gone', set())); [s.person(p, False, ('worry', 'calm', 'smile', 'warm') if n == 'ritu' else ('calm', 'smile', 'warm')) for n, p in P]; s.thing('man', b['R'], full=True); s.run(ONLY)
{f.__name__: f for f in (ven5, two5, four5)}[ID]()
