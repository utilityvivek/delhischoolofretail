# "Cards, Split Payments and Refunds": every shot of the lesson.   python cards_split.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'cards-split-refunds'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
NK = 'nikhilstaff'; LOOK['stranger'] = dict(f=0, skin=1, hair='short', fit='shirt', top='#5C6470', trim='#4A515C', leg='#2B3445', shoe='#15171C') # seen only from behind
# ---- the machine and the papers
def pinpad():
    s = S_(); topdown(); C = (0, -.98, TOP); g, sc_ = edc(C, 'e_6'); look((.0, -2.15, 1.30), (.0, -1.0, TOP), 45); s.background(1920); states(s, [sc_], 'edcm', **{k: 'e_' + k for k in ('m0', 'm1', 'm2', 'm3', 'm4', 'p0', 'p1', 'p2', 'p3', 'p4', '62', '62x', 'ok', 'tap')})
    HX, HN = (-.58, .66, -.42), (.36, .16, .90); cat = [o for o in s.all()]; tip_ = Vector((C[0] + .0, C[1] + edc_key(1, 1)[1], TOP + .132))
    for n, who in (('nfinger', NK), ('sfinger', 'sharmaji')): h = handrig(who, 'point', HX, HN, -1, bend=(.0, .1, .32)); aim(h, 'point', HX, HN, -1, tip_); s.thing(n, h, catch=cat, full=True)
    X, N = (-.74, .52, -.20), (.30, -.05, .94); h = handrig('sharmaji', 'pinch', X, N, -1, bend=(0, .1, .20)); T = Vector((.22, -1.20, TOP + .24)); aim(h, 'pinch', X, N, -1, T); d = card('tc', .42, .264, picture('dcard', 'dcard', .35, .3), h, .010, .016); d.rotation_euler = (math.radians(-84), math.radians(4), math.radians(10)); d.location = T + Vector((-.17, .045, -.006)) - h.location; s.thing('tapc', h, catch=cat, full=True); s.run(ONLY)
def possplit(): # the bill, one part at a time; later the refund
    s = S_(); back(poster=-1.9); counter(); g, c = pos((.10, -1.02, TOP), 0, 'p_s0', 1.); e, _ = edc((-1.02, -1.02, TOP), 'e_6', 14, .62, 0); desk((0, -1.1, .1), .8); look((.10, -3.75, .30), (.06, -1.05, .10), 58, (0, -1.06, .15), 1.4); s.background(1920); states(s, [c], 'posm', s1='p_s1', s2='p_s2', r0='p_r0', r1='p_r1', r2='p_r2'); s.run(ONLY)
def slips(): # the card slip and the bill
    s = S_(); topdown(); a = lay(card('ca', .56, .777, picture('ca', 'cslip0', .7), None, .004, .005), -.36, -1.0, .004, 4); b = lay(card('cb', .56, .777, picture('cb', 'cbill0', .7), None, .004, .005), .36, -1.0, .004, -3); look((.0, -1.95, 1.30), (.0, -1.05, TOP), 46); s.background(1920); s.state('m1', [a], lambda: swap(MATS['ca'], 'cslip1')); s.state('m2', [b], lambda: swap(MATS['cb'], 'cbill1')); s.run(ONLY)
def closing(): # the closing sheet, and Nikhil's pen
    s = S_(); topdown(); c = lay(card('cs', .98, .762, picture('cs', 'cl0', .7), None, .004, .006), 0, -1.0, .004, 2); look((.0, -1.95, 1.22), (.0, -1.05, TOP), 47); HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(NK, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((.36, -1.13, TOP + .012)) - Vector(pn.location); s.background(1920); states(s, [c], 'cs', c1='cl1', c2='cl2'); s.thing('pen', h, catch=[o for o in s.all() if o.name.startswith(('ct', 'cs'))], full=True); s.run(ONLY)
def bankph(): # that night
    s = S_(); storefloor(-3); area((-1.4, -2.6, 1.6), (0, -1.1, .1), 1.2, 30, '#FFE3BC'); area((1.8, -2.2, .9), (0, -1.1, .1), 1.4, 20, '#8FB0FF'); world(.10, '#7C93C4'); look((.0, -3.4, .20), (.03, -1.1, .08), 66, (0, -1.2, .1), .7); h = handrig('sharmaji', 'grip', (-1, .08, .12), (0, 1, .05), -1, bend=(.30, .1, .8)); h.location = (.19, -1.2, .02); h.scale = (1.28,) * 3; ph, c = phone('u_20k', h); ph.location = (-.175, -.085, .045); s.background(1280); s.thing('phone', h, sharp=True); s.run(ONLY)
def give5(): # the refund slip
    s = S_(); storefloor(-3); desk((0, -1.1, .1), 1.); world(.36); look((.0, -3.4, .20), (.03, -1.1, .08), 58, (0, -1.2, .1), .7); s.background(1280); X, N = (.86, -.10, .28), (-.22, -.55, .80); h = handrig(NK, 'pinch', X, N, 1, bend=(.0, .1, .35)); T = Vector((-.34, -1.30, .03)); aim(h, 'pinch', X, N, 1, T); c = card('rs', .80, .653, picture('rslip', 'rslip', .6), h, .006, .010); c.location = T + Vector((.36, -.004, .04)) - h.location; c.rotation_euler = (math.radians(-4), math.radians(3), math.radians(3)); s.thing('slip', h, sharp=True); s.run(ONLY)
# ---- people
def nik():
    s = S_(); back(poster=-1.05); studio((0, 0, 1.4)); a = person(NK, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.44), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'sad', 'worry', 'warm')); s.run(ONLY)
