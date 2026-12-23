# Selling Without Pressure, "Turning Shoppers into Repeat Customers": every shot.   python swp9.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'repeat-customers'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera', 'swpkit'): exec(open(f'{HERE}/{q}.py').read())
GOODS = 'grocery'
LOOK['dev'] = dict(f=0, skin=1, hair='short', haircolor='#1B1614', fit='polo', top='#1C1E24', trim='#30333C', leg='#2B3445', shoe='#15171C', badge='Dev')   # Dev, his first day as a salesman
LOOK['devo'] = {**LOOK['dev'], 'badge': None, 'top': '#D9722B', 'trim': '#B85B1E', 'leg': '#3A3D45'}   # until yesterday: the trolley helper in the parking
LOOK['monu'] = dict(f=0, skin=2, hair='side', haircolor='#241C18', stache=1, fit='polo', top='#D9722B', trim='#B85B1E', leg='#3A3D45', shoe='#15171C')   # Monu, the new helper
BUILD.update(devo=lambda *q, **k: plate_(person('devo', *q, **k), 'bdv'), monu=lambda *q, **k: plate_(person('monu', *q, **k), 'bmo'))
KA, RH = 'kavita', 'rohit'
# ---- things
def cookies(loc, k=1., yaw=0, tilt=0, fam=False): # a blue packet of cookies: .50 wide, .66 high; the family pack is larger
    g = empty('ckp'); turn_(g, loc, yaw, tilt); w, h, d = (.72, .95, .26) if fam else (.50, .66, .17); g.scale = (k,) * 3; B = M('ckb', '#2E5FA8', .32, .4); box('cp1', (w, d, h * .90), (0, 0, h * .5), B, d * .42, g, 6); [box('cp2', (w, .018, h * .07), (0, 0, z), M('ckb2', '#1F4683', .35, .4), .004, g) for z in (h * .025, h * .975)]; f = 'ckg' if fam else 'ckf'; c = card('cp3', w * .90, h * .86, picture(f, f, .35, .3), g, .010, .004); c.location = (0, -d / 2 - .003, h * .5); return g
def basket9(): g = empty('bk9'); [setattr(ggoods((x, y, TOP), n, k, w), 'parent', g) for x, y, n, k, w in ((-.10, -.10, 0, .92, 30), (.24, -.42, 6, .78, 40), (-.16, -.72, 1, .80, 30), (.10, -1.06, 5, .74, 46))]; return g
def packs9(): g = empty('pk9'); [setattr(cookies((x, y, TOP), 1.0, w), 'parent', g) for x, y, w in ((-.02, -.42, 26), (.10, -.90, 18))]; return g
# ---- the car park in front of the store
def park(row=True, cart=None, sg=3.30):
    sky('#CFE6F2', .95, 26); y = 6.4; mesh('gr', [(-30, -14, FLOOR), (30, -14, FLOOR), (30, 26, FLOOR), (-30, 26, FLOOR)], [(0, 1, 2, 3)], M('asp', '#8C9096', .95, bumps=((40, 40, 40, .25, .01),)), None, False); [box('pln', (.13, 7, .006), (x, .8, FLOOR + .004), M('pln', '#F4F2EA', .8), 0) for x in (-6.6, -3.1, 4.0, 7.5)]; box('kerb', (40, 1.6, .16), (0, y - 1.0, FLOOR + .08), M('kerb', '#D8D2C4', .9), .03)
    box('fw', (26, .4, 9), (0, y + .2, 2.0), M('fwl', '#E3D3BC', .9), .02); box('fsg', (6.6, .24, 1.12), (.4, y - .16, sg), INK, .04); c = card('fsc', 6.3, 1.05, picture('sgp', 'sgp', .5), None, .004, .006); c.location = (.4, y - .30, sg)
    gl = M('fgl', '#F2DDB2', .4); glow(gl, .75); fr = M('ffr', '#3A404B', .4, .4); box('fg', (9.4, .1, 4.6), (.4, y - .02, .02), gl, 0); [box('ffr', (.14, .2, 4.7), (x, y - .10, .02), fr, .01) for x in (-4.3, -2.0, .4, 2.8, 5.1)]; box('ffr', (9.5, .2, .14), (.4, y - .10, 2.36), fr, .01); box('awn', (10.2, 1.5, .14), (.4, y - .8, 2.62), M('awn', '#2F5B41', .8), .03)
    [box('fsh', (8.6, .1, .07), (.4, y - .10, z), OAK, .01) for z in (-1.3, .1)]; [ggoods((-3.5 + 1.12 * i, y - .30, z + .04), i * 3 + j, 1.25) for j, z in enumerate((-1.3, .1)) for i in range(8)]; tree(-7.4, 8.0, 2.3, 1.7, 1); tree(9.4, 9.0, 2.6, 2.0, 3); [bush(x, 5.3, .8, i) for i, x in enumerate((-7.4, -5.9, 6.9, 8.4))]
    row and [trolley((3.3 + .52 * i, 3.4 + .10 * i, FLOOR), 192, .92) for i in range(5)]; cart and trolley(*cart); sunlight((0, 0, 1.1), .95); area((0, -2, 5.5), (0, y, 1.5), 6, 420, '#FFF1DA'); world(.50, '#E6EEF2')
