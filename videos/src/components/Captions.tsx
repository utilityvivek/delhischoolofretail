import React from 'react';
import { interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout } from '../context';
import { bodyStartFrame } from '../timeline';
import type { Line } from '../types';

// Burned-in captions, built for muted autoplay. Each script line is split
// into short chunks (one or two rows). Words light up as they are spoken;
// the current word gets the lime accent. Word timing is estimated from
// syllable-ish length inside each line's start/end, which is close enough
// for Hinglish speech at a conversational pace.

type Word = { text: string; start: number; end: number };
type Chunk = { words: Word[]; start: number; end: number; name?: string };

function weight(w: string) {
  return w.replace(/[^\p{L}\p{N}]/gu, '').length + 2;
}

export function buildChunks(lines: Line[], maxChars: number): Chunk[] {
  const chunks: Chunk[] = [];
  for (const line of lines) {
    const startCount = chunks.length;
    const raw = line.text.split(/\s+/).filter(Boolean);
    const total = raw.reduce((a, w) => a + weight(w), 0);
    const dur = line.end - line.start;
    let t = line.start;
    // with marks, place each caption word where the same share of letters is spoken
    const marks = line.marks, letters = marks?.reduce((a, m) => a + m[2], 0) || 1;
    const spokenAt = (share: number) => {
      let acc = 0;
      for (const [a, b, n] of marks!) { if (acc + n >= share * letters - 1e-6) return a + (b - a) * Math.max(0, (share * letters - acc) / n); acc += n; }
      return line.end;
    };
    let done = 0;
    const words: Word[] = raw.map((w) => {
      if (marks?.length) {
        const a = spokenAt(done / total + 1e-4); done += weight(w);
        return { text: w, start: a, end: spokenAt(done / total) };
      }
      const d = (weight(w) / total) * dur;
      const word = { text: w, start: t, end: t + d };
      t += d;
      return word;
    });
    // Split the line into n evenly sized chunks (each fits two rows), and
    // nudge each break to a nearby punctuation mark. Avoids one-word tails.
    const chars = words.reduce((acc, w) => acc + w.text.length + 1, 0);
    const n = Math.max(1, Math.ceil(chars / (maxChars * (line.name ? 1.04 : 1.9))));
    let cur: Word[] = [];
    let len = 0;
    const flush = () => {
      if (cur.length) chunks.push({ words: cur, start: cur[0].start, end: cur[cur.length - 1].end, name: line.name });
      cur = []; len = 0;
    };
    const target = chars / n;
    words.forEach((w, i) => {
      cur.push(w);
      len += w.text.length + 1;
      if (chunks.length - startCount >= n - 1 || i === words.length - 1) return;
      const punct = /[,.!?;:…—]$/.test(w.text);
      if (len >= target || (punct && len >= target * 0.7)) flush();
    });
    flush();
  }
  // hold each chunk until the next one starts (short gaps only)
  for (let i = 0; i < chunks.length; i++) {
    const next = chunks[i + 1];
    chunks[i].end = next && next.start - chunks[i].end < 0.8 ? next.start : chunks[i].end + 0.35;
  }
  return chunks;
}

export const Captions: React.FC<{ lines: Line[] }> = ({ lines }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const L = useLayout();
  const t = (frame - bodyStartFrame(fps)) / fps;
  const chunks = React.useMemo(() => buildChunks(lines, L.captionMaxChars), [lines, L.captionMaxChars]);
  const chunk = chunks.find((c) => t >= c.start && t < c.end);
  if (!chunk) return null;

  const inF = Math.round((t - chunk.start) * fps);
  const p = spring({ frame: inF, fps, config: SPRING.snappy });
  const size = L.captionFont;

  return (
    <div
      style={{
        position: 'absolute', left: 0, right: 0, top: L.captionsY,
        display: 'flex', justifyContent: 'center', padding: '0 70px',
      }}
    >
      <div
        style={{
          background: C.ink, color: C.surface, fontFamily: FONT, fontWeight: 650,
          fontSize: size, lineHeight: 1.22, letterSpacing: '-0.015em',
          padding: `${size * 0.32}px ${size * 0.5}px ${size * 0.38}px`, borderRadius: size * 0.42,
          maxWidth: L.isReel ? 900 : 1500, textAlign: 'center',
          transform: `translateY(${interpolate(p, [0, 1], [18, 0])}px) scale(${interpolate(p, [0, 1], [0.97, 1])})`,
          opacity: interpolate(p, [0, 0.5], [0, 1], { extrapolateRight: 'clamp' }),
        }}
      >
        {chunk.name ? <span style={{ display: 'inline-block', verticalAlign: '0.12em', background: C.lime, color: C.ink, borderRadius: size * 0.22, fontSize: size * 0.56, fontWeight: 720, padding: `${size * 0.05}px ${size * 0.24}px ${size * 0.09}px`, marginRight: size * 0.34 }}>{chunk.name}</span> : null}
        {chunk.words.map((w, i) => {
          const spoken = t >= w.start;
          const current = t >= w.start && t < w.end + 0.06;
          return (
            <React.Fragment key={i}>
              <span
                style={{
                  color: current ? C.lime : C.surface,
                  opacity: spoken ? 1 : 0.5,
                }}
              >
                {w.text}
              </span>
              {i < chunk.words.length - 1 ? ' ' : ''}
            </React.Fragment>
          );
        })}
      </div>
    </div>
  );
};
