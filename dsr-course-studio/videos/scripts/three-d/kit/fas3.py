# Fashion: Fitting Room to Billing, "The Fitting Room Is the Sale": every shot.   python fas3.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "fitting-room-is-the-sale"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit"): exec(open(f"{HERE}/{q}.py").read())
TA, NI, SU, SO = "tara", "nikhilstaff", "sunitas", "sunitao"; GC = (1, 3, 0, 4, 2, 5, 3, 1)
def rail8(): # eight garments, then seven
    s = S_(); cabin(); curtain(-4.42, -3.3); curtain(-1.18, 1.73); curtain(2.05, 3.0); studio((0, 0, .8), .9); tube([(-2.6, 0, 2.30), (2.6, 0, 2.30)], .05, STEEL, None, res=8); [tube([(x, 0, 2.30), (x, 0, FLOOR)], .05, STEEL, None, res=8) for x in (-2.6, 2.6)]; n0 = None; G_ = []
    for i, c in enumerate(GC): e = set(col.objects); garment((-1.96 + .56 * i, 0, 2.06), c, 2.1, 52, 1.0); G_.append([o for o in col.objects if o not in e])
    look((0, -9.4, 1.2), (0, 0, 1.02), 54, (0, -.3, 1.2), 1.8); s.background(1920); s.state('s7', G_[2], lambda: setattr(s, 'gone', set(G_[2]))); s.run(ONLY)
def tarc(): close_(TA, ('calm', 'worry', 'warm', 'smile', 'ask'), place=cab_, z=1.42)
def sunw(): close_('sunitas', ('calm', 'warm', 'smile', 'ask'), place=cab_, z=1.10, lens=76)
def suno(): close_('sunitao', ('smile', 'warm', 'calm'), place=cab_, z=1.10, lens=76)
def saleT(): two_(TA, SU, ('calm', 'worry', 'warm', 'smile'), ('calm', 'warm', 'smile'), place=cabs_, al=('down', 'down'), ar=('down', 'down'), tgt=.86, dx=1.36, lens=60)
def saleB(): two_(TA, 'sunitap', ('calm', 'worry', 'warm', 'smile'), ('calm', 'warm', 'smile'), place=cabs_, tgt=.86, dx=1.36, lens=60, ar=('down', 'down'))   # before the trial
def saleN(): two_(TA, NI, ('calm', 'worry', 'warm', 'smile'), ('calm', 'warm', 'smile', 'ask'), place=fstore, ar=('down', 'down'), tgt=.90, dx=1.36, lens=60)
def room(): # after a trial; k: clear again
    s = S_(); room_(); rail = box('hkr', (2.6, .07, .30), (-.35, 1.865, 1.95), oak('oakr', '#8A6A4A', '#B08C64', '#9E7B56'), .02); [hook_((x, 1.83, 1.95), 1.05) for x in (-1.25, -.35, .55)]; n0 = set(col.objects)
    [garment((x, 1.52, 1.66), c, 1.7, yw, .86) for x, c, yw in ((-1.25, 3, 14), (-.35, 1, -10))]; g = folded((1.35, 1.00, FLOOR + 1.14), 4, 1.05, 1, 25); box('pp', (.34, .22, .03), (-.6, .6, FLOOR + .02), M('ppr', '#F4F0E4', .8), .004).rotation_euler = (0, 0, .5); foldwear((-1.35, .55, FLOOR + .06), 'sweater', '#5E7F6B', .95, 24, -82); q = [o for o in col.objects if o not in n0]
    look((0, -7.6, 1.0), (-.05, 1.0, .10), 37, (0, 1.5, .6), 2.8); s.background(1920); s.state('k', s.all(), lambda: setattr(s, 'gone', set(q))); s.run(ONLY)
def sht(): paper_('fs3_s0', o='fs3_s1')
def eve(): paper_('fs3_e0', m='fs3_e1', b='fs3_e2')
def plan(): paper_('fs3_p0', p1='fs3_p2', p2='fs3_p5')
def sz2(): # the second size waits already
    s = S_(); cabin(); curtain(-4.42, -3.3); curtain(-1.18, 1.73); curtain(2.05, 3.0); box('tb', (3.6, 1.0, .09), (0, -.6, -.30), OAK, .02); [box('tl', (.09, .09, 2.1), (x, y, -1.40), OAK, .01) for x in (-1.6, 1.6) for y in (-.95, -.25)]; studio((0, 0, .6), .8); [foldwear((x, -.60, -.25), 'sweater', '#8E3B46', 1.05, w) for x, w in ((-.92, 7), (.92, -7))]; T_ = [stand('sz' + f, 'fs2_' + f, .50, .384, (x, -.98, -.255), -8, w, .6) for f, x, w in (('m', -.92, 7), ('l', .92, -7))]; look((0, -7.0, .95), (0, -.3, .42), 56, (0, -.7, .3), 2.4); s.background(1920); s.run(ONLY)
def nob(): # her bag stays closed
    s = S_(); cabin(); curtain(-4.42, -3.3); curtain(-1.18, 1.73); curtain(2.05, 3.0); box('tb', (3.6, 1.0, .09), (0, -.6, -.30), OAK, .02); [box('tl', (.09, .09, 2.1), (x, y, -1.40), OAK, .01) for x in (-1.6, 1.6) for y in (-.95, -.25)]; studio((0, 0, .6), .8); bagh((-.72, -.62, -.25), 1.30, 10); stand('nob', 'fs3_nob', 1.20, .912, (.82, -.72, -.255), -9, -7, .6); look((0, -7.0, .95), (0, -.3, .42), 56, (0, -.7, .3), 2.4); s.background(1920); s.run(ONLY)
def bl3(): # three bills
    s = S_(); counter_(); row_(['fs3_b'] * 3, .72, 1.052, .92, names='b'); look((0, -4.7, .74), (0, -1.0, .10), 42, (0, -1.0, .2), 3.2); s.background(1920); s.run(ONLY)
{f.__name__: f for f in (rail8, tarc, sunw, suno, saleT, saleB, saleN, room, sht, eve, plan, sz2, nob, bl3)}[ID]()
