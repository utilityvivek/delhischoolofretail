# "Cash and Suspect Notes": every shot of the lesson.   python cash_notes.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'cash-and-suspect-notes'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def bn(name, file, w, parent=None): return card(name, w, w * .44, picture(name, file, .7), parent, .004, .008) # the teaching note
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42)
LOOK['harmaa'] = {**LOOK['maa'], 'skin': 2, 'top': '#A9A3C4', 'trim': '#EDE8F4', 'print_': '#D9D3EA', 'dupatta': '#F4F1EA', 'leg': '#EDE8F4', 'bangles': ['#B9BCC2']}; LOOK['harmaa'].pop('bindi', None) # Harpreet's mother
SPOT = ((-.52, -.82), (0, -.80), (.52, -.82), (-.27, -1.10), (.27, -1.10)); FAKE = 3
# ---- the notes
def five(): # five notes; one of them is not real
    s = S_(); topdown()
    for i, (x, y) in enumerate(SPOT): lay(bn(f'v{i}', 'c_g', .49), x, y, .004, (3, -2, 4, -3, 2)[i])
    look((.0, -2.10, 1.18), (.0, -.965, TOP), 46); s.background(1920); s.run(ONLY)
def fivet(): # the same five, tilted
    s = S_(); back(poster=None); counter(); box('rise', (1.75, .30, .27), (0, -.86, TOP + .135), oak('oakr', '#8E6A47', '#A98058', '#9A744E'), .02); N = []
    for i in range(5): x, z, y = ((-.54, 0, .54)[i], .27, -.95) if i < 3 else ((-.27, .27)[i - 3], 0, -1.22); g = empty('t', None, (x, y, TOP + z + .125)); g.rotation_euler = (math.radians(-22), 0, 0); N.append(bn(f'v{i}', 'c_g', .50, g))
    ring = card('ring', .55, .27, M('ringm', LIME_, .5) if 'LIME_' in globals() else LIME, N[FAKE].parent, .004, .02); ring.location = (0, .006, 0); s.gone = {ring}; desk((0, -1.1, -.1), 1.05); look((.0, -3.6, .22), (.0, -1.05, -.10), 58, (0, -1.1, -.1), 2.5); s.background(1920)
    def blue(): [swap(MATS[f'v{i}'], 'c_b') for i in range(5) if i != FAKE]
    def pick(): blue(); s.gone = set()
    s.state('blue', N, blue); s.state('pick', [ring, N[FAKE]], pick); s.run(ONLY)
def held(who, w, at, X=(.86, -.10, .28), N=(-.22, -.55, .80)): # a note held by its left edge; g turns the hand and the note together
    g = empty('hg', None, at); h = handrig(who, 'pinch', X, N, 1, bend=(.0, .1, .35)); aim(h, 'pinch', X, N, 1, (-w / 2 + .05, -.012, -.03)); h.parent = g; n = bn('big', 'c_g', w, g); return g, n
