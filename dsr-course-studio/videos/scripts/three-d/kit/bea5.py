# Kit file for "Read the Pack" (Beauty: Match, Don't Push, lesson 5). python3 bea5.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "read-the-pack"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit", "beakit"): exec(open(f"{HERE}/{q}.py").read())
C5 = '#EFE6F6'; LC = '#6A4A9A'
def cream5(loc, k=1., yaw=0, **q): return jarc(loc, 'be5_crm', k, yaw, C5, True, 'j5', lc=LC, **q)
FAR = [(-6.6, 3.6, .10), (-5.2, 3.2, .02), (-3.8, 3.7, .16), (-2.4, 3.3, .04), (-1.0, 3.7, .12), (.45, 3.3, .0), (1.9, 3.7, .14), (3.35, 3.3, .05), (4.8, 3.7, .12), (6.2, 3.3, .04)]   # the row far away, in the dark
BK = ('meera', 'arjun', 'khushi', 'kavita', 'raghav', 'himani', 'sneha', 'nikhil', 'shruti', 'neha', 'priya', 'vikramc')
NEAR = (('meera', -4.3, 1.4), ('arjun', -2.75, 1.0), ('khushi', -1.35, 1.5), ('raghav', .15, .9), ('kavita', 1.55, 1.4), ('himani', 2.95, 1.0), ('neha', 4.35, 1.5), ('nikhil', -3.5, -.9), ('priya', -1.9, -.6), ('sneha', -.45, -1.0), ('ishani', 1.0, -.7), ('mohanp', 2.5, -1.0), ('tara', 3.9, -.6))
def people_(P): # the ones who stand near us, from behind: (who, x, y)
    for w, x, y in P: a = folk(w, (x, y, 0), 180 + (x * -2.2), full=True); L = LOOK[w]; blob((0, .185, .845), (.150, .085, .150), cloth(L['trim']) if L['fit'] in ('shirt', 'polo', 'tee') else fabric(L), a['R'], seg=30, rings=18)
def mall(): # the last evening of the year
    s = S_(); mall_(); crowd_(FAR); people_(NEAR); area((-3.0, -5.6, 4.4), (0, .6, .8), 2.4, 330, '#E9D8FF'); look((0, -10.6, 3.60), (0, 4.0, 1.98), 40, (0, 5.5, 1.6), 1.8); s.background(1920); c = next(o for o in bpy.data.objects if o.type == 'MESH' and o.data.materials and o.data.materials[0] == MATS['scr']); states(s, [c], 'scr', a='be5_c10', b='be5_c9', c='be5_c8', n='be5_ny'); s.run(ONLY)
def jar(): # the cream on the table of the green room; two hours are left
    s = S_(); green_(None); box('gt2', (9, 1.8, .10), (0, -.90, TOP - .05), OAK, .02); cream5((-.62, -1.05, TOP), 1.72, 6); wclock((1.02, -.60, .18), 1.14, -8, 10, 0); box('cst', (.5, .3, .13), (1.02, -.58, TOP + .065), DARK, .02); area((-1.6, -3.2, 1.8), (0, -1.0, -.2), 1.2, 62, '#FFE9CC'); look((0, -4.7, .74), (.10, -1.0, .13), 46, (-.3, -1.3, .1), 2.8); s.background(1920); s.run(ONLY)
JH = ((.470, -.660, .060), (-.42, -.42, .78), (-.20, -.90, -.36), 'open')
def jarhand5(a, k=.62, s=1): return jarc((.74 * s, -.93, .285), 'be5_crm', k, -14 * s, C5, True, 'jhl', a['R'], lc=LC)
def two1(): two_('rohit', 'shrutis', ('smile', 'warm', 'calm'), ('warm', 'calm', 'smile'), None, ('counter', 'offer'), ('clasp', 'clasp'), hold=lambda a, b: jarhand5(a), tgt=.92, lens=58, dx=1.40)
def rohc(): staff_('rohit', ('smile', 'worry', 'calm', 'sad', 'warm'))
def pck5(name, first, **S): # the back of the pack, close
    s = S_(); counter_(.95); g, c = pack_((-.02, -.98, TOP), first, 1.16, 1.46, .52, -4, 'pck', '#E3D8EE'); cream5((1.04, -1.00, TOP), .98, -12); look((0, -4.7, .84), (.10, -1.0, .245), 50, (0, -1.2, .3), 3.4); s.background(1920); states(s, [c], 'pck', **S); s.run(ONLY)
