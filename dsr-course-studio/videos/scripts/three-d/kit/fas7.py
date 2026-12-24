# Fashion: Fitting Room to Billing, "Handover at Billing": every shot.   python fas7.py <draft|full> <threads> <shot> [parts]
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "handover-at-billing"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit"): exec(open(f"{HERE}/{q}.py").read())
TA, SH, RA, RJ, VI = "tara", "sharmaji", "raghav", "raghavj", "vikram"
def hall7(): # Sharma ji's bedroom: a wall, a wardrobe door, a lamp
    y = 1.6; box('hw', (26, .1, 14), (0, y + .05, 1.6), M('hw7', '#9FB0A3', .9), 0); box('wd', (1.7, .5, 7), (-3.0, y - .22, .6), oak('oakw', '#6E4A32', '#8C6446', '#7E583C'), .02); box('wd2', (.03, .03, 1.0), (-2.45, y - .49, .3), GOLD, .01); framed(1.1, .8, (2.55, y - .06, 1.55), M('hp7', '#E0C08A', .8)); area((-2.8, -3.2, 3.4), (0, y, .9), 2.0, 210, '#FFE9C8'); area((3.0, -2.2, 2.4), (0, y, .9), 1.8, 70, '#F2F0FF'); world(.38, '#EFE6D6')
