import { P } from './palette';
import type { PersonStyle, Variant } from './Person';

// The cast. Each lesson picks its own associate and customer so videos don't
// repeat the same faces. Associates always wear the lime lanyard and badge;
// uniform colours vary by store. Owner rule: non-Muslim characters only.
// Retired characters stay at the bottom so older lessons still render; never
// cast them in a new lesson.
export const CAST: Record<string, PersonStyle> = {
  // associates
  ritu: { role: 'associate', female: true, skin: P.skin[0], top: P.ink, bottom: P.inkSoft, hair: 'bun', earrings: true, watch: true, rich: { name: 'Ritu', watchStrap: '#6E3A2A' } },
  neha: { role: 'associate', female: true, skin: P.skin[1], top: '#2F3A4A', bottom: '#3A3D45', hair: 'ponytail', rich: { name: 'Neha', bangles: ['#D9A441'],  } },
  priya: { role: 'associate', female: true, skin: P.skin[2], top: '#4B5D7C', bottom: P.ink, hair: 'curly', earrings: true, rich: { name: 'Priya', tipping: '#D9A441', bangles: ['#D9A441', '#C9785B'],  } },
  rohit: { role: 'associate', skin: P.skin[1], top: P.ink, bottom: '#4A4D57', hair: 'short', glasses: true, watch: true, rich: { name: 'Rohit', watchStrap: '#2B2F38' } },
  vikram: { role: 'associate', skin: P.skin[0], top: '#3A3D45', bottom: P.ink, hair: 'side', mustache: true, rich: { name: 'Vikram', watch: true, watchStrap: '#6E3A2A' } },
  harpreet: { role: 'associate', skin: P.skin[2], top: '#2F3A4A', bottom: '#3A3D45', hair: 'turban', turban: '#7E2D3A', beard: 'full', rich: { name: 'Harpreet', kada: true, print: 'melange' } },
  // customers
  meera: { role: 'customer', female: true, skin: P.skin[2], top: P.customerTop, bottom: P.customerBottom, hair: 'long', outfit: 'kurti', accent: '#E8C27A', bindi: true, earrings: true, rich: { print: 'buti', printColor: '#F0D2A6', bangles: ['#D9A441', '#B52B25', '#D9A441'],  } },
  anjali: { role: 'customer', female: true, skin: P.skin[0], top: '#8FA89A', bottom: P.denim[0], hair: 'ponytail', watch: true, rich: { watchStrap: '#8C6A4F',  } },
  sneha: { role: 'customer', female: true, skin: P.skin[1], top: '#D9A441', bottom: P.ink, hair: 'bob', earrings: true, rich: { bangles: ['#23406E'],  } },
  kavita: { role: 'customer', female: true, skin: P.skin[1], top: '#B4677A', bottom: '#E6DCCB', hair: 'braid', hairColor: '#2E2622', outfit: 'kurti', accent: '#E8C27A', dupatta: '#E9D3B0', bindi: true, earrings: true, rich: { print: 'buti', printColor: '#E9C9A0', bangles: ['#D9A441', '#7E2D3A', '#D9A441'],  } },
  nikhil: { role: 'customer', skin: P.skin[2], top: '#9DB4CF', bottom: '#4A4D57', hair: 'side', glasses: true, outfit: 'shirt', watch: true, rich: { print: 'stripe', printColor: '#B7CADF', pen: true, watchStrap: '#6E3A2A' } },
  arjun: { role: 'customer', skin: P.skin[0], top: '#6E8B7A', bottom: P.denim[2], hair: 'short', hairColor: '#241B17', outfit: 'jacket', accent: '#F2F0EA', rich: { jeans: true } },
  sharmaji: { role: 'customer', skin: P.skin[0], top: '#E2D6C3', bottom: '#EDE7DB', hair: 'grey', mustache: true, glasses: true, outfit: 'kurta', shoes: '#6E4A3A', rich: { watch: true, watchStrap: '#6E3A2A',  } },
  // "Your First Week in a Store": Rohit as he arrives (own clothes, backpack, no badge yet), and people around him
  rohitday1: { role: 'customer', skin: P.skin[1], top: '#A9C3DB', bottom: '#2B3445', hair: 'short', glasses: true, watch: true, outfit: 'shirt', backpack: '#7E2D3A', shoes: '#15171C', rich: { watchStrap: '#2B2F38' } },
  rohitin: { role: 'customer', skin: P.skin[1], top: '#A9C3DB', bottom: '#2B3445', hair: 'short', glasses: true, watch: true, outfit: 'shirt', shoes: '#15171C', rich: { watchStrap: '#2B2F38' } },
  rohitinterview: { role: 'customer', skin: P.skin[1], top: '#ECECE5', bottom: '#2B3445', hair: 'short', glasses: true, watch: true, outfit: 'shirt', shoes: '#15171C', rich: { watchStrap: '#2B2F38' } },
  sir: { role: 'customer', skin: P.skin[0], top: '#B9AE96', bottom: '#5A5048', hair: 'grey', mustache: true, glasses: true, outfit: 'shirt', watch: true, shoes: '#4A3428', rich: { print: 'check', printColor: '#A39878', pen: true, watchStrap: '#4A3428' } },
  nehafirst: { role: 'customer', female: true, skin: P.skin[1], top: '#D9A441', bottom: '#3A3D45', hair: 'ponytail', outfit: 'shirt', rich: { print: 'check', printColor: '#C8923A' } },
  guard: { role: 'customer', skin: P.skin[0], top: '#66758A', bottom: '#2B2F38', hair: 'short', mustache: true, outfit: 'shirt', cap: '#2F3A4A', shoes: '#15171C' },
  maa: { role: 'customer', female: true, skin: P.skin[1], top: '#8FA89A', bottom: '#E6DCCB', hair: 'bun', hairColor: '#8D8780', outfit: 'kurti', accent: '#E8C27A', dupatta: '#F1E3C8', bindi: true, earrings: true, rich: { print: 'buti', printColor: '#E9DDBE', bangles: ['#D9A441', '#7E2D3A', '#D9A441'],  } },
  nikhilday1: { role: 'customer', skin: P.skin[2], top: '#F4F4EE', bottom: '#2B3445', hair: 'side', glasses: true, outfit: 'shirt', watch: true, tie: '#33507A', shoes: '#15171C', rich: { pen: true, watchStrap: '#6E3A2A' } }, // the shirt and tie from lesson 6
  // premium clients (luxury lessons, course 12): jewel tones, ivory, camel, navy; gold accents; no logos
  malini: { role: 'customer', premium: true, female: true, skin: P.skin[1], top: '#1F5C4A', bottom: '#E8DCC6', hair: 'bun', hairColor: '#A39C93', outfit: 'kurti', accent: '#C9A24B', dupatta: '#D8B46A', bindi: true, earrings: true, necklace: '#F2EEE6', handbag: '#7A4A2A', shoes: '#5A3A2A' },
  tanvi: { role: 'customer', premium: true, female: true, skin: P.skin[0], top: '#B98E62', bottom: '#2B2F38', hair: 'bob', hairColor: '#2A1F1A', outfit: 'jacket', accent: '#F4EFE6', earrings: true, watch: true, necklace: '#C9A24B', handbag: '#15171C', shoes: '#15171C' },
  devika: { role: 'customer', premium: true, female: true, skin: P.skin[2], top: '#B0284F', bottom: '#F1E3C8', hair: 'long', outfit: 'kurti', accent: '#D8B46A', dupatta: '#E2734A', bindi: true, earrings: true, necklace: '#D8B46A', handbag: '#F1E3C8', shoes: '#B0284F' },
  aditya: { role: 'customer', premium: true, skin: P.skin[2], top: '#1E2A44', bottom: '#1E2A44', hair: 'short', hairColor: '#1C1612', outfit: 'jacket', accent: '#F4F4F0', beard: 'stubble', watch: true, pocketSquare: '#8C2F39', shoes: '#3A2A22' },
  mehraji: { role: 'customer', premium: true, skin: P.skin[0], top: '#F1ECE2', bottom: '#F6F2EA', hair: 'grey', mustache: true, glasses: true, outfit: 'kurta', watch: true, shoes: '#6E4A3A' },
  varun: { role: 'customer', premium: true, skin: P.skin[1], top: '#3A3D45', bottom: '#4B5D7C', hair: 'curly', hairColor: '#2A1F1A', outfit: 'jacket', accent: '#15171C', beard: 'stubble', glasses: true, watch: true, shoes: '#15171C' },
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
  malini: { name: 'Malini', note: 'Senior client · emerald silk, pearls' },
  tanvi: { name: 'Tanvi', note: 'Young professional · camel blazer' },
  devika: { name: 'Devika', note: 'Bride-to-be · rani pink, gold' },
  aditya: { name: 'Aditya', note: 'Business client · navy suit' },
  mehraji: { name: 'Mehra ji', note: 'Senior patron · ivory kurta' },
  varun: { name: 'Varun', note: 'Collector · charcoal jacket' },
};

export const DEFAULT_CAST = { associate: 'ritu', customer: 'meera' };

// A cast member playing the store manager: same face, in a blazer over a white shirt.
export const managerLook = (s: PersonStyle): PersonStyle => ({ ...s, role: 'associate', outfit: 'jacket', top: '#2B3445', bottom: '#2B3445', accent: '#F2F0EA' });

// Drawing style for every scene (owner's pick: soft flat).
export const PERSON_VARIANT: Variant = 'soft';