def pck(): pck5('pck', 'be5_k0', j='be5_kj', b='be5_kb')
def pck2(): pck5('pck2', 'be5_k0', a='be5_k1', b='be5_k2', i='be5_ki', c='be5_k3', x='be5_kx', y='be5_ky')
JV = ((.420, -.700, .300), (-.55, -.42, .60), (-.35, -.80, .30), 'hold')
def viks(): # closing time: he looks at ten packs, and stops at this one
    def hold(a): g, o = pack_((.12, -.86, .10), 'be5_k0', .50, .63, .22, 0, 'pkh', '#E3D8EE', a['R']); g.rotation_euler = (math.radians(-8), 0, math.radians(180 - 16))
    staff_('vikram', ('calm', 'stern', 'worry', 'warm'), z=1.14, poster=1.30, arms=(PH5, PH5), lens=78, hold=hold, speak=False)
PH5 = ((.44, -.62, .22), (-.42, -.62, .58), (-.80, .30, -.30), 'hold')
def cal(): # it belongs to the time before January
    s = S_(); counter_(.95); c = stand('m5', 'be5_m0', 2.30, 1.164, (.0, -.95, TOP), -8, 0, .7); look((0, -4.7, .74), (0, -1.0, .11), 44, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'm5', a='be5_m1', b='be5_m2'); s.run(ONLY)
def run5(place, loc, yaw, cam, tgt, lens, moods=('worry', 'ask')): # Rohit runs; the frames of his step are the sequence "run"
    s = S_(); place(); a, fn = runner('rohit', loc, yaw); a['talk'](0., 0., -.15); a['eyes'](0., 0., .30, .8); jarc((0, -.10, -.06), 'be5_crm', .50, 0, C5, True, 'jrn', None, lc=LC) if False else None; look(cam, tgt, lens, (loc[0], loc[1] - .4, 1.0), 1.6); s.background(1920); K = lambda *q: kids(a["R"]); s.seq('run', K(), 8, fn, K); s.run(ONLY)
def run1(): run5(lambda: (mall_(), people_((('meera', -2.05, 1.5), ('arjun', -3.45, .8), ('khushi', 1.95, 1.7), ('raghav', 3.40, .9), ('kavita', -.85, 3.2), ('neha', 1.05, 3.4), ('ishani', -3.0, 3.4), ('himani', 3.0, 3.6), ('sneha', -4.9, 2.4), ('nikhil', 4.9, 2.6))), area((-2.4, -5.0, 2.6), (0, -.6, 1.2), 1.4, 300, '#FFE7D0')), (.0, -.6, 0), 14, (0, -10.4, 1.25), (.05, 0, .62), 48)
def stair(): # the lift is full: he takes the stairs
    def place():
        box('w', (30, .2, 16), (0, 3.2, 1.5), M('stw', '#CFC4DA', .85), 0); m = M('stp', '#EDE7F2', .5, .2); n = M('stn', '#8E84A6', .6); [(box('st', (.92, 3.0, .34), (-4.6 + .80 * i, 1.4, FLOOR + .17 + .34 * i - .34 * 3), m, .02), box('stf2', (.92, 3.0, 6), (-4.6 + .80 * i, 1.42, FLOOR - 3.0 + .34 * i - .34 * 3), n, 0)) for i in range(13)]
        tube([(-5.0, 2.7, FLOOR + .55), (5.8, 2.7, FLOOR + 5.15)], .055, M('rlm', '#C79A4E', .3, .4, metal=.8), None, res=4); [tube([(-4.6 + 1.6 * i, 2.7, FLOOR - .7 + .68 * i), (-4.6 + 1.6 * i, 2.7, FLOOR + .72 + .68 * i)], .028, STEEL, None, res=4) for i in range(7)]; wclock((-2.75, 3.05, 2.35), 1.15, 0, 11, 55)
        studio((0, 0, 1.0), 1.15); area((0, -1.0, 5.4), (0, 3.0, 1.0), 4, 300, '#E9E2FF', 2.4); world(.38, '#E4DDF0')
    run5(place, (.15, .75, .82), 62, (0, -10.4, 1.70), (.10, 0, 1.36), 42)
