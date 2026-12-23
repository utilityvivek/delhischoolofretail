import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { C, FONT } from './brand';
import { SceneProvider } from './context';
import { Illustration, type Visual } from './illustrations/Illustration';
import { ART, ART_FOR, PLATES } from './illustrations/Plates';
import type { Lesson } from './types';

// Store plates: one background (1920×1080, empty store, or with the usual associate and customer spots
// when `people` is set) and a catalogue sheet of every plate with its id, for picking a set.
const NO_LESSON = { lines: [], scenes: [] } as unknown as Lesson;
const plateVisual = (id: string, people = false, art?: string): Visual => {
  const p = PLATES[id];
  return {
    set: 'plate', plate: id, plateArt: art, zoom: 0.92, focusY: 470,
    cast: { associate: 'priya', customer: 'malini' },
    beats: [{ camera: 1000, associate: people ? { x: p.assoc, snap: true, look: p.cust < p.assoc ? 'left' : 'right', mouth: 'smile', arms: 'clasp' } : { x: -900, snap: true, visible: false }, customer: people ? { x: p.cust, snap: true, look: p.cust < p.assoc ? 'right' : 'left', mouth: 'smile', arms: 'bag' } : { x: -900, snap: true, visible: false } }],
  } as Visual;
};
const Bg: React.FC<{ id: string; w: number; h: number; people?: boolean; art?: string }> = ({ id, w, h, people, art }) => (
  <SceneProvider value={{ lesson: NO_LESSON, startF: 0, endF: 30 }}>
    <Illustration visual={plateVisual(id, people, art)} width={w} height={h} bare />
  </SceneProvider>
);

export type PlateProps = { id: string; people?: boolean; art?: string };
export const Plate: React.FC<PlateProps> = ({ id, people, art }) => <AbsoluteFill><Bg id={id} w={1920} h={1080} people={people} art={art} /></AbsoluteFill>;

export const PlateSheet: React.FC<{ people?: boolean; art?: string }> = ({ people, art }) => {
  const ids = Object.keys(PLATES);
  return (
    <AbsoluteFill style={{ background: C.paper, fontFamily: FONT, color: C.ink, padding: '56px 64px' }}>
      <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', marginBottom: 36 }}>
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: 26, fontWeight: 720 }}><Img src={staticFile('brand/logo.png')} style={{ width: 52, height: 52 }} />Delhi School of Retail</div>
          <div style={{ fontSize: 84, fontWeight: 800, letterSpacing: '-0.045em', lineHeight: 1, marginTop: 16 }}>Store backgrounds{art ? ' · Set B' : ' · Set A'}</div>
        </div>
        <span style={{ background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontSize: 36, fontWeight: 800 }}>{ids.length} store types · set: "plate"{art ? ` · plateArt: "${art}"` : ''}</span>
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(6, 1fr)', gap: 22 }}>
        {ids.map((id, i) => (
          <div key={id} style={{ background: C.surface, borderRadius: 16, overflow: 'hidden', border: `2px solid ${C.border}` }}>
            <Bg id={id} w={480} h={270} people={people} art={art} />
            <div style={{ padding: '10px 14px 12px', display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', gap: 8 }}>
              <span style={{ fontSize: 22, fontWeight: 760 }}>{String(i + 1).padStart(2, '0')} · {PLATES[id].name}</span>
              <span style={{ fontSize: 16, fontWeight: 650, color: C.muted, fontFamily: 'ui-monospace, Menlo, monospace', textAlign: 'right' }}>{id}{art ? <><br />{ART[art === 'auto' ? ART_FOR[id] : art]?.name}</> : null}</span>
            </div>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};
