# First-Time Supervisor 2, "Run the Shift": every shot.   python sup2.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'run-the-shift'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
LOOK['nehasup'] = {**LOOK['neha'], 'badge': 'NehaSup'}; NK = 'nikhilstaff' # Neha with her new badge
def turn_sign(g, k): g.rotation_euler = (0, 0, math.pi * k)
# ---- the door, from both sides
def front(): # the store from the corridor
    s = S_(); shopfront(); g = doorsign(); person('rohit', (-3.0, 4.6, 0), 14, full=True, arms=('counter', 'down')); person('ritu', (3.6, 5.9, 0), -10, full=True); world(.34); look((0, -17, .95), (0, 0, .84), 55); s.background(1920); s.state('open', kids(g), lambda: (swap(MATS['dsf'], 'sgO'), swap(MATS['dsk'], 'sgC'))); s.run(ONLY)
def dsign(): # close: what the customer reads
    s = S_(); shopfront(); g = doorsign(); person('rohit', (-1.5, 5.2, 0), 14, full=True); world(.34); area((-1.4, -3.4, 2.4), (0, 0, 1.0), 1.4, 70, '#FFF3E0'); look((.10, -4.6, 1.12), (.02, 0, 1.06), 62, (0, -.1, 1.0), 1.6); C = [o for o in s.all()]; X, N = (-.86, .30, .20), (.25, -.92, .28); h = handrig('priya', 'hold', X, N, -1, bend=(.0, .1, .30)); h.location = (.86, -.24, .72); h.scale = (1.25,) * 3; s.background(1920); DRAFT and turn_sign(g, float(os.environ.get('KK', 0))); s.seq('flip', kids(g), 22, lambda k: turn_sign(g, k)); turn_sign(g, float(os.environ.get('KK', 0))); s.thing('hand', h, catch=[o for o in s.all() if o.name.startswith('mf')], full=True); s.run(ONLY)
def inside(): # what the team saw
    s = S_(); g = indoor(clock='1000'); [turn_(folded(cloth(q), .74, .56, 5 - i % 3), (x, -3.6, -.80), a) for i, (q, x, a) in enumerate((('#3C567E', -3.0, 3), ('#C8973C', -2.05, -2), ('#B0573A', 2.05, 2), ('#5E7F6B', 3.0, -3)))]; [box('dt', (2.2, 1.2, .10), (x, -3.6, -.85), OAK, .02) for x in (-2.52, 2.52)]; area((0, -5, 4.6), (0, -1, .4), 5, 330, '#FFE9C8', 3.); world(.34); look((0, -13.5, 1.05), (0, 0, .66), 62); ck = [o for o in s.all() if o.name.startswith('ck')]; s.background(1920); states(s, ck, 'ck', t1100='clk1100', t1130='clk1130', t1200='clk1200', t700='clk700'); s.run(ONLY)
def isign(): # close: from inside
    s = S_(); indoor(); area((-1.4, -3.4, 2.4), (0, 0, 1.0), 1.4, 90, '#FFE9C8'); world(.34); look((-.10, -4.6, 1.12), (-.02, 0, 1.06), 62, (0, -.1, 1.0), 1.6); s.background(1920); s.run(ONLY)
def walk(): # through the door, as a customer
    s = S_(1280); shopfront(112, poster=0.); person('priya', (-1.25, 5.0, 0), 12, full=True, arms=('namaste', 'namaste')); person('ritu', (2.75, 5.9, 0), -10, full=True); person('rohit', (-3.0, 7.0, 0), 20, full=True); area((0, 2.0, 4.2), (0, 6, 0), 4, 170, '#FFE9C8', 3.); world(.36); e = lambda k: k * k * (3 - 2 * k); mv = lambda k: look((.10 * (1 - k), -11.5 + 10.9 * e(k), 1.20), (.05, 9, .98 - .18 * k), 36); mv(0); s.background(1280); DRAFT and mv(float(os.environ.get('KK', 0))); s.seq('go', s.all(), 60, mv); s.run(ONLY)
def meerao(): # Meera, outside
    s = S_(); shopfront(); doorsign(); studio((0, -1.8, 1.3), .85); world(.34); P = ((.60, -.30, 1.02), (-.10, .05, 1), (1, -.45, 0), 'hold'); a = person('meera', (1.02, -2.2, 0), -8, arms=('down', P)); h = empty('kp', a['R']); box('phb', (.06, .30, .60), (0, 0, 0), BLACK, .02, h, 5); h.location = (.535, -.34, 1.27); h.rotation_euler = (math.radians(-14), 0, math.radians(-8)); look((.35, -11.0, 1.42), (.55, 0, 1.14), 76, (1.0, -2.6, 1.4), 1.6); s.background(1280); s.person(a, True, ('ask', 'calm', 'warm')); s.run(ONLY)
