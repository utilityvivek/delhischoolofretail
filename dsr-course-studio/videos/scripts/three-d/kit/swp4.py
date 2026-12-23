# Selling Without Pressure, "Upselling Without Pushing": every shot.   python swp4.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'upselling-without-pushing'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
GOODS = 'electronics'   # a mixer grinder is sold in an electronics and appliances store
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
def stand(name, file, w, h, loc, tilt=-10, yaw=0): g = empty(name); turn_(g, loc, yaw); c = card(name, w, h, picture(name, file, .6), g, .010, .012); c.rotation_euler = (math.radians(tilt), 0, 0); c.location = (0, 0, h / 2 * math.cos(math.radians(tilt))); return c
NK = 'nikhilstaff'
RH = 'rohit'
LOOK['sunita'] = {**LOOK['maa'], 'skin': 2, 'haircolor': '#5E5852', 'glasses': 1, 'top': '#6E4560', 'trim': '#D9B27A', 'print_': '#C9A0B4', 'dupatta': '#E8D8DC', 'leg': '#EDE4DA', 'bangles': ['#D9A441', '#6E2F4A', '#D9A441']}   # Sunita ji, a grandmother
# ---- the things
def mixer(loc=(0, 0, 0), yaw=0, big=True, k=1., parent=None): # a mixer grinder: big = 750 watt, dark with a red line; small = 500 watt, white
    g = empty('mxr', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; W, H, J, R0 = (.56, .36, .52, .185) if big else (.46, .27, .36, .150); n = 'b' if big else 's'
    B = M('mx' + n, '#23262E' if big else '#ECEAE3', .28, .5); T = M('mxst', '#C6CAD0', .22, .3, metal=1.); A = M('mxa' + n, '#B5362E' if big else '#4F86A8', .35, .4)
    box('mx1', (W, W * .92, H), (0, 0, H / 2 + .02), B, .085, g, 6); box('mx2', (W + .012, W * .92 + .012, .030), (0, 0, .085), A, .012, g, 3); [blob((sx * W * .36, sy * W * .33, .012), (.035, .035, .018), BLACK, g, seg=20, rings=10) for sx in (-1, 1) for sy in (-1, 1)]
    lathe('mx3', [(R0 + .035, H + .005), (R0 + .035, H + .045), (R0 + .010, H + .065), (0, H + .065)], BLACK, g, 56); z = H + .062
    lathe('mxj', [(R0 - .030, z), (R0 - .010, z + .02), (R0 + .012, z + J * .55), (R0 + .035, z + J), (R0 + .042, z + J + .008), (R0 + .030, z + J + .012)], T, g, 72); lathe('mxl', [(R0 + .046, z + J), (R0 + .048, z + J + .035), (R0 + .010, z + J + .065), (.07, z + J + .075), (.062, z + J + .115), (0, z + J + .120)], M('mxld' + n, '#17191E' if big else '#5F93B2', .2, .5), g, 64)
    tube([(R0 + .015, 0, z + J * .92), (R0 + .125, 0, z + J * .90), (R0 + .150, 0, z + J * .70), (R0 + .135, 0, z + J * .30), (R0 + .005, 0, z + J * .20)], .030, BLACK, g, res=6)
    y = -W * .46 - .004; o = lathe('mxk', [(0, .045), (.052, .045), (.060, .030), (.066, 0)], T, g, 40); o.rotation_euler = (math.radians(90), 0, 0); o.location = (W * .27, y, H * .60); c = card('mxt', W * .52, W * .52 * .36, picture('mxt' + n, 'mxt' + n, .4, .3), g, .004, .01); c.location = (-W * .14, y - .003, H * .62); return g
def tiffin(loc=(0, 0, 0), yaw=0, k=1., parent=None): # a child's steel tiffin box, two storeys, with a handle; its top is at .60
    g = empty('tif', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; T = M('mxst', '#C6CAD0', .22, .3, metal=1.); Y = M('tfy', '#E0A02E', .4, .4)
    [lathe('tf', [(.0, z), (.180, z), (.196, z + .015), (.200, z + .16), (.206, z + .175), (.200, z + .185)], T, g, 64) for z in (.0, .185)]; lathe('tfb', [(.2035, .225), (.2055, .230), (.2055, .315), (.2035, .320)], Y, g, 64); lathe('tfl', [(.206, .365), (.206, .390), (.16, .415), (0, .425)], T, g, 64)
    [box('tfc', (.022, .06, .34), (s * .216, 0, .235), T, .006, g) for s in (-1, 1)]; tube([(-.216, 0, .39), (-.205, 0, .50), (-.12, 0, .585), (.12, 0, .585), (.205, 0, .50), (.216, 0, .39)], .017, Y, g, res=6); return g
def bowl(loc, k=1.): g = empty('bwl'); turn_(g, loc, 0); g.scale = (k,) * 3; lathe('bw', [(0, 0), (.09, 0), (.10, .012), (.165, .07), (.195, .135), (.200, .140), (.190, .140), (.155, .075), (.0, .03)], M('mxst', '#C6CAD0', .22, .3, metal=1.), g, 64); blob((0, 0, .104), (.172, .172, .022), M('chut', '#5C8A3A', .75, bumps=((60, 60, 60, .5, .03),)), g); return g
def holdphone(p, P, file): wr, x, n = [np.array(q, float) * (-1, 1, 1) for q in P[:3]]; g, c = phone(file); inhand(g, wr, x, n, -1, (.175, .045, -.085), p['R'])
SPK = ((.33, -.60, .30), (-.92, -.12, .20), (.10, -.97, .12), 'grip')   # the phone in front of her: the speaker is on
def othershop(): # a store in another city: blue-grey, not ours, no poster
    box('ow', (24, .2, 14), (0, 3.4, 1.5), M('owm', '#9FB0BC', .9), 0); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 230, '#EAF2FF', 2.5); world(.34, '#DDE4EA'); cs = ('#C9603F', '#E9E5DB', '#3C567E', '#D49D3A')
    for z in (.02, 1.25): box('os', (9, .62, .08), (0, 3.0, z), PALE); [egoods((-4 + i * .80, 2.96, z + .04), i * 3 + int(z * 2), 1.15) for i in range(11)]
def kitchen(): # Maa's kitchen, evening
    box('kw', (24, .1, 14), (0, 2.4, 1.5), M('kwm', '#D8C6A2', .9), 0); [box('kt', (.40, .03, .40), (-3.9 + .42 * i, 2.33, .0 + .42 * j), M('ktl%d' % ((i + j) % 2), ('#E8E0CE', '#CFDAD0')[(i + j) % 2], .3, .3), .008) for i in range(20) for j in range(2)]; box('ks', (7.4, .42, .07), (0, 2.12, 1.35), OAK, .01)
    for i, c in enumerate(('#B5562E', '#C8973C', '#7A8F4E', '#8E4A3A', '#D9C39A', '#5F7F6B', '#B5562E', '#C8973C', '#7A8F4E')): x = -3.2 + .8 * i; lathe('kj', [(0, 0), (.17, 0), (.18, .02), (.18, .40), (.15, .44)], M('kj' + c, c, .35, .4), None, 40).location = (x, 2.1, 1.39); lathe('kl', [(.165, .43), (.165, .52), (0, .53)], M('mxst', '#C6CAD0', .22, .3, metal=1.), None, 40).location = (x, 2.1, 1.39)
    area((2.4, -.8, 3.6), (0, 0, .6), 1.6, 130, '#FFD49A'); area((0, .2, 4.6), (0, 2.4, 1.0), 3, 150, '#FFE2B8', 1.5); world(.28, '#E6D3C0')
# ---- the store
def shelf2(): # both models on one shelf: the big one in front, the simple one at the side
    s = S_(); box('rw', (12, .1, 8), (0, .75, .8), M('rwm', '#D8C9B2', .85)); box('rs', (7, 1.7, .09), (0, -.45, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .015); box('rs2', (7, .5, .08), (0, .45, 1.22), OAK, .012); area((-1.7, -2.6, 2.2), (0, -.4, 0), 1.2, 80, '#FFEFD6'); area((2.2, -2.4, .9), (0, -.4, 0), 1.6, 26, '#DCE8FF'); world(.32)
    egoods((2.0, .30, TOP), 4, 1.25, -8); egoods((.26, .34, TOP), 2, 1.2); egoods((-1.75, .25, TOP), 0, 1.3, 10); [egoods((x, .42, 1.27), q, 1.1) for x, q in ((-1.7, 0), (-.9, 2), (-.1, 5), (.7, 3), (1.5, 6), (2.3, 4))]; mixer((-.45, -.62, TOP), 10, True, 1.28); mixer((.92, -.20, TOP), -10, False, 1.16)
    for n, x, y in (('pt7', -.45, -1.12), ('pt5', .92, -.86)): c = stand(n, n, .50, .235, (x, y, TOP), -16)
    look((.18, -4.6, .52), (.18, -.5, .06), 47, (0, -.85, 0), 2.6); s.background(1920); s.run(ONLY)
def two4(who, things, m1, m2):
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (1.45, 5., .09), (0, 1.2, TOP - .045), OAK, .015); box('cf', (1.32, 4.9, 2.0), (0, 1.2, TOP - 1.09), INK, .02); box('cl', (1.33, 4.91, .05), (0, 1.2, TOP - .30), LIME, 0); area((0, -4.4, 1.6), (0, -.8, -.3), 1.2, 26, '#FFF3E0'); things(s); a = person(RH, (-1.52, .1, 0), 38); b = person(who, (1.52, .1, -.10), -36, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -10.2, 1.35), (.0, 0, .84), 62, (0, -.4, 1.2), 1.3); s.background(1280); s.person(a, True, m1); s.person(b, True, m2); s.run(ONLY)
def saleU(): two4('sunita', lambda s: (mixer((-.20, -.55, TOP), 10, True, .80), tiffin((.36, -1.02, TOP), 12, .72)), ('warm', 'calm', 'smile'), ('warm', 'calm', 'smile'))
def saleM(): two4('meera', lambda s: (mixer((-.33, -.62, TOP), 10, False, .74), mixer((.33, -.62, TOP), -8, True, .74)), ('warm', 'smile', 'calm'), ('calm', 'warm', 'smile'))
def close_(who, moods): s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person(who, (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, moods); s.run(ONLY)
def sunc(): close_('sunita', ('calm', 'warm', 'worry'))
def meec(): close_('meera', ('warm', 'calm', 'smile'))
def rohc(): s = S_(); back(poster=-1.05); studio((0, 0, 1.4)); a = person(RH, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.44), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('warm', 'calm', 'smile', 'worry')); s.run(ONLY)
def rohp(): # Rohit, the phone in front of him
    s = S_(); back(poster=1.25); studio((0, 0, 1.4)); a = person(RH, (.12, 0, 0), -12, arms=(SPK, 'down')); holdphone(a, SPK, 'pm_talk'); look((0, -8.6, 1.42), (.08, 0, 1.22), 84, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'worry', 'sad', 'warm', 'smile')); s.run(ONLY)
