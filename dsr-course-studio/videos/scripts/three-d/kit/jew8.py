# Kit file for "Weddings and Families" (Jewellery: Sell With Trust, lesson 8). python3 jew8.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "weddings-and-families"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit"): exec(open(f"{HERE}/{q}.py").read())
def plainbags(): m = M('lgc', '#FBF1DE', .7); [o.data.materials.__setitem__(0, m) for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith('lg')]   # bags from other shops: no lime, it would call the eye
def eye(v): return lambda a: a.__setitem__('look', v)   # where somebody looks: -1 left, 1 right
def desk_(y=-1.30, z=TOP): box('ctb', (12, 1.25, .10), (0, y, z - .05), OAK, .03); box('ctc', (12, 1.12, 2.4), (0, y + .02, z - 1.30), INK, .02); area((0, -4.6, 1.8), (0, y, z), 1.4, 34, '#FFF3E0')
def fam_(W, lens, tgt, k): # the family behind one necklace, seen from the staff's side
    s = S_(); floor_(-3.5); studio((0, 0, 1.2), 1.15); desk_(); haar_((0, -1.35, TOP), 'mid', k); P = []
    for w, x, y, a, e in W: p = folk(w, (x, .30, 0), y, arms=a, full=True); p['look'] = e; P.append(p)
    look((0, -10.4, 1.55), (0, 0, tgt), lens, (0, .2, 1.4), 1.6); s.background(1920); [s.person(p, False, ('calm', 'smile', 'worry')) for p in P]; s.run(ONLY)
def fam4(): fam_((('bua', -2.42, 16, ('down', 'chest'), .5), ('nandini', -.84, 6, ('clasp', 'clasp'), .2), ('gopal', .84, -6, ('clasp', 'clasp'), -.2), ('meenal', 2.42, -16, ('clasp', 'clasp'), -.5)), 47, .90, 1.75)
def fam5(): fam_((('nandini', -2.95, 24, ('clasp', 'clasp'), .7), ('bua', -1.50, 14, ('clasp', 'clasp'), .7), ('savitri', 0, 0, ('clasp', 'clasp'), 0), ('gopal', 1.50, -14, ('clasp', 'clasp'), -.7), ('meenal', 2.95, -24, ('clasp', 'clasp'), -.7)), 42, 1.06, 1.45)
def trs8(): # tray after tray
    s = S_(); counter_(); G_ = [haar_((x, y, TOP), st, k, r, c) for x, y, st, k, r, c in ((-.42, -.70, 'mid', .92, 4, '#EFE7D8'), (.42, -.70, 'heavy', .92, -4, '#5E3444'), (-1.24, -.78, 'light', .92, 8, '#5E3444'), (1.24, -.78, 'old', .92, -8, '#EFE7D8'), (0, -1.36, 'light', .92, 0, '#5E3444'), (-.84, -1.42, 'heavy', .92, 5, '#EFE7D8'), (.84, -1.42, 'mid', .92, -5, '#5E3444'), (-1.62, -1.46, 'old', .92, 9, '#5E3444'), (1.62, -1.46, 'heavy', .92, -9, '#EFE7D8'))]; A_ = [kids(g) for g in G_]; al = [o for q in A_ for o in q]; st = lambda n: set(o for q in A_[n:] for o in q)
    s.gone = st(2); look((0, -5.3, 1.05), (0, -1.05, .13), 45, (0, -1.1, .1), 6); s.background(1920); [s.state(n, al, lambda k=k: setattr(s, 'gone', st(k))) for n, k in (('b', 4), ('c', 7), ('d', 9))]; s.run(ONLY)
