# First-Time Supervisor 3, "The Five-Minute Huddle": every shot.   python sup3.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'five-minute-huddle'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
LOOK['nehasup'] = {**LOOK['neha'], 'badge': 'NehaSup'}; NK = 'nikhilstaff' # Neha with her new badge
RAISE = lambda a: (12, lambda k: a['pose'](None, None, 0, k, None, 'wave'))
KK = os.environ.get('KK')
def floor4(): storefloor(-4); studio((0, 0, 1.0), 1.25); area((0, -7, 4), (0, 0, -.5), 6, 260, '#FFF3E0'); world(.40)
# ---- the team
def hud(): # they listen; one hand goes up
    s = S_(); floor4(); s.background(1280)
    for n, x, y, yaw, arms in (('rohit', -.88, .55, 6, ('down', 'down')), ('ritu', .88, .55, -6, ('clasp', 'clasp')), ('priya', -2.24, 0, 14, ('clasp', 'clasp')), (NK, 2.24, 0, -14, ('down', 'down'))): p = person(n, (x, y, 0), yaw, arms=arms, happy=.4); s.person(p, False, ('smile', 'calm', 'worry', 'warm'), seqs={'h': RAISE(p)} if n == NK else None); KK and n == NK and RAISE(p)[1](1)
    look((0, -12.0, 1.45), (.10, 0, 1.10), 62, (0, -.4, 1.4), 1.6); s.run(ONLY)
def hud2(): # everybody looks at Nikhil
    s = S_(); floor4(); s.background(1280)
    for n, x, y, yaw, arms in (('rohit', -.88, .55, 40, ('down', 'down')), ('ritu', .88, .55, 34, ('clasp', 'clasp')), ('priya', -2.24, 0, 42, ('clasp', 'clasp')), (NK, 2.24, 0, -20, ('down', 'down'))): p = person(n, (x, y, 0), yaw, arms=arms, happy=.5); p['look'] = .55 if n != NK else -.2; s.person(p, n == NK, ('warm', 'smile') if n != NK else ('calm', 'warm', 'smile'))
    look((0, -12.0, 1.45), (.10, 0, 1.10), 62, (0, -.4, 1.4), 1.6); s.run(ONLY)
def nikh(): # he has something to say
    s = S_(); storefloor(-3); studio((0, 0, 1.3)); world(.34); a = person(NK, (-.10, 0, 0), -4); look((0, -8.8, 1.42), (.06, 0, 1.14), 70, (0, -.45, 1.4), 1.4); s.background(1280); s.person(a, True, ('calm', 'worry', 'sad', 'warm', 'smile'), seqs={'h': RAISE(a)}); KK and RAISE(a)[1](1); s.run(ONLY)
# ---- time and rain
def clock3(): # 9:50 to 10:12, a minute at a time
    s = S_(); box('w', (30, .2, 16), (0, .3, 1.5), WALL, 0); cuff(None, (0, .10, 1.4), (0, -1, 0), 1.02, .20, INK, .08); c = card('ckf', 1.98, 1.98, picture('face', 'face', .4), None, .01, .99); c.location = (0, -.01, 1.4); hh = empty('hh'); mh = empty('mh'); hh.location = (0, -.05, 1.4); mh.location = (0, -.08, 1.4); box('h1', (.085, .02, .56), (0, 0, .22), INK, .02, hh); box('h2', (.060, .02, .84), (0, 0, .34), INK, .02, mh); disc(None, (0, -.10, 1.4), (0, -1, 0), .075, .04, LIME)
    def setm(k): m = 50 + 22 * k; hh.rotation_euler = (0, math.radians(270 + m / 2), 0); mh.rotation_euler = (0, math.radians(m * 6), 0) # both turn clockwise, seen from the front
    setm(0); framed(1.36, 1.75, (-3.05, .16, 1.55), picture('poster', 'poster', .4)); area((-2.6, -4.2, 3.4), (0, 0, 1.4), 2.2, 210, '#FFF0DC'); area((3.4, -3.6, 1.6), (0, 0, 1.4), 2, 50, '#DCE8FF'); world(.32); look((0, -9.0, 1.45), (-.35, 0, 1.38), 58, (0, 0, 1.4), 2.); s.background(1920); s.seq('go', kids(hh) + kids(mh), 22, setm, more=lambda k: [(-1.0, -.05, .4), (1.0, -.05, 2.4)]); s.run(ONLY)
def wait(): # the rain, and people outside the door
    s = S_(); indoor(sign=False, rain=True); area((0, -5, 4.6), (0, -1, .4), 5, 260, '#FFE9C8', 3.); world(.26); P = [person('meera', (-.46, 1.7, 0), 6, full=True, arms=('clasp', 'clasp'), happy=-.35), person('sharmaji', (.62, 2.4, 0), -8, full=True, arms=('clasp', 'clasp'), happy=-.35)]; look((0, -11.0, 1.15), (0, 0, .66), 65); C = [o for o in s.all()]; G_ = set(sum([kids(p['R']) for p in P], [])); s.gone = set(G_); s.background(1920); s.state('people', C, lambda: setattr(s, 'gone', set())); s.m['pts']['door'] = s.xy((-.9, 0, 2.5)) + s.xy((.9, 0, FLOOR + .2)); s.run(ONLY)
