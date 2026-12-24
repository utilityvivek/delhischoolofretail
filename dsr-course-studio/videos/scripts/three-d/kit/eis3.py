# Electronics: Explain It Simply, "A Demo That Works": every shot.   python eis3.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'a-demo-that-works'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera', 'swpkit', 'eiskit'): exec(open(f'{HERE}/{q}.py').read())
src8 = open(HERE + '/swp8.py').read(); i = src8.index("LOOK['joshi']"); exec(src8[i:src8.index('# ---- on screens and paper', i)]); src9 = open(HERE + '/swp9.py').read(); i = src9.index("LOOK['dev']"); exec(src9[i:src9.index('\n', i)])   # Joshi ji, his room, and Dev
KH = ('#A98B55', '#5A3B2A', '#3A2A20')   # khaki, leather, dark leather
DE, JO = 'dev', 'joshi'
def dph(): phoneshot(DE, dict(b='m3_2', c='m3_3', d='m3_4', n='m3_n', m='m3_d'), 'm3_1', lambda: storefloor(-3))   # Dev's own hand
def jph(): phoneshot(JO, dict(b='m3_b', c='m3_c', m='m3_m', r='m3_r'), 'm3_s', lambda: storefloor(-3))   # now it is in Joshi ji's hand
def c3(): cardset(['c3_1', 'c3_2', 'c3_3'], .84, 1.0, 'abc', .22)
def t3(): cardset(['t3_1', 't3_2', 't3_3'], .84, 1.0, 'abc', .22)
def low(): s = S_(); counter_(); bphone((-.62, -.85, TOP), 'c11_bl', 2.0, 8); c = stand('q3', 'q3_1', 1.3, .52, (.62, -.95, TOP), -8, -6, .7); look((0, -4.7, .74), (0, -1.0, .19), 41, (0, -1.0, .3), 3.2); s.background(1920); s.gone = K_(c.parent); showing(s, None, q=set()); s.run(ONLY)
def endq(): s = S_(); counter_(); bphone((-.62, -.85, TOP), 'm2_0', 2.0, 8); c = stand('q3', 'q3_1', 1.3, .52, (.62, -.95, TOP), -8, -6, .7); look((0, -4.7, .74), (0, -1.0, .19), 41, (0, -1.0, .3), 3.2); s.background(1920); s.run(ONLY)
def plan(): paper_('pl3_0', p1='pl3_1', p2='pl3_2', p3='pl3_3')
# ---- people
HIDE = ((.16, .40, -.34), (-.95, .05, -.10), (0, 1, .1), 'relax')   # hands behind the back
def saleJ(): two_(DE, JO, ('smile', 'warm', 'calm'), ('calm', 'warm', 'sad'), al=(SPK, 'explain'), hold=lambda a, b: holdphone(a, SPK, 'm3_1'), tgt=.92, lens=60)   # the phone stays with Dev
def saleK(): two_(DE, JO, ('warm', 'smile', 'calm'), ('calm', 'warm', 'smile', 'ask'), al=(HIDE, HIDE), ar=('down', SPK), hold=lambda a, b: holdphone(b, SPK, 'm3_b'), tgt=.92, lens=60)   # his hands are behind his back
def josc(): close_(JO, ('calm', 'warm', 'smile', 'sad', 'ask'))
def devc(): close_(DE, ('warm', 'smile', 'calm'))   # people from "Repeat Customers", only bg is new
def homv(): # he sends his first message
    s = S_(); jhome(); studio((0, 0, 1.2), .95); a = person(JO, (-.30, 0, 0), 4, arms=(SPK, 'down')); holdphone(a, SPK, 'm3_r'); a['down'] = .3; box('ct', (12, 1.1, .09), (0, -1.0, TOP - .045), oak('oakj', '#7A5236', '#9A6E4C', '#8A6040'), .02); cup((.86, -.98, TOP), '#F1EDE2', 1.25); look((0, -8.6, 1.32), (.06, 0, .82), 58, (-.2, -.45, 1.3), 1.6); s.background(1920); s.person(a, True, ('smile', 'warm', 'calm')); s.run(ONLY)
{f.__name__: f for f in (dph, jph, c3, t3, low, endq, plan, saleJ, saleK, josc, devc, homv)}[ID]()