def phn(): # Maa calls
    s = S_(); storefloor(-3); area((-1.4, -2.6, 1.6), (0, -1.1, .1), 1.2, 40, '#FFE9CC'); area((1.8, -2.2, .9), (0, -1.1, .1), 1.4, 20, '#CFE0FF'); world(.26); look((.0, -3.4, .20), (.03, -1.1, .08), 66, (0, -1.2, .1), .7); h = handrig(RH, 'grip', (-1, .08, .12), (0, 1, .05), -1, bend=(.30, .1, .8)); h.location = (.19, -1.2, .02); h.scale = (1.28,) * 3; ph, c = phone('pm_ring', h); ph.location = (-.175, -.085, .045); s.background(1920); states(s, [c], 'phs', talk='pm_talk'); s.run(ONLY)
def tifs(): # the tiffin box goes back
    s = S_(); box('rw', (12, .1, 8), (0, .75, .8), M('rwm', '#D8C9B2', .85)); box('rs', (7, 1.5, .09), (0, -.45, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .015); area((-1.7, -2.6, 2.2), (0, -.4, 0), 1.2, 78, '#FFEFD6'); area((2.2, -2.4, .9), (0, -.4, 0), 1.6, 22, '#DCE8FF'); world(.30)
    egoods((-1.45, -.10, TOP), 3, 1.25, 10); egoods((1.62, -.08, TOP), 5, 1.25, -12); t = tiffin((0, -.75, TOP), 14, 1.35); X, N = (-.80, .30, -.26), (-.20, .22, .95); h = handrig('sunita', 'pinch', X, N, -1, bend=(.0, .05, .30)); aim(h, 'pinch', X, N, -1, (.06, -.77, TOP + .80)); g = tiffin((0, 0, 0), 14, 1.35, None); g.parent = h; g.location = Vector((0, -.75, TOP + .003)) - h.location
    C = [o for o in s.all() if o not in set(kids(h)) | set(kids(t))]; look((.05, -4.1, .45), (.10, -.75, -.06), 48, (0, -.85, -.1), 2.4); s.background(1920); s.gone = set(kids(t)); s.thing('put', h, catch=C, sharp=True, full=True); s.state('on', C + kids(t), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def counter_(): back(poster=None); counter(); desk((0, -1.1, -.1), .85)
def bothm(): # both, side by side, and who each one is for
    s = S_(); counter_(); mixer((-1.20, -.95, TOP), 8, False, .95); mixer((.16, -.95, TOP), -4, True, .95); a = stand('m5', 'm5', .64, .305, (-.57, -1.20, TOP), -12, 4); b = stand('m7', 'm7', .64, .305, (.86, -1.20, TOP), -12, -6); look((-.10, -4.7, .62), (-.10, -1.05, -.02), 43, (0, -1.25, -.1), 3.2); s.background(1920); s.gone = {a, b}; s.state('c5', [a], lambda: setattr(s, 'gone', {b})); s.state('c7', [b], lambda: setattr(s, 'gone', {a})); s.run(ONLY)
def exch(): # Sunita ji's counter, put right
    s = S_(); counter_(); mixer((-.62, -.92, TOP), 8, False, 1.05); c = stand('apv', 'apv', .60, .50, (.20, -.86, TOP), -14, -4); t = tiffin((.98, -1.12, TOP), -14, 1.05); look((.05, -4.3, .60), (.12, -1.05, -.05), 45, (0, -1.15, -.1), 3.2); s.background(1920); s.gone = set(kids(t)); s.state('tf', [o for o in s.all()], lambda: setattr(s, 'gone', set())); s.run(ONLY)
def diary(): # that night, three rules
    s = S_(); topdown(.92); c = lay(card('dy', 1.10, .90, picture('dy', 'dy0', .7), None, .010, .010), 0, -1.02, .006, 1.5); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'dy', d1='dy1', d2='dy2', d3='dy3'); s.thing('pen', penhand(RH, (.40, -.80)), catch=C, full=True); s.run(ONLY)
def plan(): # the practice
    s = S_(); topdown(); c = lay(card('pl', 1.10, .90, picture('pl', 'pl0', .7), None, .004, .006), 0, -1.02, .004, -1.2); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); s.background(1920); states(s, [c], 'pl', p1='pl1', p2='pl2', p3='pl3', p4='pl4'); s.run(ONLY)