def chair_(x, y, z, yaw=0): g = empty('chr', None, (x, y, z)); g.rotation_euler = (0, 0, math.radians(yaw)); V_ = M('chv', '#6E8F86', .9, sheen=.4, bumps=CLOTH); W_ = oak('oakc', '#7A5236', '#9A6E4C', '#8A6042'); box('ch1', (1.62, .24, 1.75), (0, .52, .28), V_, .11, g, 6); box('ch2', (1.70, 1.20, .30), (0, -.05, -.86), V_, .10, g, 6); [box('ch3', (.12, .12, 2.6), (q * .84, .52, -.35), W_, .02, g) for q in (-1, 1)]; [box('ch4', (.13, 1.05, .10), (q * .88, -.02, -.28), W_, .03, g) for q in (-1, 1)]; return g
def heap_(x, y, z): [bag(x + a, y + b, z + c, q, k) for a, b, c, q, k in ((-.56, -.62, -1.22, '#E8B4A0', .92), (.58, -.64, -1.22, '#A9C7D6', .92), (.02, -.78, -1.30, '#EFD9A7', .98), (-1.12, -.40, -1.78, '#C9B6DA', 1.0), (1.14, -.42, -1.78, '#B9D3B0', 1.0), (-.34, -1.06, -1.95, '#D98E7A', .95), (.44, -1.08, -1.95, '#8FB3C9', .95))]
def savc(): # nobody has asked her anything: she sits with everybody's bags
    s = S_(); floor_(-3.5); studio((0, 0, .9), 1.15); chair_(0, 0, -.10); a = folk('savitri', (0, 0, -.42), 0, arms=('clasp', 'clasp'), full=True); heap_(0, 0, .0); plainbags(); look((0, -10.2, 1.10), (0, 0, .24), 54, (0, -.4, 1.0), 1.5); s.background(1920); s.person(a, False, ('calm', 'smile', 'sad')); s.run(ONLY)
def glan(): # after every necklace, one look at her mother
    s = S_(); floor_(-3.5); studio((0, 0, 1.2), 1.1); chair_(-1.62, 1.9, -.05, 26); b = folk('savitri', (-1.62, 1.9, -.37), 26, arms=('clasp', 'clasp'), full=True); heap_(-1.62, 1.9, .05); plainbags(); a = folk('meenal', (.80, -.6, 0), -46, arms=('down', 'down'), full=True); a['look'] = -1.0; look((0, -9.6, 1.46), (-.06, 0, 1.16), 72, (.7, -1.0, 1.5), 1.4); s.background(1920); s.person(a, False, ('calm', 'warm', 'sad')); s.person(b, False, ('calm',)); s.run(ONLY)
def meec(): close_('meenal', ('smile', 'calm', 'sad', 'warm', 'ask'))
def savf(): close_('savitri', ('calm', 'ask', 'smile', 'warm', 'sad'))
def saleTM(): two_('tara', 'meenal', ('ask', 'smile', 'warm', 'calm'), ('smile', 'calm', 'sad', 'warm'), lambda: haar_((0, -.66, TOP), 'old', .84), ('down', 'offer'), ('clasp', 'clasp'), (True, True))
def oldph(): # the wedding photograph: 25 years ago
    s = S_(); box('ow', (18, .1, 10), (0, 2.4, 1.2), M('owl', '#B9A88E', .95)); curtain(-4.2, -1.9, 2.2, '#8E7A62', 3.4); curtain(1.9, 4.2, 2.2, '#8E7A62', 3.4); studio((0, 0, 1.3), 1.05); world(.36); a = folk('gopaly', (-.66, .10, 0), 9, arms=('down', 'down')); b = folk('savitriy', (.62, -.02, 0), -8, arms=('clasp', 'clasp')); [gb.__setitem__('look', 0) for gb in (a, b)]; look((0, -9.0, 1.40), (0, 0, 1.16), 74, (0, -.4, 1.5), 3); s.background(1600); s.run(ONLY)
def oldp(): # her necklace, in the old photograph
    s = S_(); topt(.95); box('alb', (2.32, 1.42, .05), (0, -1.0, TOP + .025), M('alb', '#3B2A26', .85, sheen=.3), .02); c = lay(card('pl', 1.66, .934, picture('pl', 'jw8_old', .55), None, .006, .010), 0, -1.0, .056, 0); W_ = M('alw', '#F6EFDF', .9); [lay(card('abw', 1.80, 1.074, W_, None, .004, .012), 0, -1.0, .052, 0)]; [box('acn', (.17, .17, .012), (q * .83, -1.0 + r * .467, TOP + .064), M('acn', '#2A1F1C', .7), .004).__setattr__('rotation_euler', (0, 0, math.radians(45))) for q in (-1, 1) for r in (-1, 1)]; bpy.context.scene.objects['pl'].parent if False else None
    look((-.0, -2.35, 1.42), (.0, -1.02, TOP), 47); s.background(1920); s.run(ONLY)
def cow2(): # the first two cows of the dairy
    s = S_(); yard_(); cow_((-2.10, 1.20, FLOOR), 6, 1.40); cow_((2.85, 1.70, FLOOR), 174, 1.38, c='#E9D9C2', patch='#7A4A30', turn=-58); can_((.42, .10, FLOOR), .90, 10); sunlight((0, 0, .4), 1.05); look((0, -10.8, .80), (.36, 0, -.30), 41, (0, .6, 0), 1.8); s.background(1920); s.run(ONLY)