def parade(): # everybody goes home dry
    s = S_(); shopfront(rain=True); doorsign('sgO', 'sgC'); studio((0, -1.8, 1.3), .8); area((-1.2, -9.5, .5), (0, -2.2, 1.35), 4, 330, '#FFF1DC', 2.5); world(.34, '#D5E0EC')
    for n, x, y, yaw, c in (('kavita', -2.55, -2.0, 12, '#D9452F'), ('sharmaji', 0, -2.5, 0, '#3C6FB0'), ('meera', 2.55, -2.0, -12, '#E0A72E')): W = ((.74, -.50, .60), (-.72, -.30, .30), (-.30, -.70, .45), 'grip'); p = person(n, (x, y, 0), yaw, arms=('down', W), happy=.6); u = umbrella(c, p['R'], True, 1.0); u.location = (.66, -.56, .92); u.rotation_euler = (math.radians(2), math.radians(-8), 0); s.person(p, False, ('smile', 'warm'))
    s.layers.insert(0, ('bg', 1920, [])); look((0, -15.5, 1.25), (0, 0, 1.28), 54, (0, -2.2, 1.3), 2.8); s.run(ONLY)
# ---- the thing nobody heard
def umbs(): # the empty stand
    s = S_(); storefloor(-3); counter(-3, 3, -2.0, -.2); desk((0, -1.1, .0), 1.1); world(.36); W_ = 1.9; [box('ust', q, p, OAK, .02) for q, p in (((W_, .08, .62), (0, -1.38, TOP + .31)), ((W_, .08, .62), (0, -.72, TOP + .31)), ((.08, .74, .62), (-W_ / 2 + .04, -1.05, TOP + .31)), ((.08, .74, .62), (W_ / 2 - .04, -1.05, TOP + .31)), ((W_, .70, .06), (0, -1.05, TOP + .04)))]; c = card('uc', 1.50, .4125, picture('umb', 'umb', .4)); c.location = (0, -1.43, TOP + .32); look((.0, -6.2, 1.25), (0, -1.0, .40), 56, (0, -1.1, .2), 2.); C = [o for o in s.all()]
    U = [umbrella(q, None, False, .86) for q in ('#D9452F', '#3C6FB0', '#E0A72E', '#5E8A5B', '#8F5C7A', '#2B3A54')]
    for i, u in enumerate(U): u.location = (-.72 + .288 * i, -1.05 + .10 * (i % 2), TOP + 1.30); u.rotation_euler = (math.radians(180 + (4 if i % 2 else -4)), math.radians((-5, 3, -2, 4, -3, 5)[i]), 0)
    A = lambda k: set(sum([kids(u) for u in U[k:]], [])); s.gone = A(0); s.background(1920); [s.state(f'u{k}', C + sum([kids(u) for u in U], []), lambda k=k: setattr(s, 'gone', A(k))) for k in (2, 4, 6)]; s.run(ONLY)
def cart(): # in the stock room
    s = S_(); stockroom(); [o.location.__setitem__(1, 30) for o in list(col.objects) if o.name.startswith('ctn') and abs(o.location.z - (-.06)) < .03 and -1.9 < o.location.x < 2.0]
    for x, a in ((-1.02, 3), (.42, -4)): g = carton((x, 2.35, -.06), 1.30, .82, .95, a); [bpy.data.objects.remove(o) for o in list(g.children) if o.name.startswith('cnl')]; c = card('cl', .86, .497, picture('umbl', 'umbl', .5), g); c.location = (0, -.425, .50)
    studio((0, 0, 1.0), .9); area((-1.6, -.6, 2.2), (-.3, 2.2, .4), 1.4, 90, '#FFF1DC'); world(.34, '#DCE4EE'); look((-.25, -5.6, .85), (-.28, 2.2, .52), 62, (-.3, 1.9, .4), 2.); s.background(1920); s.run(ONLY)
def tim(): # five minutes on the phone
    s = S_(); storefloor(-3); studio((0, 0, .4), .8); area((-1.4, -2.6, 1.6), (0, -1.1, .1), 1.2, 34, '#FFE3BC'); world(.30); look((.0, -3.4, .20), (.03, -1.1, .08), 66, (0, -1.2, .1), .7); h = handrig('neha', 'grip', (-1, .08, .12), (0, 1, .05), -1, bend=(.30, .1, .8)); h.location = (.19, -1.2, .02); h.scale = (1.28,) * 3; ph, c = phone('tm0', h); ph.location = (-.175, -.085, .045); s.background(1280); s.thing('phone', h, dict(done=lambda: swap(MATS['phs'], 'tm1')), sharp=True); s.run(ONLY)
def hcard(): # the huddle card
    s = S_(); topdown(); c = lay(card('sh', .82, .853, picture('sh', 'hc0', .7), None, .004, .006), 0, -1.0, .004, 2); look((.0, -1.92, 1.34), (.0, -1.04, TOP), 47); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'sh', **{q: q for q in ('hc1', 'hc2', 'hc3', 'hc4', 'hc5', 'dy0', 'dy1')}); s.thing('pen', penhand('neha', (.26, -1.08)), catch=C, full=True); s.run(ONLY)
{f.__name__: f for f in (hud, hud2, nikh, clock3, wait, parade, umbs, cart, tim, hcard)}[ID]()
