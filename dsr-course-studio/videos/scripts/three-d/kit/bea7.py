# Kit file for "Samples, Records, Problems" (Beauty: Match, Don't Push, lesson 7). python3 bea7.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "samples-records-problems"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit", "beakit"): exec(open(f"{HERE}/{q}.py").read())
C7 = '#F6E3D3'; LC = '#A65A3E'
def cream7(loc, k=1., yaw=0, parent=None, **q): return jarc(loc, 'be7_crm', k, yaw, C7, True, 'j7', parent, lc=LC, **q)
def inhand7(p, s=1): return cream7((.74 * s, -.93, .285), .62, -14 * s, p['R'])
def dh(): # the doll's house; its number lights up
    s = S_(); play_(); g, c = dhouse((-.02, -.80, TOP), 'be7_b0', .98, -5); doll_((.50, -1.56, TOP), .92, 8); look((0, -4.9, .86), (.03, -1.0, .22), 43, (0, -1.3, .2), 3.0); s.background(1920); states(s, [c], 'dhc', a='be7_b1'); s.run(ONLY)
def dhn(): # the new house gets a number too
    s = S_(); play_(); g, c = dhouse((-.02, -.80, TOP), 'be7_new', .98, -5, '#DCEAF5', '#E0A83B'); doll_((.50, -1.56, TOP), .92, 8); [crayon_((x, y, TOP), q, w) for x, y, q, w in ((-.95, -1.62, '#C2314F', 14), (-.45, -1.70, '#F2A32B', -8))]; look((0, -4.9, .86), (.03, -1.0, .22), 43, (0, -1.3, .2), 3.0); s.background(1920); states(s, [c], 'dhc', a='be7_one'); s.run(ONLY)
def pih7(speak, moods, arms, hold=None): # Pihu behind the table, next to her doll's house
    s = S_(); play_(); g, c = dhouse((-.92, -.62, TOP), 'be7_b0', .80, 7); doll_((-.05, -1.30, TOP), .78, 10); a = child((1.05, .62, .80), -12, arms=arms); hold and hold(a); look((0, -7.4, 1.00), (.02, 0, .26), 57, (.3, -.3, .3), 2.0); s.background(1920); states(s, [c], 'dhc', a='be7_b1'); s.person(a, speak, moods); s.run(ONLY)
def pihd(): pih7(False, ('smile', 'warm', 'calm'), ('down', 'down'))
def pihp(): pih7(True, ('smile', 'warm', 'ask', 'calm'), (SPK, 'down'), lambda a: holdphone(a, SPK, 'm8_t'))   # on the phone with Dev
def srch(): two_('vikram', 'dev', ('worry', 'calm', 'stern'), ('worry', 'sad', 'calm'), lambda: [cream7((x, y, TOP), .62, w) for x, y, w in ((-.52, -.92, 8), (.0, -.70, -6), (.50, -.95, -14))], ('counter', 'offer'), ('offer', 'down'), (False, False), hold=lambda a, b: (inhand7(a), inhand7(b, -1)), tgt=.92, lens=58, dx=1.40)
def two1(): two_('dev', 'kavitar', ('smile', 'worry', 'sad', 'calm', 'warm'), ('worry', 'sad', 'ask', 'calm'), None, ('counter', 'counter'), ('offer', 'down'), hold=lambda a, b: inhand7(b, -1), tgt=.92, lens=58, dx=1.40)   # she brings the cream back
def two2(): two_('dev', 'meerar', ('worry', 'sad', 'calm'), ('worry', 'sad', 'ask', 'calm'), None, ('counter', 'counter'), ('offer', 'down'), hold=lambda a, b: inhand7(b, -1), tgt=.92, lens=58, dx=1.40)   # the same cream, the same rash
def smp(): two_('dev', 'kavita', ('warm', 'smile', 'calm', 'ask'), ('warm', 'smile', 'calm'), None, ('counter', 'offer'), ('clasp', 'clasp'), hold=lambda a, b: inhand7(a), tgt=.92, lens=58, dx=1.40)   # three days before: a sample, and a question
def kavr(): close_('kavitar', ('worry', 'sad', 'ask', 'calm'))
def merr(): close_('meerar', ('worry', 'sad', 'calm'), speak=False)
def devc(): staff_('dev', ('worry', 'sad', 'calm', 'ask', 'warm', 'smile'))
def devp(): calls_('dev', ('ask', 'worry', 'warm', 'smile', 'calm'))
def bin7(): # he throws it away
    s = S_(); box('w', (30, .1, 14), (0, 1.9, 1.6), M('bw7', '#C9AE8C', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 1.9, FLOOR), (-15, 1.9, FLOOR)], [(0, 1, 2, 3)], oak('oakh', '#8A6444', '#B08660', '#9E7550'), None, False); box('skt', (30, .06, .30), (0, 1.84, FLOOR + .15), M('skt', '#EFE4D2', .6), .01); bin_((0, 0, FLOOR), 1.5); g = cream7((0, -.05, FLOOR + 3.2), 1.25, 8)
    def fall(u): z = 3.35 - 2.35 * u ** 2; g.location = (.02, -.05, FLOOR + z); g.rotation_euler = (math.radians(-26 * u), math.radians(18 * u), math.radians(8 + 20 * u))
    fall(float(os.environ.get('U', 0))); area((-2.4, -3.6, 1.6), (0, 0, FLOOR + 1.4), 1.8, 210, '#FFEBD0'); area((3.0, -3.0, 1.0), (0, 0, FLOOR + 1.2), 2.2, 80, '#DCE8FF'); world(.38, '#E9DCCB'); look((0, -7.2, FLOOR + 3.1), (0, 0, FLOOR + 1.62), 58, (0, -.4, FLOOR + 1.6), 2.6); s.background(1920); s.seq('drop', kids(g), 9, fall); s.run(ONLY)