def cow3(): # three cows, in their marigolds
    s = S_(); yard_(); cow_((-2.62, 1.30, FLOOR), -52, 1.42, garl=True, turn=34); cow_((.42, 1.10, FLOOR), -78, 1.46, c='#E9D9C2', patch='#7A4A30', garl=True, turn=12); cow_((3.52, 1.40, FLOOR), -128, 1.42, patch='#4A3A34', garl=True, turn=-34); garland(-6.0, -2.1, 2.45, 4.5, .35, 24, 1.2); garland(-1.9, 2.3, 2.45, 4.5, .35, 24, 1.2); sunlight((0, 0, .4), 1.05); look((0, -10.8, .70), (.42, 0, -.02), 36.5, (0, .6, 0), 1.8); s.background(1920); s.run(ONLY)
def gopb(): # he says nothing, and takes all the bags
    def H(a, b): ([bagp(a['R'], (q * (.60 + .17 * j), -.24 + .14 * j, -.80), c, .92, 74) for q, j, c in ((-1, 0, '#E8B4A0'), (-1, 1, '#A9C7D6'), (1, 0, '#EFD9A7'), (1, 1, '#C9B6DA'))], plainbags())
    two_('gopal', 'savitri', ('calm', 'warm', 'sad'), ('calm', 'warm', 'smile'), None, ('down', 'down'), ('clasp', 'clasp'), (False, False), place=lambda: (floor_(-3.5), studio((0, 0, 1.0), 1.15), world(.36)), hold=H, tgt=.14, dx=1.20, yaw=(22, -26), lens=45)
def q3(): cardset(('jw8_q1', 'jw8_q2', 'jw8_q3'), .84, .92, 'abc', .09, 40, h=.915)
def t3(): cardset(('jw8_t1', 'jw8_t2', 'jw8_t3'), .84, .92, 'abc', .09, 40, h=.915)
def rohq(): calls_('rohit', ('smile', 'calm', 'warm'))
def gopq(): # Gopal ji listens, at home
    s = S_(); homef(); studio((0, 0, 1.3), .95); a = folk('gopal', (.10, 0, 0), -11, arms=(EAR, 'down')); holdphone(a, EAR, 'm8_t'); look((0, -8.6, 1.42), (.06, 0, 1.38), 92, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, False, ('calm', 'warm', 'smile')); s.run(ONLY)
def cal8(): s = S_(); counter_(); c = stand('say', 'jw8_l1', 1.70, 1.133, (-.34, -.95, TOP), -9, 2, .7); haar_((1.10, -.95, TOP), 'old', 1.12, -10); look((0, -4.8, .82), (.06, -.95, .08), 45, (0, -1.0, .1), 4); s.background(1920); states(s, [c], 'say', b='jw8_l2'); s.run(ONLY)
def plan(): paper_('jw8_p0', w=1.42, h=.871, a='jw8_p1', b='jw8_p2', c='jw8_p3', d='jw8_p4')
def wedp(): wedd_(); studio((0, 0, 1.3), .85)
def wed8(): # on the wedding day everybody looks at the mother first
    s = S_(); wedd_(); studio((0, 0, 1.2), .95); c = card('ban', 3.3, .834, picture('ban', 'jw8_ban', .7), None, .02, .06); c.location = (0, 2.22, 2.72); P = []
    for w, x, y, a, e in (('nandini', -2.50, 26, ('clasp', 'clasp'), .8), ('savitriw', -.78, 6, ('clasp', 'clasp'), 0), ('meenalb', .82, -20, ('clasp', 'clasp'), -.9), ('bua', 2.50, -28, ('clasp', 'clasp'), -.8)): p = folk(w, (x, .30, 0), y, arms=a, full=True); p['look'] = e; P.append(p)
    look((0, -10.4, 1.50), (0, 0, 1.12), 46, (0, .2, 1.4), 1.6); s.background(1920); [s.person(p, False, ('smile', 'warm')) for p in P]; s.run(ONLY)
def meew(): close_('meenalb', ('warm', 'smile', 'up'), place=wedp, hold=eye(-.6))
def savw(): close_('savitriw', ('smile', 'warm', 'calm', 'up'), place=wedp, arms=('chest', 'down'), z=1.24, lens=84)
{f.__name__: f for f in (fam4, fam5, trs8, savc, glan, meec, savf, saleTM, oldph, oldp, cow2, cow3, gopb, q3, t3, rohq, gopq, cal8, plan, wed8, meew, savw)}[ID]()
