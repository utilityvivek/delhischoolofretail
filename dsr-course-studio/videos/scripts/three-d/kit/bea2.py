# Kit file for "The Three-Minute Consultation" (Beauty: Match, Don't Push, lesson 2). python3 bea2.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "three-minute-consultation"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit", "beakit"): exec(open(f"{HERE}/{q}.py").read())
JH = ((.470, -.660, .060), (-.42, -.42, .78), (-.20, -.90, -.36), 'open')   # an open hand with a jar on it
def jarhand(a, file='be2_alm', c='#F4E7DA', k=.62, s=1): p = tipof(((.605, -.62, .10), (.78, -.55, .22), (.05, .35, -.93), 'open'), s); return jarc((.74 * s, -.93, .285), file, k, -14 * s, c, True, 'jhl', a['R'])
def goods2(): jarc((-.36, -.82, TOP), 'be2_alm', .56, 12, '#F4E7DA', True, 'g1'); jarc((.02, -.58, TOP), 'be2_msk', .56, 4, '#F2D3CF', True, 'g2'); fwash((.34, -.80, TOP), .62, -8); serum((.10, -1.02, TOP), .80)
def talk2(): # five hundred words, and none
    def ex(s, a, b, q): signs(s, w=sign_('sw', 'be2_500', 1.72, .568, (-1.44, .10, 2.90), 3), z=sign_('sz', 'be2_0', 1.72, .568, (1.44, .10, 3.12), -3)); g = s.layers; A_ = set().union(*[set(kids(o)) for o in bpy.data.objects if o.name.startswith('sig')]); s.state('wz', [o for o in A_ if o.type == 'MESH' and not o.name.startswith('tube')], lambda: setattr(s, 'gone', set()))
    two_('kajal', 'shruti', ('smile', 'warm', 'worry', 'sad', 'calm'), ('calm', 'warm', 'worry', 'smile'), goods2, ('counter', 'offer'), ('clasp', 'clasp'), (True, False), extra=ex, hold=lambda a, b: jarhand(a), tgt=1.34, lens=46)
def kajc(): staff_('kajal', ('smile', 'worry', 'calm', 'sad', 'warm'), z=1.42)
def kajs(): staff_('kajal', ('sad', 'worry', 'calm', 'warm', 'smile', 'ask'), z=1.42, poster=1.35)
def shrc(): close_('shruti', ('calm', 'warm', 'worry', 'smile', 'ask'), z=1.52, lens=94, speak=False)
def crm(): # the jar she is holding
    s = S_(); counter_(.95); jarc((0, -1.02, TOP), 'be2_alm', 1.75, 0); [al_((x, y, TOP + .045), k_, r) for x, y, k_, r in ((-.98, -1.12, 1.1, 24), (-.80, -1.34, .95, -40), (.88, -1.26, 1.05, 60), (1.06, -.98, 1., -12), (-1.12, -.80, .9, 80))]; look((0, -4.6, .60), (0, -1.0, -.04), 50, (0, -1.4, -.1), 3.4); s.background(1920); s.run(ONLY)
def al_(loc, k=1., yaw=0): # an almond
    o = blob(loc, (.115 * k, .070 * k, .045 * k), M('almd', '#A5642F', .75, bumps=((30, 60, 60, .7, .03),)), None, seg=30, rings=18); o.rotation_euler = (0, 0, math.radians(yaw)); [setattr(v.co, 'y', v.co.y * (1 - max(0, v.co.x / (.115 * k)) ** 2 * .75)) for v in o.data.vertices] if False else None; return o
def padh(): # her notepad on the counter; she writes
    s = S_(); topdown(); g = empty('pg', None, (.02, -.98, TOP + .012)); g.rotation_euler = (math.radians(-90), 0, math.radians(-4)); q, c = npad('be2_n0', .92, 1.10, (0, 0, -.55), 0, 0, 'npd', g); h = penhand('shruti', (.36, -1.02)); look((.0, -2.02, 1.10), (.04, -1.02, TOP), 46); s.background(1920); states(s, [c], 'npd', a='be2_n1', b='be2_n2'); s.thing('hand', h); s.run(ONLY)
def ans(): # her answers
    s = S_(); topdown(); g = empty('pg', None, (.02, -.98, TOP + .012)); g.rotation_euler = (math.radians(-90), 0, math.radians(-4)); q, c = npad('be2_a0', .92, 1.10, (0, 0, -.55), 0, 0, 'npd', g); h = penhand('shruti', (.36, -1.02)); look((.0, -2.02, 1.10), (.04, -1.02, TOP), 46); s.background(1920); states(s, [c], 'npd', a='be2_a1', b='be2_a2'); s.thing('hand', h); s.run(ONLY)
