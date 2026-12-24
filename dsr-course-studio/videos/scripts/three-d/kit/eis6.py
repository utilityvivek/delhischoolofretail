# Electronics: Explain It Simply, "Warranty and Protection Plans": every shot.   python eis6.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "warranty-and-plans"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit"): exec(open(f"{HERE}/{q}.py").read())
RI, RO, NI, DE, KA, ME, SN, AJ = "ritu", "rohit", "nikhilstaff", "dev", "kavita", "meera", "sneha", "arjun"; KO = lambda *q: KS(*[o.parent for o in q]); store_ = lambda: back(poster=None)
def front(aim=.19, lens=41): look((0, -4.7, .74), (0, -1.0, aim), lens, (0, -1.0, .3), 3.2)
src5 = open(HERE + '/swp5.py').read(); a_ = src5.index("LOOK['veer']"); exec(src5[a_:src5.index('def money(', a_)]); BUILD['veerh'] = lambda loc, yaw, **k: boy('veerh', loc, yaw, **k)
def liv(): # n: the TV works   s: the ball on the sofa   (bg): the TV after the second shot
    s = S_(); g, c = room6('tvcrk'); b1 = ball_((.30, 1.75, FLOOR + .165), .13); b2 = ball_((2.75, 1.25, FLOOR + 1.02), .13); bat_((1.42, 1.75, FLOOR + .02), 9, 1.25, -14); look((0, -7.6, .75), (.35, 2.0, -.28), 41, (0, 1.5, 0), 4.5); s.background(1920); s.gone = KS(b2); sw = lambda f: swap(MATS['tvs'], f)
    s.state('n', s.all(), lambda: (sw('tvon'), setattr(s, 'gone', KS(b1, b2)))); s.state('s', s.all(), lambda: (sw('tvon'), setattr(s, 'gone', KS(b1)))); s.run(ONLY)
def crk(): s = S_(); room6('tvcrk'); ball_((.42, 2.45, FLOOR + .86), .13); look((0.2, -4.2, 1.0), (-.10, 2.8, .72), 58, (0, 2.6, .8), 3.5); s.background(1920); s.run(ONLY)   # the TV, close
def ppr(): paper_('x6_0', x='x6_1')
def svc(): phoneshot(AJ, dict(), 's6_1', store_)
def w6(): cardset(['w6_1', 'w6_2', 'w6_3', 'w6_4'], .74, .81, 'abcd')
def tim(): s = S_(); counter_(); c = stand('t6', 't6_1', 2.75, 1.137, (0, -.85, TOP), -6, 0, .7); front(.10, 43); s.background(1920); states(s, [c], 't6', b='t6_2'); s.run(ONLY)
def nob(): cardset(['n6_1', 'n6_2'], 1.04, 1.18, 'ab')
def gul(): # what he brings
    s = S_(); room6('tvcrk'); box('ct', (12, 2.0, .09), (0, -.9, TOP - .045), oak('oakq', '#7A5A41', '#9A7556', '#8A674B'), .02); desk((0, -1.1, -.1), .8); g, l = gullak((-.42, -.90, TOP), 10, 1.45); ball_((.62, -1.05, TOP + .14), .14); front(.08, 46); s.background(1920); s.run(ONLY)
def plan(): paper_('pl6_0', p1='pl6_2', p2='pl6_4')
def park(): # outside
    s = S_(); sky('#BFE0F0', .95); ground(); [tree(x, y, FLOOR, k, i) for i, (x, y, k) in enumerate(((-5.2, 7.5, 1.3), (-1.6, 11, 1.2), (3.2, 9.0, 1.35), (6.6, 7.0, 1.1)))]; [bush(x, 6.2, .8, i) for i, x in enumerate((-7.4, -3.2, 1.0, 5.0, 8.0))]; W_ = oak('oakw', '#D9B98A', '#EBD2A6', '#E2C596'); mesh('pit', [(-.9, -9, FLOOR + .012), (1.7, -9, FLOOR + .012), (1.15, 5, FLOOR + .012), (-.45, 5, FLOOR + .012)], [(0, 1, 2, 3)], M('pit', '#D2B283', .95), None, False)
    [lathe('stm', [(0, 0), (.045, 0), (.045, 1.62), (0, 1.65)], W_, None, 20).__setattr__('location', (.05 + .20 * i, 1.6, FLOOR)) for i in range(3)]; [tube([(.03 + .21 * i, 1.6, FLOOR + 1.66), (.22 + .21 * i, 1.6, FLOOR + 1.66)], .022, W_, None, res=8) for i in range(2)]; bat_((1.02, 1.50, FLOOR), -14, 1.35, -6); ball_((-.70, .1, FLOOR + .14), .13); sunlight((0, 1, -1), 1.25); world(.55, '#DDEBF4'); look((0, -6.4, -.85), (.15, 1.5, -1.12), 50, (0, 1.4, -1.2), 4.5); s.background(1920); s.run(ONLY)
