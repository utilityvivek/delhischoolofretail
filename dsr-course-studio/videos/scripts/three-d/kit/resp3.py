# Respect at Work 3, "When the Person Is a Customer": every shot. Store: electronics store   python resp3.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'customer-line'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def shop3(): electro(poster=-2.05, tvs=((3.1, 'tv_hill'), (-5.4, 'tv_city'))); counter(-5, 5, -1.72, -.62); pos((3.42, -1.0, TOP), 14); studio((0, 0, 1.1), 1.05); world(.34, '#DDE6F2')
def man3(s): b = person('stranger', (-1.95, -3.1, .12), 158, badge=False); return b
def rit3(): # Ritu's counter, every Saturday
    s = S_(); shop3(); a = person('ritu', (.45, 0, 0), -8, arms=('down', 'down')); a['look'] = -.3; c = person('priya', (2.12, .15, 0), -16); c['look'] = -.45; b = man3(s); look((0, -10.8, 1.50), (.15, 0, .98), 58, (.6, -.3, 1.3), 1.6); AL = [o for o in s.all()]; s.gone = set(kids(c['R'])); s.background(1920); s.state('two', AL, lambda: setattr(s, 'gone', set())); s.person(c, False, ('calm', 'warm')); s.person(a, True, ('smile', 'worry', 'sad', 'calm')); s.thing('man', b['R'], full=True); s.run(ONLY)
def har3(): # and today, somebody else stands there
    s = S_(); shop3(); a = person('harpreet', (.55, 0, 0), -10); a['look'] = -.35; b = man3(s); look((0, -10.8, 1.50), (.15, 0, .98), 58, (.6, -.3, 1.3), 1.6); s.background(1920); s.person(a, True, ('calm', 'stern', 'warm')); s.thing('man', b['R'], full=True); s.run(ONLY)
def hr3(): # one question
    s = S_(); stockroom(); studio((0, 0, 1.2), 1.0); world(.34, '#DCE4EE'); a = person('harpreet', (-1.26, 0, 0), 24); b = person('ritu', (1.26, 0, -.02), -24, arms=('clasp', 'clasp')); a['look'] = .35; b['look'] = -.35; look((0, -10.0, 1.44), (0, 0, 1.12), 60, (0, -.4, 1.4), 1.6); s.background(1920); s.person(a, True, ('calm', 'warm', 'smile')); s.person(b, True, ('worry', 'sad', 'calm', 'warm')); s.run(ONLY)
def mee3(): # somebody saw everything
    s = S_(); electro(poster=.02, tvs=((-3.3, 'tv_sea'), (3.4, 'tv_hill'))); studio((0, 0, 1.2), 1.05); world(.36, '#DDE6F2'); a = person('meera', (-1.26, 0, 0), 24, arms=('clasp', 'clasp')); b = person('harpreet', (1.26, 0, 0), -24); a['look'] = .35; b['look'] = -.35; look((0, -10.0, 1.42), (0, 0, 1.10), 60, (0, -.4, 1.4), 1.6); s.background(1920); s.person(a, True, ('calm', 'warm', 'smile')); s.person(b, False, ('calm', 'warm', 'smile')); s.run(ONLY)
{f.__name__: f for f in (rit3, har3, hr3, mee3)}[ID]()
