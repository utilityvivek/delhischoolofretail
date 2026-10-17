import { P } from './palette';
import type { PersonStyle } from './Person';

// The cast. Each lesson picks its own associate and customer so videos don't
// repeat the same faces. Associates always wear the lime lanyard and badge;
// uniform colours vary by store. Add new people here.
export const CAST: Record<string, PersonStyle> = {
  // associates
  ritu: { role: 'associate', skin: P.skin[0], top: P.ink, bottom: P.inkSoft, hair: 'bun' },
  neha: { role: 'associate', skin: P.skin[1], top: '#2F3A4A', bottom: '#3A3D45', hair: 'ponytail' },
  priya: { role: 'associate', skin: P.skin[2], top: '#4B5D7C', bottom: P.ink, hair: 'curly' },
  aman: { role: 'associate', skin: P.skin[0], top: '#3A3D45', bottom: P.ink, hair: 'side', beard: true },
  farhan: { role: 'associate', skin: P.skin[1], top: P.ink, bottom: '#4A4D57', hair: 'short', glasses: true },
  // customers
  meera: { role: 'customer', skin: P.skin[2], top: P.customerTop, bottom: P.customerBottom, hair: 'long' },
  anjali: { role: 'customer', skin: P.skin[0], top: '#8FA89A', bottom: P.denim[0], hair: 'ponytail' },
  sara: { role: 'customer', skin: P.skin[1], top: '#D9A441', bottom: P.ink, hair: 'curly' },
  rahul: { role: 'customer', skin: P.skin[2], top: '#9DB4CF', bottom: '#4A4D57', hair: 'side', glasses: true, collar: true },
  kavita: { role: 'customer', skin: P.skin[1], top: '#B4677A', bottom: '#E6DCCB', hair: 'bun', hairColor: '#2E2622', kurta: true },
  arjun: { role: 'customer', skin: P.skin[0], top: '#6E8B7A', bottom: P.denim[2], hair: 'short', hairColor: '#241B17' },
  sharmaji: { role: 'customer', skin: P.skin[0], top: '#E2D6C3', bottom: '#EDE7DB', hair: 'short', hairColor: '#B9BBC2', beard: true, kurta: true },
};

export const DEFAULT_CAST = { associate: 'ritu', customer: 'meera' };
