# First-Time Supervisor 1, "From Friend to Supervisor": every shot.   python sup1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'friend-to-supervisor'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
LOOK['nehasup'] = {**LOOK['neha'], 'badge': 'NehaSup'}; NK = 'nikhilstaff' # Neha with her new badge
# ---- the break room
def broom(): # they laugh; then they see her
    s = S_(); breakroom(poster=.0, lock=((1.75, 4),), board=-2.55); table(); studio((0, 0, 1.1), 1.15); area((0, -7, 4), (0, 0, -.5), 6, 200, '#FFF3E0'); world(.38); [cup((x, -1.25, TOP), q, 1.15) for x, q in ((-1.45, '#F1EDE2'), (-.42, '#5FA89B'), (.55, '#C8973C'), (1.5, '#F1EDE2'))]; s.background(1920)
    for n, x, y, yaw, arms in (('rohit', -.86, .62, 8, ('down', 'down')), ('ritu', .86, .62, -8, ('down', 'down')), ('priya', -2.18, .10, 20, ('counter', 'down')), (NK, 2.18, .10, -20, ('down', 'counter'))): s.person(person(n, (x, y, 0), yaw, arms=arms, happy=.6), False, ('smile', 'calm', 'worry'))
    look((0, -12.0, 1.50), (0, 0, .98), 62, (0, -.3, 1.4), 1.6); s.run(ONLY)
def nehab(): # Neha at the door
    s = S_(); breakroom(poster=1.55, lock=((-5.2, 6),), board=None); [box('drf', q, p, OAK, .015) for q, p in (((.10, .16, 4.2), (2.55, 2.70, .4)), ((.10, .16, 4.2), (4.3, 2.70, .4)))]; studio((0, 0, 1.2), 1.0); world(.34); a = person('nehasup', (.05, 0, 0), -4); look((0, -8.8, 1.36), (.04, 0, .90), 61, (0, -.45, 1.4), 1.4); s.background(1280); s.person(a, False, ('smile', 'sad', 'calm', 'warm', 'worry')); s.run(ONLY)
def badge(): # the only thing that changed
    s = S_(); topdown(); c = lay(card('bd', .56, .73, picture('bd', 'bdg0', .45, .25), None, .008, .03), .0, -1.05, .008, 3); box('bcl', (.075, .10, .02), (-.02, -.65, TOP + .02), STEEL, .008); tube([(-.04, -.61, TOP + .02), (-.30, -.40, TOP + .02), (-.75, -.42, TOP + .02), (-1.05, -.75, TOP + .02), (-1.5, -.70, TOP + .02)], .020, LIME, None, res=8); tube([(.0, -.61, TOP + .02), (.26, -.38, TOP + .02), (.72, -.46, TOP + .02), (1.0, -.82, TOP + .02), (1.5, -.86, TOP + .02)], .020, LIME, None, res=8); look((.0, -1.98, 1.22), (.0, -1.04, TOP), 45); s.background(1920); s.state('sup', [c], lambda: swap(MATS['bd'], 'bdg1')); s.run(ONLY)
def chai(): # five o'clock
    s = S_(); breakroom(poster=1.05, lock=((2.2, 3),), board=-1.75, clock=None, light=.9); table(-1.0, 1.2); a = cup((-.26, -1.05, TOP), '#F1EDE2', 1.7); b = cup((.34, -1.02, TOP), '#5FA89B', 1.7); a.rotation_euler = (0, 0, math.radians(200)); b.rotation_euler = (0, 0, math.radians(-25)); area((-1.7, -2.3, 1.3), (0, -1.0, -.3), 1.1, 46, '#FFDFB4'); area((1.9, -2.2, .7), (0, -1.0, -.3), 1.3, 14, '#C9D8FF'); world(.28); cuff(None, (.04, 2.66, .20), (0, -1, 0), .30, .10, INK, .045); c = card('ck', .575, .575, picture('clk500', 'clk500', .4), None, .01, .286); c.location = (.04, 2.62, .20); look((.03, -4.0, .30), (.04, -1.0, -.12), 52, (0, -1.0, -.3), 2.2); G_ = kids(b); s.gone = set(); s.background(1920); s.state('solo', [o for o in s.all()], lambda: setattr(s, 'gone', set(G_))); s.run(ONLY)
def locker(): # Priya, alone
    s = S_(); breakroom(poster=None, lock=((-4.3, 13),), board=None, light=.62); studio((0, 0, 1.3), .72); world(.24, '#C6CEDF'); a = person('priya', (.10, 0, 0), -10); a['down'] = .2; look((0, -8.6, 1.42), (.05, 0, 1.24), 84, (.1, -.45, 1.5), 1.2); s.background(1280); s.person(a, True, ('sad', 'calm', 'worry', 'warm', 'smile')); s.run(ONLY)
def two1(): # two friends
    s = S_(); breakroom(poster=None, lock=((-4.3, 13),), board=None, light=.72); studio((0, 0, 1.3), .82); world(.27, '#CDD3E0'); a = person('nehasup', (-1.04, 0, 0), 24); b = person('priya', (1.04, 0, -.02), -24); a['look'] = .35; b['look'] = -.35; look((0, -8.8, 1.42), (.0, 0, 1.14), 62, (0, -.4, 1.4), 1.6); s.background(1280); s.person(a, True, ('worry', 'sad', 'calm', 'warm', 'smile')); s.person(b, True, ('sad', 'calm', 'warm', 'smile')); s.run(ONLY)
