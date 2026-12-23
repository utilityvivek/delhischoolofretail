# "Close and Tally": every shot of the lesson.   python close_tally.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'close-and-tally'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFE9C8'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#C9D8FF'); world(.42 * k)
def evening(**kw): behind(**kw); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 120, '#FFE6C2', 2.5); world(.22, '#C3C9DC') # the store after hours
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): # a hand that writes at this point of the counter
    HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
def tray(): # a cash drawer, seen from above
    m = M('tray', '#2A2D35', .5, .1); box('tb', (1.86, .98, .02), (0, -1.02, TOP + .01), m, .01); [box('tw', (1.86, .03, .13), (0, y, TOP + .065), m, .008) for y in (-1.51, -.53)]; [box('tw', (.03, .98, .13), (x, -1.02, TOP + .065), m, .008) for x in (-.93, -.465, 0, .465, .93)]
    for v, x, n in ((500, -.6975, 5), (200, -.2325, 4), (100, .2325, 6), (50, .6975, 5)): g = notes(v, n, (x, -1.0, TOP + .022), 90); g.scale = (.94,) * 3
    swap(MATS['n500'], 'c_g')

def cal8(): # 26 perfect days
    s = S_(); behind(y=.6, poster=None, spans=((-6, -2.2), (2.2, 6))); f = box('nf', (2.02, .05, 1.42), (0, .44, .32), M('nf', '#2A2D35', .4), .014); c = card('cal', 1.94, 1.343, picture('cal', 'cal0', .6), None, .006, .010); c.location = (0, .405, .32); area((-1.8, -2.6, 2.2), (0, .4, .3), 1.4, 90, '#FFF1DC'); area((2.2, -2.4, .8), (0, .4, .3), 1.6, 26, '#DCE8FF'); world(.40); look((.0, -3.5, .30), (.0, .4, .30), 53); s.background(1920); states(s, [c], 'cal', c7='cal7', c14='cal14', c21='cal21', c26='cal26', x='calx'); s.run(ONLY)
def drawer8(): # her own money
    s = S_(); topdown(.92); tray(); look((-.02, -2.10, 1.30), (.0, -1.04, TOP), 43); C = [q for q in s.all()]; X, N = (-.70, .54, -.34), (.45, -.10, .90); h = handrig('ritu', 'pinch', X, N, -1, bend=(0, 0, .18)); T = Vector((.36, -1.12, TOP + .15)); aim(h, 'pinch', X, N, -1, T)
    for i, (dx, dy, yw) in enumerate(((-.17, .05, 12), (-.185, .02, 4))): n = note(100, h, w=.42); n.rotation_euler = (math.radians(-84), math.radians(3), math.radians(yw)); n.location = T + Vector((dx, dy, -.004 + .004 * i)) - h.location
    s.background(1920); s.thing('add', h, catch=C, full=True); s.run(ONLY)
def purse(): # where it comes from
    s = S_(); topdown(.85); m = M('prs', '#A8553F', .55, .15); m2 = M('prs2', '#8C432F', .6); box('pb1', (1.12, .70, .10), (-.12, -.98, TOP + .05), m, .05); box('pb2', (.96, .54, .03), (-.12, -.96, TOP + .10), M('prsi', '#3A2520', .9), .012); box('pfl', (1.12, .30, .05), (-.12, -.60, TOP + .10), m2, .03); disc(None, (-.12, -.50, TOP + .128), (0, 0, 1), .035, .012, GOLD); [lay(note(v, None, w=.40), x, y, .118 + .004 * i, yw) for i, (v, x, y, yw) in enumerate(((100, -.36, -.98, 6), (50, .10, -.96, -4)))]; k_ = box('key_', (.10, .035, .008), (.72, -1.18, TOP + .006), STEEL, .003); k_.rotation_euler = (0, 0, .6); cuff(None, (.64, -1.24, TOP + .008), (0, 0, 1), .05, .008, STEEL, .006); look((.0, -2.05, 1.22), (.0, -1.03, TOP), 46); C = [q for q in s.all()]
    X, N = (-.70, .54, -.34), (.45, -.10, .90); h = handrig('ritu', 'pinch', X, N, -1, bend=(0, 0, .18)); T = Vector((.10, -1.06, TOP + .20)); aim(h, 'pinch', X, N, -1, T)
    for i, (dx, dy, yw) in enumerate(((-.17, .05, 12), (-.185, .02, 4))): n = note(100, h, w=.42); n.rotation_euler = (math.radians(-84), math.radians(3), math.radians(yw)); n.location = T + Vector((dx, dy, -.004 + .004 * i)) - h.location
    s.background(1920); s.thing('take', h, catch=C, full=True); s.run(ONLY)
