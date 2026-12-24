# Kit file for "Skin and Shade Basics" (Beauty: Match, Don't Push, lesson 1). python3 bea1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "skin-and-shade-basics"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit", "beakit"): exec(open(f"{HERE}/{q}.py").read())
def papers(a): # the pages of the news in both hands, on the desk
    [box('nwp', (.62, .44, .008), (.02 * i, -.74 - .01 * i, TOP + .012 + .009 * i), M('nwp', '#FBFAF5', .8), .002).__setattr__('rotation_euler', (0, 0, math.radians(3 * i - 4))) for i in range(4)]
def news1(who='ishnl', speak=False, moods=('calm', 'smile', 'warm', 'worry'), arms=('counter', 'counter'), hold=None): # the news is over; the lamp goes off
    s = S_(); news_(); c = onair((2.02, .9, 2.40), 'be1_on'); a = folk(who, (0, -.04, 0), 0, arms=arms); (hold or papers)(a); look((0, -9.2, 1.40), (0, 0, .92), 58, (0, -.4, 1.4), 2.2); s.background(1920); s.state('off', [c], lambda: swap(MATS['onair'], 'be1_off')); s.person(a, speak, moods); s.run(ONLY)
def news(): news1()
def news2(): news1('ishn', True, ('calm', 'smile', 'warm'), (SPK, 'counter'), lambda a: (papers(a), holdphone(a, SPK, 'be1_v0')))   # after the news: a voice message for Tara
def bed_(): box('nw', (14, .1, 8), (0, 1.6, 1.0), M('nwm', '#4B4F74', .9)); counter(); blob((-1.05, 1.0, .55), (.30, .30, .26), M('blmp', '#FFD9A0', .5), None); glow(MATS['blmp'], 2.6); area((-1.05, .4, .9), (0, -.6, -.2), .6, 16, '#FFCE8A')
def msgs(): phoneshot('ishn', dict(a='be1_m1', b='be1_m2', c='be1_m3', d='be1_m4', x='be1_m5'), 'be1_m0', bed_)
def ent(): two_('taral', 'ishl', ('smile', 'calm', 'worry', 'warm'), ('calm', 'warm', 'smile'), al=('counter', 'counter'), ar=('down', 'down'), dx=1.38, tgt=.86, lens=58, speak=(True, True))
def tarc(): staff_('taral', ('smile', 'worry', 'sad', 'calm', 'warm'), z=1.42)
def ishc(): close_('ishl', ('calm', 'warm', 'smile'), z=1.42, lens=96)
def shd(): # her shade, and the shade she was given: two lighter
    s = S_(); counter_(.95); [fbottle((-1.53 + .34 * i, -.86, TOP), c, 1.18) for i, c in enumerate(SH10)]; X = lambda i: -1.53 + .34 * i; Q = []
    for n, i, f, w in (('a', 7, 'be1_r1', 1.02), ('b', 5, 'be1_r2', .92)): g = empty('rg' + n); c = stand('rg' + n, f, w, w * 190 / 900, (X(i) + (.02 if n == 'a' else -.46), -1.36, TOP), -14, 0, .7); cuff(g, (X(i), -.86, TOP + .012), (0, 0, 1), .150, .022, LIME, .022); Q.append([g, c.parent])
    look((0, -4.7, .74), (0, -1.0, .06), 40, (0, -1.0, .0), 3.2); s.background(1920); K = lambda *q: set(sum([kids(o) for o in q], [])); s.gone = K(*Q[0], *Q[1]); showing(s, None, a=K(*Q[1]), b=set()); s.run(ONLY)
