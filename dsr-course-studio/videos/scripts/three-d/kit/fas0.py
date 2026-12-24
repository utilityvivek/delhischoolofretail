# a look at the new people: python fas0.py draft 1 <a|b>
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "cast-fashion"; ID = sys.argv[3]; ONLY = None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit"): exec(open(f"{HERE}/{q}.py").read())
def row(who, w=1600):
    s = Shot(SLUG, ID, 6, w, True); storefloor(-3); world(.34); studio((0, 0, 1.4), 1.2); n = len(who); [folk(x, ((i - (n - 1) / 2) * 1.75, 0, 0), -8) for i, x in enumerate(who)]; look((0, -10.2, 1.35), (0, 0, 1.05), 58); s.background(); s.run(None)
def a(): row(['tara', 'desai', 'master'])
def b(): row(['raghav', 'bride', 'desaiw'])
def c(): row(['raghavj', 'dev', 'joshi'])
{f.__name__: f for f in (a, b, c)}[ID]()
