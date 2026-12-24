# Grocery 6, "Expired and Damaged: Off the Shelf": every shot. Store: supermarket   python grc6.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'off-the-shelf'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

def bis6(): # four times it came back
    s = S_(); box('w', (30, .2, 16), (0, 3.3, 1.5), M('smw', '#D3DFD2', .9), 0); gondola(-6.2, 6.2, 3.0, ('dal,salt', 'tea,sugar', 'bisc', 'juice,bread'), zs=(-1.10, -.18, .70, 1.32)); Q = [o for e in list(col.objects) if e.name.startswith('gi') and e.type == 'EMPTY' and abs(e.location.z - .70) < .02 and abs(e.location.x) < .30 for o in list(e.children) + [e]]; [bpy.data.objects.remove(o) for o in Q]
    c = card('ptb', .52, .208, picture('pt_bisc', 'pt_bisc', .5), None, .004, .01); c.location = (0, 2.26, .60); o0 = set(col.objects); e = gput('bisc', (0, 2.40, .70), 1.0, 0); d = card('xpd', .40, .11, picture('xpd', 'xpd', .5), None, .003, .008); d.location = (0, 2.312, .770); X = set(col.objects) - o0; studio((0, 1.4, 1.0), .6); area((-1.4, -.6, 2.4), (0, 2.6, .8), 1.2, 60, '#FFF1DC'); world(.42); look((0, -1.5, 1.02), (0, 2.6, .80), 52, (0, 2.4, .8), 2.6); AL = [o for o in s.all()]; s.background(1920); s.state('gap', AL, lambda: setattr(s, 'gone', set(X))); s.run(ONLY)
def two6(): # who brings it back? and a bad idea
    s = S_(); aisle(); light2(); a = person('nehasup', (-1.66, 0, 0), 26, full=True, arms=('down', 'down')); b = person('rohit', (1.66, 0, 0), -26, full=True, arms=('explain', 'down')); a['look'] = .3; b['look'] = -.3; cam2(); s.background(1920); s.person(a, True, ('worry', 'calm', 'stern', 'warm')); s.person(b, True, ('calm', 'smile', 'sad', 'worry')); s.run(ONLY)
def nig6(): # he only wanted to help
    s = S_(); stockroom(); studio((0, 0, 1.2), .95); world(.34, '#DCE4EE'); W = ((.40, -.66, -.02), (-.55, -.80, .05), (.60, .10, -.75), 'hold'); a = person(NK, (.05, 0, 0), 4, arms=(W, W)); e = gput('bisc', (0, -.80, -.10), 1.25, 0); e.parent = a['R']; look((0, -8.8, 1.38), (.05, 0, .96), 58, (0, -.5, 1.2), 1.8); s.background(1920); s.person(a, True, ('calm', 'sad', 'worry', 'smile')); s.run(ONLY)
def red6(): # not for sale
    s = S_(); stockroom(); box('rfl', (6, 3, .08), (0, -.6, TOP - .04), M('rflm', '#A7ACAE', .5, .1), .01); m = M('rbx', '#C6352A', .35, .4); W, D, H = 1.9, 1.05, .92; [box('rb', q, p, m, .03) for q, p in (((W, .06, H), (0, -1.0 + D / 2, TOP + H / 2)), ((.06, D, H), (-W / 2, -1.0, TOP + H / 2)), ((.06, D, H), (W / 2, -1.0, TOP + H / 2)), ((W, D, .05), (0, -1.0, TOP + .03)), ((W + .04, .06, H - .10), (0, -1.0 - D / 2, TOP + H / 2 - .05)))]; c = card('nfs', 1.30, .546, picture('nfs', 'nfs', .5), None, .005, .02); c.location = (0, -1.0 - D / 2 - .036, TOP + .42)
    o0 = set(col.objects); gput('bisc', (.0, -1.02, TOP + .62), 1.5, -6, -8); X = set(col.objects) - o0; [gput(n, p, k, a, -10) for n, p, k, a in (('juice', (-.62, -.95, TOP + .50), 1.3, 10), ('paneer', (.60, -.92, TOP + .52), 1.3, -12))]; area((-1.8, -3.2, 1.8), (0, -1.0, .2), 1.2, 70, '#FFF3DE'); studio((0, -1, .4), .55); world(.36); look((-.10, -5.0, 1.15), (0, -1.0, .06), 50, (0, -1.4, .2), 2.4); AL = [o for o in s.all()]; s.gone = X; s.background(1920); s.state('in', AL, lambda: setattr(s, 'gone', set())); s.run(ONLY)
{f.__name__: f for f in (bis6, two6, nig6, red6)}[ID]()