# ---- people
def saleK(): # Rohit and Kavita: every Sunday; on Friday the cookies are on the counter
    def ck(s, a, b, q): s.gone = K_(q[1]); s.state('ck', still_(s, a, b), lambda: setattr(s, 'gone', K_(q[0])))
    two_(RH, KA, ('calm', 'warm', 'worry', 'smile'), ('calm', 'warm', 'ask', 'smile'), put=lambda: (basket9(), packs9()), extra=ck)
FLOORP = lambda: (storefloor(-3.5), studio((0, 0, 1.2), 1.1), world(.36))
def saleD(): two_('dev', KA, ('warm', 'smile', 'calm'), ('calm', 'ask', 'warm', 'smile'), place=FLOORP, tgt=.95, dx=1.22, lens=66)
def devc(): close_('dev', ('warm', 'smile', 'calm'), z=1.44)
def kavc(): close_(KA, ('calm', 'ask', 'warm', 'smile', 'sad'))
def rohs(): staff_(RH, ('calm', 'worry', 'sad', 'warm'))   # Rohit, ashamed
def rohc(): staff_(RH, ('warm', 'calm', 'smile', 'worry'))   # his face comes from soft-closing/rohc
CART = ((-.05, .95, FLOOR), 66, 1.0, (3, 0, 6, 1, 4))
def parkD(): two_(KA, 'devo', ('warm', 'smile', 'calm'), ('calm', 'smile', 'warm'), place=lambda: (park(False, CART, 5.6), studio((0, 0, 1.2), .7)), speak=(True, False), al=('clasp', 'clasp'), ar=('down', 'down'), tgt=.92, dx=1.30, lens=62)
def parkM(): two_(KA, 'monu', ('warm', 'smile', 'calm'), ('calm', 'ask', 'smile'), place=lambda: (park(False, CART, 5.6), studio((0, 0, 1.2), .7)), speak=(True, True), al=('clasp', 'clasp'), ar=('down', 'down'), tgt=.92, dx=1.30, lens=62)   # Kavita and the background come from parkD
def parkP(): # "Mumma, cookies mil gayin?"
    s = S_(); park(True, ((-1.35, 1.5, FLOOR), 12, .96, (3, 0, 6, 1, 4))); studio((0, 0, .6), .8); a = person(KA, (-.95, .2, 0), 30, arms=('clasp', 'clasp'), full=True); b = child((.98, .0, .0), -34); a['look'] = .3; b['look'] = -.35; a['down'] = .5; look((0, -10.6, .75), (.0, 0, .10), 50, (0, -.2, .2), 1.6); s.background(1920); s.person(a, False, ('warm', 'calm', 'sad')); s.person(b, True, ('ask', 'calm', 'sad')); s.run(ONLY)
def trow(): # Dev in the car park, with his row of trolleys
    s = S_(); park(False); [trolley((1.75 + .56 * i, .75 + .05 * i, FLOOR), 6, 1.0) for i in range(5)]; studio((0, 0, 1.0), .75); H = lambda y: ((.18, -.72, .10), (-.10, -.95, .08), (0, -.05, 1), 'relax'); a = plate_(person('devo', (-.62, .55, -.02), 40, arms=('down', 'down'), full=True), 'bdv'); a['look'] = .15; look((0, -10.8, 1.1), (.55, 0, .70), 47, (0, -.2, .8), 1.8); s.background(1920); s.person(a, False, ('warm', 'calm', 'smile')); s.run(ONLY)
# ---- things to see
def shlf(): # the empty place on the shelf, with its tag
    s = S_(); y = .2; box('w', (30, .2, 16), (0, y + .9, 1.5), WALL, 0); [box('ws', (9, .95, .09), (0, y + .30, z), OAK, .01) for z in (-.62, .78)]; [ggoods((x, y + .18, -.575), n, 1.45, 0) for x, n in ((-2.62, 0), (-1.58, 5), (1.62, 7), (2.66, 1))]; [ggoods((x, y + .18, .825), n, 1.45, 0) for x, n in ((-2.62, 6), (-1.6, 1), (-.55, 3), (.5, 4), (1.55, 0), (2.6, 2))]; box('tgb', (1.02, .03, .21), (0, y - .20, -.62), WHITE, .01); c = card('tgc', .98, .218 * .9, picture('tgc', 'tgc', .5), None, .004, .004); c.location = (0, y - .222, -.62)
    P = [cookies((x, y + .08 + dy, -.575), 1.32, w) for x, dy, w in ((-.62, .10, 4), (0, .02, -3), (.62, .10, 2))]; area((-2.4, -3.4, 3.2), (0, 0, 0), 2, 170, '#FFEBCF'); area((2.8, -3.2, 1.4), (0, 0, 0), 2, 60, '#E6EEFF'); world(.34); look((.0, -5.6, .42), (0, 0, .02), 58, (0, 0, 0), 2.6); s.background(1920); s.gone = K_(*P); showing(s, None, full=set()); s.run(ONLY)
