import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

type TreeScene = Extract<Scene, { type: 'tree' }>;
export const treeDelay = (i: number) => 8 + i * 8;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const NODE_H = 96;

// Places nodes by depth: the root centred on top, level 1 spread evenly,
// level 2 grouped under its parent and kept inside the box.
function place(nodes: TreeScene['nodes'], W: number, R: boolean) {
  const depth = (id: string): number => {
    const n = nodes.find((x) => x.id === id);
    return n?.parent ? depth(n.parent) + 1 : 0;
  };
  const level = Object.fromEntries(nodes.map((n) => [n.id, depth(n.id)]));
  const rowY = R ? [0, 170, 340] : [0, 175, 350];
  const width = (l: number) => (l === 2 ? (R ? 210 : 220) : 270);
  const pos: Record<string, { x: number; y: number; w: number }> = {};
  for (const l of [0, 1]) {
    const row = nodes.filter((n) => level[n.id] === l);
    row.forEach((n, i) => (pos[n.id] = { x: (W * (2 * i + 1)) / (2 * row.length), y: rowY[l], w: width(l) }));
  }
  const parents = [...new Set(nodes.filter((n) => level[n.id] === 2).map((n) => n.parent as string))];
  for (const pid of parents) {
    const kids = nodes.filter((n) => n.parent === pid);
    const w = width(2);
    const gap = 24;
    const span = kids.length * w + (kids.length - 1) * gap;
    const left = Math.max(0, Math.min(W - span, pos[pid].x - span / 2));
    kids.forEach((k, i) => (pos[k.id] = { x: left + w / 2 + i * (w + gap), y: rowY[2], w }));
  }
  return { pos, level, H: rowY[2] + NODE_H + 4 };
}

// A KPI tree (Sales → Footfall, Conversion, ABV → UPT, price). Nodes grow in
// on their lines. A `focus` cue lights one node, slides the tree aside and
// opens a panel listing that node's `chips` (floor actions) as they're said.
export const Tree: React.FC<{ scene: TreeScene }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const W = R ? 940 : 1000;
  const { pos, level, H } = place(scene.nodes, W, R);
  const starts = Object.fromEntries(scene.nodes.map((n, i) => [n.id, at(n.at, treeDelay(i)) + Math.round((n.delay ?? 0) * fps)]));
  const focuses = (scene.focus ?? []).map((f) => ({ ...f, f: at(f.at, 0) }));
  const focus = focuses.filter((f) => frame >= f.f).pop();
  const panelP = focuses.length ? spring({ frame: frame - focuses[0].f, fps, config: SPRING.soft }) : 0;
  const titleP = focus ? spring({ frame: frame - focus.f, fps, config: SPRING.snappy }) : 0;
  const chips = (scene.chips ?? []).filter((c) => focus && c.node === focus.node);

  const tree = (
    <div style={{ position: 'relative', width: W, height: H, flexShrink: 0, fontFamily: FONT }}>
      <svg width={W} height={H} style={{ position: 'absolute', inset: 0, overflow: 'visible' }}>
        {scene.nodes.filter((n) => n.parent).map((n) => {
          const a = pos[n.parent as string];
          const b = pos[n.id];
          const p = interpolate(frame - starts[n.id], [0, 14], [0, 1], clamp);
          const y1 = a.y + NODE_H;
          const my = (y1 + b.y) / 2;
          const on = focus?.node === n.id;
          return (
            <path
              key={n.id} d={`M${a.x} ${y1} C${a.x} ${my} ${b.x} ${my} ${b.x} ${b.y}`}
              stroke={on ? C.ink : C.borderStrong} strokeWidth={on ? 6 : 4} fill="none" strokeLinecap="round"
              pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p}
            />
          );
        })}
      </svg>
      {scene.nodes.map((n) => {
        const p = spring({ frame: frame - starts[n.id], fps, config: SPRING.pop });
        const P = pos[n.id];
        const root = level[n.id] === 0;
        const on = focus?.node === n.id;
        const dim = focus && !on && !root ? 0.5 : 1;
        return (
          <div
            key={n.id}
            style={{
              position: 'absolute', left: P.x - P.w / 2, top: P.y, width: P.w, height: NODE_H, borderRadius: 24,
              background: root ? C.ink : on ? C.lime : C.surface, color: root ? C.lime : C.ink,
              border: `${on ? 4 : 2}px solid ${root || on ? C.ink : C.borderStrong}`,
              display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
              opacity: frame >= starts[n.id] ? Math.min(1, p * 2) * dim : 0,
              transform: `scale(${(0.8 + 0.2 * Math.min(1, p)) * (on ? 1.06 : 1)})`,
              boxShadow: on ? '0 30px 60px -30px rgba(21,23,28,0.5)' : 'none',
            }}
          >
            <div style={{ fontSize: level[n.id] === 2 ? 30 : 36, fontWeight: 760, letterSpacing: '-0.02em', whiteSpace: 'nowrap' }}>{n.label}</div>
            {n.sub ? <div style={{ fontSize: 22, fontWeight: 600, color: root ? C.mutedSoft : C.muted, whiteSpace: 'nowrap' }}>{n.sub}</div> : null}
          </div>
        );
      })}
    </div>
  );
  if (!focuses.length) return tree;

  const panelW = R ? 940 : 580;
  return (
    <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', justifyContent: 'center', width: '100%', fontFamily: FONT }}>
      {tree}
      <div
        style={{
          width: R ? panelW : panelW * panelP, height: R ? 400 * panelP : 'auto', marginLeft: R ? 0 : 50 * panelP,
          marginTop: R ? 40 * panelP : 0, overflow: 'hidden', opacity: panelP, flexShrink: 0,
        }}
      >
        <div style={{ width: panelW, display: 'flex', flexDirection: 'column', gap: 18 }}>
          {focus?.title ? (
            <div style={{ fontSize: 48, fontWeight: 760, letterSpacing: '-0.03em', lineHeight: 1.05, opacity: titleP, transform: `translateY(${(1 - titleP) * 16}px)` }}>
              {focus.title}
            </div>
          ) : null}
          {chips.map((c, i) => {
            const cs = at(c.at, 0) + Math.round((c.delay ?? 0) * fps);
            const cp = spring({ frame: frame - cs, fps, config: SPRING.snappy });
            if (frame < cs) return null;
            return (
              <div
                key={`${c.node}${i}`}
                style={{
                  display: 'flex', alignItems: 'center', gap: 18, background: C.surface, border: `2px solid ${C.borderStrong}`,
                  borderRadius: 22, padding: '16px 22px', fontSize: R ? 38 : 34, fontWeight: 650, letterSpacing: '-0.02em', lineHeight: 1.15,
                  opacity: Math.min(1, cp * 1.6), transform: `translateX(${(1 - cp) * 30}px)`,
                }}
              >
                <span style={{ width: 54, height: 54, borderRadius: 16, background: C.lime, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
                  <Icon name={c.icon ?? 'check'} size={34} progress={cp} />
                </span>
                {c.text}
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
};
