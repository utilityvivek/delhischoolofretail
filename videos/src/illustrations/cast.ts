import { P } from './palette';
import type { PersonStyle, Variant } from './Person';

// The cast. Each lesson picks its own associate and customer so videos don't
// repeat the same faces. Associates always wear the lime lanyard and badge;
// uniform colours vary by store. Owner rule: non-Muslim characters only.
// Retired characters stay at the bottom so older lessons still render; never
// cast them in a new lesson.
export const CAST: Record<string, PersonStyle> = {
  // associates
  ritu: { role: 'associate', female: true, skin: P.skin[0], top: P.ink, bottom: P.inkSoft, hair: 'bun', earrings: true, watch: true },
  neha: { role: 'associate', female: true, skin: P.skin[1], top: '#2F3A4A', bottom: '#3A3D45', hair: 'ponytail' },
  priya: { role: 'associate', female: true, skin: P.skin[2], top: '#4B5D7C', bottom: P.ink, hair: 'curly', earrings: true },
  rohit: { role: 'associate', skin: P.skin[1], top: P.ink, bottom: '#4A4D57', hair: 'short', glasses: true, watch: true },
  vikram: { role: 'associate', skin: P.skin[0], top: '#3A3D45', bottom: P.ink, hair: 'side', mustache: true },
  harpreet: { role: 'associate', skin: P.skin[2], top: '#2F3A4A', bottom: '#3A3D45', hair: 'turban', turban: '#7E2D3A', beard: 'full' },
  // customers
  meera: { role: 'customer', female: true, skin: P.skin[2], top: P.customerTop, bottom: P.customerBottom, hair: 'long', outfit: 'kurti', accent: '#E8C27A', bindi: true, earrings: true },
  anjali: { role: 'customer', female: true, skin: P.skin[0], top: '#8FA89A', bottom: P.denim[0], hair: 'ponytail', watch: true },
  sneha: { role: 'customer', female: true, skin: P.skin[1], top: '#D9A441', bottom: P.ink, hair: 'bob', earrings: true },
  kavita: { role: 'customer', female: true, skin: P.skin[1], top: '#B4677A', bottom: '#E6DCCB', hair: 'braid', hairColor: '#2E2622', outfit: 'kurti', accent: '#E8C27A', dupatta: '#E9D3B0', bindi: true, earrings: true },
  nikhil: { role: 'customer', skin: P.skin[2], top: '#9DB4CF', bottom: '#4A4D57', hair: 'side', glasses: true, outfit: 'shirt', watch: true },
  arjun: { role: 'customer', skin: P.skin[0], top: '#6E8B7A', bottom: P.denim[2], hair: 'short', hairColor: '#241B17', outfit: 'jacket', accent: '#F2F0EA' },
  sharmaji: { role: 'customer', skin: P.skin[0], top: '#E2D6C3', bottom: '#EDE7DB', hair: 'grey', mustache: true, glasses: true, outfit: 'kurta', shoes: '#6E4A3A' },
  // retired (older lessons only)
  farhan: { role: 'associate', skin: P.skin[1], top: P.ink, bottom: '#4A4D57', hair: 'short', glasses: true, retired: true },
  aman: { role: 'associate', skin: P.skin[0], top: '#3A3D45', bottom: P.ink, hair: 'side', beard: 'full', retired: true },
  sara: { role: 'customer', female: true, skin: P.skin[1], top: '#D9A441', bottom: P.ink, hair: 'curly', retired: true },
  rahul: { role: 'customer', skin: P.skin[2], top: '#9DB4CF', bottom: '#4A4D57', hair: 'side', glasses: true, outfit: 'shirt', watch: true, retired: true },
};

// Names and one-line looks for the character chart.
export const CAST_META: Record<string, { name: string; note: string }> = {
  ritu: { name: 'Ritu', note: 'Bun, ink polo' },
  neha: { name: 'Neha', note: 'Ponytail, slate polo' },
  priya: { name: 'Priya', note: 'Curly hair, blue polo' },
  rohit: { name: 'Rohit', note: 'Short hair, glasses' },
  vikram: { name: 'Vikram', note: 'Moustache, side parting' },
  harpreet: { name: 'Harpreet', note: 'Turban, full beard' },
  meera: { name: 'Meera', note: 'Long hair, kurti' },
  anjali: { name: 'Anjali', note: 'Ponytail, casual' },
  sneha: { name: 'Sneha', note: 'Bob cut, mustard top' },
  kavita: { name: 'Kavita', note: 'Braid, kurti, dupatta' },
  nikhil: { name: 'Nikhil', note: 'Glasses, office shirt' },
  arjun: { name: 'Arjun', note: 'Jacket, jeans' },
  sharmaji: { name: 'Sharma ji', note: 'Senior, kurta, glasses' },
};

export const DEFAULT_CAST = { associate: 'ritu', customer: 'meera' };

// A cast member playing the store manager: same face, in a blazer over a white shirt.
export const managerLook = (s: PersonStyle): PersonStyle => ({ ...s, role: 'associate', outfit: 'jacket', top: '#2B3445', bottom: '#2B3445', accent: '#F2F0EA' });

// Drawing style for every scene (owner's pick: soft flat).
export const PERSON_VARIANT: Variant = 'soft';