def meet(): # the two of them, outside, the sign between them
    s = S_(); shopfront(); g = doorsign('sgO', 'sgC'); studio((0, -1.8, 1.3), .85); world(.34); a = person('nehasup', (-1.62, -2.0, 0), 26); b = person('meera', (1.62, -2.0, 0), -26); a['look'] = .3; b['look'] = -.3; look((0, -12.0, 1.42), (0, 0, 1.0), 61, (0, -1.6, 1.2), 2.2); s.background(1920); s.state('closed', kids(g), lambda: (swap(MATS['dsf'], 'sgC'), swap(MATS['dsk'], 'sgO'))); s.person(a, True, ('worry', 'sad', 'warm', 'smile')); s.person(b, True, ('warm', 'smile', 'calm')); s.run(ONLY)
# ---- the team at work
def nehaph(): # the call
    s = S_(); back(poster=-1.75); studio((0, 0, 1.1), 1.1); P = ((.60, -.30, 1.02), (-.10, .05, 1), (1, -.45, 0), 'hold'); a = person('nehasup', (.05, 0, 0), 4, arms=('down', P)); h = empty('kp', a['R']); box('phb', (.06, .30, .60), (0, 0, 0), BLACK, .02, h, 5); h.location = (.535, -.34, 1.27); h.rotation_euler = (math.radians(-14), 0, math.radians(-8)); look((0, -8.8, 1.38), (.05, 0, 1.02), 64, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, True, ('calm', 'warm', 'worry', 'sad')); s.run(ONLY)
def rohsh(): # Rohit fills the shelves
    s = S_(); storefloor(-3.2); studio((0, 0, 1.2), 1.1); world(.34); W = ((.36, -.70, -.06), (-.55, -.75, .05), (.30, .20, -.93), 'hold'); a = person('rohit', (.05, 0, 0), -14, arms=(W, W)); [box('fl_', (.86, .56, .10), (0, -.88, .0 + .105 * i), cloth(q), .04, a['R']) for i, q in enumerate(('#3C567E', '#C8973C', '#3C567E'))]; look((0, -8.8, 1.38), (.05, 0, .92), 62, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, False, ('calm', 'smile')); s.run(ONLY)
def nikst(): # Nikhil in the stock room
    s = S_(); stockroom(); box('sg', (1.9, .08, .53), (2.05, 1.55, 2.20), INK, .02); c = card('sgc', 1.84, .506, picture('stockr', 'stockr', .4)); c.location = (2.05, 1.49, 2.20); studio((0, 0, 1.2), .95); world(.34, '#DCE4EE'); W = ((.46, -.66, -.12), (-.40, -.88, .05), (.62, .10, -.75), 'hold'); a = person(NK, (.05, 0, 0), 12, arms=(W, W)); carton((0, -.98, -.16), .92, .56, .50, 0, a['R']); look((0, -8.8, 1.38), (.05, 0, .92), 60, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, False, ('calm', 'smile')); s.run(ONLY)
def idle(): # three o'clock
    s = S_(); back(poster=-3.55, clock='300', cx=-.78); studio((0, 0, 1.0), 1.15); area((0, -7, 4), (0, 0, -.5), 6, 160, '#FFF3E0')
    for n, x, y, yaw, arms in (('rohit', -1.95, .1, 8, ('hips', 'down')), ('ritu', .0, .2, 0, ('clasp', 'clasp')), (NK, 1.95, .1, -8, ('down', 'hips'))): s.person(person(n, (x + .35, y, 0), yaw, arms=arms, happy=.4), False, ('calm', 'smile'))
    ck = [o for o in s.all() if o.name.startswith('ck')]; s.layers.insert(0, ('bg', 1920, [])); states(s, ck, 'clk300', t1200='clk1200'); look((0, -12.0, 1.45), (0, 0, 1.12), 64, (0, -.4, 1.4), 1.8); s.run(ONLY)
