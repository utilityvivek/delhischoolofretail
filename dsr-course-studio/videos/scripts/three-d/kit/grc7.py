# Grocery 7, "Fill Fast at Peak": every shot. Store: supermarket   python grc7.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'fill-fast'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

LOOK['kid'] = {**{k: v for k, v in LOOK['rohit'].items() if k not in ('badge', 'glasses', 'watch')}, 'fit': 'tee', 'top': '#E0A63A', 'trim': '#C98F2C', 'leg': '#3C567E', 'skin': 0}
def cart7(loc, k=1., fill=True, yaw=0): # a customer's trolley
    g = empty('trl'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('trw', '#B9C0C4', .25, .3, metal=.6); W, D = .62, .42; T = lambda pts, r=.016: tube(pts, r, m, g, res=6)
    for z, a in ((.0, .86), (.20, .92), (.40, .98), (.60, 1.04)): T([(-W * a, -D * a, z), (W * a, -D * a, z), (W * a, D * a, z), (-W * a, D * a, z), (-W * a, -D * a, z)])
    for i in range(9): x = -W + W * 2 * i / 8; T([(x * .86, -D * .86, 0), (x * 1.04, -D * 1.04, .60)], .010); T([(x * .86, D * .86, 0), (x * 1.04, D * 1.04, .60)], .010)
    tube([(W * 1.04, -D * 1.04, .60), (W * 1.40, -D, .78), (W * 1.40, D, .78), (W * 1.04, D * 1.04, .60)], .032, M('trh', '#C6402E', .5, .3), g, res=8); [T([(x, y, 0), (x * 1.1, y, -.62)], .022) for x in (-W * .8, W * .8) for y in (-D * .8, D * .8)]
    if fill:
        for n, x, y, z, q, a in (('atta', -.32, .10, .02, .92, 8), ('rice', .14, .14, .02, .92, -6), ('tea', -.10, -.18, .02, 1., 5), ('dal', .28, -.16, .02, 1., -10), ('bread', -.36, -.16, .36, .8, 12), ('milk', .40, .10, .20, .95, -8), ('juice', .06, -.20, .40, 1.1, 0)): gput(n, (0, 0, 0), q, a).__setattr__('parent', g); g.children[-1].location = (x, y, z)
    return g
def sne7(): # one thing is missing
    s = S_(); aisle(poster=.35, spans=((-6.4, -.75), (1.45, 6.4)), sign=None, no='salt'); light2(); cart7((1.25, -1.25, -.56), 1.18, yaw=8); a = person('sneha', (-1.25, 0, 0), 14, full=True, arms=('clasp', 'clasp')); a['look'] = .2; look((0, -11.4, 1.45), (.05, 0, .92), 58, (0, -.6, 1.2), 2.0); s.background(1920); s.person(a, True, ('sad', 'worry', 'smile', 'calm')); s.run(ONLY)
def sal7(): # the shelf of twenty-eight rupees
    s = S_(); box('w', (30, .2, 16), (0, 3.3, 1.5), M('smw', '#D3DFD2', .9), 0); gondola(-6.2, 6.2, 3.0, ('atta,rice', 'dal,tea', 'bisc', 'tea,sugar'), zs=(-1.30, -.50, 1.26, 1.80)); box('gos', (12.4, .62, .05), (0, 2.64, .39), M('gon', '#EEF0EA', .5, .1), .008); box('goe', (12.4, .02, .10), (0, 2.32, .40), M('goe', '#FFFFFF', .4), .004); [grow('sugar', a, b_, 2.50, .42, 1., 1, 4) for a, b_ in ((-6.0, -1.16), (1.16, 6.0))]; [box('dv', (.03, .50, .60), (x, 2.66, .70), M('gon', '#EEF0EA', .5, .1), .006) for x in (-1.12, 1.12)]; c = card('pts', .62, .248, picture('pt_salt', 'pt_salt', .5), None, .004, .01); c.location = (0, 2.30, .34)
    o0 = set(col.objects); grow('salt', -1.10, 1.10, 2.44, .42, 1., 2, 2); X = set(col.objects) - o0; studio((0, 1.4, 1.0), .6); area((-1.4, -.6, 2.4), (0, 2.6, .8), 1.2, 60, '#FFF1DC'); world(.42); look((0, -1.7, .98), (0, 2.6, .66), 52, (0, 2.4, .7), 2.6); AL = [o for o in s.all()]; s.gone = X; s.background(1920); s.state('full', AL, lambda: setattr(s, 'gone', set())); s.run(ONLY)
def salt7(x, z, a, y=2.35): g = carton((x, y, z), 1.30, .82, .95, a); [bpy.data.objects.remove(o) for o in list(g.children) if o.name.startswith('cnl')]; c = card('cl', .86, .401, picture('ctnS', 'ctn_salt', .5), g); c.location = (0, -.425, .50)
def two7(): # it was in the store all the time
    s = S_(); stockroom(); [o.location.__setitem__(1, 30) for o in list(col.objects) if o.name.startswith('ctn') and abs(o.location.z - (-.06)) < .03 and -1.9 < o.location.x < 2.0]; [salt7(x, -.06, a) for x, a in ((-.72, 3), (.72, -3))]; studio((0, 0, 1.2), 1.0); area((0, -.6, 2.4), (0, 2.2, .5), 1.4, 60, '#FFF1DC'); world(.34, '#DCE4EE'); a = person('nehasup', (-1.95, 0, 0), 24, full=True, arms=('down', 'explain')); b = person(NK, (1.95, 0, 0), -24, full=True); a['look'] = .35; b['look'] = -.35; cam2(); s.background(1920); s.person(a, True, ('calm', 'warm', 'worry')); s.person(b, False, ('worry', 'sad', 'calm')); s.run(ONLY)
def tro7(): # nothing to see behind so many cartons
    s = S_(); aisle(poster=2.05, spans=((-6.4, 1.1), (3.0, 6.4)), sign=None); light2(); box('hub', (1.7, 1.0, .10), (-1.05, -1.0, -1.18), M('hbm', '#C6402E', .5, .3), .02); [cuff(None, (x, -1.45, -1.32), (0, -1, 0), .13, .10, INK, .05) for x in (-1.65, -.45)]
    for j, (x, z, a) in enumerate(((-1.45, -1.12, 2), (-.62, -1.12, -3), (-1.42, -.36, -2), (-.64, -.36, 3), (-1.44, .40, 3), (-.62, .40, -2), (-1.05, 1.16, 4))): carton((x, -1.0, z), .80 if z < 1 else 1.12, .74, .74 if z < 1 else .92, a)
    a = person(NK, (-1.05, .55, .0), 0, full=True, arms=('down', 'down')); b = person('kid', (1.75, -.65, -.62), -30, scale=.66, full=True, arms=('down', 'down')); b['look'] = -.4; look((0, -12.0, 1.45), (.1, 0, .72), 60, (0, -.6, 1.0), 2.2); s.background(1920); s.person(b, False, ('worry', 'calm', 'smile')); s.run(ONLY)
def low7(): # cartons below his eyes
    s = S_(); aisle(poster=2.62, spans=((-6.4, 1.7), (3.55, 6.4)), sign=None); light2(); box('hub', (1.7, 1.0, .10), (.0, -1.0, -1.18), M('hbm', '#C6402E', .5, .3), .02); [cuff(None, (x, -1.45, -1.32), (0, -1, 0), .13, .10, INK, .05) for x in (-.60, .60)]; [carton((x, -1.0, z), .80, .74, .74, a) for x, z, a in ((-.42, -1.12, 2), (.42, -1.12, -3))]; a = person(NK, (.0, .35, 0), 0, full=True, arms=('down', 'down')); look((0, -11.0, 1.45), (.0, 0, .84), 58, (0, -.6, 1.0), 2.2); s.background(1920); s.person(a, True, ('worry', 'calm', 'smile', 'sad')); s.run(ONLY)
{f.__name__: f for f in (sne7, sal7, two7, tro7, low7)}[ID]()
