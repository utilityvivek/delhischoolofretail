# First-Time Supervisor 4, "Rosters That Are Fair": every shot. Store: the staff room, and Ritu's home   python sup4.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'fair-roster'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 8, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
LOOK['nehasup'] = {**LOOK['neha'], 'badge': 'NehaSup'}; NK = 'nikhilstaff' # Neha with her new badge
LOOK['rituhome'] = {**{k: v for k, v in LOOK['ritu'].items() if k != 'badge'}, 'fit': 'kurti', 'top': '#C58A3C', 'trim': '#F3E6C6', 'print_': '#F6E4B8', 'leg': '#E6DCCB'}
# ---- at home
def tabl(): # two plates, and one stays empty
    s = S_(); homeroom(2.9); table(-1.05, 1.5, 5.2); P = [thali((x, -1.05, TOP), True, 1.18) for x in (-.56, .56)]; chair((-.62, .45, FLOOR + .35), 0, seat='#B0573A'); chair((.66, .45, FLOOR + .35), 0, seat='#B0573A'); area((-1.9, -2.7, 1.7), (0, -1.0, TOP), 1.1, 60, '#FFEBCB'); studio((0, 0, .6), .55); world(.36); look((.0, -4.05, 1.75), (0, -.95, TOP + .10), 55, (0, -1.0, TOP), 2.6); C = [o for o in s.all()]; A, B = [set(kids(q[1])) for q in P]; s.gone = A | B; s.background(1920); s.state('one', C, lambda: setattr(s, 'gone', set(B))); s.state('both', C, lambda: setattr(s, 'gone', set())); s.run(ONLY)
def homepair(): # Maa alone, and later the two of them
    s = S_(); homeroom(2.7); table(-1.10, 1.1, 6.); P = [thali((x, -1.12, TOP), True, .95) for x in (-1.05, 1.05)]; studio((0, 0, 1.1), 1.0); area((-1.6, -3.0, 2.0), (0, -1.1, TOP), 1.4, 34, '#FFEBCB'); world(.36); a = person('maa', (-1.08, .12, 0), 14, arms=('counter', 'down')); b = person('rituhome', (1.08, .12, 0), -14, arms=('down', 'counter')); a['look'] = .3; b['look'] = -.3; look((0, -10.4, 1.55), (0, 0, .92), 58, (0, -.3, 1.4), 1.9); C = [o for o in s.all()]; s.gone = set(kids(P[1][1])) | set(kids(b['R'])); s.background(1920); s.state('both', C, lambda: setattr(s, 'gone', set())); s.person(a, False, ('warm', 'sad', 'smile')); s.person(b, False, ('smile', 'warm')); s.run(ONLY)
# ---- the staff room
def askteam(): # who is free on Sunday?
    s = S_(); breakroom(poster=.02, lock=((2.95, 4),), board=-3.0); studio((0, 0, 1.0), 1.2); area((0, -7, 4), (0, 0, -.5), 6, 230, '#FFF3E0'); world(.40); s.background(1920)
    for n, x, y, yaw, arms in (('rohit', -.88, .55, 6, ('down', 'down')), ('ritu', .88, .55, -6, ('clasp', 'clasp')), ('priya', -2.24, 0, 14, ('down', 'down')), (NK, 2.24, 0, -14, ('down', 'down'))): s.person(person(n, (x, y, 0), yaw, arms=arms, happy=.4), True, ('calm', 'smile', 'sad', 'warm'))
    look((0, -12.0, 1.45), (.0, 0, 1.10), 62, (0, -.4, 1.4), 1.6); s.run(ONLY)
def maastore(): # the plates come to the store
    s = S_(); breakroom(poster=.35, lock=((2.4, 4),), board=-2.75); table(); [thali((x, -1.22, TOP), True, .95) for x in (-.42, .52)]; studio((0, 0, 1.1), 1.1); area((-1.6, -3.0, 2.0), (0, -1.1, TOP), 1.4, 30, '#FFEBCB'); world(.36); a = person('maa', (-1.25, .10, 0), 18, arms=('counter', 'down')); b = person('nehasup', (1.30, .10, 0), -18); a['look'] = .3; b['look'] = -.3; look((0, -10.4, 1.55), (0, 0, .92), 57, (0, -.3, 1.4), 1.9); s.background(1920); s.person(a, True, ('warm', 'calm', 'sad')); s.person(b, False, ('calm', 'worry', 'sad')); s.run(ONLY)
