# "MRP, Rounding and Discounts": every shot of the lesson.   python mrp_round.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'mrp-rounding-discounts'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def coffee(parent=None, k=1.): return pack('cof0', .40 * k, .514 * k, .18 * k, M('cofm', '#4A2E20', .5, .15), parent)
def coin50(parent=None, r=.10): g = empty('c50', parent); disc(g, (0, 0, .006), (0, 0, 1), r, .012, M('steel5', '#B9BCC2', .3, metal=1)); c = card('c5', r * 1.94, r * 1.94, picture('c50', 'c50', .35, .3), g, .002, r * .968); c.rotation_euler = (math.radians(-90), 0, 0); c.location = (0, 0, .0215); return g
def paper(name, file, w): i = {'b': 820 / 640, 'r': 860 / 640, 'o': 900 / 760}[file[0]]; return card(name, w, w * i, picture(name, file, .7), None, .004, .005)
# ---- two bills, one product
def twob():
    s = S_(); topdown(); a = lay(paper('ba', 'b180', .60), -.45, -1.0, .004, 4); b = lay(paper('bb', 'b200', .60), .45, -1.0, .004, -4); look((.0, -1.95, 1.30), (.0, -1.05, TOP), 45); s.background(1920); s.state('xa', [a], lambda: swap(MATS['ba'], 'b180x')); s.state('xb', [b], lambda: swap(MATS['bb'], 'b200x')); s.run(ONLY)
def packc(): # the product and its printed price
    s = S_(); back(poster=1.7); counter(); g = coffee(None, 1.25); turn_(g, (0, -1.05, TOP), -5); [turn_(coffee(None, 1.05), (x, y, TOP), yw) for x, y, yw in ((-.72, -.72, 12), (.76, -.70, -12))]; F = [o for o in kids(g) if o.name.startswith('pkc')]; desk((0, -1.1, -.2), .95); look((.02, -3.5, .08), (.0, -1.1, -.13), 62, (0, -1.17, -.2), 1.2); s.background(1920)
    def hl(): m = MATS['cof0'].copy(); F[0].data.materials[0] = m; swap(m, 'cof1')
    s.state('hl', F, hl); s.run(ONLY)
def bills(): # the bill on the screen
    s = S_(); back(poster=-1.9); counter(); g, c = pos((.10, -1.02, TOP), 0, 'q0', 1.); turn_(coffee(None, .8), (-.96, -.98, TOP), 12); desk((0, -1.1, .1), .8); look((.10, -3.75, .30), (.06, -1.05, .10), 58, (0, -1.06, .15), 1.4); s.background(1920); states(s, [c], 'posm', q180='q180', q200='q200', up='qup', ex='qex', dn='qdn', no='qno', off='qof'); s.run(ONLY)
def coins5(): # the coin; later it goes into her palm
    s = S_(); topdown(); C = [o for o in s.all()]; coin50(None, .15).location = (0, -1.0, TOP + .002); look((.0, -1.75, .95), (.0, -1.02, TOP), 47, (0, -1.0, TOP), 2.); s.background(1920); s.run(ONLY)
def palm():
    s = S_(); topdown(); look((.0, -2.05, 1.20), (.0, -1.04, TOP + .1), 47); X2, N2 = (-.94, .20, .02), (.05, .10, -1.); a = handrig('meera', 'open', X2, N2, -1, bend=(.0, .10, .16)); a.location = (.26, -1.12, TOP + .20); m = axes(X2, N2, -1); P = Vector(a.location) + Vector(np.array((.115, .02, -.055)) @ m.T); co = coin50(a, .068); co.location = P - Vector(a.location) + Vector((0, 0, .012))
    X, N = (.80, .34, -.40), (-.40, .05, .90); h = handrig('rohit', 'pinch', X, N, 1, bend=(.0, .1, .25)); T = P + Vector((-.02, .0, .10)); aim(h, 'pinch', X, N, 1, T); c2 = coin50(h, .068); c2.location = T + Vector((.045, .0, -.012)) - h.location; c2.rotation_euler = (math.radians(20), math.radians(24), 0); cat = [o for o in s.all() if o.name.startswith('ct')]
    s.background(1920); s.thing('palm', a, {'no': lambda: setattr(co, 'location', (0, 0, -9))}, catch=cat, full=True); s.thing('give', h, {'no': lambda: setattr(c2, 'location', (0, 0, -9))}, catch=cat, full=True); s.run(ONLY)
