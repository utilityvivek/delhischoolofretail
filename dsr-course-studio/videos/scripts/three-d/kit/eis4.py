# Electronics: Explain It Simply, "Read the Labels": every shot.   python eis4.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'read-the-labels'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera', 'swpkit', 'eiskit'): exec(open(f'{HERE}/{q}.py').read())
NI, MO = 'nikhilstaff', 'mohan'
def ibox(x, y, z, k=1.): g = empty('ibx'); g.location = (x, y, z); g.scale = (k,) * 3; box('ib', (.40, .30, .30), (0, 0, .15), M('ibx', '#F4F1EA', .5, .2), .010, g); c = card('ibc', .39, .2925, picture('ibc', 'b4_1', .45, .2), g, .002, .008); c.location = (0, -.152, .15); return g
def irn(): # its label, line by line
    s = S_(); counter_(); iron_((-.82, -.85, TOP + .01), 1.05, 18, cord=[(-1.42, -.62, TOP + .30), (-1.62, -.50, TOP + .10), (-1.70, -.30, TOP + .03), (-1.3, -.05, TOP + .02), (-.9, .10, TOP + .02)]); c = stand('l4', 'l4_0', 1.18, 1.062, (.66, -.95, TOP), -8, -6, .7); look((0, -4.7, .78), (.0, -1.0, .22), 41, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'l4', a='l4_1', b='l4_2', y='l4_3'); s.run(ONLY)
def idc(): # everybody has an ID card.   q: also an iron   y: now it is complete
    s = S_(); counter_(); a = stand('i1', 'i4_m', .86, 1.13, (-.62, -.95, TOP), -8, 5, .6); b = stand('i2', 'i4_q', .86, 1.13, (.62, -.95, TOP), -8, -5, .6); look((0, -4.7, .78), (.0, -1.0, .27), 41, (0, -1.0, .3), 3.2); s.background(1920); s.gone = K_(b.parent); showing(s, None, q=set()); s.state('y', s.all(), lambda: (setattr(s, 'gone', set()), swap(MATS['i2'], 'i4_y'))); s.run(ONLY)