def jrs(): # one rash, or two
    s = S_(); counter_(.95); A = [cream7((-1.40, -1.00, TOP), .98, 8)]; B = [cream7((.02, -.96, TOP), .98, 6), cream7((.64, -1.02, TOP), .98, -8)]; a = stand('n1', 'be7_n1', .72, .604, (-.71, -1.06, TOP), -10, 4, .7); b = stand('n2', 'be7_n2', .72, .604, (1.33, -1.06, TOP), -10, -6, .7); look((0, -4.9, .92), (-.02, -1.0, .02), 40, (0, -1.1, .1), 3.4); s.background(1920); K = lambda *q: set(sum([kids(o) for o in q], [])); s.gone = K(a.parent, b.parent, *B); showing(s, None, a=K(b.parent, *B), b=K(b.parent), c=set()); s.run(ONLY)
def shl(): # every jar of the batch leaves the shelf
    s = S_(); counter_(.95); box('sh7', (3.5, .62, .07), (0, -.62, TOP + .74), OAK, .02); [box('sh8', (.07, .55, .74), (q * 1.70, -.60, TOP + .37), OAK, .01) for q in (-1, 1)]; J = [cream7((-1.32 + .53 * i, -.68, TOP), .80, 6 - 2 * i) for i in range(6)] + [cream7((-1.32 + .53 * i, -.66, TOP + .775), .80, 6 - 2 * i) for i in range(6)]; look((0, -4.9, 1.02), (0, -1.0, .16), 42, (0, -1.0, .2), 3.4); s.background(1920); K = lambda q: set(sum([kids(o) for o in q], [])); showing(s, None, a=K(J[9:]), b=K(J[5:]), c=K(J[2:]), d=K(J)); s.run(ONLY)
def rep(): # the report goes to the company
    s = S_(); counter_(.95); c = stand('rp', 'be7_r0', 2.00, 1.253, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .74), (0, -1.0, .15), 44, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'rp', a='be7_r1'); s.run(ONLY)
def rec(): # Kavita ji's record
    s = S_(); topdown(1.05); c = lay(card('rc', 1.30, 1.0, picture('rc', 'be7_c0', .7), None, .004, .006), -.05, -1.02, .004, 1.2); g = empty('pn'); turn_(g, (.86, -1.30, TOP + .022), 24); p = pen(g); p.rotation_quaternion = Vector((0, 1, .02)).to_track_quat('Z', 'Y'); look((.0, -1.98, 1.28), (.02, -1.06, TOP), 43); s.background(1920); states(s, [c], 'rc', a='be7_c1', b='be7_c2'); s.run(ONLY)
def stp(): cardset(['be7_s1', 'be7_s2', 'be7_s3', 'be7_s4'], .76, .82, 'abcd', .13, 40)
def prac(): paper_('be7_p0', a='be7_p1', b='be7_p2', c='be7_p3', d='be7_p4')
BX = ((.46, -.66, .02), (-.36, -.70, .56), (-.82, .30, -.30), 'hold'); BY = ((.47, -.70, .13), (-.36, -.70, .56), (-.82, .30, -.30), 'hold')
def nbox(a, k=1., z=.02): g = empty('nbx', a['R']); g.location = (.0, -.90, z); g.scale = (k,) * 3; box('nb1', (.86, .60, .58), (0, 0, 0), M('nbx', '#C9DEEF', .85), .012, g); box('nb2', (.875, .13, .59), (0, 0, 0), M('nbr', '#E9A93A', .6), .006, g); return g   # a new box, with a ribbon
def end(): # she is well again; Dev brings Pihu a new box
    s = S_(); storefloor(-3.4); studio((0, 0, .9), 1.12); a = folk('dev', (-1.42, .25, 0), 34, arms=(BX, BX), full=True); nbox(a); b = folk('kavita', (1.78, .35, 0), -26, arms=('down', 'down'), full=True); c = child((.52, -.45, 0), -30, arms=('down', 'down')); a['look'] = .3; b['look'] = -.3; look((0, -10.4, 1.05), (.12, 0, .46), 52, (0, -.4, .8), 2.0); s.background(1920); s.person(a, False, ('warm', 'smile')); s.person(b, False, ('smile', 'warm')); s.person(c, False, ('smile', 'warm', 'ask')); s.run(ONLY)
def pihe(): # she turns the box round: where is the number?
    s = S_(); back(poster=None); studio((0, 0, .1), .85); a = child((.06, 0, 0), -8, arms=(BY, BY)); nbox(a, 1.0, .08); look((0, -8.6, .02), (.04, 0, -.36), 84, (0, -.3, 0), 1.2); s.background(1280); s.person(a, True, ('ask', 'smile', 'warm', 'calm')); s.run(ONLY)
{f.__name__: f for f in (dh, dhn, pihd, pihp, srch, two1, two2, smp, kavr, merr, devc, devp, bin7, jrs, shl, rep, rec, stp, prac, end, pihe)}[ID]()
