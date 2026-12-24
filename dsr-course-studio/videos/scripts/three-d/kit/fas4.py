# Fashion: Fitting Room to Billing, "Private Means Private": every shot.   python fas4.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "private-means-private"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit"): exec(open(f"{HERE}/{q}.py").read())
RI, SN, HA, DE = "ritu", "sneha", "harpreet", "dev"
def wall4(): W_ = M('rmw', '#DCCDB6', .92, bumps=((9, 9, 9, .10, .02),)); box('rw', (12, .1, 8), (0, 1.95, 1.2), W_, 0); box('hkr', (3.2, .08, .42), (0, 1.86, 1.0), oak('oakr', '#8A6A4A', '#B08C64', '#9E7B56'), .02); area((-2.0, -2.4, 3.2), (0, 1.9, .9), 1.3, 120, '#FFEBD0'); area((2.6, -1.6, 1.6), (0, 1.9, .9), 1.4, 36, '#EAF0FF'); world(.36)
def hks(): # three hooks; then four
    s = S_(); wall4(); [hook_((x, 1.82, 1.0), 1.25) for x in (-1.15, -.38, .39)]; h = hook_((1.16, 1.82, 1.0), 1.25, True); look((-.25, -3.4, 1.10), (.0, 1.86, .93), 49, (0, 1.6, 1.0), 2.8); s.background(1920); s.gone = KS(h); s.state('f', s.all(), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def hkz(): # the fourth one, very close
    s = S_(); wall4(); [hook_((x, 1.82, 1.0), 1.25) for x in (-1.15, -.38, .39)]; hook_((1.16, 1.82, 1.0), 1.25, True); q = M('rgl', '#CDF85A', .4); glow(q, 2.2); r = tube([(1.16 + .115 * math.cos(a), 1.715, 1.065 + .115 * math.sin(a)) for a in [2 * math.pi * i / 40 for i in range(40)]], .011, q, None, True); look((.80, -.95, 1.42), (1.14, 1.80, .96), 62, (1.16, 1.75, 1.05), 4.); s.background(1920); s.gone = {r}; s.state('r', s.all(), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def chk(): paper_('fs4_k0', w=1.28, h=1.0, h1='fs4_k1')
def que(): # Sunday: the queue in front of the fitting rooms
    s = S_(); cabs_(); P = [folk(w, (x, y, 0), yaw, arms=a, full=True) for w, x, y, yaw, a in ((SN, -1.35, -.25, -32, ('down', 'hips')), ('meera', .35, .25, -28, ('down', 'clasp')), ('anjali', 1.95, .65, -30, ('down', 'down')))]; [p.__setitem__('look', -.6) for p in P]; look((0, -10.2, 1.45), (.15, 0, .80), 54, (0, -.3, 1.3), 1.6); s.background(1920); [s.person(p, False, ('calm', 'worry')) for p in P[::-1]]; s.run(ONLY)
def snec(): close_(SN, ('calm', 'worry', 'stern', 'warm', 'smile'), place=cab_)
def ritc(): close_(RI, ('calm', 'worry', 'stern', 'warm', 'smile'), place=cab_, z=1.44)
def harc(): close_(HA, ('calm', 'warm', 'stern'), place=cab_, z=1.52, lens=94)
def bin_(): # the easy way: throw it away
    s = S_(); W_ = M('rmw', '#DCCDB6', .92); box('rw', (12, .1, 9), (0, 1.9, 1.2), W_, 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 8, FLOOR), (-15, 8, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False); m = M('binm', '#4A4F59', .5, .2); o = lathe('bn', [(0, 0), (.46, 0), (.48, .03), (.60, 1.22), (.635, 1.24), (.635, 1.29), (.585, 1.29), (.565, 1.20), (.45, .10), (0, .10)], m, None, 64); o.location = (0, .3, FLOOR); [blob((x, .3 + y, FLOOR + 1.0 + z), (.26, .24, .20), M('ppw', '#EDE7D8', .9, bumps=((14, 14, 14, .7, .06),)), None, seg=20, rings=12) for x, y, z in ((-.22, .05, 0), (.20, .12, .03), (.02, -.18, -.05))]
    area((-2.0, -2.8, 1.8), (0, .3, -1.4), 1.6, 130, '#FFEBD0'); area((2.6, -2.2, .8), (0, .3, -1.4), 1.6, 40, '#EAF0FF'); world(.36); h = empty('hh'); hook_((0, 0, 0), 1.25, True, h); h.location = (0, .15, -.42); h.rotation_euler = (math.radians(12), math.radians(-14), 0); i = empty('ii'); hook_((0, 0, 0), 1.25, True, i); i.location = (.05, .22, FLOOR + 1.25); i.rotation_euler = (math.radians(-64), math.radians(16), 0); look((0, -4.9, 1.35), (0, .3, -1.0), 52, (0, .2, -1.0), 2.6); s.background(1920); s.gone = KS(i); s.state('i', s.all(), lambda: setattr(s, 'gone', KS(h))); s.run(ONLY)
def cls(): # room 3 is closed
    s = S_(); cabs_(); c = stand('cls', 'fs4_cls', 1.30, .988, (.62, .55, -.30), -6, -6, .6); box('pst', (.10, .10, 2.2), (.62, .66, -1.36), INK, .02); box('psf', (.90, .60, .06), (.62, .66, FLOOR + .03), INK, .02); a = folk(RI, (-1.05, -.25, 0), 16, arms=('down', 'explain'), full=True); look((0, -10.2, 1.35), (-.05, 0, .72), 56, (0, -.3, 1.2), 1.8); s.background(1920); s.person(a, True, ('warm', 'calm', 'worry')); s.run(ONLY)
def c3(): cardset(['fs4_a1', 'fs4_a2', 'fs4_a3'], w=.88, gap=.96)
def b4(): cardset(['fs4_b1', 'fs4_b2', 'fs4_b3', 'fs4_b4'], w=.72, gap=.78)
def law(): paper_('fs4_law0', k='fs4_law1')
def saleH(): two_(RI, HA, ('worry', 'calm', 'warm'), ('calm', 'warm', 'stern'), place=cabs_, al=('down', 'clasp'), ar=('down', 'down'), tgt=.90, dx=1.36, lens=59)
def devp(): # he only reads a message from home
    s = S_(); cabs_(); a = folk(DE, (-.95, -.2, 0), 20, arms=('down', 'phone'), full=True); ph, c = phone('fs4_msg', a['R']); P = POSE(.645)['phone']; inhand(ph, *[tuple(q) for q in P[:3]], 1, (.175, -.045, -.085), a['R']); a['down'] = .8; a['look'] = .2; c = card('nph', 1.16, .882, picture('nph', 'fs4_nph', .6), None, .02, .03); c.location = (1.02, 1.55, 1.05); look((0, -10.2, 1.35), (.10, 0, .82), 58, (0, -.3, 1.2), 2.0); s.background(1920); s.gone = {c}; s.state('s', s.all(), lambda: setattr(s, 'gone', set())); s.person(a, False, ('smile', 'worry', 'calm')); s.run(ONLY)
def msg(): phoneshot(DE, dict(), 'fs4_msg', cabs_)
def knk(): # knock on the wood, and wait
    s = S_(); box('kp', (1.7, .3, 6), (-.95, .3, 1.2), oak('oakk', '#6E4E36', '#8F6C4E', '#7E5C42'), .02); box('kp2', (.10, .36, 6), (-.12, .3, 1.2), M('kpe', '#4E3828', .6), .01); curtain(-.05, 3.2, .42, z1=4.0); area((-2.0, -2.8, 3.2), (0, .2, 1.0), 1.4, 130, '#FFEBD0'); area((2.6, -2.0, 1.6), (0, .2, .9), 1.4, 40, '#EAF0FF'); world(.36); h = handrig(RI, 'fist', (-.10, .72, .69), (-.12, -.70, .70), 1, bend=(.0, .0, -.35), length=1.7); h.scale = (1.35,) * 3; h.location = (-.70, -.42, .62); look((.0, -4.4, 1.35), (-.02, .2, .98), 58, (-.4, 0, 1.0), 2.8); s.background(1920); s.thing('hand', h); s.run(ONLY)
def plan(): paper_('fs4_p0', p1='fs4_p2', p2='fs4_p5')
def saleS(): two_(RI, SN, ('warm', 'calm', 'smile'), ('calm', 'warm', 'stern'), place=cabs_, al=('down', 'clasp'), ar=('down', 'down'), hold=lambda a, b: setattr(bagh((-.64, -.17, -1.30), .66, 0, '#5E7F6B'), 'parent', b['R']), tgt=.62, dx=1.36, lens=53)
{f.__name__: f for f in (hks, hkz, chk, que, snec, ritc, harc, bin_, cls, c3, b4, law, saleH, devp, msg, knk, plan, saleS)}[ID]()