# ---- people
def saleA(): two_(RO, AJ, ('calm', 'warm', 'smile', 'ask'), ('calm', 'warm', 'worry', 'smile'), put=lambda: [tv_((0, 1.1, TOP), 1.12, 0)[0]])   # people from "Soft Closing", only bg
def saleM(): two_(RO, ME, ('warm', 'smile', 'calm'), ('calm', 'warm', 'smile'), put=lambda: [tv_((0, 1.1, TOP), 1.12, 0)[0]])   # people from "Upselling Without Pushing", only bg
def arjc(): close_(AJ, ('calm', 'worry', 'warm'))   # soft-closing/arjc, only bg
def rohe(): staff_(RO, ('warm', 'calm', 'smile', 'worry'))   # the-right-accessory/rohe
def rohs(): staff_(RO, ('calm', 'worry', 'sad', 'warm'))   # repeat-customers/rohs, only bg
def veeh(): # its-too-expensive/veeh in the new home, only bg
    s = S_(); room6('tvcrk'); studio((0, 0, .35), 1.1); a = boy('veerh', (-.42, 0, 0), 10); look((0, -8.6, .48), (.06, 0, -.02), 82, (-.3, -.35, .2), 1.6); s.background(1280); s.person(a, True, ('warm', 'calm', 'smile')); s.run(ONLY)
def veen(): # the same Veer, his TV works again, only bg
    s = S_(); room6('tvon'); studio((0, 0, .35), 1.1); a = boy('veerh', (-.42, 0, 0), 10); look((0, -8.6, .48), (.06, 0, -.02), 82, (-.3, -.35, .2), 1.6); s.background(1280); s.person(a, True, ('warm', 'calm', 'smile')); s.run(ONLY)
HOME = lambda f='tvcrk': (room6(f), area((-2.6, -4.2, 3.2), (0, 0, 1.2), 2.6, 60, '#FFF0DC'))
def arjh(): close_(AJ, ('calm', 'worry', 'warm'), place=HOME)   # arjc at home, only bg
def rohh(): s = S_(); HOME('tvon'); studio((0, 0, 1.4)); a = person(RO, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.44), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'worry', 'sad', 'warm')); s.run(ONLY)   # rohs at home, only bg
def rohb(): s = S_(); HOME('tvcrk'); studio((0, 0, 1.4)); a = person(RO, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.44), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'worry', 'sad', 'warm')); s.run(ONLY)   # rohs at home, before the repair, only bg
def homR(): two_(RO, 'veerh', ('calm', 'sad', 'warm', 'smile'), ('sad', 'calm', 'warm', 'smile'), place=lambda: (room6('tvon'), area((-2.6, -4.4, 3.0), (0, 0, .5), 2.6, 215, '#FFF0DC'), area((3.6, -3.8, 1.4), (0, 0, .4), 2.8, 70, '#DCE8FF')), al=('down', 'down'), ar=('down', 'down'), dx=.98, tgt=.50, lens=54, zr=0.)
def homB(): two_(RO, 'veerh', ('calm', 'sad', 'warm', 'smile'), ('sad', 'calm', 'warm', 'smile'), place=lambda: (room6('tvcrk'), area((-2.6, -4.4, 3.0), (0, 0, .5), 2.6, 215, '#FFF0DC'), area((3.6, -3.8, 1.4), (0, 0, .4), 2.8, 70, '#DCE8FF')), al=('down', 'down'), ar=('down', 'down'), dx=.98, tgt=.50, lens=54, zr=0.)   # before the repair, only bg
{f.__name__: f for f in (liv, crk, ppr, svc, w6, tim, nob, gul, plan, park, saleA, saleM, arjc, rohe, rohs, veeh, veen, arjh, rohh, rohb, homR, homB)}[ID]()