def look_(): # against the light: what appears
    s = S_(2560); back(poster=None); counter(); bul = ball_('bul', (.0, -.10, .10), .20) if 'ball_' in globals() else disc(None, (.0, -.10, .10), (0, -1, 0), .46, .02, M('lampm', '#FFF6DC', .4)); desk((0, -1.1, 0), .8); g, n = held('neha', 1.16, (.10, -1.25, .02)); look((.0, -3.5, .10), (.02, -1.2, .02), 52, (0, -1.25, 0), 1.6); s.background(2560); B = [o for o in s.all()]
    def lit(): swap(MATS['big'], 'c_l'); b = MATS['big'].node_tree.nodes['Principled BSDF']; L = MATS['big'].node_tree.links; i = [q for q in MATS['big'].node_tree.nodes if q.type == 'TEX_IMAGE'][0]; L.new(i.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .62; e = MATS['lampm'].node_tree.nodes['Principled BSDF'].inputs; e['Emission Color'].default_value = lin('#FFF1C9'); e['Emission Strength'].default_value = 5.; area((0, -.3, .1), (0, -1.2, 0), .8, 30, '#FFF1C9')
    s.state('lit', B, lit); bpy.context.view_layer.update(); s.m['pts'] = dict(wm=s.xy((.10 + .30, -1.26, .06)), reg=s.xy((.10 - .46, -1.26, .02))); s.run(ONLY)
def feel(): # the raised print
    s = S_(); topdown(); n = lay(bn('big', 'c_g', 1.22), 0, -1.0); look((.0, -2.05, .98), (.0, -1.03, TOP), 46); HX, HN = (-.50, .74, -.40), (.32, .20, .92); h = handrig('neha', 'point', HX, HN, -1, bend=(.0, .1, .30)); aim(h, 'point', HX, HN, -1, (-.075, -1.150, TOP + .012)); s.background(1920); s.state('up', [n], lambda: swap(MATS['big'], 'c_feel')); s.state('old', [n], lambda: swap(MATS['big'], 'c_old')); s.thing('finger', h, catch=[n] + [o for o in s.all() if o.name.startswith('ct')], full=True); s.run(ONLY)
def tilt(): # the thread turns from green to blue; on the other note it does not
    s = S_(); back(poster=None); counter(); desk((0, -1.1, 0), 1.); g, n = held('neha', 1.12, (.12, -1.25, .02)); look((.0, -3.5, .16), (.02, -1.2, .0), 54, (0, -1.25, 0), 1.6); s.background(1920)
    def f(k, real=True): g.rotation_euler = (math.radians(4 - 40 * k), 0, math.radians(3 * k)); swap(MATS['big'], f'c_t{round(6 * max(0., min(1., k * 1.5 - .4)))}' if real else 'c_t0')
    f(0); s.peelseq('tilt', kids(g), 22, f); s.peelseq('fake', kids(g), 22, lambda k: f(k, False)); s.run(ONLY)
# ---- the drawer, the counter, the papers
def tray(): # a cash drawer, seen from above
    m = M('tray', '#2A2D35', .5, .1); box('tb', (1.86, .98, .02), (0, -1.02, TOP + .01), m, .01); [box('tw', (1.86, .03, .13), (0, y, TOP + .065), m, .008) for y in (-1.51, -.53)]; [box('tw', (.03, .98, .13), (x, -1.02, TOP + .065), m, .008) for x in (-.93, -.465, 0, .465, .93)]
    for v, x, n in ((500, -.6975, 5), (200, -.2325, 4), (100, .2325, 6), (50, .6975, 5)): g = notes(v, n, (x, -1.0, TOP + .022), 90); g.scale = (.94,) * 3
    swap(MATS['n500'], 'c_g')
def drawer():
    s = S_(); topdown(); tray(); o = lay(bn('sus', 'c_g', .43), -.69, -1.03, .062, 84); look((-.12, -2.10, 1.30), (-.10, -1.04, TOP), 45); C = [q for q in s.all() if q.name.startswith(('ct', 'n', 'sus', 'tb', 'tw'))]
    X, N = (-.72, .50, -.34), (.45, -.10, .90); h = handrig('neha', 'pinch', X, N, -1, bend=(0, 0, .18)); aim(h, 'pinch', X, N, -1, (-.62, -1.10, TOP + .10)); X2, N2 = (-.96, -.16, .02), (.05, .10, -1.); a = handrig('harpreet', 'open', X2, N2, -1, bend=(.0, -.10, .16)); a.location = (.42, -.95, TOP + .36); s.background(1920); s.thing('hand', h, catch=C, full=True); s.thing('ask', a, catch=C, full=True); s.run(ONLY)
def cashx(): # four notes stay in sight until the change is counted
    s = S_(); topdown(); P = ((-.555, -.80), (-.185, -.80), (.185, -.80), (.555, -.80))
    for i, (x, y) in enumerate(P): lay(bn(f'v{i}', 'c_g', .40), x, y, .004 + .003 * i, (4, -3, 3, -4)[i])
    look((.0, -2.10, 1.18), (.0, -.985, TOP), 46); X, N = (-.66, .60, -.26), (.40, -.02, .92); h = handrig('neha', 'pinch', X, N, -1, bend=(0, 0, .15)); T = Vector((.17, -1.20, TOP + .085)); aim(h, 'pinch', X, N, -1, T); a = bn('g5', 'c_g', .44, h); b = note(100, h, w=.44)
    for o, d, yw in ((b, (-.17, .035, -.006), 14), (a, (-.19, .015, -.001), 4)): o.rotation_euler = (math.radians(-86), math.radians(3), math.radians(yw)); o.location = T + Vector(d) - h.location
    s.background(1920); s.thing('change', h, catch=[o for o in s.all() if o.name.startswith(('ct', 'v'))], full=True); bpy.context.view_layer.update(); s.m['pts'] = {f'n{i + 1}': s.xy((x + .02, y + .02, TOP + .02)) for i, (x, y) in enumerate(P)}; s.run(ONLY)
def papers(): # the receipt from the bank, and the closing sheet
    s = S_(); topdown(); r = lay(card('rc', .66, .78, picture('rc', 'rcpt', .7), None, .004, .006), -.42, -1.0, .004, 4); c = lay(card('cs', .66, .78, picture('cs', 'cs0', .7), None, .004, .006), .42, -1.0, .004, -3); look((.0, -1.95, 1.30), (.0, -1.06, TOP), 45)
    HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig('neha', 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((.46, -1.10, TOP + .012)) - Vector(pn.location); s.background(1920); s.state('diff', [c], lambda: swap(MATS['cs'], 'cs1')); s.thing('pen', h, catch=[c] + [o for o in s.all() if o.name.startswith('ct')], full=True); s.run(ONLY)
def envc(): # the school fees
    s = S_(); storefloor(-3); desk((0, -1.1, .1), 1.); world(.36); look((.0, -3.4, .16), (.03, -1.1, .02), 60, (0, -1.2, .1), .7); X, N = (.86, -.10, .28), (-.22, -.55, .80); h = handrig('kavita', 'pinch', X, N, 1, bend=(.0, .1, .35)); T = Vector((-.31, -1.30, .0)); aim(h, 'pinch', X, N, 1, T); e = card('env', .72, .416, picture('env', 'env', .7), h, .012, .012); e.location = T + Vector((.33, -.002, .0)) - h.location; n = bn('in', 'c_g', .60, h); up = T + Vector((.33, .012, .150)) - h.location; dn = up - Vector((0, 0, .15)); n.location = up; s.background(1280); s.thing('env', h, {'no': lambda: setattr(n, 'location', dn)}, sharp=True); s.run(ONLY)
def pharm(y=2.6, z0=-.9): # shelves of medicine boxes
    box('pw', (14, .1, 9), (0, y + .5, 1.2), M('phw', '#B9CBC8', .9)); rnd = np.random.RandomState(7); cs = [M(f'px{i}', c, .55, .1) for i, c in enumerate(('#F1F0EA', '#3E8E8A', '#D8E3E0', '#C96F5A', '#E9D9A8', '#7FA3BF'))]
    for j in range(6):
        z = z0 + .66 * j; box('ps_', (14, .5, .05), (0, y + .2, z), M('phs_', '#F2F1EC', .6), .006); x = -4.6
        while x < 4.6: w, h = rnd.uniform(.20, .38), rnd.uniform(.22, .46); box('pm', (w, .22, h), (x + w / 2, y + .1, z + .03 + h / 2), cs[rnd.randint(6)], .012); x += w + rnd.uniform(.015, .10)
def past(): # ten years ago, another counter
    s = S_(); pharm(1.4); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 200, '#DCE6F2', 2.5); world(.36, '#D6DEE8'); box('ct', (12, 2.0, .09), (0, -1.0, TOP - .045), M('ctw', '#C9CED2', .35, .3), .015); [turn_(pack('medi', .34, .21, .13, M('medm', '#F1F0EA', .5, .2)), (x, y, TOP), a) for x, y, a in ((-.88, -.80, 14), (-.80, -.62, -8), (.92, -.64, -14))]; desk((0, -1.1, -.2), .9); look((.0, -3.1, .42), (.0, -1.15, -.24), 60, (0, -1.25, -.3), 1.2)
    X, N = (-.78, .34, -.30), (.38, -.42, .82); h = handrig('harmaa', 'pinch', X, N, -1, bend=(0, .1, .25)); T = Vector((.36, -1.34, -.20)); aim(h, 'pinch', X, N, -1, T); n = bn('marked', 'c_ink', .76, h); n.rotation_euler = (math.radians(-16), math.radians(2), math.radians(3)); n.location = T + Vector((-.34, .012, .03)) - h.location; s.background(1280); s.thing('note', h, sharp=True); s.run(ONLY)
# ---- people
def duo4(): # Harpreet and Neha
    s = S_(); back(poster=.0); studio((0, 0, 1.3), 1.05); a = person('harpreet', (-.98, 0, 0), 17); b = person('neha', (.98, 0, -.03), -17); look((0, -8.6, 1.42), (.02, 0, 1.28), 67, (0, -.4, 1.4), 1.6); s.background(1280); s.person(a, True, ('calm', 'sad', 'warm')); s.person(b, False, ('sad', 'calm', 'warm')); s.run(ONLY)
def harsolo(): # Harpreet remembers
    s = S_(); back(poster=1.05); studio((0, 0, 1.4)); a = person('harpreet', (-.12, 0, 0), 9); look((0, -8.6, 1.45), (-.08, 0, 1.50), 94, (-.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'sad', 'warm')); s.run(ONLY)
def maa(): # his mother, at the medicine shop
    s = S_(); pharm(3.); studio((0, 0, 1.4), .82); area((0, -.5, 5.), (0, 3., 1.2), 4, 200, '#DCE6F2', 2.5); world(.36, '#D3DCE8'); a = person('harmaa', (.06, 0, 0), -8, arms=('clasp', 'clasp')); a['down'] = .25; look((0, -8.6, 1.42), (.05, 0, 1.24), 86, (0, -.45, 1.5), 1.1); s.background(1280); s.person(a, False, ('calm', 'worry', 'sad')); s.run(ONLY)
def kav(): # Kavita and the envelope
    s = S_(); storefloor(-3); studio((0, 0, 1.4)); a = person('kavita', (.06, 0, 0), -11, arms=('down', ((.32, -.72, .30), (-.70, -.35, .50), (.55, .20, -.80), 'hold'))); g = empty('eh', a['R'], (.02, -.98, .40)); card('ev', .74, .43, picture('env', 'env', .7), g, .012, .012); g.rotation_euler = (math.radians(-22), math.radians(-5), math.radians(8)); look((0, -8.6, 1.42), (.05, 0, 1.12), 78, (.1, -.45, 1.5), 1.2); world(.34); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile')); s.run(ONLY)
def arjun():
    s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person('arjun', (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 102, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('worry', 'calm', 'warm')); s.run(ONLY)
def serve4(): # Neha at her counter
    s = S_(); back(poster=-1.7); counter(); studio((0, 0, 1.1), 1.1); area((0, -5, 3.2), (0, -1.2, -.6), 3, 60, '#FFF3E0'); pos((1.42, -1.02, TOP), -20, 'p_cash', .82); sound_box((-1.10, -1.05, TOP), 10); a = person('neha', (0, 0, 0), 3, arms=('counter', 'counter')); [lay(bn(f'v{i}', 'c_g', .34), -.02 + .07 * i, -1.36 - .012 * i, .004 + .003 * i, 6 - 7 * i) for i in range(4)]; look((0, -8.8, 1.38), (.05, 0, .88), 57, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile'), seqs={'g': (12, lambda k: a['pose'](None, None, 0, k, None, 'explain'))}); s.run(ONLY)
def line4(): # nobody in the queue noticed
    s = S_(); storefloor(-4); studio((0, 0, 1.0), 1.25); area((0, -7, 4), (0, 0, -.5), 6, 260, '#FFF3E0'); world(.40); s.background(1280)
    for n, x, y, yaw, arms in (('nikhil', -1.16, .75, 14, ('down', 'down')), ('sharmaji', 1.24, .75, -14, ('down', 'down')), ('meera', -2.22, 0, 22, ('down', 'down')), ('sneha', 2.28, 0, -20, ('down', 'down')), ('anjali', .05, 0, -10, ('clasp', 'clasp'))): p = person(n, (x, y, 0), yaw, arms=arms, happy=.5); s.person(p, False, ('calm', 'warm'))
    look((0, -12.4, 1.45), (0, 0, 1.16), 73, (0, -.4, 1.4), 1.6); s.run(ONLY)
{'five': five, 'fivet': fivet, 'look': look_, 'feel': feel, 'tilt': tilt, 'drawer': drawer, 'cashx': cashx, 'papers': papers, 'envc': envc, 'past': past, 'duo4': duo4, 'harsolo': harsolo, 'maa': maa, 'kav': kav, 'arjun': arjun, 'serve4': serve4, 'line4': line4}[ID]()
