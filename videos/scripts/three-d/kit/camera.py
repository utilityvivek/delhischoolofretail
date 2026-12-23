# The 3D kit, part 3: photographs a shot as parts that the player can move, swap and lip-sync (src/scenes/Shots.tsx)
import json
from bpy_extras.object_utils import world_to_camera_view as wcv
MOOD = {'calm': (0, 0, .35), 'smile': (.15, 0, .95), 'warm': (.1, 0, .65), 'worry': (.35, .95, -.35), 'sad': (0, .85, -.55), 'stern': (-.35, -.75, -.05), 'ask': (.7, .25, .15), 'up': (1., 0, .45)} # brow, worry, happy
OPS = (.14, .28, .45, .66, .92)
def needed(slug, shot): # what the finished edit asks of a shot: {person: (moods, speaks)}; None when there is no edit yet. Write the edit first, then photograph only this
    try:
        J = next(json.load(open(q)) for q in (HERE + f'/../lesson/videos/public/lessons/{slug}/lesson.json', HERE + f'/../../../public/lessons/{slug}/lesson.json') if os.path.exists(q)); S = J['scenes'][0]['shots']; L = {l['id']: l for l in J['lines']}
        t = [max(0, L[q['at']]['start'] + q.get('delay', 0)) for q in S]; t[0] = 0; t.append(1e9); R = {}
        for i, q in enumerate(S):
            if q['shot'] != shot: continue
            for it in q.get('items', []):
                if it['k'] == 'who': m, sp = R.setdefault(it['n'], (set(), [])); m.update(x['m'] for x in it.get('moods', [])); sp.append(any(l.get('who') == it.get('as', it['n']) and l['start'] < t[i + 1] + .4 and l['end'] > t[i] - .4 for l in J['lines']))
        return {k: (v[0], any(v[1])) for k, v in R.items()} or None
    except Exception as e: print('no edit yet:', repr(e)[:80]); return None
