# "UPI: Trust Your Own Screen": every shot of the lesson.   python trust_screen.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'trust-your-own-screen'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else 1920, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def views(mat_, **files): return {n: (lambda f=f: swap(MATS[mat_], f)) for n, f in files.items()}
LOOK['stranger'] = dict(f=0, skin=0, hair='short', fit='shirt', top='#8C98A8', trim='#9BA7B6', leg='#2B3445', shoe='#15171C') # only ever a hand: nobody from the cast plays him
def phonehand(who, file, at, k=1.): h = handrig(who, 'grip', (-1, .05, .10), (0, 1, .05), -1, bend=(.35, .2, .75)); h.location = at; h.scale = (k,) * 3; ph, c = phone(file, h); ph.location = (-.175, -.085, .045); return h
# ---- close-ups
def claim(): # a phone that says yes, a sound box that says nothing
    s = S_(); back(poster=1.55); counter(); sound_box((-.28, -1.12, TOP), 7); b = pack('hp', .40, .48, .20, INK); turn_(b, (-.86, -.86, TOP), 14); desk((0, -1.1, -.2)); look((.02, -4.1, .20), (.03, -1.1, -.15), 68, (-.25, -1.2, -.2), .8); h = phonehand('stranger', 'u_ok', (.42, -2.15, -.15)); s.background(1920); s.thing('phone', h, views('phs', pic='u_pic'), sharp=True); s.run(ONLY)