def duohn():
    s = S_(); back(poster=.0); studio((0, 0, 1.3), 1.05); a = person('harpreet', (-.98, 0, 0), 17); b = person(NK, (.98, 0, -.03), -17); look((0, -8.6, 1.42), (.02, 0, 1.28), 67, (0, -.4, 1.4), 1.6); s.background(1280); s.person(a, True, ('calm', 'warm')); s.person(b, True, ('sad', 'worry', 'calm', 'warm')); s.run(ONLY)
def side(): # across the counter
    storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (1.05, 5., .09), (0, 1.2, TOP - .045), OAK, .015); box('cf', (.92, 4.9, 2.0), (0, 1.2, TOP - 1.09), INK, .02); box('cl', (.93, 4.91, .05), (0, 1.2, TOP - .30), LIME, 0); edc((.04, -.62, TOP), 'e_p0', 62, .72); look((0, -10.2, 1.35), (.02, 0, .86), 66, (0, -.4, 1.2), 1.3)
def meet5():
    s = S_(); side(); a = person(NK, (-1.30, .1, 0), 38); b = person('sharmaji', (1.34, .1, -.02), -36, arms=('clasp', 'clasp')); s.background(1280); s.person(a, True, ('calm', 'warm', 'sad')); s.person(b, True, ('warm', 'sad', 'calm')); s.run(ONLY)
def away(): # his eyes are somewhere else
    s = S_(); side(); a = person(NK, (-1.30, .1, 0), -34); b = person('sharmaji', (1.34, .1, -.02), -40, arms=('counter', 'down')); b['down'] = .5; s.background(1280); s.person(a, False, ('warm', 'calm')); s.person(b, False, ('calm', 'warm')); s.run(ONLY)
def serve5():
    s = S_(); back(poster=-1.7); counter(); studio((0, 0, 1.1), 1.1); area((0, -5, 3.2), (0, -1.2, -.6), 3, 60, '#FFF3E0'); g, sc_ = pos((1.42, -1.02, TOP), -20, 'p_s0', .82); edc((-.98, -1.12, TOP), 'e_6', 10, .74, 18); a = person(NK, (0, 0, 0), 3, arms=('counter', 'counter')); look((0, -8.8, 1.38), (.05, 0, .86), 57, (0, -.5, 1.2), 1.8); s.background(1280); states(s, [sc_], 'posm', m='p_m', s1='p_s1', s2='p_s2', r0='p_r0'); s.person(a, True, ('calm', 'warm', 'smile'), seqs={'g': (12, lambda k: a['pose'](None, None, 0, k, None, 'explain'))}); s.run(ONLY)
def cctv(): # the queue, from the ceiling; later the same picture is a recording
    s = S_(); behind(y=2.6, poster=-2.2); counter(-3.2, 3.2); area((0, -3, 6.), (0, -1.5, 0), 5, 420, '#FFF3E0'); area((-4, -5, 4), (0, -1, 0), 3, 160, '#DCE8FF'); world(.42); pos((1.05, -1.0, TOP), -14, 'p_s0', .8); edc((-.10, -1.10, TOP), 'e_m0', 180, .7); a = person(NK, (.05, .25, 0), 0, arms=('counter', 'counter'), full=True); b = person('sharmaji', (.0, -2.75, 0), 176, arms=('counter', 'down'), full=True); c = person('stranger', (.42, -4.15, 0), 190, arms=('down', 'down'), full=True); d = person('meera', (1.05, -5.45, 0), 176, arms=('down', 'down'), full=True)
    look((-3.9, -9.6, 6.0), (.22, -2.15, .30), 41); s.background(1920); bpy.context.view_layer.update(); s.m['pts'] = dict(man=s.xy((.42, -4.15, 1.5))); s.run(ONLY)
{f.__name__: f for f in (pinpad, possplit, slips, closing, bankph, give5, nik, duohn, meet5, away, serve5, cctv)}[ID]()