# ---- Maa
def maas(): # in the other store
    s = S_(); othershop(); studio((0, 0, 1.4)); a = person('maa', (.12, 0, 0), -12, arms=(SPK, 'down')); holdphone(a, SPK, 'pr_talk'); look((0, -8.6, 1.42), (.08, 0, 1.14), 78, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'worry', 'sad')); s.run(ONLY)
def maah(): # at home, the chutney is ready
    s = S_(); kitchen(); studio((0, 0, 1.3), .8); box('ct', (12, 1.1, .09), (0, -1.0, TOP - .045), oak('oakk', '#6E6A66', '#8E8983', '#7E7974'), .02); box('kf', (12, .06, 2.4), (0, -1.50, TOP - 1.29), M('kfm', '#B8906A', .6), .01); mixer((1.12, -.95, TOP), -14, False, .92); bowl((-1.05, -1.10, TOP), 1.15); a = person('maa', (-.05, 0, 0), -4, arms=(SPK, 'down')); holdphone(a, SPK, 'pr_talk'); look((0, -8.6, 1.30), (.06, 0, .63), 51, (0, -.6, .9), 1.4); s.background(1920); s.person(a, True, ('warm', 'smile', 'calm')); s.run(ONLY)
def chutc(): # one small bowl
    s = S_(); kitchen(); box('ct', (12, 1.6, .09), (0, -1.0, TOP - .045), oak('oakk', '#6E6A66', '#8E8983', '#7E7974'), .02); mixer((-.52, -.85, TOP), 12, False, 1.15); bowl((.62, -1.22, TOP), 1.35); desk((0, -1.1, -.1), .9); look((.05, -4.1, .60), (.05, -1.05, -.05), 45, (0, -1.15, -.2), 2.6); s.background(1920); s.run(ONLY)
{f.__name__: f for f in (shelf2, saleU, saleM, sunc, meec, rohc, rohp, phn, tifs, bothm, exch, diary, plan, maas, maah, chutc)}[ID]()