def rest(): # a table in Jaipur
    s = S_(); box('tbl', (5, 4, .09), (0, -1.0, TOP - .045), oak('oakd', '#5A3B28', '#7A5338', '#6A4730'), .015); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 44, '#FFDFB0'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 14, '#DCE8FF'); world(.30, '#EBD9C2'); W_ = M('plate', '#F4F1EA', .25, .5); lathe('pl_', [(0, .006), (.26, .008), (.36, .045), (.37, .05), (.36, .055), (.26, .02), (0, .018)], W_, None, 64).location = (-.72, -.80, TOP); lathe('cup_', [(0, .01), (.09, .012), (.125, .10), (.135, .19), (.125, .19), (.11, .10), (.08, .03), (0, .028)], W_, None, 48).location = (.74, -.66, TOP); disc(None, (.74, -.66, TOP + .15), (0, 0, 1), .118, .004, M('chai', '#A8693A', .15, .4)); [box('fk', (.022, .52, .010), (x, -.82, TOP + .008), STEEL, .004) for x in (-.27, -.22)]
    r = lay(paper('rb', 'rb0', .64), .14, -1.02, .004, -4); look((.0, -1.95, 1.28), (.02, -1.03, TOP), 46); s.background(1920); s.state('up', [r], lambda: swap(MATS['rb'], 'rb1')); s.run(ONLY)
def order_(): # what the commission said
    s = S_(); topdown(); o = lay(paper('od', 'od0', .80), 0, -1.0, .004, 2); coin50(None, .085).location = (.66, -1.08, TOP + .002); look((.0, -1.95, 1.30), (.0, -1.03, TOP), 45); s.background(1920); states(s, [o], 'od', o1='od1', o2='od2'); s.run(ONLY)
def stand(k, x, y, yaw): g = empty('st'); turn_(g, (x, y, TOP), yaw); p = empty('stp', g, (0, 0, .36)); p.rotation_euler = (math.radians(-10), 0, 0); card('sta', .56, .74, M('acr', '#DCE6EA', .08, .8), p, .018, .03); c = card('stc' + k, .52, .7057, picture('of' + k, 'of' + k, .5, .25), p, .004, .012); c.location = (0, -.012, 0); box('stb', (.56, .24, .022), (0, .02, .011), M('acr', '#DCE6EA', .08, .8), .006, g); return c
def offers(): # three approved offers
    s = S_(); back(poster=None); counter(); O = [stand('A', -.68, -1.02, 8), stand('B', 0, -.96, 0), stand('C', .68, -1.02, -8)]; desk((0, -1.1, -.1), 1.); look((.0, -3.9, .22), (.0, -1.05, -.05), 47, (0, -1.05, -.1), 2.); s.background(1920)
    [s.state('h' + k, [O[i]], (lambda i=i: [swap(MATS['of' + q], 'of' + q + ('1' if j <= i else '')) for j, q in enumerate('ABC')])) for i, k in enumerate('ABC')]; bpy.context.view_layer.update(); s.m['pts'] = {f'o{i + 1}': s.xy((x, -1.1, TOP + .84)) for i, x in enumerate((-.68, 0, .68))}; s.run(ONLY)
def offone(): # one offer, for everyone
    s = S_(); back(poster=1.6); counter(); c = stand('A', -.34, -1.02, 6); turn_(coffee(None, 1.1), (.38, -1.06, TOP), -8); desk((0, -1.1, -.1), 1.); look((.02, -3.5, .16), (.02, -1.05, -.08), 60, (0, -1.1, -.1), 1.5); s.background(1920); s.state('hl', [c], lambda: swap(MATS['ofA'], 'ofA1')); s.run(ONLY)
