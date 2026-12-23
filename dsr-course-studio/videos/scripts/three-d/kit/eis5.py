# Electronics: Explain It Simply, "EMI Without Surprises": every shot.   python eis5.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "emi-without-surprises"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit"): exec(open(f"{HERE}/{q}.py").read())
RI, RO, NI, DE, KA, ME, SN, AJ = "ritu", "rohit", "nikhilstaff", "dev", "kavita", "meera", "sneha", "arjun"; KO = lambda *q: KS(*[o.parent for o in q]); store_ = lambda: back(poster=None)
def front(aim=.19, lens=41): look((0, -4.7, .74), (0, -1.0, aim), lens, (0, -1.0, .3), 3.2)
def tvp(): s = S_(); counter_(); tv_((-.10, -.45, TOP), 1.0, 0); p = stand('p', 'p5_1', .98, .462, (1.02, -1.10, TOP), -10, -8, .7); front(); s.background(1920); s.gone = KO(p); showing(s, None, p=set()); s.run(ONLY)
def off(): s = S_(); counter_(); tv_((.82, -.55, TOP), .72, -10); c = stand('of', 'o5_0', 1.20, 1.421, (-.82, -.85, TOP), -6, 7, .7); front(); s.background(1920); states(s, [c], 'of', x='o5_1'); s.run(ONLY)
def stm(): phoneshot(KA, dict(x='m5_1'), 'm5_0', store_)
def f5(): cardset(['f5_1', 'f5_2', 'f5_3', 'f5_4', 'f5_5'], .60, .655, 'abcde')
def ncm(): s = S_(); counter_(); a = stand('n1', 'n5_1', 1.50, .60, (-.80, -.90, TOP), -7, 4, .7); b = stand('n2', 'n5_2', 1.50, .60, (.80, -.90, TOP), -7, -4, .7); front(.05, 43); s.background(1920); s.gone = KO(a, b); showing(s, None, a=KO(b), b=set()); s.run(ONLY)
def rbi(): s = S_(); counter_(); c = stand('r5', 'r5_0', 1.92, 1.327, (0, -.90, TOP), -6, 0, .7); front(); s.background(1920); states(s, [c], 'r5', a='r5_1', b='r5_2', c='r5_3'); s.run(ONLY)
def otp(): phoneshot(SN, dict(o='l5_1', d='l5_2'), 'l5_0', store_)
def his(): s = S_(); counter_(); tv_((-.98, -.60, TOP), .66, 12); c = stand('h5', 'h5_1', 1.48, 1.332, (.72, -.90, TOP), -6, -6, .7); front(); s.background(1920); states(s, [c], 'h5', b='h5_2', c='h5_3', d='h5_4'); s.run(ONLY)
def plan(): paper_('pl5_0', p1='pl5_2', p2='pl5_5')
def hlp(): # her place at work: a call comes in
    s = S_(); office_(); box('ct', (12, 2.2, .09), (0, -.8, TOP - .045), oak('oakq', '#B58F64', '#CDA97C', '#C19B6E'), .02); desk((0, -1.1, -.1), .8); monitor('mn', 'c5_0', 1.95, 1.17, (-.25, -.55, TOP), -5, 5); cup_ = lathe('cu', [(0, 0), (.11, 0), (.125, .24), (.112, .24), (.10, .03), (0, .03)], M('cup5', '#D9705E', .3, .5), None, 40); cup_.location = (1.12, -1.05, TOP); front(.12, 43); s.background(1920); s.run(ONLY)
# ---- people
TV5 = lambda: [tv_((0, 1.1, TOP), 1.12, 0)[0]]
def saleT(): two_(RI, KA, ('warm', 'smile', 'calm', 'worry', 'sad'), ('calm', 'ask', 'warm', 'sad'), put=TV5, tgt=.92, lens=60)
def saleV(): two_(RI, SN, ('warm', 'smile', 'calm', 'worry'), ('calm', 'warm', 'worry', 'smile'), put=TV5, ar=(((.16, .40, -.34), (-.95, .05, -.10), (0, 1, .1), 'relax'),) * 2, tgt=.92, lens=60)   # people from "One-Step Routine" (saleB), only bg is new
def ritb(): staff_(RI, ('calm', 'warm', 'worry', 'stern', 'sad'), z=1.50)   # one-step-routine/ritb, only bg
def ritv(): staff_(RI, ('warm', 'smile', 'calm'), z=1.50)   # one-step-routine/ritv, only bg
def kavc(): close_(KA, ('calm', 'ask', 'warm', 'smile', 'sad'))   # repeat-customers/kavc, only bg
def kavh(): close_(KA, ('calm', 'warm', 'smile', 'ask'), place=office_, hold=headset_, z=1.47, lens=93)   # at work, with her headset
{f.__name__: f for f in (tvp, off, stm, f5, ncm, rbi, otp, his, plan, hlp, saleT, saleV, ritb, ritv, kavc, kavh)}[ID]()
