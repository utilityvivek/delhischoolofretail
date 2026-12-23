# First-Time Supervisor 7, "When Tempers Rise": every shot. Store: department store   python sup7.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'tempers-rise'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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
LOOK['stranger'] = {**{k: v for k, v in LOOK['arjun'].items() if k not in ('zip', 'inner')}, 'fit': 'tee', 'top': '#3A3040', 'trim': '#2A2230', 'skin': 1} # a voice and a back, never a face
def fight7(): # two people, both of them right
    s = S_(); storefloor(-4); studio((0, 0, 1.0), 1.12); world(.36); person('anjali', (-.55, 3.4, 0), 14, happy=-.45, full=True); person('arjun', (.95, 3.6, 0), -10, happy=-.45, full=True); a = person('priya', (-1.62, 0, 0), 30, arms=('down', 'explain')); b = person(NK, (1.62, 0, 0), -30, arms=('explain', 'down')); a['look'] = .4; b['look'] = -.4; look((0, -12.0, 1.45), (0, 0, 1.02), 61, (0, -.3, 1.3), 2.0); s.background(1920); s.person(a, True, ('stern', 'sad', 'calm', 'smile')); s.person(b, True, ('stern', 'sad', 'calm', 'smile')); s.run(ONLY)
def lis7(): # one after the other
    s = S_(); stockroom(); studio((0, 0, 1.2), 1.0); world(.34, '#DCE4EE'); a = person('nehasup', (-1.24, 0, 0), 24); b = person('priya', (1.24, 0, -.02), -24, arms=('clasp', 'clasp')); a['look'] = .35; b['look'] = -.35; look((0, -9.8, 1.42), (0, 0, 1.10), 60, (0, -.4, 1.4), 1.6); s.background(1920); s.person(a, False, ('calm', 'warm')); s.person(b, False, ('sad', 'calm', 'warm')); s.run(ONLY)
def man7(): # nine at night: a stranger at the counter
    s = S_(); behind(poster=1.75); counter(-5, 5, -1.72, -.62); pos((2.5, -1.1, TOP), 14); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 90, '#FFE4BE', 2.5); studio((0, 0, 1.1), .72); world(.20, '#A8B2D4'); a = person('nehasup', (.55, 0, 0), -6); b = person('stranger', (-1.75, -3.1, .12), 158, badge=False); look((0, -10.4, 1.50), (.05, 0, .98), 58, (.5, -.3, 1.3), 1.5); s.background(1920); s.person(a, False, ('worry', 'calm')); s.thing('man', b['R'], full=True); s.run(ONLY)
def fallen7(): # the display stand
    s = S_(); storefloor(-3); mesh('flr', [(-8, -8, -1.2), (8, -8, -1.2), (8, 5, -1.2), (-8, 5, -1.2)], [(0, 1, 2, 3)], M('fl7', '#B99F82', .35, .1), None, False); studio((0, 0, .2), .8); area((-1.6, -2.6, 2.6), (0, 0, -.8), 1.4, 90, '#FFE7C4'); world(.28)
    def stand(t): # its own origin is on the floor
        g = empty('dst'); [box('dp', (.07, .07, 1.9), (x, 0, .95), INK, .01, g) for x in (-.62, .62)]; [box('ds', (1.4, .52, .06), (0, 0, z), OAK, .012, g) for z in (.10, .72, 1.34)]; box('dh', (1.4, .06, .30), (0, .05, 1.98), LIME, .02, g); return g
    A = stand(0); A.location = (.05, .15, -1.2); o0 = set(col.objects); [stock(-.45 + .30 * i, .12, -1.2 + z + .03, (i + j) % 4, .40) for j, z in enumerate((.10, .72, 1.34)) for i in range(4)]; up = [o for o in col.objects if o not in o0] + kids(A)
    B = stand(1); B.location = (-.75, -.15, -.94); B.rotation_euler = (0, math.radians(84), math.radians(12)); r = np.random.RandomState(7); dn = kids(B)
    for i, (px, py, pa) in enumerate(((-2.02, -.10, 62), (-1.75, -1.02, 20), (-.88, -1.18, 95), (-.02, -1.02, 118), (.82, -1.24, 70), (1.02, -.36, 24), (1.72, -.72, 128), (1.66, .20, 80), (-2.25, -1.42, 100), (2.35, -1.30, 40))): o1 = set(col.objects); stock(0, 0, 0, i % 4, .40); n = [o for o in col.objects if o not in o1 and not o.parent]; e = empty('rl'); [setattr(o, 'parent', e) for o in n]; e.location = (px, py, -1.2 + .066); e.rotation_euler = (math.radians(90), 0, math.radians(pa)); dn += kids(e)
    look((0, -5.6, 1.10), (.05, 0, -.42), 50, (0, -.2, -.6), 2.6); C = [o for o in s.all()]; s.gone = set(up); s.background(1920); s.state('up', C, lambda: setattr(s, 'gone', set(dn))); s.run(ONLY)
def nikb7(): # Nikhil waits in the break room
    s = S_(); breakroom(poster=-1.55, lock=((1.5, 6),), board=None); studio((0, 0, 1.1), 1.1); world(.38); a = person(NK, (.05, 0, 0), -4, arms=('clasp', 'clasp')); look((0, -8.8, 1.38), (.05, 0, .96), 58, (0, -.5, 1.2), 1.8); s.background(1920); s.person(a, False, ('calm', 'smile', 'sad')); s.run(ONLY)
def pair7(): # the same two, and Neha
    s = S_(); storefloor(-4); studio((0, 0, 1.0), 1.12); world(.36); c = person('nehasup', (0, .85, 0), 0, full=True); a = person('priya', (-1.62, 0, 0), 16, full=True, arms=('clasp', 'clasp')); b = person(NK, (1.62, 0, 0), -16, full=True); look((0, -12.0, 1.45), (0, 0, 1.02), 61, (0, -.3, 1.3), 2.0); s.background(1920); s.person(c, False, ('warm', 'calm')); s.person(a, False, ('smile', 'calm')); s.person(b, False, ('smile', 'calm')); s.run(ONLY)
def pcall7(): # three things for 112
    s = S_(); stockroom(); studio((0, 0, 1.1), 1.0); world(.32, '#DCE4EE'); a = person('priya', (.05, 0, 0), 2, arms=('down', EAR)); h = empty('kp', a['R']); box('phb', (.06, .30, .60), (0, 0, 0), BLACK, .02, h, 5); h.location = (.575, -.34, 1.27); h.rotation_euler = (math.radians(-14), 0, math.radians(-8)); look((0, -8.8, 1.38), (.05, 0, 1.02), 64, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, True, ('worry', 'calm')); s.run(ONLY)
def exit7(): # everybody out by the other door
    s = S_(); indoor(sign=False, night=True); area((0, -5, 4.6), (0, -1, .4), 5, 200, '#FFE9C8', 3.); studio((0, -1, 1.2), .9); world(.28); a = person(NK, (-1.55, -1.6, 0), 26, arms=('down', 'offer')); b = person('sharmaji', (.55, -1.4, 0), -20, arms=('clasp', 'clasp')); c = person('anjali', (2.05, -1.9, 0), -26); a['look'] = .3; look((0, -12.4, 1.42), (.1, 0, 1.0), 60, (0, -1.6, 1.2), 2.2); s.background(1920); s.person(b, False, ('worry', 'calm')); s.person(a, False, ('calm', 'worry')); s.person(c, False, ('worry', 'calm')); s.run(ONLY)
{f.__name__: f for f in (fight7, nikb7, pair7, lis7, man7, fallen7, pcall7, exit7)}[ID]()
