# Selling Without Pressure, "Fashion: The Second Item": every shot.   python swp10.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'fashion-second-item'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera', 'swpkit'): exec(open(f'{HERE}/{q}.py').read())
GOODS = 'fashion'
LOOK['dev'] = dict(f=0, skin=1, hair='short', haircolor='#1B1614', fit='polo', top='#1C1E24', trim='#30333C', leg='#2B3445', shoe='#15171C', badge='Dev')
WOOL = dict(fit='jacket', top='#8E3B46', trim='#73303A', inner='#E9DCC3', leg='#2B2E36', shoe='#3A2A20')
LOOK['manq'] = dict(f=1, skin=3, hair='bun', **WOOL)   # the best salesman of the store: a complete winter look
LOOK['anjw'] = {**LOOK['anjali'], **WOOL, 'watch': 0}   # Anjali in exactly the same clothes
LOOK['anjb'] = {**LOOK['anjali'], 'fit': 'jacket', 'top': '#2C3E66', 'trim': '#24345A', 'inner': '#B9D3EA', 'leg': '#2C3E66', 'shoe': '#3A2A20'}   # her own light blue shirt and one navy blazer
LOOK['forms'] = dict(f=1, skin=3, hair='bun', fit='shirt', top='#B9D3EA', trim='#A5C3DE', leg='#2C3E66', shoe='#3A2A20'); LOOK['formb'] = {**LOOK['anjb'], 'skin': 3, 'hair': 'bun', 'watch': 0, 'ears': 0}
LOOK['manm'] = dict(f=0, skin=3, hair='short', fit='jacket', top='#54614F', trim='#465243', inner='#F2EEE2', leg='#3A3D45', shoe='#3A2A20')   # the second mannequin, for men
def manq_(loc, yaw=0, **k): return muffler(faceless(person('manq', loc, yaw, full=True, **k)))
def manm_(loc, yaw=0, **k): return faceless(person('manm', loc, yaw, full=True, **k))
BUILD.update(anjw=lambda *q, **k: muffler(person('anjw', *q, **k)))
DV, AN = 'dev', 'anjali'
def plinth(x, y): lathe('pl', [(0, 0), (.85, 0), (.88, .03), (.88, .16), (.85, .19), (0, .19)], M('pli', '#F1EBDD', .6), None, 64).location = (x, y, FLOOR - .19)
def floor_(y=-3.5): storefloor(y); world(.36)
def cabin(): # the fitting rooms: panels, curtains, a number
    y = 1.9; box('cw', (30, .2, 16), (0, y + 1.6, 1.5), M('cbw', '#D9CBB6', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 8, FLOOR), (-15, 8, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False); W_ = M('cbp', '#6E5A48', .7); [box('cp', (.34, 1.7, 6.4), (x, y + .75, FLOOR + 3.2), W_, .02) for x in (-4.6, -1.35, 1.9, 5.15)]; box('ch', (30, .36, 1.5), (0, y + .05, 3.55), W_, .02); tube([(-4.6, y + .02, 2.62), (5.2, y + .02, 2.62)], .035, GOLD, None)
    disc(None, (.275, y - .16, 3.35), (0, -1, 0), .34, .03, INK); c = card('rno', .56, .56, picture('rno', 'rno', .5), None, .002, .27); c.location = (.275, y - .185, 3.35); area((-2.4, -2.6, 4.6), (0, y, 1.2), 2.4, 200, '#FFEBD0'); area((3.0, -2.0, 3.6), (.6, y, .6), 2.2, 90, '#FFF6EA'); world(.36)
def curtain(x0, x1, y=1.92, c='#8C4A52'): # heavy folds from the rail to the floor
    n, V = 90, []; [V.append((x0 + (x1 - x0) * i / n, y + .085 * math.sin(i / n * (x1 - x0) * 15) * (1 if z < 1 else .55), z)) for z in (2.55, 1.4, 0., -1.2, FLOOR + .10) for i in range(n + 1)]; o = mesh('crt', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(4) for i in range(n)], M('crt' + c, c, .95, sheen=.5, bumps=CLOTH)); return o
def mirror_(): # a tall mirror on the wall of the store; whoever stands behind its frame is the reflection
    F = M('mrf', '#C79A4E', .35, .4, metal=.6); X = 1.72; [box('mrf', q, p, F, .03) for q, p in (((.17, .16, 6.2), (-X, -.95, .30)), ((.17, .16, 6.2), (X, -.95, .30)), ((2 * X + .17, .16, .17), (0, -.95, 3.32)), ((2 * X + .17, .16, .17), (0, -.95, -2.72)))]; W_ = M('mrw', '#CDBBA2', .9); [box('mrw', (9, .10, 14), (s * (X + 4.5), -.90, 1.), W_, 0) for s in (-1, 1)]; box('mrw', (2 * X, .10, 6), (0, -.90, 6.36), W_, 0)
    [garment((s * (2.62 + .46 * i), -1.25, 2.30), (i + (s > 0) * 2) % 6, 2.3, 62) for s in (-1, 1) for i in range(4)]; [tube([(s * 2.2, -1.25, 2.52), (s * 5.4, -1.25, 2.52)], .035, GOLD, None) for s in (-1, 1)]
    area((-2.8, -4.4, 3.2), (-2.6, -.9, .6), 1.6, 90, '#FFE9CC'); area((3.0, -4.2, 2.8), (3, -.9, .6), 1.6, 50, '#FFF3E2'); area((0, .4, 5.8), (0, 4.5, 0), 3.2, 420, '#FFF1DC', 1.2)
