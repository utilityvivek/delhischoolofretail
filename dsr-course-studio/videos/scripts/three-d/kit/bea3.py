# Kit file for "Suggest, Don't Push" (Beauty: Match, Don't Push, lesson 3). python3 bea3.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "suggest-dont-push"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit", "beakit"): exec(open(f"{HERE}/{q}.py").read())
NI = 'nikhilstaff'
LOOK['nikk'] = dict(f=0, child=1, skin=2, hair='side', glasses=1, fit='shirt', top='#F1F0EA', trim='#E4E2DA', leg='#3B4357', shoe='#15171C', haircolor='#1D1411')   # Nikhil at school, about 10
LOOK['kida'] = dict(f=0, child=1, skin=1, hair='short', fit='shirt', top='#F1F0EA', trim='#E4E2DA', leg='#3B4357', shoe='#15171C', haircolor='#140D0B'); LOOK['kidb'] = dict(f=1, child=1, skin=0, hair='sleek', fit='shirt', top='#F1F0EA', trim='#E4E2DA', leg='#3B4357', shoe='#15171C')
def hpos(): # the photograph for the poster: photos/be3_him.webp, upright
    s = S_(); box('bk', (14, .1, 12), (0, 3.0, 1.2), M('pbk', '#5A1420', .9), 0); HINT[0] = (.62, .10, -1.); a = folk('himanib', (0, 0, 0), -14, arms=GUARD); HINT[0] = None; glove(a, GUARD[0], -1); glove(a, GUARD[1], 1); area((-2.8, -3.6, 3.2), (0, 0, 1.2), 1.4, 330, '#FFF1DC'); area((3.2, -2.8, 1.6), (0, 0, 1.1), 1.6, 70, '#FF9C8A'); area((2.4, 2.2, 3.4), (0, 0, 1.4), 1.0, 230, '#FFD7A6'); area((-2.6, 2.0, 2.4), (0, 0, 1.4), 1.0, 150, '#FF7A6A'); area((0, 1.0, .2), (0, 3, 1.8), 1.8, 160, '#FF6A5A'); world(.20, '#E8C8C0')
    a['eyes'](0., 0., -.20, -.35); a['talk'](0., 0., .25); look((0, -7.4, 1.20), (.02, 0, 1.04), 86, (0, -.5, 1.4), 2.8); r = sc.render; r.resolution_x, r.resolution_y = (450, 600) if DRAFT else (1200, 1600); r.film_transparent = False; sc.cycles.samples = 6 if DRAFT else 40; r.image_settings.file_format = 'PNG' if DRAFT else 'WEBP'; r.image_settings.color_mode = 'RGB'; r.image_settings.quality = 90; r.filepath = OUT + 'draft/hpos.png' if DRAFT else HERE + '/photos/be3_him.webp'; bpy.ops.render.render(write_still=True); print('DRAFT hpos')
def frt(): # every day Nikhil walks past this poster
    s = S_(); front_(); poster_((-2.45, 2.18, .62), 2.16); a = folk(NI, (1.75, .55, 0), -64, arms=('down', 'down'), full=True, step=.42); studio((1.2, 0, 1.0), .75); look((0, -10.6, 1.30), (-.15, 1.0, .86), 42, (-1.0, 1.4, 1.0), 3.); s.background(1920); s.person(a, False, ('calm', 'smile')); s.run(ONLY)
def pos(): # the poster, close
    s = S_(); front_(.8); poster_((0, 2.18, .62), 2.16); look((0, -6.4, .80), (0, 2.1, .60), 53, (0, 2.1, .7), 5); s.background(1920); s.run(ONLY)
def posz(): # and very close: the mark at the eyebrow
    s = S_(); front_(.8); poster_((0, 2.18, .62), 2.16); look((.25, -5.0, 1.10), (.16, 2.1, 1.02), 160, (0, 2.1, 1.0), 6); s.background(1920); s.run(ONLY)