def botl(a): p = tipof(((.605, -.62, .10), (.78, -.55, .22), (.05, .35, -.93), 'open'), 1); b = fbottle((.80, -.98, .30), SH10[5], .82, 0, a['R']); return b
def flash(): two_('taral', 'ishn', ('smile', 'warm', 'calm'), ('calm', 'warm', 'smile'), al=('counter', 'offer'), ar=('down', 'down'), hold=lambda a, b: botl(a), dx=1.38, tgt=.86, lens=58, speak=(True, False))   # the day before: she offers the wrong shade, and means it well
def chl(): # Tara as a child, at her mother's mirror
    s = S_(); box('hw', (18, .1, 10), (0, 2.6, 1.2), M('chw', '#E8CDB0', .9)); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 12, FLOOR), (-15, 12, FLOOR)], [(0, 1, 2, 3)], oak('oakh', '#8A6444', '#B08660', '#9E7550'), None, False)
    framed(1.05, 1.42, (-1.15, 2.5, .62), M('vmir', '#DCE4E6', .12, .6, metal=.55)); box('dt', (3.6, .8, .10), (-1.0, 2.05, -.55), oak('oakv', '#6E4A33', '#94694A', '#80583D'), .03); [bgoods((x, 2.0, -.50), k_, .9) for x, k_ in ((-2.0, 1), (-.10, 3), (.30, 6))]; framed(.8, .6, (1.75, 2.53, 1.25), picture('kids', 'drawing', .7))
    LOOK['tarak']['makeup'] = lambda v, c, rgb: c.__iadd__((rgb('#E3C6AC') - c) * (np.exp(-((v[:, 0] - .29) / .13) ** 2 - ((v[:, 2] - 1.44) / .12) ** 2) * .80 * (v[:, 1] < 0))[:, None])
    a = folk('tarak', (-.10, 0, 0), 14); hz = 1.42 * .60; H, N = (-.86, .20, .20), (-.20, -.80, -.55); h = handrig('kavita', 'hold', H, N, -1, bend=(.0, -.05, -.45)); h.scale = (.96,) * 3; g = empty('pf', h); p = tip('hold', .0095) @ axes(H, N, -1).T; g.location = tuple(p + np.array((-.10, -.0, .0))); blob((0, 0, 0), (.085, .150, .150), M('puf', '#F6D3CE', .98, sheen=.8, bumps=((60, 60, 60, .8, .04),)), g); h.location = (.56, -.86, -.17)
    area((-2.2, -4.2, 2.2), (0, 0, -.1), 2.4, 330, '#FFF0DA'); area((3.0, -3.6, 1.2), (0, 0, -.2), 2.6, 130, '#FFF0E4'); area((-1.2, 1.4, 2.4), (-1.0, 2.4, .5), 1.4, 60, '#FFE0B4'); world(.40, '#F0DFCF'); look((0, -8.4, .60), (.10, 0, -.30), 92, (0, -.4, -.2), 1.8); s.background(1920); s.person(a, False, ('calm', 'smile', 'warm')); s.run(ONLY)
def mirI(a, **k): return gripped(a, mirh((0, 0, 0), .80, 0, 0, '#C98F8C'), HM)
def hld(a, b): g = mirh((0, 0, 0), .74, 0, 0, '#C98F8C', b['R']); g.location = (-.50, -.92, .62); g.rotation_euler = (math.radians(6), 0, math.radians(150)); return g
HMI = ((.440, -.640, .050), (-.55, -.60, .58), (.62, -.52, .30), 'fist')
def door(): day2('taral', 'ishl', ('worry', 'sad', 'calm', 'warm', 'smile'), ('calm', 'warm', 'smile'), speak=(True, True))
def doorI(): daym('ishl', ('calm', 'warm', 'smile'), z=1.42, lens=96)   # her face and her neck, in daylight
def mirT(): daym('taral', ('worry', 'sad', 'calm'), z=1.40, lens=104, speak=False)   # and Tara's
def doorM(): LOOK['ishani']['makeup'] = stripes_(('#A98672', None, '#3A2016')); daym('ishani', ('calm', 'warm', 'smile'), z=1.40, lens=110, yaw=-26)   # two of three stripes can be seen; the one in the middle has gone
def doorT(): daym('tara', ('smile', 'warm', 'calm'), z=1.42, lens=96)   # her own match
def door2(): day2('tara', 'ishani', ('warm', 'smile', 'calm'), ('warm', 'smile', 'calm'), speak=(True, True))   # both of them matched
def three(): # light, medium, deep
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.15); counter(); P = [folk('nikhilstaff', (-1.62, .15, 0), 10, arms=('down', 'down')), folk('kajal', (0, .25, 0), 0, arms=('down', 'down')), folk('ishani', (1.62, .15, 0), -10, arms=('down', 'down'))]; C_ = [stand('d%d' % (i + 1), 'be1_d%d' % (i + 1), 1.16, .305, (-1.40 + 1.40 * i, -1.12, TOP), -10, 4 - 4 * i, .7) for i in range(3)]
    look((0, -10.0, 1.30), (0, 0, .92), 58, (0, .0, 1.3), 2.4); s.background(1920); K = lambda *q: KS(*[o.parent for o in q]); s.gone = K(*C_); showing(s, None, a=K(*C_[1:]), b=K(C_[2]), c=set()); [s.person(p, False, ('calm', 'smile')) for p in P]; s.run(ONLY)