def brk(): # seven o'clock, in the break room
    s = S_(); breakroom(poster=-1.05, lock=((1.75, 4),), board=-3.1, clock='700'); table(); studio((0, 0, 1.1), 1.1); world(.36); [cup((x, -1.25, TOP), q, 1.3) for x, q in ((-.55, '#5FA89B'), (.62, '#F1EDE2'))]; s.background(1280); ck = [o for o in s.all() if o.name.startswith('ck')]; states(s, ck, 'clk700', t300='clk300')
    for n, x, yaw, arms in (('rohit', -1.05, 16, ('down', 'counter')), (NK, 1.05, -16, ('counter', 'down'))): p = person(n, (x, .1, 0), yaw, arms=arms, happy=.6); p['look'] = .3 if x < 0 else -.3; s.person(p, False, ('smile', 'calm'))
    look((0, -10.0, 1.50), (0, 0, .92), 58, (0, -.3, 1.4), 1.6); s.run(ONLY)
# ---- the plan
def sheet(): # every sheet of this lesson lies here
    s = S_(); topdown(.92); c = lay(card('sh', .82, .853, picture('sh', 'pl0', .7), None, .004, .006), 0, -1.0, .004, 2); look((.0, -1.92, 1.34), (.0, -1.04, TOP), 47); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'sh', **{q: q for q in ('pl1', 'pl2', 'pl3', 'pl4', 'pl5', 'ol3', 'ol4', 'mp0', 'mp1', 'mp2', 'mp3', 'hh0', 'hh1', 'hh2', 'hh3', 'hh4', 'hh5')}); s.thing('pen', penhand('neha', (.26, -1.08)), catch=C, full=True); s.run(ONLY)
# ---- the round
def trialr(): # Sharma ji waits
    s = S_(); box('tw', (24, .2, 12), (0, 1.4, 1.6), WALL, 0); mesh('fl', [(-14, -14, FLOOR), (14, -14, FLOOR), (14, 1.4, FLOOR), (-14, 1.4, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False); box('tbk', (2.5, .10, 4.6), (-2.75, 1.32, -.10), M('tbk', '#8B7B66', .9), 0); [box('tfr', q, p, OAK, .02) for q, p in (((.16, .30, 4.8), (-4.05, 1.25, -.05)), ((.16, .30, 4.8), (-1.45, 1.25, -.05)), ((2.76, .30, .16), (-2.75, 1.25, 2.40)))]; curtain(-3.95, -1.55, FLOOR + .16, 2.22, 1.10); box('sg', (1.9, .08, .53), (-2.75, 1.05, 2.72), INK, .02); c = card('sgc', 1.84, .506, picture('trial', 'trial', .4)); c.location = (-2.75, .99, 2.72); framed(1.36, 1.75, (.55, 1.24, 1.75), picture('poster', 'poster', .4)); studio((0, 0, .9), 1.2); area((0, -5, 4.6), (0, 0, -1.2), 4, 210, '#FFF1DC'); world(.36)
    sj = person('sharmaji', (-1.05, 0, 0), 8, full=True, arms=('clasp', 'clasp')); a = person('nehasup', (2.35, -.1, 0), -22, full=True, arms=('offer', 'down')); a['look'] = -.3; look((-1.0, -13.6, 1.15), (-.92, 0, .60), 57, (0, 0, .8), 3.); C = [o for o in s.all()]; s.background(1920); q = chair((.62, .05, FLOOR), 0); G_ = kids(q); s.gone = set(G_) | set(kids(a['R'])) # her shadow comes with her
    s.state('chair', C + G_, lambda: setattr(s, 'gone', set())); s.state('empty', C + G_, lambda: setattr(s, 'gone', set(G_) | set(kids(a['R'])) | set(kids(sj['R'])))); s.person(sj, False, ('sad', 'calm', 'warm', 'smile')); s.person(a, True, ('worry', 'calm', 'warm', 'smile')); s.run(ONLY)
def prient(): # Priya at the entrance
    s = S_(); indoor(sign=False); studio((0, 0, 1.2), 1.05); area((0, -5, 4.6), (0, -1, .4), 5, 200, '#FFE9C8', 3.); world(.34); a = person('priya', (.05, -2.2, 0), 0, arms=('namaste', 'namaste')); look((0, -11.0, 1.40), (.05, 0, .98), 62, (0, -2.7, 1.2), 1.8); s.background(1280); s.person(a, False, ('smile', 'warm')); s.run(ONLY)
{f.__name__: f for f in (front, dsign, inside, isign, walk, meerao, meet, nehaph, rohsh, nikst, idle, brk, sheet, trialr, prient)}[ID]()
