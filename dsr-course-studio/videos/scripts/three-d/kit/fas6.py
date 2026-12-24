# Fashion: Fitting Room to Billing, "Alterations and Promises": every shot.   python fas6.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "alterations-and-promises"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit"): exec(open(f"{HERE}/{q}.py").read())
DE, JO, MA = "dev", "joshif", "master"
def table6(): box('tb', (12, 1.3, .10), (0, -.9, TOP - .05), oak('oakb', '#7A5236', '#9A6E4C', '#8A6040'), .02)
def mch(): # midnight: one machine is running (d: needle down)
    s = S_(); troom(True); table6(); g, up, dn = sewm((.55, -.92, TOP), 1.35, -10); box('clt', (1.9, .62, .03), (.18, -1.02, TOP + .235), M('clt', COAT6, .92, sheen=.4, bumps=CLOTH), .012).rotation_euler = (0, 0, math.radians(-10)); tlamp((-1.35, -.55, TOP), 1.35); [spool((x, y, TOP), c, 1.1) for x, y, c in ((-1.95, -.95, '#E0A93A'), (-1.72, -1.12, '#B5362E'), (2.0, -1.0, '#3E7C93'))]; wclock((.05, 2.5, 2.05), .88, 0, 12, 0); area((-1.35, -1.0, 1.05), (.4, -.9, .3), .5, 26, '#FFC777'); area((-.5, -3.2, 1.8), (.3, -.9, .3), 1.2, 34, '#FFD9A0'); look((-.12, -7.4, 1.05), (.02, 0, .86), 50, (.3, -.9, .3), 2.6); s.background(1920); s.gone = KS(dn); s.state('d', s.all(), lambda: setattr(s, 'gone', KS(up))); s.run(ONLY)
def masn(): close_(MA, ('calm', 'sad', 'worry'), place=lambda: troom(True), speak=False)
def masd(): close_(MA, ('calm', 'warm', 'smile', 'worry'), place=troom)
def josc(): close_(JO, ('calm', 'warm', 'smile', 'worry', 'sad', 'ask'))
def devc(): close_(DE, ('calm', 'warm', 'smile', 'worry', 'sad', 'ask'))
def saleJ(): two_(DE, JO, ('smile', 'warm', 'calm', 'worry'), ('calm', 'warm', 'smile', 'worry', 'sad'), place=fstore, al=('down', 'down'), ar=('down', 'down'), tgt=.90, dx=1.36, lens=60)
def saleD(): two_(DE, MA, ('calm', 'warm', 'smile', 'worry', 'ask'), ('calm', 'warm', 'smile'), place=troomd, al=('down', 'explain'), ar=('down', 'down'), tgt=.90, dx=1.36, lens=60)
def cot6(): # p: pinned; t: measured; b: both short; f: the right one let down again
    s = S_(); troom(); studio((0, 0, .8), .85); g, q = coath((0, 0, 1.92), 1.12); s_ = lambda *k: KS(*[o for n, o in q.items() if n not in k]); look((0, -8.6, 1.15), (.0, 0, .98), 62, (0, -.3, 1.2), 2.2); s.background(1920); s.gone = s_('L0', 'R0'); showing(s, None, p=s_('L0', 'R0', 'pin', 'Lc'), t=s_('L0', 'R0', 'pin', 'Lc', 'tape'), b=s_('L1', 'R1'), m=s_('L1', 'R1', 'miss'), f=s_('L1', 'R0', 'Rc'), g=s_('L1', 'R0')); s.run(ONLY)
def cuf6(): # the left cuff, very close: pinned, then measured
    s = S_(); troom(); studio((0, 0, .8), .85); g, q = coath((0, 0, 1.92), 1.12); s_ = lambda *k: KS(*[o for n, o in q.items() if n not in k]); look((.80, -5.0, .70), (.80, 0, .62), 80, (.8, -.3, .6), 2.0); s.background(1920); s.gone = s_('L0', 'R0'); showing(s, None, p=s_('L0', 'R0', 'pin', 'Lc'), t=s_('L0', 'R0', 'pin', 'Lc', 'tape')); s.run(ONLY)