def cook(): # what Rohit has put aside for her
    s = S_(); counter_(); cookies((-.52, -1.02, TOP), 1.55, 8); c = stand('slpk', 'slpk', .98, .567, (.50, -1.22, TOP), -12, -6); f = cookies((1.10, -.52, TOP), 1.16, -8, 0, True); look((0, -4.7, .62), (.10, -1.0, .06), 44, (0, -1.0, .1), 3.2); s.background(1920); s.gone = K_(f); showing(s, None, fam=set()); s.run(ONLY)
def nst9(): # a new store, right below her home
    s = S_(); sky('#CFE6F2', .95, 26); y = 5.4; ground('#A7A39A'); box('nb', (13, 2, 16), (0, y + 1, 5.2), M('nbw', '#E2C3A4', .9), .04); [(box('nw', (1.25, .10, 1.15), (x, y - .02, 4.35), M('nwg', '#5F7E92', .25, .6), .02), box('nwf', (1.5, .16, .10), (x, y - .06, 3.70), WHITE, .01), box('nbk', (1.7, .7, .10), (x, y - .30, 3.42), M('nbk', '#C99E7A', .9), .02)) for x in (-4.4, -1.5, 1.5, 4.4)]
    box('nsb', (6.2, .3, 1.12), (0, y - .20, 2.35), M('nsb', '#8C3B4A', .5), .03); c = card('nsc', 5.9, 1.04, picture('nst', 'nst', .5), None, .004, .006); c.location = (0, y - .36, 2.35); gl = M('ngl', '#F7E4BE', .4); glow(gl, .8); box('ng', (6.0, .1, 3.6), (0, y - .05, -.45), gl, 0); fr = M('nfr', '#5A2A34', .5); [box('nfr', (.13, .2, 3.7), (x, y - .10, -.45), fr, .01) for x in (-3.0, -1.0, 1.0, 3.0)]; [box('nsh', (1.8, .1, .06), (x, y - .10, z), OAK, .01) for x in (-2.0, 2.0) for z in (-1.35, -.1)]; [ggoods((x + dx, y - .28, z + .03), i + j * 2, 1.05) for i, x in enumerate((-2.0, 2.0)) for dx in (-.55, 0, .55) for j, z in enumerate((-1.35, -.1))]
    stand('nop', 'nop', 1.55, .857, (0, 4.5, FLOOR + .62), -8, 0); box('nol', (1.3, .08, .66), (0, 4.62, FLOOR + .33), fr, .02); cs = ('#D9452F', '#E8C23C', '#3E7C8C', '#F4EFE4', '#C9707E'); [(blob((sx * (3.35 + .30 * math.sin(i * 1.7)), y - .55, -1.6 + .52 * i), (.27, .27, .31), M('blo%d' % (i % 5), cs[i % 5], .25, .5), None, seg=24, rings=14)) for sx in (-1, 1) for i in range(9)]; [bush(x, 4.0, .75, i) for i, x in enumerate((-6.6, 5.2, 6.6))]; sunlight((0, 2, 1.2), 1.7); area((0, -1, 6), (0, y, 1), 6, 620, '#FFF1DA'); world(.52, '#E6EEF2'); look((0, -9.5, .9), (0, 4.5, .95), 47, (0, 3, 1), 9.); s.background(1920); s.run(ONLY)
def bdg9(): # his badge: she has read it on the first day
    s = S_(); back(poster=None); studio((0, 0, .6), 1.0); person(RH, (.0, 0, 0), 0); area((-1.4, -3.0, 1.0), (0, -.4, 0), 1., 26, '#FFF1DA'); look((.0, -4.6, .02), (.0, -.3, -.12), 100, (0, -.45, .0), 1.6); s.background(1920); s.run(ONLY)
def note9(): s = S_(); topdown(); c = lay(card('nt', 1.30, 1.0, picture('nt', 'nt9_0', .7), None, .004, .02), 0, -1.02, .004, -1.4); look((.0, -1.94, 1.36), (.0, -1.05, TOP), 46); s.background(1920); states(s, [c], 'nt', n1='nt9_1', n2='nt9_2', n3='nt9_3'); s.run(ONLY)
def stok(): s = S_(); counter_(); c = stand('st9', 'st9_0', 1.52, 1.17, (0, -1.0, TOP), -9, 0, .7); look((0, -4.7, .66), (0, -1.0, .10), 43, (0, -1.0, .1), 3.2); s.background(1920); states(s, [c], 'st9', d='st9_1', ok='st9_2'); s.run(ONLY)
def plan(): s = S_(); topdown(); c = lay(card('pl', 1.30, .92, picture('pl', 'pl9_0', .7), None, .004, .006), 0, -1.02, .004, 1.2); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 45); s.background(1920); states(s, [c], 'pl', p1='pl9_1', p2='pl9_2', p3='pl9_3'); s.run(ONLY)
{f.__name__: f for f in (saleK, saleD, devc, kavc, rohs, rohc, parkD, parkM, parkP, trow, shlf, cook, nst9, bdg9, note9, stok, plan)}[ID]()
