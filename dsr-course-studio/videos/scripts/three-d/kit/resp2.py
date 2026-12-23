# Respect at Work 2, "What the Law Counts as Harassment": every shot. Store: fashion store   python resp2.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'law-counts'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def tray(x, file): # an open box with its name in front
    m = cloth('#D9CDB4'); W, D, H = 1.12, .62, .34; [box('ty', q, p, m, .012) for q, p in (((W, .04, H), (x, -.92 + D / 2, TOP + H / 2)), ((.04, D, H), (x - W / 2, -.92, TOP + H / 2)), ((.04, D, H), (x + W / 2, -.92, TOP + H / 2)), ((W, D, .03), (x, -.92, TOP + .015)), ((W + .04, .04, H), (x, -.92 - D / 2, TOP + H / 2)))]; c = card('tl' + file, W + .02, .325, picture('tl' + file, file, .7), None, .004, .01); c.location = (x, -.92 - D / 2 - .024, TOP + H / 2)
def tab2(): # eight cards, three boxes
    s = S_(); breakroom(poster=None, lock=((-5.0, 16),), board=None, y=2.6); box('ct', (6., 1.9, .09), (0, -1.35, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02); [tray(x, f) for x, f in ((-1.26, 'bxA'), (0, 'bxB'), (1.26, 'bxC'))]; P = lambda i: picture(f'kc{i}', f'kc{i}', .7)
    F, T = [], []
    for i in range(1, 9): c = card(f'f{i}', .50, .33, P(i), None, .006, .02); turn_(c, (-1.26 + .84 * ((i - 1) % 4), -1.62 - .44 * ((i - 1) // 4), TOP + .012), (4, -3, 2, -4, -3, 4, -2, 3)[i - 1], -84); F.append(c)
    for i, x, y, a in ((1, -1.42, -.86, 5), (2, -1.10, -.98, -4), (3, .0, -.92, 3), (4, .98, -.74, 4), (5, 1.52, -.76, -4), (6, 1.02, -.90, 3), (7, 1.50, -.92, -3), (8, 1.26, -1.08, 2)): c = card(f't{i}', .58, .38, P(i), None, .006, .02); turn_(c, (x, y, TOP + .40), a, -12); T.append(c)
    area((-1.8, -3.0, 1.9), (0, -1.2, TOP), 1.2, 62, '#FFF1DC'); studio((0, -1, .4), .55); world(.36); look((0, -5.7, 1.95), (0, -1.26, TOP + .08), 45, (0, -1.3, TOP), 2.6); AL = [o for o in s.all()]; K = [set(kids(q)) for q in F]; Q = [set(kids(q)) for q in T]; g = lambda n: set().union(*K[:n], *Q[n:]) if n else set().union(*Q); s.gone = g(0); s.background(1920); [s.state(f'c{n}', AL, lambda n=n: setattr(s, 'gone', g(n))) for n in (3, 7, 8)]; s.run(ONLY)
def vik2(): # around the table
    s = S_(); breakroom(poster=.02, lock=((2.4, 4),), board=-2.9); table(); [turn_(card(f'v{i}', .40, .26, picture(f'kc{i}', f'kc{i}', .7), None, .006, .02), (x, -1.15, TOP + .012), a, -84) for i, x, a in ((3, -.55, 8), (8, .10, -5), (6, .70, 6))]; studio((0, 0, 1.1), 1.1); area((-1.6, -3.0, 2.0), (0, -1.1, TOP), 1.4, 30, '#FFEBCB'); world(.36); a = person('vikram', (-1.30, .10, 0), 20, arms=('down', 'counter')); b = person(NK, (1.30, .10, 0), -20); a['look'] = .3; b['look'] = -.3; look((0, -10.4, 1.55), (0, 0, .92), 57, (0, -.3, 1.4), 1.9); s.background(1920); s.person(a, True, ('calm', 'warm', 'worry')); s.person(b, True, ('calm', 'worry', 'sad')); s.run(ONLY)
def pho2(): # eleven forty-two at night
    s = S_(); homeroom(2.6, night=True); studio((0, 0, .4), .30); area((-1.4, -2.6, 1.2), (0, -1.1, .1), 1.2, 16, '#FFCF96'); area((1.8, -2.2, .9), (0, -1.1, .1), 1.4, 18, '#8FB0FF'); world(.14, '#8C9CC0'); look((.0, -3.4, .20), (.03, -1.1, .08), 66, (0, -1.2, .1), .7); h = phand('sneha', 'nm0'); s.background(1280); s.thing('phone', h, {q: (lambda q=q: swap(MATS['phs'], q)) for q in ('nm1', 'nm2', 'nm3')}, sharp=True); s.run(ONLY)
def ent2(): # card number eight comes in through the door
    s = S_(); indoor(sign=False); studio((0, 0, 1.2), 1.05); area((0, -5, 4.6), (0, -1, .4), 5, 200, '#FFE9C8', 3.); world(.34); P = ((.33, -.62, .20), (-.92, -.12, .20), (.10, -.97, .12), 'grip'); a = person('sneha', (.05, -2.2, 0), 0, full=True, arms=(P, 'down')); h = empty('kp', a['R']); inhand(h, *[np.array(q, float) * (-1, 1, 1) for q in P[:3]], -1, (.215, .10, -.070), a['R']); box('phb', (.262, .034, .540), (0, 0, 0), BLACK, .014, h, 5); look((0, -11.6, 1.40), (.05, 0, .92), 59, (0, -2.7, 1.2), 1.8); s.background(1920); s.person(a, False, ('stern', 'sad', 'calm')); s.run(ONLY)
def sneh2(): # she tells them
    s = S_(); fashion(poster=.02, rails=((1.35, 6.6), (-6.6, -1.35))); studio((0, 0, 1.2), 1.05); world(.36); a = person('sneha', (-1.26, 0, 0), 24, arms=('clasp', 'clasp')); b = person('vikram', (1.26, 0, 0), -24); a['look'] = .35; b['look'] = -.35; look((0, -10.0, 1.42), (0, 0, 1.10), 60, (0, -.4, 1.4), 1.6); s.background(1920); s.person(a, True, ('sad', 'stern', 'calm', 'warm')); s.person(b, True, ('worry', 'calm', 'warm')); s.run(ONLY)
def wom2(): # staff, trainee, customer, any age
    s = S_(); fashion(poster=.0, rails=((1.35, 6.6), (-6.6, -1.35))); studio((0, 0, 1.0), 1.25); area((0, -7, 4), (0, 0, -.5), 6, 220, '#FFF3E0'); world(.40); s.background(1920)
    for n, x, y, yaw, arms in (('simran', -.86, .55, 6, ('down', 'down')), ('meera', .86, .55, -6, ('clasp', 'clasp')), ('priya', -2.36, 0, 14, ('down', 'down')), ('maa', 2.36, 0, -14, ('clasp', 'clasp'))): s.person(person(n, (x, y, 0), yaw, full=True, arms=arms, happy=.5), False, ('calm', 'smile'))
    look((0, -12.0, 1.45), (.0, 0, 1.06), 60, (0, -.4, 1.4), 1.6); s.run(ONLY)
{f.__name__: f for f in (tab2, vik2, pho2, ent2, sneh2, wom2)}[ID]()