def kids(o): return [o] + sum([kids(c) for c in o.children], [])
class Shot:
    def __init__(s, slug, id, spp=14, W=1920, draft=False, bgw=1920):
        s.slug = slug; s.id, s.draft, s.W, s.H = id, draft, W, round(W * 9 / 16); s.out = OUT + f'{slug}/{id}/'; os.makedirs(s.out, exist_ok=True); s.spp, s.bgw = spp, bgw; s.m = dict(rects={}, people={}, pts={}); globals().get('ONLY') and os.path.exists(s.out + 'shot.json') and s.m.update(json.load(open(s.out + 'shot.json'))); s.layers = []; s.gone = set(); s.t0 = time.time(); setup(s.W, s.H, spp, True, THREADS); sc.render.image_settings.file_format = 'WEBP'; sc.render.image_settings.quality = 92; s.todo = []
    def all(s): return [o for o in col.objects if o.type in ('MESH', 'CURVE')]
    def shoot(s, name, see, hold=(), crop=None, catch=(), solid=False, w=None, hide=(), spp=None): # hide: not there at all, not even as a shadow
        r = sc.render; see, hold, catch = set(see), set(hold), set(catch); w = w or s.W; h = round(w * 9 / 16); r.resolution_x, r.resolution_y = w, h
        hide = set(hide)
        for o in s.all(): o.hide_render = o in hide or o in s.gone; o.visible_camera = o in see or o in hold or o in catch; o.is_holdout = o in hold and o not in see; o.is_shadow_catcher = o in catch
        r.film_transparent = not solid; r.image_settings.color_mode = 'RGB' if solid and not crop else 'RGBA'; r.use_border = bool(crop); r.use_crop_to_border = bool(crop)
        if crop: a = [max(0, int(crop[0] * w)), max(0, int(crop[1] * w)), min(w, int(crop[2] * w)), min(h, int(crop[3] * w))]; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = a[0] / w, a[2] / w, 1 - a[3] / h, 1 - a[1] / h; s.m['rects'][name] = [q / w for q in a]
        sc.cycles.samples = spp or (8 if solid else s.spp); r.filepath = s.out + name + '.webp'; t = time.time(); bpy.ops.render.render(write_still=True); print('DONE', s.id, name, round(time.time() - t, 1), flush=True); s.save()
    def save(s): json.dump(s.m, open(s.out + 'shot.json', 'w'))
    def xy(s, p): v = wcv(sc, cam, Vector(p)); return [v.x, (1 - v.y) * 9 / 16]
    def rect(s, objs, pad=.012, more=()): # in fractions of the width
        bpy.context.view_layer.update(); q = [s.xy(o.matrix_world @ Vector(c)) for o in objs if o.type in ('MESH', 'CURVE') for c in o.bound_box] + [s.xy(p) for p in more]; return [max(0, min(v[0] for v in q) - pad), max(0, min(v[1] for v in q) - pad), min(1, max(v[0] for v in q) + pad), min(9 / 16, max(v[1] for v in q) + pad)]
    def frect(s, p, x0, x1, z0, z1): bpy.context.view_layer.update(); M_ = p['H'].matrix_world; q = [s.xy(M_ @ Vector((x, -.42, z - 1.10))) for x in (x0, x1) for z in (z0, z1)]; return [min(v[0] for v in q), min(v[1] for v in q), max(v[0] for v in q), max(v[1] for v in q)]
    # what is in front of what: people and movable things are listed from back to front; the rest is the background
    def background(s, w=None, hide=()): s.layers.append(('bg', w, list(hide)))
    def person(s, p, talks=False, moods=('calm',), looks=None, seqs=None):
        q = (needed(s.slug, s.id) or {}).get(p['who']) if not s.draft and not os.environ.get('ALL') else None # ALL=1: every mood, for the library
        if q: moods = tuple(m for i, m in enumerate(moods) if m in q[0] or i == 0); talks = talks and q[1]; print('ONLY', s.id, p['who'], moods, 'speaks' if talks else '', flush=True)
        s.layers.append(('person', p, talks, moods, seqs or {}))
    def thing(s, name, root, states=None, catch=(), full=False, sharp=False): s.layers.append(('thing', name, root, states or {}, list(catch), full, sharp)) # states: name -> function
    def peelseq(s, name, root, n, fn, catch=()): s.layers.append(('lseq', name, root, n, fn, list(catch))) # frames of a moving thing on its own, with its shadow
    def state(s, name, objs, fn, solid=True): s.layers.append(('state', name, objs, fn))
    def pages(s, card_, w, h, names, pt='sheet'): # a blank card: remembers its corners and brings the drawn pages (kit/tex/<name>.png), so none of them has to be photographed; in the edit: pg('name', on, off)
        from PIL import Image; bpy.context.view_layer.update(); M_ = card_.matrix_world; y = min(v[1] for v in card_.bound_box); s.m['pts'][pt] = sum([s.xy(M_ @ Vector(c)) for c in ((-w / 2, y, h / 2), (w / 2, y, h / 2), (w / 2, y, -h / 2), (-w / 2, y, -h / 2))], [])
        for n in names: Image.open(S + f'tex/{n}.png').convert('RGB').save(s.out + n + '.webp', quality=93)
        s.save()
    def seq(s, name, objs, n, fn, more=None): s.layers.append(('seq', name, objs, n, fn, more)) # frames of real movement in the background
    def run(s, only=None):
        lay = set(); [lay.update(kids(l[1]['R'])) for l in s.layers if l[0] == 'person']; T_ = set(); [T_.update(kids(l[2])) for l in s.layers if l[0] == 'thing']; [T_.update(l[2]) for l in s.layers if l[0] == 'lseq']; lay |= T_
        if s.draft: r = sc.render; r.film_transparent = False; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.filepath = OUT + f'draft/{s.id}.png'; t = time.time(); bpy.ops.render.render(write_still=True); print('DRAFT', s.id, round(time.time() - t, 1), 'build', round(t - s.t0, 1), flush=True); return
        world_ = lambda: [o for o in s.all() if o not in lay]
        for l in s.layers:
            k = l[0]; name = l[1] if isinstance(l[1], str) else k if k != 'person' else l[1]['who']
            if only and name not in only: continue
            if k == 'bg': s.shoot('bg', [o for o in world_() if o not in l[2]], solid=True, w=l[1], hide=T_)
            if k == 'state': l[3](); s.shoot(l[1], world_(), crop=s.rect(l[2]), solid=True, hide=T_)
            if k == 'seq':
                [l[4](q) for q in (0, 1)]; R0 = None
                for i in range(l[3] + 1): l[4](i / l[3]); R1 = s.rect(l[2], .02, l[5](i / l[3]) if l[5] else ()); R0 = R1 if R0 is None else [min(R0[0], R1[0]), min(R0[1], R1[1]), max(R0[2], R1[2]), max(R0[3], R1[3])]
                for i in range(l[3] + 1): l[4](i / l[3]); s.shoot(f'{l[1]}{i:02d}', world_(), crop=R0, solid=True, hide=T_)
                s.m.setdefault('seqs', {})[l[1]] = l[3]
            if k == 'thing': # other things may stand in the same place, so they are taken away
                dof = cam.data.dof.use_dof; cam.data.dof.use_dof = dof and not l[6]
                R = kids(l[2]); c = None if l[5] else s.rect(R, .03 if l[4] else .012); H_ = [o for o in s.all() if o not in set(kids(l[2])) | set(l[4])] if l[4] else [o for o in T_ if o not in set(kids(l[2]))]; s.shoot(l[1], kids(l[2]), catch=l[4], crop=c, hide=H_)
                for n, fn in l[3].items(): fn(); s.shoot(f'{l[1]}-{n}', kids(l[2]), catch=l[4], crop=c, hide=H_)
                cam.data.dof.use_dof = dof
            if k == 'lseq':
                R0 = None; dof = cam.data.dof.use_dof; cam.data.dof.use_dof = False; H_ = [o for o in s.all() if o not in set(l[2]) | set(l[5])]
                for i in range(l[3] + 1): l[4](i / l[3]); R1 = s.rect(l[2], .03); R0 = R1 if R0 is None else [min(R0[0], R1[0]), min(R0[1], R1[1]), max(R0[2], R1[2]), max(R0[3], R1[3])]
                for i in range(l[3] + 1): l[4](i / l[3]); s.shoot(f'{l[1]}{i:02d}', l[2], catch=l[5], crop=R0, hide=H_, w=1440, spp=6)
                cam.data.dof.use_dof = dof; s.m.setdefault('seqs', {})[l[1]] = l[3]
            if k == 'person': s.shoot_person(l[1], l[2], l[3], l[4], world_())
        s.save(); print('SHOT', s.id, round(time.time() - s.t0), flush=True)
    def shoot_person(s, p, talks, moods, seqs, wd):
        who = p['who']; f0 = MOOD[moods[0]]; face = lambda m, bl=0.: p['eyes'](p.get('look', 0.), bl, m[0], m[1], p.get('down', 0.)); p['talk'](0., 0., f0[2]); face(f0); H = lambda: kids(p['H']); B = lambda: [o for o in kids(p['R']) if o not in set(kids(p['H']))]
        s.shoot(f'{who}-body', B(), hold=wd, crop=s.rect(B()))
        if os.environ.get('BODY'): return # only the body again
        s.shoot(f'{who}-head', H(), hold=wd + B(), crop=s.rect(H())); er, mr = s.frect(p, -.37, .37, 1.49, 1.92), s.frect(p, -.21, .21, 1.15, 1.44)
        for m in moods:
            q = MOOD[m]; p['talk'](0., 0., q[2]); s.shoot(f'{who}-{m}-m0', H(), hold=wd + B(), crop=mr)
            for i, bl in enumerate((0., .5, 1.)): face(q, bl); s.shoot(f'{who}-{m}-e{i}', H(), hold=wd + B(), crop=er)
        face(f0)
        if talks:
            for i, op in enumerate(OPS):
                for w, n in ((-.7, 'o'), (.6, 'e')): p['talk'](op, w, f0[2]); s.shoot(f'{who}-m{i + 1}{n}', H(), hold=wd + B(), crop=mr)
            p['talk'](0., 0., f0[2])
        for n, (N, fn) in seqs.items(): # a gesture: fn(k) poses the arms
            R0 = None
            for i in range(0, N + 1, 3): fn(i / N); R1 = s.rect(B()); R0 = R1 if R0 is None else [min(R0[0], R1[0]), min(R0[1], R1[1]), max(R0[2], R1[2]), max(R0[3], R1[3])]
            for i in range(1, N + 1): fn(i / N); s.shoot(f'{who}-{n}{i:02d}', B(), hold=wd, crop=R0)
            s.m.setdefault('seqs', {})[f'{who}-{n}'] = N; fn(0)
        bpy.context.view_layer.update(); s.m['people'][who] = dict(moods=list(moods), talks=talks, pivot=s.xy(p['H'].matrix_world.translation))
