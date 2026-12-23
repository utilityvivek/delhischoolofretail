import React from 'react';
import { AbsoluteFill } from 'remotion';
import { C, FONT } from './brand';
import { Logo } from './components/Logo';

// Profile covers for each social platform. Text only, brand colours. The main
// block (logo, name, slogan, site) is drawn at a fixed design size and scaled
// into each platform's safe area, away from crops and the profile-photo overlap.
export type Platform = 'youtube' | 'x' | 'linkedin-company' | 'linkedin-profile' | 'facebook' | 'profile';
type Box = { x: number; y: number; w: number; h: number };
export const SOCIAL: Record<Platform, { w: number; h: number; safe: Box }> = {
  youtube: { w: 2560, h: 1440, safe: { x: 507, y: 508, w: 1546, h: 423 } }, // area visible on every device
  x: { w: 1500, h: 500, safe: { x: 340, y: 90, w: 1080, h: 320 } },
  'linkedin-company': { w: 1128, h: 191, safe: { x: 210, y: 22, w: 860, h: 147 } },
  'linkedin-profile': { w: 1584, h: 396, safe: { x: 500, y: 50, w: 1020, h: 296 } },
  facebook: { w: 1640, h: 624, safe: { x: 320, y: 120, w: 1080, h: 360 } },
  profile: { w: 1080, h: 1080, safe: { x: 0, y: 0, w: 1080, h: 1080 } },
};
export type SocialCoverProps = { platform: Platform; slogan?: [string, string] };

const DW = 1400, DH = 360;

export const SocialCover: React.FC<SocialCoverProps> = ({ platform, slogan = ["Building India's", 'retail professionals.'] }) => {
  const { w, h, safe } = SOCIAL[platform];
  const bg = (
    <>
      <div style={{ position: 'absolute', inset: 0, background: `radial-gradient(circle at 80% 15%, rgba(197,248,42,0.13), transparent 50%)` }} />
      <div style={{ position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(255,255,255,0.07) 2px, transparent 2px)', backgroundSize: `${Math.round(h / 16)}px ${Math.round(h / 16)}px` }} />
    </>
  );
  if (platform === 'profile') {
    return (
      <AbsoluteFill style={{ background: C.ink, alignItems: 'center', justifyContent: 'center' }}>
        {bg}
        <Logo size={760} />
      </AbsoluteFill>
    );
  }
  const s = Math.min(safe.w / DW, safe.h / DH);
  const ring = h * 0.8;
  return (
    <AbsoluteFill style={{ background: C.ink, overflow: 'hidden' }}>
      {bg}
      <div style={{ position: 'absolute', width: ring, height: ring, borderRadius: '50%', border: `${Math.round(h * 0.055)}px solid ${C.lime}`, right: -ring * 0.42, top: -ring * 0.55, opacity: 0.9 }} />
      <div style={{ position: 'absolute', left: safe.x + (safe.w - DW * s) / 2, top: safe.y + (safe.h - DH * s) / 2, width: DW, height: DH, transform: `scale(${s})`, transformOrigin: 'top left', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 60 }}>
        <Logo size={230} />
        <div style={{ width: 4, alignSelf: 'stretch', margin: '20px 0', background: 'rgba(255,255,255,0.14)', borderRadius: 2 }} />
        <div style={{ fontFamily: FONT, display: 'flex', flexDirection: 'column' }}>
          <div style={{ fontWeight: 700, fontSize: 40, color: '#C9CBD2', letterSpacing: '-0.01em' }}>Delhi School of Retail</div>
          <div style={{ fontWeight: 780, fontSize: 100, lineHeight: 0.98, letterSpacing: '-0.045em', color: C.surface, marginTop: 18, fontVariationSettings: '"opsz" 96' }}>{slogan[0]}</div>
          <div style={{ fontWeight: 780, fontSize: 100, lineHeight: 0.98, letterSpacing: '-0.045em', color: C.lime, fontVariationSettings: '"opsz" 96' }}>{slogan[1]}</div>
          <div style={{ fontWeight: 600, fontSize: 34, color: C.mutedSoft, marginTop: 24 }}>delhischoolofretail.com</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