def lift(): # 11:55, and the lift is full
    s = S_(); box('w', (30, .2, 16), (0, 3.0, 1.5), M('stw', '#CFC4DA', .85), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 3, FLOOR), (-15, 3, FLOOR)], [(0, 1, 2, 3)], M('mfl', '#D8D1C4', .16, .4), None, False); D = M('lfd', '#AEB4BE', .28, .4, metal=.85, bumps=((2, 90, 2, .05, .01),)); [box('lf1', (1.42, .06, 4.1), (.95 + q * .725, 2.86, FLOOR + 2.05), D, .01) for q in (-1, 1)]; [box('lf2', q, p, M('lff', '#3A3550', .4, .3), .02) for q, p in (((.22, .16, 4.35), (-.62, 2.86, FLOOR + 2.17)), ((.22, .16, 4.35), (2.52, 2.86, FLOOR + 2.17)), ((3.36, .16, .24), (.95, 2.86, FLOOR + 4.28)))]
    c = card('ful', .98, .42, screen('ful', 'be5_ful', 1.6), None, .01, .03); c.location = (.95, 2.74, 2.35); box('flb', (1.10, .08, .54), (.95, 2.82, 2.35), BLACK, .02); wclock((-2.75, 2.90, 1.75), 1.20, 0, 11, 55); box('lbt', (.24, .06, .44), (-1.12, 2.90, -.30), STEEL, .02); m = M('lbl', '#FF6A4A', .4); glow(m, 3); disc(None, (-1.12, 2.86, -.22), (0, -1, 0), .060, .02, m); a = folk('rohit', (-.95, .40, 0), 52, full=True); studio((0, 0, 1.1), 1.1); area((0, -1.0, 5.4), (0, 3.0, 1.0), 4, 260, '#E9E2FF', 2.4); world(.38, '#E4DDF0'); look((0, -9.8, 1.35), (.05, 0, .92), 46, (0, 1.0, 1.2), 2.); s.background(1920); s.person(a, False, ('worry', 'ask', 'calm')); s.run(ONLY)
def run2(): # behind the stage, to the green room
    def place():
        curtain(-9, 9, 3.2, '#4A2F6A', 8.0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 4, FLOOR), (-15, 4, FLOOR)], [(0, 1, 2, 3)], M('bkf', '#4A4060', .3, .3), None, False); m = M('mls', '#FFE2A0', .4); glow(m, 7); [blob((-6 + .6 * i, 2.7, 3.0 - .30 * math.sin(math.pi * (i % 5) / 5)), (.055,) * 3, m, None, seg=12, rings=8) for i in range(21)]; box('gsb', (2.24, .08, .74), (1.75, 2.62, 2.05), INK, .02); c = card('gsg', 2.14, .642, picture('gsg', 'be5_gr', .5), None, .01, .02); c.location = (1.75, 2.57, 2.05); studio((0, 0, 1.0), 1.1); area((3.4, 1.2, 2.6), (0, 0, 1.0), 1.2, 120, '#FF9CC0'); area((-3.4, 1.2, 2.6), (0, 0, 1.0), 1.2, 110, '#8FA8FF'); world(.30, '#C4B8E0')
    run5(place, (-.35, -.4, 0), 40, (0, -9.6, 1.30), (.0, 0, .92), 58)
def dts(): # use before: the first day of the month. Expiry: its last day
    s = S_(); counter_(.95); c = stand('d5', 'be5_d0', 2.20, 1.25, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .74), (0, -1.0, .15), 44, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'd5', a='be5_d1', b='be5_d2', c='be5_d3'); s.run(ONLY)
def prac(): paper_('be5_p0', a='be5_p1', b='be5_p2', c='be5_p3', d='be5_p4')
G5 = lambda: green_((12, 6))
def grn(): one_('shrutis', ('warm', 'calm', 'smile'), G5, z=1.18, lens=62, x=-.10, yaw=-6, arms=('offer', 'down'), hold=lambda a: jarhand5(a, .66, -1), speak=False, width=1920)
def rohd(): # out of breath, at the door of the green room, with the new pack in his hand
    def place(): box('w', (30, .2, 16), (0, 2.6, 1.5), M('grw', '#A9707C', .9), 0); box('dof', (2.7, .12, 5.0), (.35, 2.46, FLOOR + 2.5), M('dof', '#F4EAD9', .5), .03); m = M('dop', '#5B4A86', .6); glow(m, .5); box('dop', (2.3, .10, 4.7), (.35, 2.40, FLOOR + 2.35), m, .01); L_ = M('mls', '#FFE2A0', .4); glow(L_, 7); [blob((-.7 + .30 * i, 2.30, 2.05 - .16 * math.sin(math.pi * i / 7)), (.05,) * 3, L_, None, seg=12, rings=8) for i in range(8)]; studio((0, 0, 1.4)); world(.34, '#F0DCD4')
    one_('rohit', ('worry', 'ask', 'smile', 'warm', 'sad'), place, z=1.10, lens=70, x=.04, yaw=-8, arms=('down', 'offer'), hold=lambda a: jarhand5(a, .58))
def shrg(): one_('shrutis', ('smile', 'warm', 'calm', 'ask'), G5, z=1.52, lens=94)
def end5(): two_('rohit', 'shrutis', ('smile', 'warm', 'calm'), ('smile', 'warm', 'calm'), None, ('down', 'offer'), ('clasp', 'clasp'), (False, False), place=G5, hold=lambda a, b: jarhand5(a), tgt=1.0, lens=60, dx=1.20)
{f.__name__: f for f in (mall, jar, two1, rohc, pck, pck2, viks, cal, run1, stair, lift, run2, dts, prac, grn, rohd, shrg, end5)}[ID]()
