# a stylised hand as one smooth skin: capsules blended together, then turned into a mesh
import os
import numpy as np
from skimage import measure
def cone(P, a, b, ra, rb):
    a, b = np.array(a, float), np.array(b, float); ab = b - a; t = np.clip(((P - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(P - (a + t[..., None] * ab), axis=-1) - (ra + (rb - ra) * t)
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def build(palm, fingers, arm, step=.016, pad=.2):
    pts = np.array([p for s in palm + sum(fingers, []) + arm for p in s[:2]], float); lo, hi = pts.min(0) - pad, pts.max(0) + pad
    ax = [np.arange(l, h, step) for l, h in zip(lo, hi)]; out = np.empty([len(a) for a in ax], np.float32)
    for i, x in enumerate(ax[0]):
        P = np.stack(np.meshgrid([x], ax[1], ax[2], indexing='ij'), -1)[0]; F = None
        for f in fingers:
            d = None
            for s in f: e = cone(P, *s); d = e if d is None else smin(d, e, .03)
            F = d if F is None else smin(F, d, .014)
        B = None
        for s in palm: e = cone(P, *s); B = e if B is None else smin(B, e, .11)
        for s in arm: B = smin(B, cone(P, *s), .12)
        out[i] = smin(B, F, .06)
    v, f, _, _ = measure.marching_cubes(out, 0, spacing=(step,) * 3); return v + lo, f
# the right hand holding a bottle that stands on (0,0,0); the viewer is at -y
def grip():
    palm = [((.47, .06, 1.02), (.60, .02, .60), .13, .15), ((.52, -.04, .92), (.62, -.05, .56), .12, .15), ((.50, .14, .90), (.60, .10, .58), .12, .14)]
    fing = [[((.45, .12, 1.10), (.34, .30, 1.13), .092, .088), ((.34, .30, 1.13), (.06, .325, 1.12), .088, .082), ((.06, .325, 1.12), (-.20, .28, 1.09), .082, .072)],
            [((.46, .16, .94), (.35, .32, .95), .094, .09), ((.35, .32, .95), (.04, .335, .94), .09, .084), ((.04, .335, .94), (-.24, .28, .92), .084, .074)],
            [((.48, .16, .78), (.36, .32, .78), .09, .086), ((.36, .32, .78), (.06, .33, .77), .086, .08), ((.06, .33, .77), (-.20, .285, .76), .08, .07)],
            [((.50, .13, .63), (.38, .29, .62), .08, .075), ((.38, .29, .62), (.12, .32, .61), .075, .07), ((.12, .32, .61), (-.08, .30, .61), .07, .062)],
            [((.57, -.10, .60), (.485, -.235, .78), .125, .10), ((.485, -.235, .78), (.33, -.285, .94), .10, .088), ((.33, -.285, .94), (.17, -.268, 1.03), .088, .072)]]
    arm = [((.61, -.03, .62), (.80, -.36, .24), .16, .145), ((.80, -.36, .24), (1.42, -1.95, -1.25), .145, .235)]
    return build(palm, fing, arm)
# the left hand, first finger pointing along +x+z at (0,0,0)
def point():
    palm = [((-.78, -.10, -.42), (-1.02, -.16, -.66), .15, .16), ((-.80, -.24, -.50), (-1.03, -.26, -.70), .13, .15)]
    fing = [[((-.72, -.10, -.34), (-.50, -.085, -.17), .094, .09), ((-.50, -.085, -.17), (-.27, -.07, -.085), .09, .082), ((-.27, -.07, -.085), (-.075, -.06, -.03), .082, .068)],
            [((-.74, -.20, -.42), (-.55, -.26, -.36), .094, .09), ((-.55, -.26, -.36), (-.60, -.37, -.50), .09, .084), ((-.60, -.37, -.50), (-.74, -.36, -.55), .084, .074)],
            [((-.80, -.27, -.50), (-.63, -.34, -.47), .09, .086), ((-.63, -.34, -.47), (-.69, -.43, -.60), .086, .08), ((-.69, -.43, -.60), (-.82, -.40, -.63), .08, .07)],
            [((-.87, -.30, -.60), (-.73, -.38, -.58), .08, .076), ((-.73, -.38, -.58), (-.79, -.45, -.69), .076, .07), ((-.79, -.45, -.69), (-.90, -.42, -.71), .07, .06)],
            [((-.92, -.02, -.50), (-.76, .02, -.30), .115, .095), ((-.76, .02, -.30), (-.60, -.02, -.20), .095, .085), ((-.60, -.02, -.20), (-.47, -.05, -.19), .085, .07)]]
    arm = [((-1.0, -.18, -.66), (-1.25, -.26, -.92), .155, .145), ((-1.25, -.26, -.92), (-2.5, -.9, -2.1), .145, .22)]
    return build(palm, fing, arm)
if __name__ == '__main__':
    for n, f in (('grip', grip), ('point', point)): v, q = f(); np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work') + '/' + n + '.npz', v=v, f=q); print(n, len(v), 'points')
