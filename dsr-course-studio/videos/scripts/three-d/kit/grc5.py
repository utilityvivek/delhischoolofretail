# Grocery 5, "Weigh and Price Right": every shot. Store: supermarket   python grc5.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'weigh-right'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 8, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
LOOK['nehasup'] = {**LOOK['neha'], 'badge': 'NehaSup'}; NK = 'nikhilstaff' # Neha with her new badge
EAR = ((.60, -.30, 1.02), (-.10, .05, 1), (1, -.45, 0), 'hold')

LOOK['simran'] = {**{k: v for k, v in LOOK['ritu'].items() if k != 'watch'}, 'hair': 'braid', 'skin': 2, 'badge': 'Simran', 'bangles': ['#C9785B']}
LOOK['kiran'] = {**{k: v for k, v in LOOK['sneha'].items() if k != 'bangles'}, 'fit': 'polo', 'top': '#4B5D7C', 'trim': '#5F7396', 'leg': '#1C1E24', 'skin': 1, 'badge': 'Kiran', 'watch': 1}
LOOK['sunita'] = {**LOOK['maa'], 'haircolor': '#5B544E', 'glasses': 1, 'top': '#2F4A6B', 'trim': '#D9B25F', 'print_': '#B9CBE2', 'dupatta': '#E9E1D2', 'badge': 'Sunita'}
LOOK['stranger'] = {**{k: v for k, v in LOOK['arjun'].items() if k not in ('zip', 'inner')}, 'fit': 'tee', 'top': '#3A3040', 'trim': '#2A2230', 'skin': 1} # a back, never a face
def demo(x0=-.95, x1=.95): box('dmt', (x1 - x0, .95, .09), ((x0 + x1) / 2, -1.05, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02); box('dmb', (x1 - x0 - .16, .80, 1.9), ((x0 + x1) / 2, -1.05, TOP - 1.04), INK, .02)
def phand(who, file, at=(.19, -1.2, .02), k=1.28): h = handrig(who, 'grip', (-1, .08, .12), (0, 1, .05), -1, bend=(.30, .1, .8)); h.location = at; h.scale = (k,) * 3; ph, c = phone(file, h); ph.location = (-.175, -.085, .045); return h

def cam2(z=1.0, d=12.0, fov=60): look((0, -d, 1.45), (0, 0, z), fov, (0, -.3, 1.3), 2.0) # two people, full height to the knee
def light2(k=1.12, w=.38): studio((0, 0, 1.0), k); world(w, '#EAF2F4')

LOOK['rituhome'] = {**{k: v for k, v in LOOK['ritu'].items() if k != 'badge'}, 'fit': 'kurti', 'top': '#C58A3C', 'trim': '#F3E6C6', 'print_': '#F6E4B8', 'leg': '#E6DCCB'}
def scale5(loc, file='s_000', yaw=0, k=1.): # the shop's weighing scale; its display is material 'scd'
    g = empty('scl'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('sclm', '#DDE3E4', .3, .5); box('scb', (1.15, .86, .17), (0, 0, .085), m, .05, g, 6); box('scp', (1.02, .66, .03), (0, .06, .215), M('scpm', '#C9CDD3', .22, .2, metal=1), .02, g, 5); box('scf', (.72, .05, .125), (0, -.425, .088), DARK, .01, g); c = card('scd', .66, .228 * .5, glow('scd', file, 1.), g, .003, .008); c.location = (0, -.454, .088); box('sct', (.10, .012, .06), (.47, -.436, .11), LIME, .008, g); st = card('vst', .19, .13, picture('vst', 'vst', .5), g, .002, .01); st.location = (-.47, -.436, .088); return g
def cashews(loc, k=1., seed=3, n=46, r_=(.20, .14), par=None): # a small heap
    g = empty('csh', par); g.location = loc; g.scale = (k,) * 3; r = np.random.RandomState(seed)
    def one(): tube([(-.040, .010, 0), (-.022, -.014, .004), (.006, -.020, .006), (.030, -.006, .004), (.040, .016, 0)], [.012, .019, .021, .018, .011], M('cshm', '#E9CFA0', .5, .2), None)
    for i in range(n): a, q = r.uniform(0, 6.28), math.sqrt(r.uniform()); z = .02 + .11 * (1 - q ** 2) * r.uniform(.25, 1.); e = gi('cash', one, (r_[0] * q * math.cos(a), r_[1] * q * math.sin(a), z), 1., r.uniform(0, 360), r.uniform(-40, 40)); e.parent = g
    return g
def pbox(loc, k=1., yaw=0): g = empty('pbx'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('pbxm', '#BFE0EA', .08, .7); [box('px', q, p, m, .012, g) for q, p in (((.62, .02, .20), (0, -.21, .10)), ((.62, .02, .20), (0, .21, .10)), ((.02, .44, .20), (-.30, 0, .10)), ((.02, .44, .20), (.30, 0, .10)), ((.62, .44, .015), (0, 0, .008)))]; return g
def jars(y=3.0, gap=0.): # loose dry fruits behind the counter
    for r_, z in enumerate((-.10, .92, 1.80)):
        box('jsh', (8.6, .60, .06), (0, y - .34, z - .03), OAK, .01)
        for i in range(11): c = ('#E9CFA0', '#8A4B2A', '#C9A25A', '#5B2A1A', '#D9B98A', '#A8456B')[(i * 2 + r_) % 6]; x = -3.8 + .76 * i; abs(x) < gap and r_ > 0 or [lathe('jr', [(0, 0), (.24, 0), (.26, .04), (.26, .50), (.22, .56)], M('jrm' + c, c, .35, .5), None, 28).__setattr__('location', (x, y - .36, z)), lathe('jl', [(.235, .55), (.245, .56), (.245, .64), (0, .65)], M('jlm', '#2F3A3A', .4, .3), None, 28).__setattr__('location', (x, y - .36, z))]
def loose5(poster=.0): box('w', (30, .2, 16), (0, 3.1, 1.5), M('smw', '#D3DFD2', .9), 0); smfloor(3.0); jars(3.0, .9 if poster is not None else 0); poster is not None and framed(1.10, 1.42, (poster, 2.28, 1.72), picture('poster', 'poster', .4)); gsign('h_loose', .0, 2.94, 2.92, 2.0); [lamp_(x, 3.0) for x in (-2.6, 2.2)]; area((0, -1.2, 5.6), (0, 3, 1.0), 5, 260, '#FFF7E8', 2.5)

def cou5(): # tonight she is the customer
    s = S_(); loose5(); counter(-5, 5, -1.72, -.62); scale5((.05, -1.15, TOP), 's_500', 0, .80); pbox((.05, -1.10, TOP + .19), .80); cashews((.05, -1.10, TOP + .285), 1.02, n=90); light2(1.12); a = person('rituhome', (-1.70, 0, 0), 26); b = person('kiran', (1.70, .0, 0), -26, arms=('down', 'explain')); a['look'] = .3; b['look'] = -.3; look((0, -11.6, 1.50), (0, 0, .96), 59, (0, -.3, 1.3), 2.0); s.background(1920); s.person(a, False, ('smile', 'calm', 'warm')); s.person(b, False, ('smile', 'calm')); s.run(ONLY)
def sca5(): # an empty box also has a weight
    s = S_(); loose5(None); counter(-5, 5, -2.0, .2); scale5((0, -1.0, TOP), 's_000', 0, 1.45); o0 = set(col.objects); pbox((0, -.92, TOP + .335), 1.30); B = set(col.objects) - o0; o0 = set(col.objects); cashews((0, -.92, TOP + .50), 1.62, n=130, r_=(.20, .125)); K = set(col.objects) - o0; area((-1.8, -3.2, 1.8), (0, -1.0, .2), 1.2, 66, '#FFF3DE'); studio((0, -1, .4), .5); world(.40); look((-.10, -5.0, .95), (0, -1.0, .08), 48, (0, -1.4, .2), 2.4); AL = [o for o in s.all()]; sw = lambda g, f: lambda: (setattr(s, 'gone', set(g)), swap(MATS['scd'], f)); s.gone = B | K; s.background(1920)
    [s.state(n, AL, sw(g, f)) for n, g, f in (('wrong', set(), 's_500'), ('box', K, 's_040'), ('tare', K, 's_000'), ('right', set(), 's_500'))]; s.run(ONLY)
def hom5(): # Maa has a scale too
    s = S_(); homeroom(2.7, night=True); table(-1.10, 1.1, 6.); g = empty('kts'); turn_(g, (0, -1.15, TOP), 0); box('ktb', (.66, .50, .10), (0, 0, .05), M('ktsm', '#F1EDE2', .3, .5), .04, g, 6); c = card('scd', .34, .117, glow('scd', 's_460', 1.), g, .003, .006); c.location = (0, -.255, .052); lathe('ktp', [(0, .10), (.24, .10), (.32, .22), (.33, .23), (.31, .235), (.22, .13), (0, .125)], STEEL, g, 40); cashews((0, 0, .13), .95, n=60, par=g); studio((0, 0, 1.1), 1.0); area((-1.6, -3.0, 2.0), (0, -1.1, TOP), 1.4, 34, '#FFEBCB'); world(.36); a = person('maa', (-1.28, .10, 0), 18, arms=('counter', 'down')); b = person('rituhome', (1.28, .10, 0), -18); a['look'] = .3; b['look'] = -.3; look((0, -10.4, 1.55), (0, 0, .92), 57, (0, -.3, 1.4), 1.9); s.background(1920); s.person(a, False, ('calm', 'warm', 'smile')); s.person(b, True, ('smile', 'calm', 'warm', 'worry')); s.run(ONLY)
def kit5(): # what Maa's scale says
    s = S_(); homeroom(2.7, night=True); table(-1.10, 1.1, 6.); g = empty('kts'); turn_(g, (0, -1.15, TOP), -5); g.scale = (2.1,) * 3; box('ktb', (.66, .50, .10), (0, 0, .05), M('ktsm', '#F1EDE2', .3, .5), .04, g, 6); c = card('scd', .36, .124, glow('scd', 's_460', 1.), g, .003, .006); c.location = (0, -.255, .052); lathe('ktp', [(0, .10), (.24, .10), (.32, .22), (.33, .23), (.31, .235), (.22, .13), (0, .125)], STEEL, g, 48); cashews((0, 0, .15), 1.15, n=110, r_=(.17, .15), par=g); studio((0, -1, .5), .6); area((-1.6, -3.4, 1.8), (0, -1.1, TOP), 1.2, 40, '#FFEBCB'); world(.34); look((-.10, -5.0, .85), (0, -1.1, -.01), 46, (0, -1.4, .2), 2.4); s.background(1920); s.run(ONLY)
def har5(): # thirty customers
    s = S_(); loose5(); counter(-5, 5, -1.72, -.62); scale5((.0, -1.12, TOP), 's_000', 0, .80); light2(1.12); a = person('ritu', (-1.62, 0, 0), 26, arms=('clasp', 'clasp')); b = person('harpreet', (1.62, 0, 0), -26); a['look'] = .3; b['look'] = -.3; look((0, -11.6, 1.50), (0, 0, .96), 59, (0, -.3, 1.3), 2.0); s.background(1920); s.person(a, True, ('worry', 'sad', 'calm', 'warm')); s.person(b, True, ('calm', 'warm')); s.run(ONLY)
{f.__name__: f for f in (cou5, sca5, hom5, kit5, har5)}[ID]()
