# Electronics: Explain It Simply, "Serial Numbers, Exchange and Handover": every shot.   python eis7.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "serial-exchange-handover"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit"): exec(open(f"{HERE}/{q}.py").read())
RI, RO, NI, DE, KA, ME, SN, AJ = "ritu", "rohit", "nikhilstaff", "dev", "kavita", "meera", "sneha", "arjun"; KO = lambda *q: KS(*[o.parent for o in q]); store_ = lambda: back(poster=None)
LOOK['dev'] = dict(f=0, skin=1, hair='short', haircolor='#1B1614', fit='polo', top='#1C1E24', trim='#30333C', leg='#2B3445', shoe='#15171C', badge='Dev')
def front(aim=.19, lens=41): look((0, -4.7, .74), (0, -1.0, aim), lens, (0, -1.0, .3), 3.2)
def rst(): phoneshot(DE, dict(x='r7_1'), 'r7_0', store_)
def vml(): phoneshot(ME, dict(), 'v7_0', store_)
def vmn(): phoneshot(ME, dict(), 'v7_1', lambda: (box('nw', (14, .1, 8), (0, 1.6, 1.0), M('nwm', '#4A3B52', .9)), counter()))   # at night, at home
def two7(): # the old phone and the new one
    s = S_(); counter_(); a, c = bphone((-.68, -.85, TOP), 'b7_o', 2.35, 8); MATS['pho'] = MATS.pop('phs'); b, d = bphone((.68, -.85, TOP), 'b7_n0', 2.35, -8); front(); s.background(1920); Z = lambda f, h: lambda: (swap(MATS['pho'], f), swap(MATS['phs'], h)); s.state('n', [c, d], Z('b7_o', 'b7_n1')); s.state('x', [c, d], Z('b7_x', 'b7_n1')); s.run(ONLY)
def seal(): # o: opened, and switched on
    s = S_(); counter_(); x = phonebox((-.55, -.80, TOP), 1.95, 10, 'x7_s'); b, c = bphone((.72, -.95, TOP), 'b7_h', 2.25, -8); front(); s.background(1920); s.gone = KS(b); s.state('o', s.all(), lambda: (swap(MATS['pb11'], 'x7_o'), setattr(s, 'gone', set()))); s.run(ONLY)
def dia(): phoneshot(ME, dict(i='i7_1'), 'i7_0', store_)
def im3(): # phone, box, bill   c: the bill is wrong   y: the bill is right
    s = S_(); counter_(); C_ = row_(['m7_1', 'm7_2', 'm7_3'], .98, 1.16, 1.08); front(.17, 40); s.background(1920); K = KO; s.gone = K(*C_); showing(s, None, a=K(*C_[1:]), b=K(C_[2]), c=set()); s.state('y', s.all(), lambda: (swap(MATS['c2'], 'm7_4'), setattr(s, 'gone', set()))); s.run(ONLY)
def plan(): paper_('pl7_0', p1='pl7_2', p2='pl7_5')
# ---- people
def saleX(): two_(DE, ME, ('warm', 'smile', 'calm', 'worry'), ('calm', 'warm', 'smile', 'worry'), put=lambda: [phonebox((.16, -.62, TOP), .66, -8)], tgt=.92, lens=60)
def devc(): close_(DE, ('warm', 'smile', 'calm'))   # a-demo-that-works/devc
def meen(): close_(ME, ('calm', 'ask', 'sad', 'warm'))   # ask-before-you-explain/meen
{f.__name__: f for f in (rst, vml, vmn, two7, seal, dia, im3, plan, saleX, devc, meen)}[ID]()