# ---- the register, the work, the message
def regis():
    s = S_(); topdown(); c = lay(card('rg', .86, .8084, picture('rg', 'rg1', .7), None, .006, .008), 0, -1.0, .006, 2); box('rgb', (.94, .88, .012), (0, -1.0, TOP + .006), M('rgb', '#2B3A54', .5), .01).rotation_euler = (0, 0, math.radians(2)); c.location.z = TOP + .018; look((.0, -1.92, 1.30), (.0, -1.04, TOP), 47); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'rg', d2='rg2', d3='rg3', d4='rg4', d4x='rg4x', f0='rf_0', f1='rf_1', f2='rf_2'); s.thing('pen', penhand('neha', (.24, -1.22)), catch=C, full=True); s.run(ONLY)
def work(): # doing somebody else's work
    s = S_(); topdown(); cs = ('#3C567E', '#B0573A', '#5E7F6B'); [turn_(folded(cloth(cs[i]), .56, .42, 5 - i), (x, -.84, TOP), a) for i, (x, a) in enumerate(((-.72, 3), (.0, -2)))]; f = folded(cloth('#C8973C'), .56, .42, 2); turn_(f, (.70, -.86, TOP), 4); [bpy.data.objects.remove(o) for o in list(s.all()) if o.parent and o.parent.name.startswith('fold') and not o.name.startswith('fl_')]; look((.0, -2.30, 1.10), (.0, -.98, TOP + .06), 38); C = [o for o in s.all()]; X, N = (-.70, .46, -.36), (.42, -.10, .90); h = handrig('neha', 'hold', X, N, -1, bend=(0, 0, .2)); g = folded(cloth('#C8973C'), .54, .40, 1); [bpy.data.objects.remove(o) for o in list(g.children) if not o.name.startswith('fl_')]; g.parent = h; h.location = (.86, -1.16, TOP + .27); g.location = Vector((.66, -.90, TOP + .16)) - Vector(h.location); s.background(1920); s.thing('put', h, catch=[o for o in C if o not in kids(f)], full=True); s.run(ONLY)
def msg(): # five lines
    s = S_(); topdown(); c = lay(card('ms', .76, .878, picture('ms', 'ms0', .7), None, .004, .006), 0, -1.0, .004, 2); look((.0, -1.92, 1.34), (.0, -1.05, TOP), 47); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'ms', l1='ms1', l2='ms2', l3='ms3', l4='ms4', l5='ms5'); s.thing('pen', penhand('neha', (.24, -1.10)), catch=C, full=True); s.run(ONLY)
# ---- the floor
def scold(): # in front of everybody
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); person('rohit', (-.62, 3.1, 0), 10, happy=-.45); person('ritu', (.72, 3.2, 0), -8, happy=-.45); a = person('nehasup', (-1.38, 0, 0), 32); b = person(NK, (1.38, 0, -.02), -32); a['look'] = .3; look((0, -9.8, 1.40), (.0, 0, .92), 64, (0, -.4, 1.2), 1.3); s.background(1920); s.person(a, True, ('stern', 'calm', 'worry')); s.person(b, True, ('sad', 'calm', 'worry')); s.run(ONLY)
def speech(): # before the store opens
    s = S_(); back(poster=-1.75); studio((0, 0, 1.1), 1.1); area((0, -5, 3.2), (0, -1.2, -.6), 3, 50, '#FFF3E0'); a = person('nehasup', (.05, 0, 0), 2); look((0, -8.8, 1.38), (.05, 0, .94), 59, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile', 'worry'), seqs={'g': (12, lambda k: a['pose'](None, None, 0, k, None, 'explain'))}); s.run(ONLY)
def team(): # they listen
    s = S_(); storefloor(-4); studio((0, 0, 1.0), 1.25); area((0, -7, 4), (0, 0, -.5), 6, 260, '#FFF3E0'); world(.40); s.background(1280)
    for n, x, y, yaw, arms in (('rohit', -.88, .55, 6, ('down', 'down')), (NK, .88, .55, -6, ('down', 'down')), ('priya', -2.24, 0, 14, ('clasp', 'clasp')), ('ritu', 2.24, 0, -14, ('clasp', 'clasp'))): s.person(person(n, (x, y, 0), yaw, arms=arms, happy=.4), False, ('calm', 'warm', 'smile'))
    look((0, -12.0, 1.45), (0, 0, 1.10), 67, (0, -.4, 1.4), 1.6); s.run(ONLY)
def pchai(): # two cups
    s = S_(); storefloor(-3); studio((0, 0, 1.3)); world(.34); W1 = ((-.42, -.72, .20), (.60, -.60, .36), (-.62, .20, -.72), 'hold'); W2 = ((.42, -.72, .20), (-.60, -.60, .36), (.62, .20, -.72), 'hold'); a = person('priya', (.05, 0, 0), -3, arms=(W2, W2)); [cup((x, -1.13, .33), q, 1.55, a['R']) for x, q in ((-.27, '#F1EDE2'), (.27, '#5FA89B'))]; look((0, -8.6, 1.42), (.05, 0, 1.06), 72, (0, -.5, 1.4), 1.3); s.background(1280); s.person(a, False, ('smile', 'warm')); s.run(ONLY)
{f.__name__: f for f in (broom, nehab, badge, chai, locker, two1, regis, work, msg, scold, speech, team, pchai)}[ID]()