def inv(): paper_('fs6_inv')
def bad(): paper_('fs6_bad', w=1.28, h=.94, h1='fs6_badh')
def slp(): paper_('fs6_s0', w=1.28, h=.94, **{'s%d' % i: 'fs6_s%d' % i for i in range(1, 8)}, n='fs6_s6n')
def plan(): paper_('fs6_p0', p1='fs6_p3', p2='fs6_p6')
def cut6(): # cloth that is cut does not come back (only in his thoughts)
    s = S_(); topdown(.95); m = M('cth' + COAT6, COAT6, .9, sheen=.4, bumps=CLOTH); box('c1', (1.5, 1.1, .05), (-.62, -1.0, TOP + .03), m, .012); box('c2', (.42, 1.1, .05), (.42, -1.02, TOP + .03), m, .012).rotation_euler = (0, 0, math.radians(-7)); scissors((.19, -1.36, TOP + .10), -4, 1.1, 18); look((.0, -1.98, 1.30), (.05, -1.06, TOP), 44); s.background(1920); s.run(ONLY)
def hem(): # folded in, not cut; u: let down again
    s = S_(); topdown(.95); a, b = sleeve6(); look((.05, -2.05, 1.30), (.0, -1.04, TOP + .05), 45); s.background(1920); s.gone = KS(b); s.state('u', s.all(), lambda: setattr(s, 'gone', KS(a))); s.run(ONLY)
def clk(): # one hour before the function
    s = S_(); troom(); studio((0, 0, .8), .6); wclock((-.62, 2.45, 2.05), 1.05, 0, 5, 0); box('tb', (12, 1.3, .10), (0, -.9, -.12), oak('oakb', '#7A5236', '#9A6E4C', '#8A6040'), .02); stand('inv', 'fs6_inv', 1.10, .675, (.72, -.95, -.07), -10, -8, .6); foldwear((-.72, -.95, -.07), 'coat', COAT6, .95, 8); look((0, -7.0, 1.1), (0, 0, .78), 50, (0, -.6, .6), 3.0); s.background(1920); s.run(ONLY)
def stg(): # the evening: Joshi ji on the stage
    s = S_(); hall_('fs6_ban', 4.4, 1.035, 2.92); studio((0, 0, 1.1), 1.0); a = folk(JO, (0, 0, 0), 0, arms=('namaste', 'namaste'), full=True); G_ = [blob((.30 * math.cos(t) * (1.0), -.30 - .06 * math.sin(-t), .74 + .50 * math.sin(t) * (1 if t > math.pi else .2)), (.062, .055, .060), M('mg%d' % (i % 3), ('#E8862A', '#F2B632', '#D9591F')[i % 3], .8, sheen=.5, bumps=((40, 40, 40, .6, .02),)), a['R'], seg=16, rings=10) for i, t in enumerate(np.linspace(math.pi, 2 * math.pi, 22))] if False else 0; look((0, -10.2, 1.35), (0, 0, 1.10), 54, (0, -.3, 1.2), 1.8); s.background(1920); s.person(a, False, ('smile', 'warm')); s.run(ONLY)
def stgd(): # both sleeves right
    s = S_(); hall_('fs6_ban', 4.4, 1.035, 2.92); studio((0, 0, 1.1), 1.0); a = folk(JO, (0, 0, 0), 0, arms=('down', 'down'), full=True); look((0, -10.2, 1.2), (0, 0, .55), 62, (0, -.3, .8), 1.8); s.background(1920); s.person(a, False, ('smile', 'warm')); s.run(ONLY)
{f.__name__: f for f in (mch, masn, masd, josc, devc, saleJ, saleD, cot6, cuf6, inv, bad, slp, plan, cut6, hem, clk, stg, stgd)}[ID]()