def giveb(): # the bill reaches the customer
    s = S_(); storefloor(-3); desk((0, -1.1, .1), 1.); world(.36); look((.0, -3.4, .20), (.03, -1.1, .06), 58, (0, -1.2, .1), .7); s.background(1280); X, N = (.86, -.10, .28), (-.22, -.55, .80); h = handrig('rohit', 'pinch', X, N, 1, bend=(.0, .1, .35)); T = Vector((-.30, -1.30, .03)); aim(h, 'pinch', X, N, 1, T); c = card('gb', .60, .769, picture('gb', 'bok', .6), h, .005, .008); c.location = T + Vector((.27, -.004, -.02)) - h.location; c.rotation_euler = (math.radians(-4), math.radians(2), math.radians(3)); s.thing('bill', h, {k: (lambda k=k: swap(MATS['gb'], k)) for k in ('bof0', 'bof1', 'bof2', 'bof3')}, sharp=True); s.run(ONLY)
# ---- people
def meera():
    s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person('meera', (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'ask', 'sad', 'warm')); s.run(ONLY)
def side(): storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (1.05, 5., .09), (0, 1.2, TOP - .045), OAK, .015); box('cf', (.92, 4.9, 2.0), (0, 1.2, TOP - 1.09), INK, .02); box('cl', (.93, 4.91, .05), (0, 1.2, TOP - .30), LIME, 0); turn_(coffee(None, .8), (.02, -.70, TOP), 10); look((0, -10.2, 1.35), (.02, 0, .86), 66, (0, -.4, 1.2), 1.3)
def meetrm():
    s = S_(); side(); a = person('rohit', (-1.30, .1, 0), 38); b = person('meera', (1.34, .1, -.02), -36, arms=('clasp', 'clasp')); s.background(1280); s.person(a, True, ('calm', 'warm', 'sad', 'smile')); s.person(b, True, ('warm', 'calm', 'sad')); s.run(ONLY)
def meetra(): # his old friend
    s = S_(); side(); a = person('rohit', (-1.30, .1, 0), 38); b = person('arjun', (1.34, .1, -.02), -36); s.background(1280); s.person(a, True, ('smile', 'warm')); s.person(b, False, ('smile', 'warm')); s.run(ONLY)
def server():
    s = S_(); back(poster=-1.7); counter(); studio((0, 0, 1.1), 1.1); area((0, -5, 3.2), (0, -1.2, -.6), 3, 60, '#FFF3E0'); g, sc_ = pos((1.42, -1.02, TOP), -20, 'q0', .82); turn_(coffee(None, .8), (-.98, -1.08, TOP), 10); a = person('rohit', (0, 0, 0), 3, arms=('counter', 'counter')); look((0, -8.8, 1.38), (.05, 0, .86), 57, (0, -.5, 1.2), 1.8); s.background(1280); states(s, [sc_], 'posm', off='qof', q200='q200'); s.person(a, True, ('calm', 'warm', 'smile'), seqs={'g': (12, lambda k: a['pose'](None, None, 0, k, None, 'explain'))}); s.run(ONLY)
def duorh():
    s = S_(); back(poster=.0); studio((0, 0, 1.3), 1.05); a = person('harpreet', (-.98, 0, 0), 17); b = person('rohit', (.98, 0, -.03), -17); look((0, -8.6, 1.42), (.02, 0, 1.28), 67, (0, -.4, 1.4), 1.6); s.background(1280); s.person(a, True, ('calm', 'warm')); s.person(b, False, ('sad', 'calm', 'warm')); s.run(ONLY)
{'twob': twob, 'packc': packc, 'bills': bills, 'coins5': coins5, 'palm': palm, 'rest': rest, 'order': order_, 'offers': offers, 'offone': offone, 'giveb': giveb, 'meera': meera, 'meetrm': meetrm, 'meetra': meetra, 'server': server, 'duorh': duorh}[ID]()