def tanpura(loc, k=1., yaw=0, tilt=0): # a tanpura, standing on its gourd
    g = empty('tnp'); turn_(g, loc, yaw, 0); g.scale = (k,) * 3; p = empty('tnq', g); p.rotation_euler = (0, math.radians(tilt), 0); W1 = oak('oakg', '#6B3A1E', '#A5642F', '#8A4E26'); blob((0, .06, .42), (.44, .36, .44), W1, p, seg=48, rings=30); o = disc(p, (0, -.215, .44), (0, -1, .02), .355, .05, M('tnf', '#C98F55', .4, .4), 56); [disc(p, (0, -.2425, .44), (0, -1, .02), r, .004, M('tnr%d' % (i % 2), ('#F0E2C4', '#5A2E17')[i % 2], .5), 56) for i, r in enumerate((.340, .322))]
    box('tn1', (.150, .13, 2.10), (0, -.06, 1.78), W1, .045, p, 5); box('tn2', (.128, .02, 2.02), (0, -.130, 1.80), M('tnf', '#C98F55', .4, .4), .008, p); [tube([(x * .034, -.262, .36), (x * .026, -.156, 2.66)], .0042, M('tns', '#E9D9B0', .25, .3, metal=.9), p, res=3) for x in (-1.5, -.5, .5, 1.5)]; box('tnb', (.17, .05, .040), (0, -.262, .36), M('tnv', '#F0E2C4', .4), .008, p); [tube([(s_ * .06, -.03, z), (s_ * .20, -.03, z)], .026, W1, p, res=5) for s_ in (-1, 1) for z in (2.36, 2.58)]; return g
def stg(): # Shruti ji on a stage, with her tanpura
    s = S_(); hall_('be2_ban', 3.9, .78, 3.16); a = folk('shruti', (-.12, 0, 0), 6, arms=(((.40, -.50, .12), (-.30, -.55, .78), (.30, -.88, -.30), 'open'), 'chest'), full=True); t = tanpura((.98, -.10, FLOOR + .02), 1.18, -8, 7); m = M('mcs', '#23262D', .4, .4); tube([(-.86, -.62, FLOOR), (-.86, -.62, .62)], .026, m, None); tube([(-.86, -.62, .60), (-.52, -.66, .98)], .020, m, None); blob((-.46, -.665, 1.03), (.080, .080, .095), M('mch', '#8C9098', .5, metal=.6), None); blob((-.86, -.62, FLOOR + .03), (.28, .28, .04), m, None); area((-2.4, -5.0, 3.2), (0, 0, 1.0), 2.0, 330, '#FFF1DC'); area((2.8, -4.6, 1.6), (.4, 0, .4), 2.4, 120, '#FFE6D0'); look((0, -10.6, 1.35), (.10, 0, .84), 47, (0, -.4, 1.4), 2.4); s.background(1920); s.person(a, False, ('calm', 'warm', 'smile')); s.run(ONLY)
def swatch(loc, k=1., file='be2_sw', name='swf', yaw=0): # a big stopwatch; its hand is the empty it returns
    g = empty('swg'); turn_(g, loc, yaw); g.scale = (k,) * 3; e = empty('swe', g); e.rotation_euler = (math.radians(90), 0, 0); S1 = M('lps', '#C9CDD3', .20, .5, metal=1.); lathe('sw1', sm([(0, -.09), (.52, -.09), (.60, -.05), (.60, .05), (.55, .085), (.505, .085)], 5) + [(.50, .06), (0, .06)], S1, e, 96); c = card(name, .992, .992, picture(name, file, .4), g, .004, .4955); c.location = (0, -.066, 0); box('sw2', (.13, .11, .16), (0, 0, .67), S1, .02, g); disc(g, (0, 0, .78), (0, 0, 1), .115, .10, M('swb', '#22242B', .4, .4), 40)
    [box('sw3', (.10, .10, .13), (q * .47, 0, .47), S1, .02, g).__setattr__('rotation_euler', (0, math.radians(45 * q), 0)) for q in (-1, 1)]; h = empty('swh', g, (0, -.075, 0)); tube([(0, 0, -.10), (0, 0, .40)], .013, M('swr', '#D8392B', .4, .3), h, res=6); disc(h, (0, 0, 0), (0, -1, 0), .040, .02, M('swr', '#D8392B', .4, .3), 32); return g, h
def tmr(): # four questions, three minutes
    s = S_(); counter_(.95); g, h = swatch((0, -1.0, .22), 1.02); box('swft', (.46, .30, .10), (0, -.98, TOP + .05), DARK, .02); look((0, -4.6, .70), (0, -1.0, .13), 50, (0, -1.1, .2), 3); s.background(1920); n = 12
    s.seq('turn', kids(g), n, lambda u: h.__setattr__('rotation_euler', (0, math.radians(180 * u), 0))); s.run(ONLY)