def ent(): two_(NI, 'himani', ('smile', 'warm', 'calm', 'worry'), ('warm', 'calm', 'smile'), None, ('counter', 'counter'), ('down', 'down'), hold=lambda a, b: bagon(b), dx=1.38, tgt=.86, lens=58, speak=(True, True))
def bagon(b): g = sbag((.80, -.10, -.98), .80, 78, '#B32B34'); g.parent = b['R']; return g   # her sports bag, in her hand
def himc(): close_('himani', ('warm', 'calm', 'stern', 'smile', 'ask', 'sad'), z=1.44, lens=98)
def nikc(): staff_(NI, ('smile', 'worry', 'sad', 'calm', 'warm'))
def sch(): # Nikhil at school: every day somebody said something about his glasses
    s = S_(); box('cw', (18, .1, 10), (0, 3.0, 1.2), M('scw', '#E6D6B4', .9)); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 3, FLOOR), (-15, 3, FLOOR)], [(0, 1, 2, 3)], oak('oakh', '#8A6444', '#B08660', '#9E7550'), None, False); box('bbf', (4.9, .08, 3.0), (.10, 2.92, .92), oak('oakb', '#7A5236', '#9A6E4C', '#8A6042'), .02); c = card('bb', 4.7, 2.82, picture('bb', 'be3_brd', .9)); c.location = (.10, 2.86, .92)
    a = boy('nikk', (-.10, -.30, 0), -6, .66, 1.38, arms=('counter', 'counter')); b = boy('kida', (-1.95, 1.15, 0), 30, .64, 1.36, full=True); d = little('kidb', (1.75, 1.15, 0), -30, .62, 1.40, full=True); box('dsk', (2.0, .8, .08), (-.10, -.95, -1.02), oak('oakd', '#9A7048', '#C49A6C', '#B0865A'), .02); [box('dsl', (.08, .08, 1.4), (-.10 + q * .9, -.95, -1.75), INK, .01) for q in (-1, 1)]; box('bk1', (.52, .38, .05), (.28, -.95, -.955), M('nbkc', '#3E6B9E', .6), .01).rotation_euler = (0, 0, .2)
    area((-3.0, -4.2, 3.0), (0, 0, .2), 2.4, 330, '#FFF0D8'); area((3.4, -3.6, 1.6), (0, 0, .2), 2.6, 110, '#E6EEFF'); area((0, .8, 4.2), (0, 3, 1), 3, 130, '#FFF4E0', 1.5); world(.42, '#EFE6D6'); look((0, -9.0, .70), (0, 0, -.02), 66, (0, -.5, .1), 1.2); s.background(1920); s.person(a, False, ('sad', 'worry', 'calm')); s.run(ONLY)
def post2(): # in front of the poster: it is her
    s = S_(); front_(); poster_((1.02, 2.18, 1.18), 2.16); a = folk(NI, (-1.35, .10, 0), 30, full=True); b = folk('himani', (2.30, .10, 0), -30, arms=('down', 'down'), full=True); studio((.3, 0, 1.1), .9); a['look'] = .25; look((0, -10.2, 1.30), (.42, 0, .86), 62, (0, -.2, 1.3), 1.8); s.background(1920); s.person(a, True, ('calm', 'ask', 'smile', 'worry')); s.person(b, True, ('warm', 'smile', 'calm')); s.run(ONLY)
def fin(): # the national final
    s = S_(); box('bk', (30, .1, 16), (0, 9, 2), M('rbk', '#141A33', .9), 0); rnd = np.random.RandomState(4); CR = [M('crw%d' % i, c, .9) for i, c in enumerate(('#2B3560', '#3A2F52', '#24304A', '#40324A'))]
    for j in range(3):
        for i in range(15): x, y, z = -7.6 + 1.08 * i + rnd.rand() * .3, 5.0 + 1.2 * j, .05 + .95 * j + rnd.rand() * .2; blob((x, y, z), (.30, .30, .36), CR[(i + j) % 4], None, seg=18, rings=12); blob((x, y, z - .80), (.52, .36, .62), CR[(i + 2 * j + 1) % 4], None, seg=18, rings=12)
    LP = M('rlp', '#FFF3D0', .5); glow(LP, 12); [blob((-6.2 + 1.55 * i, 8.6, 4.6 + .25 * (i % 2)), (.13, .10, .13), LP, None, seg=16, rings=10) for i in range(9)]
    box('rfl', (16, 7, .1), (0, 1.2, FLOOR + .02), M('rfl', '#C9D3E2', .8), 0); [tube([(-6, 2.6, z), (6, 2.6, z)], .055, M('rop' + c, c, .5, .3), None, res=6) for z, c in ((-.55, '#C8232E'), (.25, '#F4F1E8'), (1.05, '#3E6FC0'))]; [box('rps', (.30, .30, 4.4), (q * 4.3, 2.7, -.35), M('rps', '#C8232E', .5, .3), .05) for q in (-1, 1)]
    a = folk('himanib', (.0, 0, 0), 4, arms=('hips', RAISE), full=True); glove(a, RAISE, 1); medal(a); plaster(a, .246, 1.800, 62, .95)
    area((-2.6, -4.2, 3.6), (0, 0, 1.2), 1.8, 330, '#FFF1DC'); area((3.4, -3.4, 2.0), (0, 0, 1.0), 2.2, 110, '#CFE0FF'); area((2.4, 2.4, 4.0), (0, 0, 1.4), 1.0, 260, '#FFE0B0'); area((-2.8, 2.2, 3.4), (0, 0, 1.4), 1.0, 170, '#9CC0FF'); area((0, 3.6, 5.0), (0, 6.5, .6), 6, 330, '#7F95E0', 2.); world(.20, '#AEB9DC'); look((0, -10.0, 1.20), (.16, 0, 1.16), 60, (0, -.4, 1.4), 2.); s.background(1920); s.person(a, False, ('smile', 'warm')); s.run(ONLY)