# ---- the silent salesman
def manq(): # the mannequin in its spotlight
    s = S_(); floor_(-3.2); plinth(.10, .1); a = manq_((.10, .1, .0), -10, arms=('hips', 'down')); studio((0, 0, 1.0), .9); area((.3, -3.2, 5.2), (.1, 0, .8), .9, 210, '#FFF0D8'); look((0, -10.2, 1.15), (.10, 0, .62), 52, (0, -.4, 1.2), 1.7); s.background(1920); s.run(ONLY)
def manp(): # two of them: a woman's and a man's look
    s = S_(); floor_(-3.2); plinth(-1.15, .1); plinth(1.25, .1); manq_((-1.15, .1, 0), 10, arms=('hips', 'down')); manm_((1.25, .1, 0), -10); studio((0, 0, 1.0), .95); area((.3, -3.2, 5.2), (.1, 0, .8), 1.4, 190, '#FFF0D8'); look((0, -10.2, 1.15), (.05, 0, .62), 50, (0, -.4, 1.2), 1.7); s.background(1920); s.run(ONLY)
def cou(): # his bills: one item; then three
    s = S_(); counter_(); a = stand('bla', 'bl10_1', .84, 1.105, (1.02, -.95, TOP), -9, -8, .8); b = stand('blb', 'bl10_3', .84, 1.105, (1.02, -.95, TOP), -9, -8, .8); g1 = foldwear((-.55, -1.0, TOP), 'shirt', '#B9D3EA', 1.05, 8); g3 = [foldwear((-1.26, -.86, TOP), 'coat', '#8E3B46', 1.0, 10), foldwear((-.20, -.86, TOP), 'sweater', '#E9DCC3', .92, -2), foldwear((-.72, -1.42, TOP), 'muffler', '#D9A441', .52, 4, -10)]; look((0, -4.7, .74), (.02, -1.0, .10), 42, (0, -1.0, .1), 3.2); s.background(1920); s.gone = K_(b, *g3); showing(s, None, three=K_(a, g1)); s.run(ONLY)
def crd3(): # what the second item has to match
    s = S_(); counter_(); q = [stand('q' + f, f, .86, 1.041, (x, -1.0, TOP), -9, w, .7) for f, x, w in (('m10c', -1.10, 5), ('m10o', 0, 0), ('m10s', 1.10, -5))]; look((0, -4.7, .72), (0, -1.0, .06), 42, (0, -1.0, .1), 3.2); s.background(1920); s.gone = K_(*q); showing(s, None, c=K_(q[1], q[2]), o=K_(q[2]), all=set()); s.run(ONLY)
def form(): # her own shirt; then with one navy blazer
    s = S_(); floor_(-3.2); studio((0, 0, 1.0), 1.0); st_ = lathe('fst', [(0, 0), (.42, 0), (.44, .03), (.10, .10), (.05, .16), (.05, 1.4), (0, 1.4)], OAK, None, 48); st_.location = (.0, .1, FLOOR); a = faceless(person('forms', (0, .1, 0), -12, full=True)); b = faceless(person('formb', (0, .1, 0), -12, full=True)); look((0, -8.6, 1.05), (.0, 0, .86), 66, (0, -.4, .4), 1.6); s.background(1920); s.gone = K_(b['R']); showing(s, None, bl=K_(a['R'])); s.run(ONLY)