def handover(): # Ritu passes the box across the counter
    s = S_(); storefloor(-3.5); box('ct', (12, 2.6, .09), (0, -1.0, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .015); desk((0, -1.1, -.2), 1.05); world(.36); look((.0, -4.0, .34), (.05, -1.1, -.10), 62, (.1, -1.2, -.1), 1.); X, N = (.93, .30, -.05), (-.28, -.55, .78); h = handrig('ritu', 'hold', X, N, 1, bend=(.05, .1, .35)); b = pack('hp', .46, .56, .24, INK, h); h.location = (-.40, -1.50, -.20); b.location = Vector((.06, -1.24, TOP)) - h.location; b.rotation_euler = (0, 0, math.radians(-7)); s.background(1280); s.thing('box', h, sharp=True); s.run(ONLY)
def cust(): # what Sneha's own phone shows
    s = S_(); storefloor(-3); desk((0, -1.1, .1), 1.); world(.36); look((.0, -3.4, .20), (.03, -1.1, .08), 66, (0, -1.2, .1), .7); h = phonehand('sneha', 'u_sms', (.19, -1.2, .02), 1.28); s.background(1280); s.thing('phone', h, views('phs', pend='u_pend', fail='u_fail', back='u_back'), sharp=True); s.run(ONLY)
def app(): # the store's app
    s = S_(); back(poster=1.6); counter(); g, c = tablet((-.02, -1.12, TOP), 'a_none', 3); sound_box((-.95, -.90, TOP), 14); desk((0, -1.1, -.1), .9); look((.02, -3.75, .16), (.0, -1.1, -.045), 60, (0, -1.25, -.1), 1.2); s.background(1920); states(s, [c], 'tabs', r0='a_r0', r1='a_r1', r2='a_r2', r3='a_r3', pend='a_pend', wrong='a_wrong', ref='a_ref', pin='a_pin', pinx='a_pinx'); s.run(ONLY)
def posx():
    s = S_(); back(poster=-1.9); counter(); g, c = pos((0, -1.02, TOP), 0, 'p_wait', 1.); desk((0, -1.1, .1), .8); look((.10, -3.75, .30), (.04, -1.05, .10), 61, (0, -1.06, .15), 1.4); s.background(1920); states(s, [c], 'posm', hold='p_hold', paid='p_paid'); s.run(ONLY)
def proof(): # the three places that count
    s = S_(); back(poster=None); counter(); g, f, led = sound_box((-1.02, -1.10, TOP), 10); t, c = tablet((-.18, -1.08, TOP), 'a_none', 2, k=.86); p, sc_ = pos((.92, -.90, TOP), -10, 'p_wait', .82); desk((0, -1.1, -.1), 1.); look((.0, -4.7, .44), (.02, -1.1, -.01), 47, (0, -1.2, -.1), 3.); s.background(1920); s.state('sb', kids(g), lambda: (sound_on(True), swap(MATS['sbs'], 'sb1650'))); s.state('app', [c], lambda: swap(MATS['tabs'], 'a_r0')); s.state('pos', [sc_], lambda: swap(MATS['posm'], 'p_paid')); bpy.context.view_layer.update(); s.m['pts'] = {f'p{i + 1}': s.xy(q) for i, q in enumerate(((-1.02, -1.10, TOP + .60), (-.18, -1.08, TOP + 1.02), (.92, -.90, TOP + 1.03)))}; s.run(ONLY)
def sound3():
    s = S_(); back(poster=-1.1); counter(); g, f, led = sound_box((.0, -1.10, TOP), 8); tablet((.98, -.72, TOP), 'a_none', -18, k=.9); desk((0, -1.1, -.2), .85); look((-.10, -3.2, .06), (.0, -1.1, -.20), 66, (0, -1.22, -.2), .8); s.background(1920); s.state('on', kids(g), lambda: (sound_on(True), swap(MATS['sbs'], 'sb1650'))); s.run(ONLY)
# ---- people
def line_(): # five people waiting
    s = S_(); storefloor(-4); studio((0, 0, 1.0), 1.25); area((0, -7, 4), (0, 0, -.5), 6, 260, '#FFF3E0'); world(.40); s.background(1280)
    for n, x, y, yaw, arms in (('nikhil', -1.16, .75, 6, ('down', 'down')), ('arjun', 1.24, .75, -6, ('down', 'down')), ('meera', -2.22, 0, 12, ('down', 'down')), ('kavita', 2.28, 0, -12, ('down', 'down')), ('anjali', .05, 0, 2, ('clasp', 'clasp'))): p = person(n, (x, y, 0), yaw, arms=arms, happy=.3); p['look'] = -.7; s.person(p, False, ('calm', 'ask'))
    look((0, -12.4, 1.45), (0, 0, 1.16), 73, (0, -.4, 1.4), 1.6); s.run(ONLY)
def sneha():
    s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person('sneha', (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 102, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('worry', 'sad', 'warm')); s.run(ONLY)
def ritu():
    s = S_(); back(poster=-1.05); studio((0, 0, 1.4)); a = person('ritu', (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.50), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'worry', 'stern', 'sad')); s.run(ONLY)
def duo3(): # Vikram explains
    s = S_(); back(poster=.0); studio((0, 0, 1.3), 1.05); a = person('vikram', (-.98, 0, 0), 17); b = person('ritu', (.98, 0, -.03), -17); look((0, -8.6, 1.42), (.02, 0, 1.26), 67, (0, -.4, 1.4), 1.6); s.background(1280); s.person(a, True, ('calm', 'warm')); s.person(b, False, ('sad', 'calm', 'warm')); s.run(ONLY)
def serve(): # the sentence
    s = S_(); back(poster=-1.7); counter(); studio((0, 0, 1.1), 1.1); area((0, -5, 3.2), (0, -1.2, -.6), 3, 60, '#FFF3E0'); g, sc_ = pos((1.42, -1.02, TOP), -20, 'p_wait', .82); sound_box((-1.10, -1.05, TOP), 10); tablet((-1.75, -.95, TOP), 'a_none', 16, k=.80); a = person('ritu', (0, 0, 0), 3, arms=('counter', 'counter')); look((0, -8.8, 1.38), (.05, 0, .88), 57, (0, -.5, 1.2), 1.8); s.background(1280); s.state('w49', [sc_], lambda: swap(MATS['posm'], 'p_w49')); s.person(a, True, ('warm', 'smile', 'calm'), seqs={'g': (12, lambda k: a['pose'](None, None, 0, k, None, 'explain'))}); s.run(ONLY)
{'claim': claim, 'handover': handover, 'cust': cust, 'app': app, 'posx': posx, 'proof': proof, 'sound3': sound3, 'line': line_, 'sneha': sneha, 'ritu': ritu, 'duo3': duo3, 'serve': serve}[ID]()
