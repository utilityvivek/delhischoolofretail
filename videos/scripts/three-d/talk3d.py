# one talking shot as a set of parts: body, head, every mouth, eyes and brows, and the frames of a gesture.  python talk3d.py <two|neha> <width> <samples> [test]
import json, os
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/people3d.py').read())
from bpy_extras.object_utils import world_to_camera_view as wcv
SHOT, W, SPP, TEST = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), len(sys.argv) > 4; HH = round(W * 9 / 16); OUT = S + f'work/talk/{SHOT}/'; os.makedirs(OUT, exist_ok=True); r = sc.render; T0 = time.time()
VIEW = {'two': ((.02, 0, 1.20), 70), 'neha': ((.80, 0, 1.47), 122)}[SHOT]; studio(); setup(W, HH, SPP); look((0, -8.6, 1.42), *VIEW); PEOPLE = {}
if SHOT == 'two': PEOPLE['rohit'] = person('rohit', (-.92, 0, 0), 17, happy=.35)
PEOPLE['neha'] = person('neha', (.92, 0, -.03), -17, happy=.55 if SHOT == 'two' else .4)
def kids(o): return [o] + sum([kids(c) for c in o.children], [])
def layer(w):
    heads = set(sum([kids(p['H']) for p in PEOPLE.values()], []))
    for o in col.objects:
        if o.type in ('MESH', 'CURVE'): h = o in heads; o.visible_camera = h if w == 'body' and False else (h == (w == 'head')) or w == 'head'; o.is_holdout = w == 'head' and not h
RECT = {}
def rect(who, x0, x1, z0, z1, y=-.42, part='H'):
    bpy.context.view_layer.update(); M = PEOPLE[who][part].matrix_world; off = Vector((0, -.02 + .02, -1.10 + 0)) if part == 'H' else Vector((0, 0, 0)); q = [wcv(sc, cam, M @ (Vector((x, y, z)) + off)) for x in (x0, x1) for z in (z0, z1)]; a = [int(min(v.x for v in q) * W), int((1 - max(v.y for v in q)) * HH), int(max(v.x for v in q) * W), int((1 - min(v.y for v in q)) * HH)]; return [max(0, a[0]), max(0, a[1]), min(W, a[2]), min(HH, a[3])]
def go(name, b=None):
    r.use_border = b is not None; r.use_crop_to_border = b is not None
    if b: r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = b[0] / W, b[2] / W, 1 - b[3] / HH, 1 - b[1] / HH; RECT[name] = [q / W for q in b]
    r.filepath = OUT + name + '.png'; t = time.time(); bpy.ops.render.render(write_still=True); print('DONE', SHOT, name, round(time.time() - t, 1), flush=True)
    json.dump(RECT, open(OUT + 'rects.json', 'w'))
OPS = (.14, .28, .45, .66, .92); talker = 'rohit' if SHOT == 'two' else 'neha'; hp = .35 if SHOT == 'two' else .4
if TEST and sys.argv[4] == 'smile': # only the closed mouths, added to a shot that is already rendered
    RECT = json.load(open(OUT + 'rects.json'))
    for who, p in PEOPLE.items():
        for n, h in (('a', .55), ('b', 1.)): p['talk'](0., 0., h); layer('head'); go(f'{who}-m0{n}', rect(who, -.20, .20, 1.16, 1.43))
    sys.exit()
if TEST: PEOPLE[talker]['talk'](.66, .5, hp); go('test'); sys.exit()
layer('body'); go('body'); layer('head'); go('head')
for who, p in PEOPLE.items():
    b = rect(who, -.36, .36, 1.50, 1.90)
    for br in ((0., 1.) if who == talker else (0.,)):
        for bl in (0., .5, 1.):
            if br == 0 and bl == 0: continue
            p['eyes'](0., bl, br); layer('head'); go(f'{who}-e{int(br)}{int(bl * 2)}', b)
    p['eyes'](0., 0., 0.)
b = rect(talker, -.20, .20, 1.16, 1.43)
for i, op in enumerate(OPS):
    for w, n in ((-.7, 'o'), (.6, 'e')): PEOPLE[talker]['talk'](op, w, hp); layer('head'); go(f'{talker}-m{i + 1}{n}', b)
PEOPLE[talker]['talk'](0., 0., hp)
if SHOT == 'two':
    b = rect('rohit', -.42, 1.05, -.62, .80, -.30, 'R'); [(PEOPLE['rohit']['pose']({1: float(ss(0, 1, k / 13))}), layer('body'), go(f'g{k:02d}', b)) for k in range(1, 14)]
print('ALL', SHOT, round(time.time() - T0), flush=True)
