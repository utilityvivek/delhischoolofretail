# Grocery 4, "Clean Hands, Clean Store": every shot. Store: supermarket   python grc4.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'clean-hands'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

GRN = lambda: M('grn', '#8FE02A', .5, .2)
def hprint(loc, k=1., yaw=0, tilt=0, roll=0): # the mark of a hand
    g = empty('hpr'); g.location = loc; g.scale = (k,) * 3; g.rotation_euler = (math.radians(tilt), math.radians(roll), math.radians(yaw)); m = GRN(); blob((0, 0, 0), (.070, .010, .075), m, g, seg=24, rings=12); [blob((x, 0, z), (.017, .009, l), m, g, (0, math.radians(a), 0), seg=14, rings=9) for x, z, l, a in ((-.056, .115, .045, -14), (-.020, .135, .053, -4), (.020, .134, .052, 5), (.056, .112, .044, 15), (.098, .020, .040, 55))]; return set(kids(g))
def gre4(): # nine in the morning
    s = S_(); produce(poster=-2.45, sign=None); light2(); a = person('vikram', (.0, 0, 0), 0, full=True, arms=('down', 'wave')); blob((.885, -.425, 1.095), (.088, .026, .100), GRN(), a['R']); [blob((.885 + x, -.412, 1.27 + z), (.022, .020, .060), GRN(), a['R'], (0, math.radians(q), 0), seg=14, rings=9) for x, z, q in ((-.052, -.01, -9), (-.017, .012, -3), (.018, .010, 4), (.053, -.012, 11))]; look((0, -9.6, 1.45), (.12, 0, 1.12), 58, (0, -.5, 1.3), 2.0); s.background(1920); s.person(a, True, ('calm', 'warm', 'worry')); s.run(ONLY)
def pnt4(): # twenty-six places
    s = S_(); aisle(3.4, poster=None, spans=((-6.4, 6.4),)); counter(-5, 5, -1.9, .2); P = []; X = lambda i: -1.72 + .69 * i; Y = -.95
    box('pdr', (.52, .10, 1.10), (X(0), Y + .1, TOP + .55), M('pdr', '#23404A', .4, .3), .02); tube([(X(0) + .14, Y + .02, TOP + .30), (X(0) + .14, Y - .10, TOP + .34), (X(0) + .14, Y - .10, TOP + .78), (X(0) + .14, Y + .02, TOP + .82)], .030, STEEL, None, res=8); P.append(hprint((X(0) - .08, Y + .035, TOP + .62), 1.15))
    [tube([(X(1) + a, Y + .1, TOP), (X(1) + a, Y + .02, TOP + .62)], .022, STEEL, None, res=6) for a in (-.24, .24)]; tube([(X(1) - .28, Y, TOP + .64), (X(1) + .28, Y, TOP + .64)], .045, M('trh', '#C6402E', .5, .3), None, res=8); P.append(hprint((X(1), Y - .042, TOP + .60), .9))
    pos((X(2), Y + .05, TOP), 0, k=.62); P.append(hprint((X(2) + .10, Y - .10, TOP + .46), 1.0, tilt=-8)); gi('apple', vg('apple'), (X(3), Y - .1, TOP + .21), 2.2); P.append(hprint((X(3), Y - .355, TOP + .20), 1.15)); gput('bread', (X(4) + .02, Y, TOP), 1.12, 0); P.append(hprint((X(4) + .05, Y - .168, TOP + .22), 1.1)); gput('juice', (X(5), Y - .05, TOP), 1.55, 0); P.append(hprint((X(5), Y - .185, TOP + .25), 1.0))
    area((-1.8, -3.4, 1.8), (0, -1.0, .2), 1.2, 70, '#FFF6E8'); studio((0, -1, .5), .55); world(.38); look((0, -6.6, .85), (0, -.95, .12), 47, (0, -1.1, .3), 2.6); AL = [o for o in s.all()]; g = lambda n: set().union(*P[n:]) if n < 6 else set(); s.gone = g(0); s.background(1920); [s.state(f'p{n}', AL, lambda n=n: setattr(s, 'gone', g(n))) for n in (1, 2, 3, 4, 5, 6)]; s.run(ONLY)
def was4(): # twenty seconds
    s = S_(); box('w', (30, .2, 16), (0, 2.3, 1.5), M('tlw', '#E3EEF0', .2, .5), 0); m = M('tln', '#C4D6DA', .6); [box('tl', (30, .012, .018), (0, 2.195, z), m, 0) for z in np.arange(-1.6, 3.6, .52)]; [box('tl', (.018, .012, 8), (x, 2.195, 1), m, 0) for x in np.arange(-5.2, 5.3, .52)]; smfloor(2.2); box('snk', (3.4, 1.0, .10), (0, -1.0, TOP - .05), M('snk', '#F4F6F6', .2, .6), .03); box('snb', (3.4, .96, 1.2), (0, -.98, TOP - .70), M('snb', '#BFD0D4', .5), .02); lathe('bas', [(0, .005), (.46, .012), (.54, .10), (.60, .115), (.60, .135), (.52, .135), (.44, .04), (0, .03)], M('basn', '#FFFFFF', .12, .8), None, 48).location = (0, -1.05, TOP); tube([(.0, -.58, TOP), (.0, -.58, TOP + .52), (.0, -.66, TOP + .60), (.0, -.86, TOP + .58), (.0, -.92, TOP + .50)], .035, STEEL, None, res=10); lathe('sop', [(0, 0), (.10, 0), (.10, .26), (.05, .30), (.03, .36), (0, .36)], M('sopm', '#8FE02A', .2, .6), None, 28).location = (.88, -1.0, TOP); tube([(.88, -1.0, TOP + .36), (.88, -1.12, TOP + .38)], .018, WHITE, None, res=6); box('ptd', (.60, .22, .62), (-1.75, 2.05, 1.35), M('ptdm', '#DDE3E4', .3, .5), .04); box('ptp', (.34, .02, .20), (-1.75, 1.93, 1.02), WHITE, .004); framed(1.10, 1.42, (1.95, 2.15, 1.75), picture('poster', 'poster', .4))
    o0 = set(col.objects); W_ = M('wtr', '#BFE4F2', .05, .9); tube([(0, -.92, TOP + .50), (0, -.92, TOP + .04)], .022, W_, None, res=8); X = set(col.objects) - o0; studio((0, 0, 1.0), 1.1); world(.42, '#EAF4F6'); a = person('vikram', (.0, .12, 0), 0, arms=(((.150, -.90, -.16), (-.90, -.20, -.20), (.05, -1, .15), 'relax'),) * 2); r = np.random.RandomState(2); [blob((r.uniform(-.17, .17), -.98 + r.uniform(-.08, .05), -.13 + r.uniform(-.09, .10)), (.045 + .03 * r.uniform(),) * 3, M('foam', '#FFFFFF', .5, .2), a['R'], seg=14, rings=9) for _ in range(20)]; look((0, -9.2, 1.70), (0, 0, .88), 56, (0, -.7, .9), 2.0); AL = [o for o in s.all()]; s.background(1920); s.person(a, False, ('calm', 'warm')); s.run(ONLY)
def kir4(): # she came to work all the same
    s = S_(); aisle(); light2(); a = person('vikram', (-1.66, 0, 0), 26, full=True, arms=('down', 'down')); b = person('kiran', (1.66, 0, 0), -26, full=True, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; cam2(); s.background(1920); s.person(a, True, ('worry', 'warm', 'calm')); s.person(b, True, ('sad', 'worry', 'calm')); s.run(ONLY)
{f.__name__: f for f in (gre4, pnt4, was4, kir4)}[ID]()