def con(): s = S_(); counter_(); c = stand('cn', 'be3_con', 2.40, 1.145, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .72), (0, -1.0, .10), 44, (0, -1.0, .3), 3.2); s.background(1920); s.run(ONLY)
def nos(): cardset(('be3_x1', 'be3_x2', 'be3_x3'), 1.02, 1.10, 'abc', .04, 42, h=.832)
def big_(x=0, y=-1.02, k=1.42): return pumpb((x, y, TOP), 'be3_m1', k)
def small_(x=0, y=-1.02, k=1.42): return pumpb((x, y, TOP), 'be3_m2', k, 0, '#CFE0EC', .135, .40, 'psl', True)
def prd(): # one main product, one simple reason; then one lower-price choice
    s = S_(); counter_(.95); A_ = big_(-1.02); c = stand('rs', 'be3_rs', 1.32, .631, (.20, -.94, TOP), -9, -3, .7); p1 = stand('p1', 'be3_p1', .66, .373, (-1.02, -1.42, TOP), -14, 0, .7); R_ = box('rsr', (.74, .56, .24), (1.16, -1.00, TOP + .12), OAK, .02); B_ = pumpb((1.16, -1.02, TOP + .24), 'be3_m2', 1.42, 0, '#CFE0EC', .135, .40, 'psl', True); p2 = stand('p2', 'be3_p2', .66, .373, (1.16, -1.46, TOP), -14, 0, .7); R_ = [R_]; look((0, -4.7, .74), (.06, -1.0, .10), 42, (0, -1.0, .3), 3.4); s.background(1920)
    K = lambda *q: set(sum([kids(o) for o in q], [])); X = K(B_, p2.parent) | set(R_); s.gone = X | K(c.parent, p1.parent); showing(s, None, a=X | K(c.parent), b=X, c=set()); s.run(ONLY)
def goods3(): pumpb((-.18, -.66, TOP), 'be3_m1', .74, 6); pumpb((.26, -.74, TOP), 'be3_m2', .82, -4, '#CFE0EC', .135, .40, 'psl', True)
def two4(): two_(NI, 'himani', ('warm', 'smile', 'calm', 'worry'), ('calm', 'smile', 'warm'), goods3, ('offer', 'counter'), ('down', 'down'), hold=lambda a, b: bagon(b), tgt=.92, lens=58, dx=1.40)
def prac(): paper_('be3_b0', a='be3_b1', b='be3_b2')
TM = {'bxa': dict(skin=4, hair='bob', haircolor='#120C0A'), 'bxb': dict(skin=2, hair='sleek', haircolor='#2E1C16'), 'bxc': dict(skin=0, hair='braid', haircolor='#17100E'), 'bxd': dict(skin=1, hair='bun', haircolor='#120C0A')}
for q, d in TM.items(): LOOK[q] = {**LOOK['himani'], 'watch': 0, **d}
def team(): # one week later: Himani and her whole team. Every face has a mark of its own
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.25); world(.40); P = [folk('bxa', (-2.75, .55, 0), 14, full=True), folk('bxb', (-1.42, .05, 0), 8, full=True), folk('himani', (0, -.22, 0), 0, arms=('hips', 'down'), full=True), folk('bxc', (1.42, .05, 0), -8, full=True), folk('bxd', (2.75, .55, 0), -14, full=True)]; plaster(P[1], -.250, 1.415, 20); plaster(P[3], .0, 1.512, 0, .95); scar_(P[0], -1, '#A8705A'); scar_(P[4], 1, '#CF9C82', .150); K = headskin(P[4]); tube([tuple(K.at(x, z, .004)[0]) for x, z in ((-.330, 1.480), (-.290, 1.445), (-.262, 1.400))], [.004, .008, .004], M('scar#CF9C82', '#CF9C82', .4, .15), headtop(P[4]))
    look((0, -10.4, 1.40), (0, 0, .92), 50, (0, -.4, 1.4), 2.2); s.background(1920); [s.person(p, False, ('calm', 'warm', 'smile')) for p in P]; s.run(ONLY)
def nikw(): staff_(NI, ('smile', 'warm', 'calm', 'ask', 'worry'), hold=lambda a: tiltg(a, 10))   # his glasses are not straight
{f.__name__: f for f in (hpos, frt, pos, posz, ent, himc, nikc, sch, post2, fin, con, nos, prd, two4, prac, team, nikw)}[ID]()
