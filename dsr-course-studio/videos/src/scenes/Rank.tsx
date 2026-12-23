import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

// The customer's priorities: a pool of criteria chips under empty numbered
// slots. Each pick flies a chip up into the next slot (it turns lime and gets
// its rank); on the dim cue the chips left in the pool fade back.
export const Rank: React.FC<{ scene: Extract<Scene, { type: 'rank' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.items.length;
  const pickF = scene.picks.map((p, k) => at(p.at, 40 + k * 40) + Math.round((p.delay ?? 0) * fps));
  const dimF = scene.dim ? at(scene.dim.at, 0) + Math.round((scene.dim.delay ?? 0) * fps) : Infinity;
  const dimP = Number.isFinite(dimF) ? interpolate(frame - dimF, [0, 12], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 0;
  const title = spring({ frame, fps, config: SPRING.snappy });

  const W = R ? 940 : 1600;
  const chipW = R ? 450 : 296, chipH = R ? 104 : 112, gap = R ? 20 : 20;
  const slotW = R ? 940 : 520, slotH = R ? 118 : 124;
  const nSlots = scene.picks.length;
  const titleH = scene.title ? (R ? 90 : 96) : 0;
  const slotY = (k: number) => titleH + 44 + (R ? k * (slotH + 46) : 0);
  const slotX = (k: number) => (R ? 0 : W / 2 - (nSlots * slotW + (nSlots - 1) * 40) / 2 + k * (slotW + 40));
  const poolTop = R ? slotY(nSlots - 1) + slotH + 70 : titleH + 44 + slotH + 90;
  const pCols = R ? 2 : n;
  const poolW = pCols * chipW + (pCols - 1) * gap;
  // pool layout for a given list of chips still in the pool (centred rows)
  const layout = (list: number[]) => {
    const pos: Record<number, { x: number; y: number }> = {};
    list.forEach((idx, j) => {
      const row = Math.floor(j / pCols);
      const inRow = Math.min(pCols, list.length - row * pCols);
      const rowW = inRow * chipW + (inRow - 1) * gap;
      pos[idx] = { x: (W - rowW) / 2 + (j % pCols) * (chipW + gap), y: poolTop + row * (chipH + gap) };
    });
    return pos;
  };
  const stages = scene.picks.map((_, k) => scene.items.map((_, i) => i).filter((i) => !scene.picks.slice(0, k + 1).some((p) => p.index === i)));
  const stageLayouts = [layout(scene.items.map((_, i) => i)), ...stages.map(layout)];
  const pickP = scene.picks.map((_, k) => spring({ frame: frame - pickF[k] - 8, fps, config: SPRING.soft }));
  // a pool chip slides from stage to stage as each pick empties its place
  const poolPos = (i: number) => {
    let { x, y } = stageLayouts[0][i];
    scene.picks.forEach((_, k) => {
      const a = stageLayouts[k][i], b = stageLayouts[k + 1][i];
      if (a && b) { x += (b.x - a.x) * pickP[k]; y += (b.y - a.y) * pickP[k]; }
    });
    return { x, y };
  };
  const H = poolTop + Math.ceil(n / pCols) * (chipH + gap);

  return (
    <div style={{ position: 'relative', width: W, height: H, fontFamily: FONT }}>
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: 0, textAlign: R ? 'left' : 'center', fontSize: R ? 58 : 62, fontWeight: 740, letterSpacing: '-0.035em', opacity: title }}>{scene.title}</div> : null}
      {scene.picks.map((_, k) => (
        <div key={k} style={{ position: 'absolute', left: slotX(k), top: slotY(k), width: slotW, height: slotH, border: `3px dashed ${C.borderStrong}`, borderRadius: 30, opacity: title }}>
          <div style={{ position: 'absolute', left: 22, top: -40, fontSize: 26, fontWeight: 760, letterSpacing: '0.08em', textTransform: 'uppercase', color: C.muted }}>Priority {k + 1}</div>
        </div>
      ))}
      {scene.items.map((it, i) => {
        const k = scene.picks.findIndex((p) => p.index === i);
        const appear = spring({ frame: frame - 6 - i * 4, fps, config: SPRING.pop });
        const fp = k >= 0 ? spring({ frame: frame - pickF[k], fps, config: SPRING.soft }) : 0;
        const from = poolPos(i);
        const w = interpolate(fp, [0, 1], [chipW, slotW - 20]);
        const x = interpolate(fp, [0, 1], [from.x, slotX(k) + 10]);
        const y = interpolate(fp, [0, 1], [from.y, slotY(k) + (slotH - chipH) / 2]);
        const picked = k >= 0 && frame >= pickF[k];
        const dim = k < 0 ? 1 - 0.6 * dimP : 1;
        const badge = k >= 0 ? spring({ frame: frame - pickF[k] - 10, fps, config: SPRING.pop }) : 0;
        return (
          <div key={i} style={{ position: 'absolute', left: x, top: y, width: w, height: chipH, display: 'flex', alignItems: 'center', gap: 16, padding: '0 22px', background: picked ? C.lime : C.surface, border: `${picked ? 3 : 2}px solid ${picked ? C.ink : C.borderStrong}`, borderRadius: 28, opacity: Math.min(1, appear * 1.5) * dim, transform: `scale(${Math.min(1, appear)})`, zIndex: picked ? 2 : 1, boxShadow: picked ? '0 24px 40px -28px rgba(21,23,28,0.5)' : 'none' }}>
            {picked ? (
              <div style={{ width: 54, height: 54, borderRadius: 16, background: C.ink, color: C.lime, display: 'grid', placeItems: 'center', fontSize: 30, fontWeight: 800, flexShrink: 0, transform: `scale(${badge})` }}>{k + 1}</div>
            ) : (
              <Icon name={it.icon ?? 'check'} size={44} strokeWidth={2.2} color={C.inkSoft} />
            )}
            <div style={{ minWidth: 0 }}>
              <div style={{ fontSize: R ? 36 : 34, fontWeight: 760, letterSpacing: '-0.03em', whiteSpace: 'nowrap' }}>{it.label}</div>
              {it.sub ? <div style={{ fontSize: R ? 26 : 24, fontWeight: 600, color: C.inkSoft, whiteSpace: 'nowrap' }}>{it.sub}</div> : null}
            </div>
          </div>
        );
      })}
    </div>
  );
};