def jkt(): # the new jacket at home; l: a letter in its pocket
    s = S_(); hall7(); studio((0, 0, .9), .9); g, L, T_ = jackf((0, .3, 1.98), 1.30); look((0, -8.6, 1.15), (.0, 0, 1.10), 60, (0, -.1, 1.2), 2.2); s.background(1920); s.gone = KS(L); s.state('l', s.all(), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def pkt(): # the pocket, very close
    s = S_(); hall7(); studio((0, 0, .9), .9); g, L, T_ = jackf((0, .3, 1.98), 1.30); look((.55, -4.6, 1.42), (.30, 0, 1.24), 92, (.35, .1, 1.2), 2.4); s.background(1920); s.gone = KS(T_); s.run(ONLY)
def let(): paper_('fs7_let0', w=1.24, h=.951, t='fs7_let1')
def shah(): close_(SH, ('calm', 'ask', 'worry', 'warm'), place=hall7, z=1.42)
def shac(): close_(SH, ('calm', 'warm', 'smile', 'stern'), z=1.42)
def tarc(): close_(TA, ('calm', 'sad', 'worry', 'warm', 'smile', 'ask'), z=1.42)
def ragc(): close_(RA, ('calm', 'sad', 'worry', 'warm', 'smile', 'ask'))
def ragj(): close_(RJ, ('warm', 'smile', 'calm'))
def saleS(): two_(TA, SH, ('calm', 'worry', 'sad', 'warm', 'smile'), ('calm', 'warm', 'smile'), put=lambda: foldwear((.05, -.95, TOP), 'coat', NAVY7, .74, 0, -16), ar=('down', 'down'), tgt=.86, dx=1.46, lens=60)
def saleR(): two_(TA, RA, ('calm', 'sad', 'worry', 'warm', 'smile'), ('warm', 'sad', 'calm', 'smile', 'worry'), place=fstore, ar=('down', 'down'), tgt=.90, dx=1.36, lens=60)
def saleJ(): two_(TA, RJ, ('ask', 'warm', 'smile', 'calm'), ('warm', 'smile', 'calm'), place=fstore, ar=('down', 'down'), tgt=.90, dx=1.36, lens=60)
def saleV(): two_(VI, SH, ('warm', 'smile', 'calm'), ('warm', 'smile', 'calm'), put=lambda: foldwear((.05, -.95, TOP), 'coat', NAVY7, .74, 0, -16), al=('down', 'thumb'), ar=('down', 'down'), tgt=.86, dx=1.46, lens=60)
def tagp(): # two days ago she looked at the tag only
    s = S_(); floor_(-3.2); studio((0, 0, .9), 1.0); g, L, T_ = jackf((0, .1, 1.98), 1.30, letter=False); look((-.55, -5.2, 1.0), (-.36, 0, .86), 88, (-.4, 0, .8), 2.2); s.background(1920); s.run(ONLY)
def cuf(): # the cuff; s: she sees the stain today
    s = S_(); topdown(.95); e = cuff7(); q = M('rgl', '#CDF85A', .4); glow(q, 2.2); r = tube([(-.21 + .27 * math.cos(a), -1.00 + .23 * math.sin(a), TOP + .13) for a in [2 * math.pi * i / 48 for i in range(48)]], .013, q, None, True); look((.0, -2.05, 1.30), (-.08, -1.03, TOP), 46); s.background(1920); s.gone = {r}; s.state('r', s.all(), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def bil7(): # the terms were on the bill, very small; b: so that everybody can read them
    s = S_(); topdown(); c = lay(card('pl', .93, 1.199, picture('pl', 'fs7_bill0', .7), None, .004, .006), 0, -1.02, .004, 1.0); look((.0, -1.74, 1.70), (.0, -.95, TOP), 43); s.background(1920); states(s, [c], 'pl', b='fs7_bill1'); s.run(ONLY)
def pair7(): # what 15 seconds would have changed: a new jacket for one, the letter for the other
    s = S_(); counter_(); a = foldwear((-.72, -.95, TOP), 'coat', NAVY7, 1.02, 7); b = stand('let', 'fs7_let0', .96, .736, (.72, -.98, TOP), -9, -7, .6); look((0, -4.7, .74), (0, -1.0, .10), 42, (0, -1.0, .2), 3.2); s.background(1920); K = KS(b); s.gone = KS(a, b); showing(s, None, a=KS(b), b=set()); s.run(ONLY)
def t15(): paper_('fs7_t0', w=1.24, h=.93, **{'t%d' % i: 'fs7_t%d' % i for i in range(1, 6)})
def law7(): paper_('fs7_law')
def c4a(): cardset(['fs7_a1', 'fs7_a2', 'fs7_a3', 'fs7_a4'], w=.72, gap=.78)
def c4b(): cardset(['fs7_b1', 'fs7_b2', 'fs7_b3', 'fs7_b4'], w=.72, gap=.78)
def rago(): # he looks at the old jacket
    s = S_(); fstore(); jackf((1.05, .25, 1.86), 1.15, -8, letter=False); a = folk(RA, (-.92, 0, 0), 32, arms=('down', 'down'), full=True); a['look'] = .5; look((0, -10.2, 1.35), (.02, 0, .90), 60, (0, -.3, 1.2), 1.7); s.background(1920); s.person(a, False, ('calm', 'warm', 'sad')); s.run(ONLY)
def plan(): paper_('fs7_p0', p1='fs7_p1', p2='fs7_p2')
def snp7(): # this time the tag is cut off
    s = S_(); topdown(.95); m = M('jk' + NAVY7, NAVY7, .9, sheen=.4, bumps=CLOTH); box('nk', (3.4, 1.9, .10), (0, -.55, TOP + .05), m, .05, None, 6); tube([(-1.7, -1.42, TOP + .11), (1.7, -1.42, TOP + .11)], .004, M('jst', '#5B6E98', .9), None, res=3); t0 = empty('t0'); t1 = empty('t1'); tube([(-.42, -.62, TOP + .112), (-.40, -.74, TOP + .13), (-.43, -.86, TOP + .125)], .008, WHITE, t0, res=4); q = lay(card('tg', .44, .597, picture('tg', 'fs7_tag', .6), None, .008, .02), -.44, -1.14, .115, 4); q.parent = t0; q1 = lay(card('tg', .44, .597, MATS['tg'], None, .008, .02), -.50, -1.22, .115, 17); q1.parent = t1; tube([(-.42, -.62, TOP + .112), (-.36, -.68, TOP + .13)], .008, WHITE, t1, res=4)
    a = scissors((.28, -.86, TOP + .17), 74, 1.10, 24); b = scissors((.28, -.86, TOP + .17), 74, 1.10, 3); h = handrig(TA, 'hold', (-.94, .30, -.10), (.10, .10, 1), -1, bend=(.0, .0, .14), length=1.4); h.scale = (1.12,) * 3; h.location = (.96, -1.10, TOP + .27); look((.0, -2.05, 1.30), (.02, -1.00, TOP), 41); s.background(1920); s.gone = KS(t1, b); s.state('c', s.all(), lambda: setattr(s, 'gone', KS(t0, a))); s.run(ONLY)
{f.__name__: f for f in (jkt, pkt, let, shah, shac, tarc, ragc, ragj, saleS, saleR, saleJ, saleV, tagp, cuf, bil7, pair7, t15, law7, c4a, c4b, rago, plan, snp7)}[ID]()
