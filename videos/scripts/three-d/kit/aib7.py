# AI for Store Managers 7, "Training Notes and Quizzes": every shot. Store: store   python aib7.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'train-and-quiz'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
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

LOOK['ramesh'] = dict(f=0, skin=1, hair='grey', haircolor='#C6C8CC', stache=1, fit='polo', top='#1C1E24', trim='#30333C', leg='#4A4D57', shoe='#15171C', badge='Ramesh', watch=1) # twenty-two years in the store
LOOK['suraj'] = dict(f=0, skin=1, hair='short', fit='polo', top='#1C1E24', trim='#30333C', leg='#2B3445', shoe='#15171C', badge='Suraj', watch=1)
LOOK['tara'] = dict(f=1, skin=0, hair='ponytail', fit='tee', top='#E08A74', trim='#CF7762', leg='#4B5D7C', shoe='#6E4A3A', ears=0) # Vikram's daughter, seven years old
LOOK['sharmaain'] = {**LOOK['maa'], 'haircolor': '#B4AFA8', 'skin': 0, 'glasses': 1, 'top': '#8E3B4A', 'trim': '#E0B565', 'print_': '#E9C9A0', 'dupatta': '#F0DDB8'}
def cam3(z=.96, d=11.6, fov=59): look((0, -d, 1.50), (0, 0, z), fov, (0, -.3, 1.3), 2.0) # two people behind a desk

def back7(night=False, open_=False, wet=False): # the stock room with its small back window
    box('bw', (30, .2, 16), (0, 3.1, 1.5), M('bwm', '#B9BFB6', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 3, FLOOR), (-15, 3, FLOOR)], [(0, 1, 2, 3)], M('bfl', '#8F8B82', .6, .05), None, False); F = M('bwf', '#6B7480', .4, .3, metal=.4); sky = M('sky7', '#CFE3F2', .4); q = sky.node_tree.nodes['Principled BSDF'].inputs; q['Emission Color'].default_value = lin('#CFE3F2'); q['Emission Strength'].default_value = .9; box('bsk', (1.42, .02, 1.10), (0, 2.985, 1.92), sky, 0); [box('bf', a, b, F, .012) for a, b in (((1.62, .14, .10), (0, 2.93, 2.51)), ((1.62, .14, .10), (0, 2.93, 1.33)), ((.10, .14, 1.28), (-.76, 2.93, 1.92)), ((.10, .14, 1.28), (.76, 2.93, 1.92)))]; g = empty('sash'); [box('bs', a, b, M('bsm', '#8A939E', .35, .3, metal=.5), .01, g) for a, b in (((1.40, .05, .07), (.70, 0, .52)), ((1.40, .05, .07), (.70, 0, -.52)), ((.07, .05, 1.10), (.035, 0, 0)), ((.07, .05, 1.10), (1.365, 0, 0)), ((.05, .05, 1.0), (.70, 0, 0)))]; box('blt', (.20, .06, .06), (1.24, -.05, 0), STEEL, .012, g); g.location = (-.70, 2.90, 1.92); g.rotation_euler = (0, 0, math.radians(-62 if open_ else 0))
    framed(.95, 1.223, (-3.18, 2.94, 1.95), picture('poster', 'poster', .4)); r = np.random.RandomState(4)
    for x0 in (-4.7, 1.35):
        for z in (-.62, .52): box('brk', (3.35, .80, .07), (x0 + 1.68, 2.55, z - .035), M('brkm', '#C97A34', .5), .01); [carton((x0 + .55 + 1.08 * i, 2.52, z), .92, .62, r.uniform(.55, .74), r.uniform(-4, 4)) for i in range(3)]
        [box('brp', (.08, .80, 3.0), (x, 2.55, -.62), M('brpm', '#3C567E', .5), .01) for x in (x0, x0 + 3.36)]
    area((0, -1.2, 5.6), (0, 3, 1.0), 5, 220, '#FFF4E2', 2.5); return sky, g
def skyc(sky, c, k): q = sky.node_tree.nodes['Principled BSDF'].inputs; q['Base Color'].default_value = lin(c); q['Emission Color'].default_value = lin(c); q['Emission Strength'].default_value = k
def ram7(): # what is missing in this note?
    s = S_(); back7(); light2(); a = person('nehasup', (-1.70, 0, 0), 26, full=True, arms=('down', 'explain')); b = person('ramesh', (1.70, 0, 0), -26, full=True); a['look'] = .3; b['look'] = -.3; cam2(); s.background(1920); s.person(a, True, ('calm', 'warm', 'smile', 'sad')); s.person(b, True, ('calm', 'warm', 'smile')); s.run(ONLY)
def kir7(): # the last thing before she goes home
    s = S_(); sky, g = back7(); skyc(sky, '#16203E', .35); light2(.95, .30); a = person('kiran', (1.62, 0, 0), -24, full=True, arms=('clasp', 'clasp')); a['look'] = -.3; cam2(); s.background(1920); s.person(a, True, ('calm', 'smile', 'warm')); s.run(ONLY)
def win7(): # one night, four years ago
    s = S_(); sky, g = back7(open_=True); skyc(sky, '#22304F', .30); box('bpl', (1.9, .75, .02), (0, 2.35, .52), M('bplm', '#A9B6C4', .05, .9), .01); [carton((x, 2.40, .53), .86, .60, .56, a) for x, a in ((-.55, 5), (.48, -6))]; studio((0, 1.4, 1.4), .42); area((-1.5, -.8, 3.0), (0, 2.6, 1.5), 1.0, 44, '#CFE0FA'); world(.24); look((0, -2.4, 1.72), (0, 2.8, 1.56), 48, (0, 2.6, 1.6), 2.6); AL = [o for o in s.all()]; s.background(1920); W_ = [o for o in col.objects if o.name.startswith('bpl')]
    def shut(): g.rotation_euler = (0, 0, 0); setattr(s, 'gone', set(W_)); bpy.context.view_layer.update()
    s.state('shut', AL, shut); s.run(ONLY)
{f.__name__: f for f in (ram7, kir7, win7)}[ID]()