def und(): cardset(('be1_uw', 'be1_uc', 'be1_un'), 1.02, 1.12, 'abc', .19, 40, h=1.208)
LS, MS, DS = '#A98672', '#93634B', '#3A2016'   # too light; the match, still wet; too deep
def jaw(): mix2('ishani', dict(a=stripes_((LS, None, None)), b=stripes_((LS, MS, None)), c=stripes_((LS, MS, DS)), m=stripes_((LS, None, DS))))
def hnd(): # not on the hand
    s = S_(); topdown(1.05); H, N = (-.94, .24, .02), (.02, -.10, 1.); h = handrig('ishani', 'relax', H, N, -1, bend=(.0, .06, .06)); h.scale = (1.35,) * 3; h.location = (.34, -1.18, TOP + .10); ontop(h, [(.265 - .100 * i, -1.150 + .024 * i) for i in range(3)], ('#A98672', '#8E5E47', '#3A2016'), (.030, .070)); c = stand('hnc', 'be1_jn', 1.10, .306, (-.72, -.50, TOP), -24, 6, .7); look((.0, -3.3, 1.35), (-.10, -.98, TOP + .12), 52, (0, -1.1, TOP + .1), 3); s.background(1920); s.run(ONLY)
def row(): # a full range, from light to deep: the deep shades come out of the drawer too
    s = S_(); counter_(.95); B = [fbottle((-1.485 + .33 * i, -.98, TOP), c, 1.24) for i, c in enumerate(SH10)]; look((0, -4.7, .80), (0, -1.0, -.02), 40, (0, -1.0, .0), 3.4); s.background(1920); K = lambda q: set(sum([kids(o) for o in q], [])); s.gone = K(B[4:]); showing(s, None, a=K(B[6:]), b=K(B[8:]), c=set()); s.run(ONLY)
def say(): s = S_(); counter_(); c = stand('sy', 'be1_s0', 2.30, 1.319, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .74), (0, -1.0, .15), 42, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'sy', a='be1_s1', b='be1_s2'); s.run(ONLY)
def jaw2(): mix2('meera', dict(a=stripes_(('#EBCBB0', None, None), phis=(10, 32, 50)), b=stripes_(('#EBCBB0', '#BF8762', None), phis=(10, 32, 50)), m=stripes_(('#EBCBB0', None, None), phis=(10, 32, 50))))   # another customer: the lighter shade she asked for, and her match, next to each other
def chc(): # her choice
    s = S_(); counter_(.95); fbottle((-1.02, -1.02, TOP), '#EBCBB0', 1.9); fbottle((-.36, -1.02, TOP), '#D3A17E', 1.9); c = stand('ch', 'be1_ch', 1.34, .923, (.78, -.95, TOP), -8, -6, .7); look((0, -4.7, .74), (.02, -1.0, .14), 44, (0, -1.0, .3), 3.2); s.background(1920); s.gone = KS(c.parent); showing(s, None, a=set()); s.run(ONLY)
def prac(): paper_('be1_p0', a='be1_p1', b='be1_p2', c='be1_p3')
def prac3(): # three colleagues in daylight, three shades on every jawline
    s = S_(); day_(); LOOK['nikhilstaff']['makeup'] = stripes_(('#F0D6C0', '#CB9672', '#9A6A4A'), 1, (14, 32, 50)); LOOK['ritu']['makeup'] = stripes_(('#E0B794', '#B27B57', '#7F5236'), 1, (10, 28, 46)); LOOK['rohit']['makeup'] = stripes_(('#C79A7C', '#8F5F45', '#5E3B29'), -1, (14, 32, 50))
    P = [folk('nikhilstaff', (-1.45, .1, 0), -4), folk('ritu', (0, .2, 0), -8), folk('rohit', (1.45, .1, 0), 4)]; look((0, -10.0, 1.40), (0, 0, 1.18), 66, (0, -.3, 1.4), 2.4); s.background(1920); [s.person(p, False, ('calm', 'smile')) for p in P]; s.run(ONLY)
def msgT(): phoneshot('tara', dict(a='be1_v1'), 'be1_v0', lambda: counter_())
def tarz(): staff_('tara', ('calm', 'warm', 'smile'), z=1.42, speak=False)   # Tara, matched
{f.__name__: f for f in (news, news2, msgs, ent, tarc, ishc, shd, flash, chl, door, doorI, mirT, doorM, doorT, door2, three, und, jaw, hnd, row, say, jaw2, chc, prac, prac3, msgT, tarz)}[ID]()