# ---- the papers
def sheet4(): # every sheet of this lesson
    s = S_(); topdown(); c = lay(card('sh', .82, .853, picture('sh', 'ro0', .7), None, .004, .006), 0, -1.0, .004, 2); look((.0, -1.92, 1.34), (.0, -1.04, TOP), 47); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'sh', **{q: q for q in ('ro0', 'ro1', 'nr0', 'nr1', 'nr2', 'ft0', 'ft1', 'rt1', 'rt2', 'rt3', 'rt4', 'hr0', 'hr1', 'hr2', 'hr3', 'ng0', 'ng1', 'ng2', 'hrc')}); s.thing('pen', penhand('neha', (.26, -1.08)), catch=C, full=True); s.run(ONLY)
def seven4(): # seven weeks side by side
    s = S_(); topdown(1.15); K = [lay(card(f'm{i}', .52, .609, picture('mi', 'mi0', .7), None, .004, .006), x, y, .004, a) for i, (x, y, a) in enumerate([(-.90 + .60 * i, -.62, (2, -1, 1, -2)[i]) for i in range(4)] + [(-.60 + .60 * i, -1.30, (-1, 2, -2)[i]) for i in range(3)])]; look((.0, -2.55, 1.98), (.0, -1.02, TOP), 47); s.background(1920); s.state('red', K, lambda: swap(MATS['mi'], 'mi1')); s.run(ONLY)
def cab4(): # the ride home
    s = S_(); W_ = M('ngw', '#33406B', .9); box('ngb', (30, .2, 14), (0, 5.2, 3.0), W_, 0); mesh('fl', [(-16, -14, FLOOR), (16, -14, FLOOR), (16, 5.2, FLOOR), (-16, 5.2, FLOOR)], [(0, 1, 2, 3)], M('road', '#4A5270', .35, .25), None, False); L_ = M('ngl', '#FFD58A', .4); q = L_.node_tree.nodes['Principled BSDF'].inputs; q['Emission Color'].default_value = lin('#FFC873'); q['Emission Strength'].default_value = .9; [box('ngv', (1.0, .06, 1.25), (x, 5.08, z), L_ if (i + j) % 3 else M('ngd', '#2F3A5E', .6), .02) for i, x in enumerate((-6.6, -4.9, -3.2, -1.5, .2, 1.9, 3.6, 5.3, 7.0)) for j, z in enumerate((1.75,))]; tube([(-4.4, 2.6, FLOOR), (-4.4, 2.6, 3.4), (-3.7, 2.4, 3.65)], .07, INK, None, res=6); blob((-3.6, 2.35, 3.58), (.26, .20, .12), L_, None); area((-3.6, 2.2, 3.3), (-2.6, 0, .6), .6, 150, '#FFCF85', 1.); q = cabcar((2.15, 1.6, FLOOR)); q.scale = (.86,) * 3; c = card('fsc', 5.2, .65, glow('fascia', 'fascia', .9)); c.location = (1.3, 5.02, 3.35); studio((-.6, 0, 1.2), .72); area((2.0, -3.6, 2.6), (2.0, 1.4, -1.0), 2., 110, '#C9D6FF'); world(.38, '#8D9CCB')
    for n, x, yaw, arms in (('ritu', -3.05, 14, ('clasp', 'clasp')), ('priya', -1.35, 4, ('clasp', 'clasp'))): s.person(person(n, (x, -.6, 0), yaw, full=True, arms=arms), False, ('calm', 'smile'))
    s.layers.insert(0, ('bg', 1920, [])); look((0, -13.6, 1.35), (.25, 0, .62), 56, (0, -.5, 1.2), 2.4); s.run(ONLY)
{f.__name__: f for f in (tabl, homepair, askteam, maastore, sheet4, seven4, cab4)}[ID]()