def kam(): # three evenings
    s = S_(); topdown(.9); P = []; [P.append(lay(card(n, .66, .486, picture(n, n, .7), None, .004, .006), x, y, .004 + .005 * i, yw)) for i, (n, x, y, yw) in enumerate((('d200', -.48, -.86, 7), ('d150', .05, -1.05, -4), ('d350', .56, -.90, 6)))]; s.gone = set(P); look((.0, -1.98, 1.30), (.03, -1.0, TOP), 41); s.background(1920); [s.state(n, P + [o for o in s.all()], (lambda i=i: setattr(s, 'gone', set(P[i + 1:])))) for i, n in enumerate(('one', 'two', 'three'))]; s.run(ONLY)
def tiffin(): # lunch
    s = S_(); topdown(.95); st = M('tfs', '#C9CDD3', .24, .2, metal=1); pr = [(0, .012), (.27, .014), (.285, .03), (.285, .20), (.292, .21), (.278, .21), (.270, .20), (.268, .04), (0, .03)]
    for x, y in ((-.36, -.94), (.34, -1.08)): lathe('tf', pr, st, None, 64).location = (x, y, TOP)
    ld = lathe('tfl', [(0, .03), (.25, .032), (.292, .022), (.296, .0), (.288, .0), (.27, .018), (0, .02)], st, None, 64); ld.location = (.98, -.70, TOP + .004); box('spn', (.028, .42, .010), (-.88, -1.05, TOP + .008), STEEL, .004); disc(None, (-.88, -.80, TOP + .010), (0, 0, 1), .05, .010, STEEL)
    F = []; r = np.random.RandomState(3); F.append(disc(None, (-.36, -.94, TOP + .10), (0, 0, 1), .262, .05, M('rice', '#F6F2E6', .8))); F += [box('rc', (.030, .012, .012), (-.36 + .22 * math.sqrt(r.rand()) * math.cos(a), -.94 + .22 * math.sqrt(r.rand()) * math.sin(a), TOP + .155), M('rice', '#F6F2E6', .8), .005) for a in r.uniform(0, 6.28, 90)]; [o.__setattr__('rotation_euler', (0, 0, r.uniform(0, 3.1))) for o in F[1:]]; F.append(disc(None, (.34, -1.08, TOP + .10), (0, 0, 1), .262, .05, M('dal', '#E0A02E', .35, .3))); F += [disc(None, (.34 + dx, -1.08 + dy, TOP + .152), (0, 0, 1), .018, .006, M('dhn', '#5E8A3A', .6), 12) for dx, dy in ((-.08, .06), (.05, .09), (.09, -.05), (-.04, -.09), (.0, .01))]
    s.gone = set(F); look((.0, -2.0, 1.25), (.0, -1.02, TOP), 45); s.background(1920); s.state('full', [o for o in s.all()], lambda: setattr(s, 'gone', set())); s.run(ONLY)