def shf(): # twenty irons came, nineteen are here.   e: the shelf is empty
    s = S_(); behind(poster=None, shelves=False); world(.36); area((-3.0, -4.6, 3.0), (0, 0, .4), 2.2, 240, '#FFEBD0'); area((3.4, -4.2, 2.4), (0, 0, .4), 2.4, 110, '#E3ECFF'); area((0, -.6, 5.0), (0, 3.0, 1.0), 4, 220, '#FFEFD8', 2.); [box('sh', (4.6, .70, .07), (0, .2, z), OAK, .012) for z in (-1.02, -.02, .98)]; [box('shs', (.08, .70, 3.6), (x, .2, .1), INK, .01) for x in (-2.34, 2.34)]
    B = [ibox(-1.86 + .62 * (i % 7), .10, (.02, -.98 + 0, 1.02)[(0, 2, 1)[i // 7] if False else i // 7] if i // 7 != 1 else -.98, 1.42) for i in range(21) if i != 9 and i != 20]; look((0, -7.4, .70), (0, 0, .16), 56, (0, 0, .3), 2.8); s.background(1920); showing(s, None, e=K_(*B)); s.run(ONLY)
def cnt(): # aaye 20, shelf par 19
    s = S_(); counter_(); [ibox(-1.02 + .50 * (i % 2) - .02 * (i // 2), -.80, TOP + .33 * (i // 2), 1.1) for i in range(4)]; c = stand('n4', 'n4_0', 1.24, .964, (.62, -.95, TOP), -8, -6, .7); look((0, -4.7, .78), (.0, -1.0, .20), 41, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'n4', a='n4_1'); s.run(ONLY)
def rfd(): # the same day
    s = S_(); counter_(); g = empty('ctn'); C = M('ctn', '#C29A68', .85); g.location = (-.80, -.70, TOP); box('cn', (1.10, .70, .66), (0, 0, .33), C, .012, g); box('cnt', (.16, .702, .662), (0, 0, .331), M('cnt', '#E3CFA6', .5, .2), .004, g); c = stand('r4', 'r4_0', 1.34, .834, (.62, -.95, TOP), -8, -6, .7); look((0, -4.7, .78), (.0, -1.0, .18), 41, (0, -1.0, .3), 3.2); s.background(1920); s.run(ONLY)
def f5(): cardset(['f4_1', 'f4_2', 'f4_3', 'f4_4', 'f4_5'], .60, .645, 'abcde', .13)
def st4(): s = S_(); counter_(); c = stand('s4', 's4_1', 1.40, 1.12, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .78), (.0, -1.0, .27), 41, (0, -1.0, .3), 3.2); s.background(1920); s.run(ONLY)
def wrn(): s = S_(); counter_(); c = stand('w4', 'w4_1', 1.95, .72, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .78), (.0, -1.0, .20), 41, (0, -1.0, .3), 3.2); s.background(1920); s.run(ONLY)
def crease(f): # not pressed today
    x = bpy.data.textures.new('crs', 'CLOUDS'); x.noise_scale = .26; x.noise_depth = 3
    for o in kids(f):
        if o.type == 'MESH': m = o.modifiers.new('sb', 'SUBSURF'); m.subdivision_type = 'SIMPLE'; m.levels = m.render_levels = 6 if o.name.startswith('fw1') else 4; d = o.modifiers.new('cr', 'DISPLACE'); d.texture = x; d.texture_coords = 'GLOBAL'; d.direction = 'Y'; d.strength = .14; d.mid_level = .5
def uni(creased=False): # his uniform and the iron
    s = S_(); counter_(); iron_((.86, -.80, TOP + .01), .92, 20, cord=None); f = foldwear((-.55, -.85, TOP), 'shirt', '#5B7BA8', .98, 6, -24); creased and crease(f); look((0, -4.7, .78), (.0, -1.0, .16), 41, (0, -1.0, .3), 3.2); s.background(1920); s.run(ONLY)
def uniw(): uni(True)
def plan(): paper_('pl4_0', p1='pl4_1', p2='pl4_2', p3='pl4_3')
# ---- people
def gsign(ev=False, y=2.6, k=1.): # name board, plants and light of the mall gate (from swp2)
    box('gbr', (1.36, .08, .42), (0, y - .20, 2.26), INK, .02); c = card('gbc', 1.30, .3345, picture('gatebd', 'gatebd', .4)); c.location = (0, y - .25, 2.26)
    for x in (-3.15, 3.15): lathe('pot', [(.30, 0), (.40, .8), (.36, .8), (.30, .7)], INK, None, 40).location = (x, y - .75, FLOOR); [blob((x + .22 * math.cos(i * 2.4), y - .75 + .18 * math.sin(i * 2.4), FLOOR + 1.0 + .15 * i), (.27, .25, .30), M('leaf', '#5E7F6B', .7, bumps=((14, 14, 14, .8, .06),)), None, seg=24, rings=16) for i in range(10)]
    area((0, y + 2.2, 4.6), (0, y + 4, 1), 3, 420, '#FFE3B0', 2); area((-3, -3.5, 5.6), (0, y, .8), 4, 260 * k, '#FFE7C8' if not ev else '#FFB987', 2.5); world(.36 * (1. if not ev else .62), '#E3E8EE' if not ev else '#8296D6')
def gate(): s = S_(); gate_(); gsign(); studio((0, 0, 1.3)); look((0, -8.9, 1.42), (.02, 0, 1.16), 62, (0, -.4, 1.4), 1.8); s.background(1280); s.run(ONLY)   # only bg: the people come from suggest-the-right-product/gate
def gday(): gate_(); area((0, -1.2, 5.4), (0, 2.6, 1.0), 6, 520, '#FFF1DA', 1.); area((-3.4, -3.0, 4.2), (-2.6, 2.6, .6), 3, 160, '#FFF6EA'); area((3.4, -3.0, 4.2), (2.6, 2.6, .6), 3, 160, '#FFF6EA'); world(.46, '#F3EBDD')
def mohg(): s = S_(); gday(); studio((0, 0, 1.4)); look((0, -8.6, 1.52), (.07, 0, 1.44), 94, (.1, -.45, 1.5), 1.1); s.background(1280); s.run(ONLY)   # only bg
def saleI(): two_(NI, MO, ('warm', 'calm', 'smile', 'worry', 'sad'), ('calm', 'warm', 'smile', 'sad'), put=lambda: [iron_((0, -.45, TOP + .01), .62, 14)], tgt=.96, lens=59)
{f.__name__: f for f in (irn, idc, shf, cnt, rfd, f5, st4, wrn, uni, uniw, plan, saleI, gate, mohg)}[ID]()
