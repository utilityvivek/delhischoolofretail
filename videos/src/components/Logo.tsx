import React from 'react';
import { Img, staticFile } from 'remotion';

// The Delhi School of Retail logo (ink rounded square, lime bag and laurel).
export const Logo: React.FC<{ size: number; style?: React.CSSProperties }> = ({ size, style }) => (
  <Img src={staticFile('brand/logo.png')} style={{ width: size, height: size, display: 'block', flexShrink: 0, ...style }} />
);
