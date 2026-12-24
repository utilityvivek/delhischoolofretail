# Electronics: Explain It Simply, "When It Stops Working": every shot.   python eis8.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "when-it-stops-working"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit"): exec(open(f"{HERE}/{q}.py").read())
RI, RO, NI, DE, KA, ME, SN, AJ = "ritu", "rohit", "nikhilstaff", "dev", "kavita", "meera", "sneha", "arjun"; KO = lambda *q: KS(*[o.parent for o in q]); store_ = lambda: back(poster=None)
LOOK['dev'] = dict(f=0, skin=1, hair='short', haircolor='#1B1614', fit='polo', top='#1C1E24', trim='#30333C', leg='#2B3445', shoe='#15171C', badge='Dev')
def front(aim=.19, lens=41): look((0, -4.7, .74), (0, -1.0, aim), lens, (0, -1.0, .3), 3.2)
src3 = open(HERE + '/swp3.py').read(); i = src3.index('def home()'); exec(src3[i:src3.index('def lowtable(', i)])   # Kavita's sitting room
def tel(): # the phone of the store   r: it rings   c: the card beside it
    s = S_(); counter_(); a = dockphone((-.95, -.90, TOP), 1.45, 10); b = dockphone((-.95, -.90, TOP), 1.45, 10, True); c = stand('k8', 'k8_1', 1.95, .845, (.52, -.90, TOP), -8, -5, .7); front(.08, 43); s.background(1920); s.gone = KS(b) | KO(c); showing(s, None, r=KS(a) | KO(c), c=KS(b), d=KS(a)); s.run(ONLY)
def log8(): s = S_(); counter_(); c = stand('c8', 'c8_0', 1.98, 1.401, (.18, -.85, TOP), -6, -3, .7); dockphone((-1.25, -.95, TOP), .95, 12); front(); s.background(1920); states(s, [c], 'c8', a='c8_1', b='c8_2', c='c8_3', d='c8_4'); s.run(ONLY)
def tvd(): # her new TV   n: it works again
    s = S_(); home(); g, c = tv_((-.64, 3.28, 1.05), 1.07, 0, 'tvoff', 'tvs', False); box('cn1', (2.9, .55, .46), (-.42, 3.02, FLOOR + .46), oak('oakc', '#7A5A41', '#9A7556', '#8A674B'), .03); look((0, -7.6, .75), (.25, 2.0, -.10), 43, (0, 1.5, 0), 4.5); s.background(1920); s.state('n', s.all(), lambda: swap(MATS['tvs'], 'tvon')); s.run(ONLY)
def tvn(): # the same room at noon: the TV works again
    s = S_(); home(); hw = MATS['hwi']; b = hw.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = lin('#BFE3F5'); b['Emission Color'].default_value = lin('#CDEBFA'); b['Emission Strength'].default_value = .9; MATS['fairy'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0; tv_((-.64, 3.28, 1.05), 1.07, 0, 'tvon', 'tvs', False); box('cn1', (2.9, .55, .46), (-.42, 3.02, FLOOR + .46), oak('oakc', '#7A5A41', '#9A7556', '#8A674B'), .03); area((-3.4, .6, 2.6), (.6, 2.6, -.4), 2.2, 170, '#F3F7FF'); world(.62, '#EAF1F6'); look((0, -7.6, .75), (.25, 2.0, -.10), 43, (0, 1.5, 0), 4.5); s.background(1920); s.run(ONLY)
def tvb(): # the back of the TV: the number is on the side of the wall
    s = S_(); box('hw', (16, .1, 10), (0, 2.2, 1.2), M('hw', '#8E775F', .9)); g = empty('tb'); box('t1', (3.3, .10, 1.92), (0, 0, .35), M('tb1', '#1B1E24', .45, .3), .04, g); box('t2', (2.2, .16, 1.0), (0, -.10, .22), M('tb2', '#262A32', .5), .05, g); [box('t3', (.62, .012, .016), (-.72, -.185, .02 + .055 * i), M('tb3', '#0B0C0F', .8), .004, g) for i in range(9)]; [box('br', (.09, .07, 1.35), (.06 + sx * .33, -.22, .28), STEEL, .015, g) for sx in (-1, 1)]; box('br2', (.95, .06, .10), (.06, -.27, .55), STEEL, .015, g); l = card('sn', .92, .43, picture('sn', 's8_1', .7), g, .004, .01); l.location = (.95, -.20, .10); g.rotation_euler = (0, 0, math.radians(-6))
    area((-2.2, -3.0, 2.2), (0, 0, .3), 1.4, 95, '#FFE7C8'); area((2.6, -2.6, 1.0), (.6, 0, .2), 1.4, 45, '#DDE8FF'); world(.28, '#E6D3C0'); look((.25, -4.7, .55), (.22, 0, .30), 50, (0, 0, .3), 3.); s.background(1920); s.run(ONLY)
def mon8(): s = S_(); counter_(); m = monitor('mn', 'b8_0', 2.0, 1.231, (0, -.70, TOP), -5, 0); front(.17, 42); s.background(1920); states(s, [m], 'mn', h='b8_1', b='b8_2'); s.run(ONLY)
def w8(): cardset(['w8_1', 'w8_2', 'w8_3', 'w8_4'], .74, .81, 'abcd')
def clk(): s = S_(); back(poster=None); box('cw', (14, .1, 8), (0, .9, 1.0), M('cwm', '#C8B79E', .9)); counter(); desk((0, -1.1, -.1), .7); wclock((.55, .82, .55), 1.12); dockphone((-.85, -.75, TOP), 1.45, 10); front(.18, 43); s.background(1920); s.run(ONLY)
def plan(): paper_('pl8_0', p1='pl8_2', p2='pl8_4')
# ---- people
def ritb(): staff_(RI, ('calm', 'warm', 'worry', 'stern', 'sad'), z=1.50)   # emi-without-surprises/ritb
def ritv(): staff_(RI, ('warm', 'smile', 'calm'), z=1.50)   # emi-without-surprises/ritv
def rohp(): calls_(RO, ('warm', 'calm', 'smile'))
def devp(): calls_(DE, ('warm', 'calm', 'smile'))
def ritp(): calls_(RI, ('calm', 'warm', 'smile', 'ask'), z=1.50)
def homep(): s = S_(); home(); studio((0, 0, .1), .75); a = child((.06, 0, 0), -8, arms=('down', 'down')); look((0, -8.6, .02), (.04, 0, -.14), 112, (0, -.3, 0), 1.2); s.background(1280); s.person(a, False, ('calm', 'warm', 'smile')); s.run(ONLY)   # Pihu, close, with the natural neck
def kavp(): close_(KA, ('sad', 'calm', 'warm', 'smile', 'ask'), place=home, arms=(EAR, 'down'), hold=lambda a: holdphone(a, EAR, 'm8_t'), z=1.40)
{f.__name__: f for f in (tel, log8, tvd, tvb, mon8, w8, clk, plan, ritb, ritv, rohp, devp, ritp, kavp, homep, tvn)}[ID]()