def reports(): # cash, UPI and card, each on its own
    s = S_(); topdown(); Q = [lay(card('rp' + k, .52, .7057, picture('rp' + k, 'rp' + k, .7), None, .004, .006), x, y, .004, yw) for k, x, y, yw in (('K', -.60, -1.0, 3), ('U', 0, -.985, 0), ('C', .60, -1.0, -3))]; look((.0, -1.98, 1.32), (.0, -1.03, TOP), 39.5); s.background(1920); [s.state(k, [o], (lambda k=k: swap(MATS['rp' + k], 'rp' + k + '1'))) for k, o in zip('KUC', Q)]; s.run(ONLY)
def modes(): # the wrong button
    s = S_(); behind(poster=-1.9); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34); counter(); g, c = pos((.10, -1.02, TOP), 0, 'md0', 1.); desk((0, -1.1, .1), .8); look((.10, -3.75, .30), (.06, -1.05, .10), 58, (0, -1.06, .15), 1.4); HX, HN = (-.42, .72, .42), (.10, -.45, .90); h = handrig('ritu', 'point', HX, HN, -1, bend=(.2, .1, .3)); aim(h, 'point', HX, HN, -1, (-.20, -1.085, TOP + .67 - .085)); s.background(1920); states(s, [c], 'posm', x='mdx', ok='mdok'); s.thing('finger', h, sharp=True); s.run(ONLY)
def sheet8(): # count first, then look
    s = S_(); topdown(.95); c = lay(card('c8', .78, .8667, picture('c8', 'cl80', .7), None, .004, .006), 0, -1.0, .004, 2); look((.0, -1.92, 1.34), (.0, -1.05, TOP), 47); C = [o for o in s.all() if o.name.startswith(('ct', 'c8'))]; s.background(1920); states(s, [c], 'c8', s1='cl81', s2='cl82', s3='cl83', s4='cl84'); s.thing('pen', penhand('ritu', (.24, -1.04)), catch=C, full=True); s.thing('pen2', penhand('harpreet', (.22, -1.25)), catch=C, full=True); s.run(ONLY)
def give8(): # her money comes back
    s = S_(); storefloor(-3); desk((0, -1.1, .1), 1.); world(.30); look((.0, -3.4, .20), (.03, -1.1, .08), 58, (0, -1.2, .1), .7); X, N = (.86, -.10, .28), (-.22, -.55, .80); h = handrig('harpreet', 'pinch', X, N, 1, bend=(.0, .1, .35)); T = Vector((-.36, -1.30, .03)); aim(h, 'pinch', X, N, 1, T); c = card('env8', .86, .497, picture('env8', 'envR', .7), h, .014, .012); c.location = T + Vector((.39, -.004, .04)) - h.location; c.rotation_euler = (math.radians(-4), math.radians(3), math.radians(3)); s.background(1280); s.thing('env', h, sharp=True); s.run(ONLY)
# ---- people, after hours
def night8():
    s = S_(); evening(poster=-1.7); counter(); studio((0, 0, 1.1), .86); area((0, -5, 3.2), (0, -1.2, -.6), 3, 34, '#FFE3BC'); pos((1.42, -1.02, TOP), -20, 'clo', .82); sound_box((-1.10, -1.05, TOP), 10); a = person('ritu', (0, 0, 0), 3, arms=('counter', 'counter')); look((0, -8.8, 1.38), (.05, 0, .88), 57, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, True, ('calm', 'worry', 'sad', 'warm', 'smile'), seqs={'g': (12, lambda k: a['pose'](None, None, 0, k, None, 'explain'))}); s.run(ONLY)
def duohr():
    s = S_(); evening(poster=0.); studio((0, 0, 1.3), .84); a = person('harpreet', (-.98, 0, 0), 17); b = person('ritu', (.98, 0, -.03), -17); look((0, -8.6, 1.42), (.02, 0, 1.28), 67, (0, -.4, 1.4), 1.6); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile')); s.person(b, True, ('worry', 'sad', 'calm', 'warm', 'smile')); s.run(ONLY)
{f.__name__: f for f in (cal8, drawer8, purse, kam, tiffin, reports, modes, sheet8, give8, night8, duohr)}[ID]()