def crd(): cardset(('be2_q1', 'be2_q2', 'be2_q3', 'be2_q4'), .755, .815, 'abcd', .13, 40, h=.894)
def lst(): two_('kajal', 'shruti', ('calm', 'warm', 'smile', 'ask'), ('calm', 'warm', 'smile'), None, ('clasp', 'clasp'), (((.250, -.640, .04), (-.55, -.70, .12), (.10, -.20, .97), 'pen'), 'down'), (True, False), hold=lambda a, b: padin(b, 'be2_a1', True), tgt=.98, lens=56, dx=1.36)
def padin(a, file, write=False): # the notepad in her hands, turned to her: we see its back; or held up to us
    g, c = npad(file, .50, .60, (0, 0, 0), 0, 0, 'npi', a['R']); g.location = (.10, -.86, .10); g.rotation_euler = (math.radians(50 if write else -10), 0, math.radians(180 if write else 0)); return g
def rec(): # the record card; the pen waits for the permission
    s = S_(); topdown(); c = lay(card('rcd', 1.42, 1.092, picture('rcd', 'be2_r0', .7), None, .004, .006), 0, -1.02, .004, 1.5); p = empty('pnl', None, (.60, -1.52, TOP + .035)); q = pen(p); q.rotation_mode = 'XYZ'; q.rotation_euler = (math.radians(90), 0, math.radians(112)); look((.0, -2.00, 1.44), (.0, -1.04, TOP), 45); s.background(1920); states(s, [c], 'rcd', a='be2_r1', b='be2_r2', c='be2_r4'); s.run(ONLY)
def ing(): # every line of the label
    s = S_(); counter_(.95); c = stand('ig', 'be2_i0', 1.72, 1.297, (-.40, -.95, TOP), -8, 5, .6); jarc((1.02, -1.10, TOP), 'be2_aloe', .98, -10, '#E8F0E4'); look((0, -4.7, .74), (.02, -1.0, .19), 42, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'ig', a='be2_i1', b='be2_i2', c='be2_i3', d='be2_i4'); s.run(ONLY)
def give(): two_('kajal', 'shruti', ('warm', 'smile', 'calm'), ('calm', 'warm', 'smile'), None, ('counter', 'offer'), ('down', 'clasp'), (True, False), hold=lambda a, b: jarhand(a, 'be2_aloe', '#E8F0E4'), tgt=.92, lens=58, dx=1.38)
def prac(): paper_('be2_p0', a='be2_p1', b='be2_p2', c='be2_p3', d='be2_p4')
def shrt(): close_('shruti', ('smile', 'warm', 'ask', 'calm'), z=1.52, lens=94, arms=('explain', 'chest'))   # and now she can speak
def talk3(): # the same three minutes, the other way round
    def ex(s, a, b, q): signs(s, z=sign_('sz', 'be2_0', 1.72, .568, (-1.44, .10, 2.90), 3), w=sign_('sw', 'be2_500', 1.72, .568, (1.44, .10, 3.12), -3)); A_ = set().union(*[set(kids(o)) for o in bpy.data.objects if o.name.startswith('sig')]); s.state('wz', [o for o in A_ if o.type == 'MESH' and not o.name.startswith('tube')], lambda: setattr(s, 'gone', set()))
    two_('kajal', 'shruti', ('smile', 'warm', 'calm'), ('smile', 'warm', 'calm', 'ask'), lambda: jarc((-.02, -.72, TOP), 'be2_aloe', .56, 6, '#E8F0E4', True, 'g1'), ('clasp', 'clasp'), ('chest', 'explain'), (False, True), extra=ex, tgt=1.34, lens=46)
def kajp(): # her answer
    def hold(a): g, c = npad('be2_sun', .92, 1.10, (0, 0, 0), 0, 0, 'npi', a['R']); g.scale = (.80,) * 3; g.location = (.02, -.92, -.04); g.rotation_euler = (math.radians(-7), 0, math.radians(3))
    staff_('kajal', ('smile', 'warm', 'calm'), z=1.02, lens=76, arms=(PH[0], PH[1]), hold=hold, speak=False)
PH = (((.50, -.60, .16), (-.35, -.62, .62), (-.86, .18, -.30), 'hold'),) * 2
{f.__name__: f for f in (talk2, kajc, kajs, shrc, crm, padh, ans, stg, tmr, crd, lst, rec, ing, give, prac, shrt, talk3, kajp)}[ID]()
