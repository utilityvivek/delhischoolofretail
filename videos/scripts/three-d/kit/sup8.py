# First-Time Supervisor 8, "Read Three Numbers, Do One Thing": every shot. Store: fashion store   python sup8.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'three-numbers'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 8, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
LOOK['nehasup'] = {**LOOK['neha'], 'badge': 'NehaSup'}; NK = 'nikhilstaff' # Neha with her new badge
def demo(x0=-.95, x1=.95): box('dmt', (x1 - x0, .95, .09), ((x0 + x1) / 2, -1.05, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02); box('dmb', (x1 - x0 - .16, .80, 1.9), ((x0 + x1) / 2, -1.05, TOP - 1.04), INK, .02)
EAR = ((.60, -.30, 1.02), (-.10, .05, 1), (1, -.45, 0), 'hold')
EAR = ((.60, -.30, 1.02), (-.10, .05, 1), (1, -.45, 0), 'hold')
def earphone(a, x): h = empty('kp', a['R']); box('phb', (.06, .30, .60), (0, 0, 0), BLACK, .02, h, 5); h.location = (x, -.34, 1.27); h.rotation_euler = (math.radians(-14), 0, math.radians(-8)); return h

LOOK['doctor'] = {**{k: v for k, v in LOOK['harpreet'].items() if k not in ('beard', 'kada', 'badge')}, 'hair': 'side', 'skin': 1, 'glasses': 1, 'top': '#F3F5F4', 'trim': '#E4E9E7', 'inner': '#6FA0B4', 'watch': 1}
LOOK['papa'] = {**{k: v for k, v in LOOK['sharmaji'].items() if k not in ('glasses', 'watch')}, 'skin': 1, 'top': '#A9C6D3', 'trim': '#8FB3C2'}
def call8(): # the area manager is on the phone
    s = S_(); fashion(poster=-1.75, rails=((.9, 6.6), (-6.6, -3.0))); studio((0, 0, 1.1), 1.08); world(.36); a = person('nehasup', (.05, 0, 0), 2, arms=('down', EAR)); earphone(a, .535); look((0, -8.8, 1.38), (.05, 0, 1.0), 62, (0, -.5, 1.2), 1.8); s.background(1920); s.person(a, True, ('calm', 'worry', 'smile', 'warm')); s.run(ONLY)
def monitor(loc, w, file): g = empty('mon'); g.location = loc; h = w * .5624; box('mnb', (w + .12, .12, h + .12), (0, 0, 0), M('mnm', '#E9ECEA', .4, .3), .05, g, 6); c = card('mnc', w, h, glow('mns', file, .9), g, .004, .02); c.location = (0, -.066, 0); return c
def ward(): # a hospital room, in the evening
    y = 2.8; box('hpw', (24, .1, 12), (0, y + .05, 1.6), M('hpw', '#D5E6E3', .9), 0); box('hpr', (24, .06, .16), (0, y - .02, .55), M('hpr', '#8FB9B3', .6), .01); mesh('fl', [(-14, -14, FLOOR), (14, -14, FLOOR), (14, y, FLOOR), (-14, y, FLOOR)], [(0, 1, 2, 3)], M('fhp', '#B9C7C4', .3, .2), None, False); area((0, -1.2, 5.4), (0, y, 1.2), 5, 230, '#F4FBFF', 3.)
def hosp8(): # two evenings after the call
    s = S_(); ward(); X = -.75; monitor((1.86, 2.62, 2.44), 1.30, 'mo4'); W_ = M('bdf', '#EDF1F0', .4, .2); box('bdh', (2.0, .12, 2.0), (X, 1.05, .70), M('bdh', '#7FA9A4', .5), .08, None, 6); box('bdp', (1.45, .34, 1.0), (X, .72, .98), M('plw', '#FAFBFA', .9), .16, None, 8); box('bdm', (1.95, 3.2, .34), (X, -.95, -.62), W_, .06, None, 5); box('bdb', (2.02, 2.7, .30), (X, -1.15, -.40), cloth('#7FB0B8'), .13, None, 8); box('bdt', (2.04, .42, .32), (X, -.02, -.39), M('plw', '#FAFBFA', .9), .13, None, 8)
    tube([(-2.35, 1.5, FLOOR), (-2.35, 1.5, 2.75), (-2.10, 1.5, 2.82)], .03, STEEL, None, res=6); box('ivb', (.28, .10, .46), (-2.08, 1.5, 2.50), M('ivb', '#DDEFF5', .15, .5), .05, None, 6)
    studio((0, 0, 1.1), 1.0); world(.42, '#E3EEF2'); p = person('papa', (X, .15, -.10), 4, happy=.4); b = person('nehasup', (1.02, .30, 0), 14, full=True, arms=('clasp', 'clasp')); c = person('doctor', (2.62, -.10, 0), -20, full=True); b['look'] = -.3; c['look'] = -.35
    st_ = M('stm', '#2B3245', .4, .3); tube([(-.21, .06, 1.02), (-.25, -.18, .98), (-.22, -.40, .80), (-.12, -.50, .45), (-.02, -.52, .22)], .022, st_, c['R'], res=8); tube([(.21, .06, 1.02), (.25, -.18, .98), (.22, -.40, .80), (.20, -.50, .50)], .022, st_, c['R'], res=8); disc(c['R'], (-.02, -.545, .18), (0, -1, 0), .07, .03, STEEL)
    look((0, -12.0, 1.50), (.15, 0, .92), 59, (0, -.3, 1.3), 2.2); s.background(1920); s.person(p, False, ('calm', 'smile')); s.person(b, True, ('calm', 'warm', 'worry')); s.person(c, False, ('calm', 'smile')); s.run(ONLY)
def moni8(): # three numbers, and one of them is not all right
    s = S_(); ward(); g = monitor((0, 2.0, 1.15), 3.2, 'mo0'); tube([(0, 2.1, FLOOR), (0, 2.1, .3)], .08, STEEL, None, res=8); studio((0, 1.6, 1.2), .30); world(.30, '#DDEAF0'); look((0, -4.6, 1.30), (0, 2.0, 1.12), 58, (0, 2.0, 1.2), 2.8); s.background(1920); states(s, [g], 'mns', mo1='mo1', mo2='mo2', mo3='mo3', mo4='mo4'); s.run(ONLY)
def serve8(): # what each number asks for
    s = S_(); fashion(poster=.0, rails=((1.35, 6.6), (-6.6, -1.35))); demo(-1.15, 1.15); studio((0, 0, 1.0), 1.12); world(.36); A = folded(cloth('#5E7F6B'), .62, .46, 3); turn_(A, (-.62, -1.10, TOP), 6); B = folded(cloth('#8E2F4A'), .66, .48, 3); turn_(B, (.10, -1.10, TOP), -5); gb = box('gbd', (.68, .06, .20), (0, -.20, .097), GOLD, .01, B); o0 = set(col.objects); bag(.78, -1.02, TOP, '#1C1E24', .70); kc = set(col.objects) - o0; a = person('priya', (-1.72, 0, 0), 26, full=True, arms=('down', 'explain')); b = person('anjali', (1.72, 0, 0), -26, full=True); a['look'] = .3; b['look'] = -.3; look((0, -12.0, 1.45), (0, 0, 1.0), 60, (0, -.3, 1.3), 2.0)
    AL = [o for o in s.all()]; kb = set(kids(B)); s.gone = kb | kc; s.background(1920); s.state('better', AL, lambda: setattr(s, 'gone', set(kc))); s.state('match', AL, lambda: setattr(s, 'gone', set())); s.person(a, False, ('smile', 'calm', 'warm')); s.person(b, False, ('calm', 'smile', 'worry')); s.run(ONLY)
def trial8(): # nobody waits alone
    s = S_(); fashion(poster=.02, rails=((3.2, 6.6), (-6.6, -3.4))); box('trb', (4.9, .5, .16), (0, 2.9, 3.12), M('trb', '#8A5A36', .4, .2), .03); [curtain(x - .62, x + .62, FLOOR + .1, 3.0, 2.75, c, 7) for x, c in ((-1.72, '#8F5C7A'), (1.72, '#8F5C7A'))]; studio((0, 0, 1.0), 1.12); world(.36); a = person('rohit', (-1.60, 0, 0), 24, full=True, arms=('down', 'explain')); b = person('meera', (1.60, 0, 0), -24, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -12.0, 1.45), (0, 0, 1.0), 60, (0, -.3, 1.3), 2.0); s.background(1920); s.person(a, False, ('smile', 'calm', 'warm')); s.person(b, False, ('calm', 'smile', 'worry')); s.run(ONLY)
def bord8(): # one number, one action
    s = S_(); breakroom(poster=-3.35, lock=(), board=None); box('wbf', (3.16, .08, 2.14), (1.02, 2.72, 1.42), STEEL, .03); c = card('wbd', 3.0, 2.0, picture('wbd', 'bd0', .5), None, .006, .02); c.location = (1.02, 2.66, 1.42); box('wbt', (2.0, .16, .05), (1.02, 2.62, .33), STEEL, .01); studio((-.6, 0, 1.1), 1.05); world(.40); a = person('nehasup', (-1.62, 0, 0), 14, arms=('down', 'offer')); a['look'] = .15; look((0, -10.2, 1.45), (.05, 0, 1.12), 58, (-.4, -.3, 1.3), 2.8); s.background(1920); states(s, [c], 'wbd', bd1='bd1', bd2='bd2'); s.person(a, True, ('calm', 'warm', 'smile')); s.run(ONLY)
{f.__name__: f for f in (call8, hosp8, moni8, serve8, trial8, bord8)}[ID]()
