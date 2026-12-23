# Respect at Work 6, "The First Hour": every shot. Store: department store, staff room   python resp6.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'first-hour'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

LOOK['senior'] = {**LOOK['stranger'], 'top': '#2C2F38', 'trim': '#24262C'}
def kir6(): # ten past five
    s = S_(); breakroom(poster=-.55, lock=((2.6, 4),), board=-3.15, clock='510'); table(); studio((0, 0, 1.1), 1.1); area((-1.6, -3.0, 2.0), (0, -1.1, TOP), 1.4, 30, '#FFEBCB'); world(.36); ck = [o for o in s.all() if o.name.startswith('ck')]; a = person('vikram', (-1.30, .10, 0), 20, arms=('counter', 'down')); b = person('kiran', (1.30, .10, 0), -20, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -10.4, 1.55), (0, 0, .94), 57, (0, -.3, 1.4), 1.9); s.background(1920); states(s, ck, 'clk510', t610='clk610'); s.person(a, True, ('worry', 'calm', 'warm')); s.person(b, True, ('worry', 'sad', 'calm', 'warm', 'smile')); s.run(ONLY)
def clo6(): # one hour back
    s = S_(); box('w', (30, .2, 16), (0, .3, 1.5), WALL, 0); cuff(None, (0, .10, 1.4), (0, -1, 0), 1.02, .20, INK, .08); c = card('ckf', 1.98, 1.98, picture('face', 'face', .4), None, .01, .99); c.location = (0, -.01, 1.4); hh = empty('hh'); mh = empty('mh'); hh.location = (0, -.05, 1.4); mh.location = (0, -.08, 1.4); box('h1', (.085, .02, .56), (0, 0, .22), INK, .02, hh); box('h2', (.060, .02, .84), (0, 0, .34), INK, .02, mh); disc(None, (0, -.10, 1.4), (0, -1, 0), .075, .04, LIME)
    def setm(k): m = 370 - 60 * k; hh.rotation_euler = (0, math.radians(m / 2), 0); mh.rotation_euler = (0, math.radians(m * 6), 0) # anticlockwise, from 6:10 to 5:10
    setm(0); framed(1.36, 1.75, (-3.05, .16, 1.55), picture('poster', 'poster', .4)); area((-2.6, -4.2, 3.4), (0, 0, 1.4), 2.2, 210, '#FFF0DC'); area((3.4, -3.6, 1.6), (0, 0, 1.4), 2, 50, '#DCE8FF'); world(.32); look((0, -9.0, 1.45), (-.35, 0, 1.38), 58, (0, 0, 1.4), 2.); s.background(1920); s.seq('back', kids(hh) + kids(mh), 24, setm); s.run(ONLY)
def roo6(): # in one room
    s = S_(); breakroom(poster=1.55, lock=((-5.6, 5),), board=None); table(-1.05, 1.0, 7.); studio((0, 0, 1.1), .86); world(.28, '#C9D0DC'); a = person('kiran', (.45, .10, 0), -10, arms=('clasp', 'clasp')); a['look'] = -.4; b = person('senior', (-1.95, -3.1, .12), 158, badge=False); look((0, -10.4, 1.50), (.10, 0, .96), 58, (.6, -.3, 1.3), 1.5); s.background(1920); s.person(a, False, ('worry', 'sad', 'calm')); s.thing('man', b['R'], full=True); s.run(ONLY)
def sun6(): # the committee takes over
    s = S_(); box('ow', (24, .1, 12), (0, 2.85, 1.6), M('ofw', '#D9DED2', .9), 0); mesh('fl', [(-14, -14, FLOOR), (14, -14, FLOOR), (14, 2.8, FLOOR), (-14, 2.8, FLOOR)], [(0, 1, 2, 3)], M('floor2', '#A99A86', .45, .08), None, False); framed(1.20, 1.545, (.02, 2.74, 2.0), picture('poster', 'poster', .4)); box('osh', (2.0, .40, .06), (2.75, 2.58, 1.15), OAK, .01); [box('obk', (.12, .28, .44 + .05 * (i % 3)), (2.05 + .15 * i, 2.56, 1.40 + .025 * (i % 3)), cloth(q), .01) for i, q in enumerate(('#3C567E', '#5E7F6B', '#C8973C', '#8F5C7A', '#3C567E', '#B0573A'))]; table(); [cup((x, -1.12, TOP), c, 1.3) for x, c in ((-.46, '#F1EDE2'), (.46, '#5FA89B'))]; area((0, -1.0, 5.2), (0, 2.8, 1.2), 4, 210, '#FFF6E6', 2.5); studio((0, 0, 1.1), 1.1); area((-1.6, -3.0, 2.0), (0, -1.1, TOP), 1.4, 30, '#FFEBCB'); world(.38); a = person('kiran', (-1.30, .10, 0), 20, arms=('counter', 'down')); b = person('sunita', (1.30, .10, 0), -20, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -10.4, 1.55), (0, 0, .92), 57, (0, -.3, 1.4), 1.9); s.background(1920); s.person(a, False, ('calm', 'warm', 'worry')); s.person(b, False, ('calm', 'warm')); s.run(ONLY)
def kic6(): # the same counter
    s = S_(); back(poster=-1.75); counter(); pos((2.35, -1.05, TOP), 14); studio((0, 0, 1.1), 1.08); a = person('kiran', (.05, 0, 0), 2, arms=('counter', 'down')); look((0, -10.4, 1.50), (.05, 0, .94), 60, (0, -.4, 1.3), 1.9); s.background(1920); s.person(a, False, ('calm', 'smile', 'sad')); s.run(ONLY)
{f.__name__: f for f in (kir6, clo6, roo6, sun6, kic6)}[ID]()
