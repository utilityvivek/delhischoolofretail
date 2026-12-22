# renders the sample as layers: python layers.py <samples> <width> <job> [job...]   jobs: A B.bg B.fg B.tag B.lab C.bg C.tag D.bg D.fg D.lab E.bg E.fg E.pt F.bg  or  pick:<from>:<to>
import json, os, sys, time
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scene.py')).read().split("if __name__ == '__main__':")[0])
from bpy_extras.object_utils import world_to_camera_view as wcv
SPP, W = int(sys.argv[1]), int(sys.argv[2]); H_ = round(W * 9 / 16); OUT = S + 'lay/'; os.makedirs(OUT + 'pick', exist_ok=True); setup(W, H_, SPP); r = sc.render; r.threads_mode = 'FIXED'; r.threads = 2
def kids(o): return [o] + sum([kids(c) for c in o.children], [])
ALL = [o for o in col.objects if o.type in ('MESH', 'CURVE')]; HK, PK = kids(HOLD), kids(P)
def layer(which): # which objects the camera sees; everything still shapes the light
    [setattr(o, 'visible_camera', (o in HK) if which == 'fg' else (o in PK) if which == 'pt' else (o not in HK and o not in PK)) for o in ALL]; r.film_transparent = which in ('fg', 'pt'); r.image_settings.color_mode = 'RGBA'
def rect(o, pad=.012): # where an object is in the picture, 0..1 from the top left
    bpy.context.view_layer.update(); q = [wcv(sc, cam, o.matrix_world @ Vector(c)) for c in o.bound_box]; return [max(0, min(v.x for v in q) - pad), max(0, 1 - max(v.y for v in q) - pad), min(1, max(v.x for v in q) + pad), min(1, 1 - min(v.y for v in q) + pad)]
def border(b): r.use_border = b is not None; r.use_crop_to_border = False; b and [setattr(r, k, v) for k, v in zip(('border_min_x', 'border_max_x', 'border_min_y', 'border_max_y'), (b[0], b[2], 1 - b[3], 1 - b[1]))]
LAB = [o for o in PICK.children if o.active_material and o.active_material.name.startswith('back')][0]
def base(): show(HOLD, True); show(P, False); show(HERO, False); H.location = (0, 0, 0); H.rotation_euler = (0, 0, 0); PICK.rotation_euler = (0, 0, math.pi)
def shotB(): base(); hold((.80, -1.42, -.86), -6, -5, 3); look((.20, -4.55, .36), (.34, -.95, -.06), 57, 1.7, (.3, -1.1, 0))
def shotC(): base(); hold((1.12, -1.5, -.7), -7, -5, 3); look((-.30, -2.42, -.05), (-.045, -.72, -.235), 60, 1.2, (-.05, -.73, -.24))
def shotD(): base(); hold((.55, -1.6, -.75), -8, -5, 2); look((.40, -3.9, -.08), (.55, -1.78, -.19), 66, .8, (.5, -1.79, -.2))
def shotE(): base(); hold((.86, -1.42, -.92), -8, -5, 3); show(P, True); P.location = (-.50, -.80, -.40); look((.12, -4.72, .26), (.30, -.95, -.16), 56, 1.7, (.2, -1.1, -.2))
def shotF(): base(); show(HOLD, False); show(HERO, True); look((-.35, -9.2, 1.9), (0, -.4, .95), 50, .32, (0, -4.6, 1.3))
def camA(): look((-.55, -7.0, 1.28), (.02, -.45, .74), 50, .7, (0, -.5, .7))
def shotA(t): # the hand comes in and takes the bottle
    show(P, False); show(HERO, False); show(HOLD, True); PICK.rotation_euler = (0, 0, 0); g = sm5((t - 2.15) / 1.05); up = sm5((t - 3.30) / 1.25); hold(mixv((0, -.30, 0), (.06, -1.0, .20), up), 4 * up, -4 * up, 2 * up); H.location = mixv((1.7, -1.7, -1.7), (0, 0, 0), g); H.rotation_euler = (0, 0, math.radians(-16 * (1 - g))); show(H, t > 2.12); camA()
def go(name): r.filepath = OUT + name; q = time.time(); bpy.ops.render.render(write_still=True); print('DONE', name, round(time.time() - q, 1), flush=True)
R = {}
for j in sys.argv[3:]:
    border(None); [setattr(o, 'visible_camera', True) for o in ALL]; r.film_transparent = False; lines(TAG, 'tag0', 'tag1', 0); lines(BACK, 'back0', 'back1', 0)
    [show(o, j == 'F.bg') for o in GAP]
    if j.startswith('pick'):
        _, a, b = j.split(':'); shotA(1.); border((.36, 0, 1, 1)) 
        for f in range(int(a), int(b)): 
            if os.path.exists(OUT + f'pick/{f:03d}.png'): continue
            shotA(f / 25); go(f'pick/{f:03d}.png')
        continue
    if j == 'A': shotA(1.); go('A.png'); continue
    s, w = j.split('.'); {'B': shotB, 'C': shotC, 'D': shotD, 'E': shotE, 'F': shotF}[s]()
    if s == 'C': lines(TAG, 'tag1', 'tag2', 0)
    if s in 'DEF': lines(TAG, 'tag2', 'tag2', 0); lines(BACK, 'back1' if s == 'D' else 'back2', 'back2', 0)
    if w == 'tag': lines(TAG, 'tag1' if s == 'B' else 'tag2', 'tag2', 0); q = rect(TG); layer('bg'); border(q); R[j] = q
    elif w == 'lab': lines(BACK, 'back1' if s == 'B' else 'back2', 'back2', 0); q = rect(LAB); layer('fg'); border(q); R[j] = q
    else: layer(w)
    if w in ('fg', 'pt', 'lab'): cam.data.dof.aperture_fstop = 9
    go(j + '.png')
if R: f = OUT + 'rects.json'; old = json.load(open(f)) if os.path.exists(f) else {}; json.dump({**old, **R}, open(f, 'w'))