def chen(): # Chennai in December: sun and sea
    s = S_(); sky('#A9DDF0', .95, 30); mesh('sea', [(-60, 9, -1.55), (60, 9, -1.55), (60, 30, -1.4), (-60, 30, -1.4)], [(0, 1, 2, 3)], M('seab', '#3E9DB5', .2, .5, bumps=((3, 6, 1, .4, .08),)), None, False); mesh('snd', [(-40, -14, FLOOR), (40, -14, FLOOR), (40, 9.4, -1.5), (-40, 9.4, -1.5)], [(0, 1, 2, 3)], M('snd', '#EBCF9E', .95, bumps=((30, 30, 30, .25, .01),)), None, False); su = M('sun', '#FFE9A0', 1.); glow(su, 4.); disc(None, (-6.6, 29.5, 8.4), (0, -1, 0), 1.5, .05, su); g = M('plm', '#4F8A4A', .8, sheen=.3); w = M('plt', '#8A6444', .9)
    for x, y, h, k in ((5.4, 5.6, 5.6, 1.), (7.9, 7.6, 6.4, 1.), (-6.6, 7.2, 5.4, .95)):
        tp = (x - .7 * k, y, FLOOR + h); tube([(x, y, FLOOR - .2), (x + .12, y, FLOOR + h * .4), (x - .15, y, FLOOR + h * .75), tp], [.20, .16, .13, .11], w, None, res=5)
        for i in range(9): a = 2 * math.pi * i / 9 + x; ribbon([(tp[0] + math.cos(a) * r, tp[1] + math.sin(a) * r * .8, tp[2] + .55 * r - .42 * r * r) for r in (0, .4, .8, 1.2, 1.6, 2.0)], .42, g, None, .02)
    y = 3.4; [box('cps', (.16, .16, 2.3), (x, y + .12, FLOOR + 1.1), INK, .02) for x in (-1.9, 1.9)]; c = card('chn', 5.0, 1.4, picture('chn', 'chn', .5), None, .05, .05); c.location = (0, y, .35); sunlight((0, 2, 1.0), 1.6); area((-6, -2, 8), (0, 5, 0), 6, 900, '#FFE7B8'); world(.55, '#E6F2F6'); look((0, -9.0, .8), (0, 4.5, .95), 47, (0, y, .4), 8.); s.background(1920); s.run(ONLY)
def plan(): s = S_(); topdown(); c = lay(card('pl', 1.50, .92, picture('pl', 'pl10_0', .7), None, .004, .006), 0, -1.02, .004, 1.0); look((.0, -1.94, 1.36), (.0, -1.06, TOP), 45); s.background(1920); states(s, [c], 'pl', p1='pl10_1', p2='pl10_2', p3='pl10_3'); s.run(ONLY)
# ---- people
def saleN(): two_(DV, AN, ('warm', 'smile', 'calm'), ('calm', 'warm', 'smile'), place=lambda: (floor_(-3.5), plinth(.05, 1.7), manq_((.05, 1.7, 0), 0, arms=('hips', 'down')), studio((0, 0, 1.2), 1.1)), tgt=.95, dx=1.42, lens=62)
def saleO(): two_(DV, 'mohan', ('warm', 'smile', 'calm'), ('warm', 'calm', 'smile'), place=lambda: (floor_(-3.5), plinth(.05, 1.7), manm_((.05, 1.7, 0), 0), studio((0, 0, 1.2), 1.1)), tgt=.99, dx=1.46, lens=60)
def curt(): # Dev in front of a curtain that does not open
    s = S_(); cabin(); curtain(-1.18, 1.73); curtain(-4.42, -3.6, c='#8C4A52'); curtain(2.08, 2.75); studio((0, 0, 1.1), .95); a = person(DV, (-1.95, -.35, 0), 42, full=True); a['look'] = .4; look((0, -10.2, 1.25), (-.35, 0, .78), 54, (0, -.4, 1.2), 1.8); s.background(1920); s.person(a, True, ('calm', 'warm', 'worry')); s.run(ONLY)
def cab_(): cabin(); curtain(-4.42, -3.4); curtain(2.0, 2.9); world(.34)
def angw(): close_('anjw', ('calm', 'sad', 'ask', 'worry'), place=cab_, z=1.40)
def angb(): close_('anjb', ('warm', 'smile', 'calm'), place=cab_, z=1.40)
def mir_(who, moods, arms): s = S_(); floor_(-4.2); mirror_(); studio((0, 0, 1.0), 1.0); a = folk(who, (.0, .15, .0), 0, arms=arms, full=True); look((0, -10.2, 1.05), (.0, 0, .66), 56, (0, -.3, 1.0), 1.9); s.background(1920); s.person(a, False, moods); s.run(ONLY)
def mirw(): mir_('anjw', ('calm', 'sad', 'worry'), ('down', 'down'))
def mirb(): mir_('anjb', ('calm', 'warm', 'smile'), ('down', 'down'))
def devc(): close_(DV, ('warm', 'smile', 'calm'), z=1.44)   # his face comes from repeat-customers/devc
def mohanc(): # his face comes from suggest-the-right-product/mohanc
    s = S_(); storefloor(-3); world(.34); studio((0, 0, 1.4)); a = guard((.10, 0, 0), -11); look((0, -8.6, 1.52), (.07, 0, 1.44), 94, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('warm', 'calm', 'sad', 'smile')); s.run(ONLY)
{f.__name__: f for f in (manq, manp, cou, crd3, form, chen, plan, saleN, saleO, curt, angw, angb, mirw, mirb, devc, mohanc)}[ID]()
