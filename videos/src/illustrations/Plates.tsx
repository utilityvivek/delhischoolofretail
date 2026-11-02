import React from 'react';
import { P } from './palette';
import {
  FLOOR, Entrance, Rack, FoldTable, ShoeWall, Gondola, TvWall, DemoTable, LuggageWall, ApplianceWall, FrameWall, OpticalCounter,
  BillingCounter, HelpDesk, HangSign, AisleShelf, Mannequin, GarmentRail, Sofa, BrandPoster, WashingMachine, Fridge, Cubbies,
  SneakerWall, FittingPouf, BeautyWall, BeautyCounter, TesterTable, CheckoutLane, ImpulseRack, HeadphoneWall, CrockeryWall,
  PendantLamp, TeeTable, VitrineWall, DisplayCounter, SeatingCorner, StockDoor, TrialRooms, BoxShelf, Trolley,
} from './Fixtures';

// Store plates (owner request: a background for every retail format). One set, `plate`, with a recipe per
// store type: wall and floor tints, back fixtures, front counters (drawn over the associate), the actors'
// usual spots and a wall poster. Built from the existing fixtures plus a generic kit below: wall shelves
// for any product kind, glass cases, pegboards, produce crates, a chiller wall, a cafe counter and menu
// board, furniture, beds, plants, paint swatches and instruments. Brand-free (no real brands), house style.

const GOLD = '#C9A24B';
const WOOD = '#B89A72';
const DARKWOOD = '#5A4636';

// ---------- art directions (set B): each changes walls, ceiling, floor and the finishes of the generic fixtures
export type Art = {
  name: string; wall: string; floor: string;
  wallFx: 'slats' | 'tiles' | 'brick' | 'panels' | 'arches' | 'concrete' | 'blocks' | 'wash' | 'none';
  ceiling: 'track' | 'ducts' | 'cove' | 'chandelier' | 'neon' | 'beams' | 'pendants' | 'panels';
  floorFx: 'planks' | 'concrete' | 'checker' | 'terrazzo' | 'tile' | 'gloss';
  fx: string; fx2?: string; // treatment colours
  wood: string; dark: string; shelfBack: string; header: string; headerText: string; caseBase: string; counter: string;
};
export const ART: Record<string, Art> = {
  noir: { name: 'Noir', wall: '#2A2B31', floor: '#3A2E26', wallFx: 'wash', ceiling: 'track', floorFx: 'planks', fx: '#F6D9A0', wood: '#C9A24B', dark: '#15171C', shelfBack: '#34353D', header: '#15171C', headerText: '#C9A24B', caseBase: '#15171C', counter: '#24252B' },
  industrial: { name: 'Industrial', wall: '#B9BAB6', floor: '#9A9B98', wallFx: 'concrete', ceiling: 'ducts', floorFx: 'concrete', fx: '#A9AAA6', wood: '#2B2D33', dark: '#15171C', shelfBack: '#C9CAC6', header: '#15171C', headerText: '#E2734A', caseBase: '#2B2D33', counter: '#3A3D45' },
  terracotta: { name: 'Terracotta', wall: '#D88A68', floor: '#EFE3D2', wallFx: 'arches', ceiling: 'beams', floorFx: 'tile', fx: '#C4704D', fx2: '#F3E6D6', wood: '#8C5A3C', dark: '#5A3626', shelfBack: '#F3E6D6', header: '#5A3626', headerText: '#F3E6D6', caseBase: '#8C5A3C', counter: '#F3E6D6' },
  fresh: { name: 'Fresh market', wall: '#F7F8F6', floor: '#E7E9E4', wallFx: 'tiles', ceiling: 'panels', floorFx: 'checker', fx: '#DDE2DC', fx2: '#2F8F4E', wood: '#2F8F4E', dark: '#1F5C3A', shelfBack: '#FFFFFF', header: '#2F8F4E', headerText: '#FFFFFF', caseBase: '#2F8F4E', counter: '#FFFFFF' },
  pastel: { name: 'Pastel', wall: '#F6E3E6', floor: '#F2EEE8', wallFx: 'blocks', ceiling: 'cove', floorFx: 'terrazzo', fx: '#CFE8DD', fx2: '#F3D6B8', wood: '#E9B7C1', dark: '#C77E92', shelfBack: '#FFF7F2', header: '#7FB5A0', headerText: '#FFFFFF', caseBase: '#E9B7C1', counter: '#FFF7F2' },
  tech: { name: 'Tech', wall: '#1B2233', floor: '#2A3246', wallFx: 'none', ceiling: 'neon', floorFx: 'gloss', fx: '#43E0F0', fx2: '#C5F82A', wood: '#E6E8EC', dark: '#0F1420', shelfBack: '#232C40', header: '#0F1420', headerText: '#43E0F0', caseBase: '#0F1420', counter: '#E6E8EC' },
  nordic: { name: 'Nordic', wall: '#F4F1EA', floor: '#DAD8D2', wallFx: 'slats', ceiling: 'pendants', floorFx: 'planks', fx: '#E2D3B8', wood: '#D9C29C', dark: '#9C8564', shelfBack: '#FAF8F3', header: '#3A3D45', headerText: '#F4F1EA', caseBase: '#D9C29C', counter: '#FAF8F3' },
  heritage: { name: 'Heritage', wall: '#5E1F2B', floor: '#4A3426', wallFx: 'panels', ceiling: 'chandelier', floorFx: 'planks', fx: '#C9A24B', wood: '#C9A24B', dark: '#3A2418', shelfBack: '#6E2A36', header: '#3A2418', headerText: '#E8C27A', caseBase: '#3A2418', counter: '#F3E6D6' },
  bold: { name: 'Bold', wall: '#F3F0E8', floor: '#DCD6CA', wallFx: 'blocks', ceiling: 'track', floorFx: 'tile', fx: '#E0A33A', fx2: '#2E7D7A', wood: '#2E7D7A', dark: '#15171C', shelfBack: '#FFFFFF', header: '#15171C', headerText: '#E0A33A', caseBase: '#2E7D7A', counter: '#FFFFFF' },
};
const DEFAULT_ART = { wood: '#B89A72', dark: '#5A4636', shelfBack: '#EFEAE2', header: '#5A4636', headerText: '#F3E1B8', caseBase: '#5A4636', counter: '#F2EEE6' };
const ArtCtx = React.createContext<Art | null>(null);
const useArt = () => React.useContext(ArtCtx) ?? DEFAULT_ART;
// set B: the art direction each store type gets in the second catalogue
export const ART_FOR: Record<string, string> = {
  'fashion-apparel': 'bold', 'ethnic-wear': 'heritage', 'kids-wear': 'pastel', 'menswear-formal': 'noir', 'denim-store': 'industrial', 'innerwear': 'pastel',
  'sportswear': 'industrial', 'footwear': 'bold', 'trial-rooms': 'nordic', 'luggage': 'industrial', 'watches': 'noir', 'leather-goods': 'terracotta',
  'fine-jewellery': 'heritage', 'fashion-jewellery': 'pastel', 'eyewear': 'nordic', 'perfumery': 'noir', 'beauty-cosmetics': 'pastel', 'salon-products': 'fresh',
  'consumer-electronics': 'tech', 'mobile-store': 'tech', 'laptops': 'tech', 'large-appliances': 'nordic', 'kitchen-appliances': 'bold', 'gadgets-audio': 'tech',
  'camera-store': 'noir', 'hypermarket-checkout': 'fresh', 'supermarket-aisle': 'fresh', 'fresh-produce': 'fresh', 'dairy-frozen': 'fresh', 'staples-aisle': 'terracotta',
  'gourmet-deli': 'noir', 'bakery': 'terracotta', 'cafe-qsr': 'industrial', 'sweets-counter': 'heritage', 'beverages': 'bold', 'homeware': 'nordic',
  'furniture': 'terracotta', 'home-furnishing': 'nordic', 'home-decor': 'terracotta', 'home-improvement': 'industrial', 'hardware-tools': 'industrial', 'garden-plants': 'terracotta',
  'pharmacy': 'fresh', 'wellness': 'nordic', 'books-stationery': 'heritage', 'toys-games': 'pastel', 'sports-equipment': 'bold', 'pet-store': 'pastel',
  'music-instruments': 'industrial', 'gifts-cards': 'pastel', 'department-store': 'heritage', 'convenience-store': 'tech', 'help-desk': 'bold',
};
type Kind = 'box' | 'jar' | 'bottle' | 'book' | 'can' | 'cloth' | 'shoebox' | 'pot' | 'perfume' | 'cake' | 'bread' | 'paint' | 'pack'
  | 'jewel' | 'toy' | 'gadget' | 'phone' | 'laptop' | 'cup' | 'tin' | 'pharma' | 'sweet' | 'cushion' | 'lamp' | 'frame' | 'ball'
  | 'card' | 'shoe' | 'tool' | 'petfood' | 'camera' | 'watch' | 'bag';
const TONES = ['#C9785B', '#4B5D7C', '#D9A441', '#6E8B7A', '#B4677A', '#8C6A4F', '#2F3A4A', '#E2734A', '#9DB4CF', '#7E2D3A', '#A3B18A', '#E6DCCB'];
const tone = (k: number, set = TONES) => set[((k % set.length) + set.length) % set.length];
const ITEM_W: Record<Kind, number> = {
  box: 46, jar: 40, bottle: 30, book: 16, can: 34, cloth: 70, shoebox: 76, pot: 64, perfume: 34, cake: 80, bread: 62, paint: 50, pack: 40,
  jewel: 60, toy: 50, gadget: 46, phone: 42, laptop: 96, cup: 40, tin: 52, pharma: 36, sweet: 44, cushion: 62, lamp: 62, frame: 64, ball: 46,
  card: 36, shoe: 76, tool: 40, petfood: 50, camera: 56, watch: 44, bag: 66,
};

// one product, standing on a surface at y (it rises above y)
const Item: React.FC<{ kind: Kind; x: number; y: number; k: number }> = ({ kind, x, y, k }) => {
  const c = tone(k);
  const o = { stroke: 'rgba(21,23,28,0.14)', strokeWidth: 2 };
  switch (kind) {
    case 'box': return <g><rect x={x} y={y - 44 - (k % 3) * 6} width={38} height={44 + (k % 3) * 6} rx={4} fill={c} {...o} /><rect x={x + 4} y={y - 30} width={30} height={8} rx={2} fill="rgba(255,255,255,0.5)" /></g>;
    case 'pack': return <g><rect x={x} y={y - 66} width={32} height={66} rx={3} fill={c} {...o} /><circle cx={x + 16} cy={y - 40} r={9} fill="rgba(255,255,255,0.55)" /></g>;
    case 'jar': return <g><rect x={x + 2} y={y - 40} width={32} height={40} rx={8} fill={c} {...o} /><rect x={x + 4} y={y - 50} width={28} height={12} rx={3} fill={P.ink} /></g>;
    case 'bottle': return <g><rect x={x + 3} y={y - 52} width={22} height={52} rx={7} fill={c} {...o} /><rect x={x + 9} y={y - 66} width={10} height={16} rx={3} fill={tone(k + 3)} /></g>;
    case 'perfume': return <g><rect x={x + 2} y={y - 40} width={28} height={40} rx={6} fill="rgba(226,234,236,0.9)" stroke={tone(k, ['#C9A24B', '#B4677A', '#8C6A4F'])} strokeWidth={3} /><rect x={x + 6} y={y - 30} width={20} height={22} rx={4} fill={tone(k, ['#F3E1B8', '#E9C9C3', '#D9C9B4'])} /><rect x={x + 9} y={y - 52} width={14} height={12} rx={3} fill={GOLD} /></g>;
    case 'book': { const h = 56 + (k % 4) * 8; return <rect x={x} y={y - h} width={14} height={h} rx={2} fill={c} {...o} />; }
    case 'can': return <g><rect x={x} y={y - 46} width={30} height={46} rx={4} fill={c} {...o} /><rect x={x} y={y - 34} width={30} height={14} fill="rgba(255,255,255,0.5)" /></g>;
    case 'tin': return <g><rect x={x} y={y - 34} width={46} height={34} rx={6} fill={c} {...o} /><rect x={x - 2} y={y - 40} width={50} height={8} rx={3} fill={tone(k + 5)} /></g>;
    case 'paint': return <g><rect x={x} y={y - 54} width={44} height={54} rx={5} fill="#D7DADF" {...o} /><rect x={x} y={y - 40} width={44} height={22} fill={c} /><path d={`M${x + 4} ${y - 54} Q${x + 22} ${y - 72} ${x + 40} ${y - 54}`} stroke={P.steel} strokeWidth={3} fill="none" /></g>;
    case 'cloth': return <g>{[0, 1, 2].map((i) => <rect key={i} x={x} y={y - 16 - i * 15} width={62} height={15} rx={4} fill={tone(k + i)} {...o} />)}</g>;
    case 'cushion': return <rect x={x} y={y - 52} width={54} height={52} rx={14} fill={c} {...o} />;
    case 'shoebox': return <g><rect x={x} y={y - 34} width={70} height={34} rx={3} fill={tone(k, ['#E6DCCB', '#D8D0C2', '#2F3A4A', '#C9785B'])} {...o} /><rect x={x} y={y - 34} width={70} height={9} rx={3} fill="rgba(21,23,28,0.15)" /></g>;
    case 'shoe': return <path d={`M${x} ${y} L${x} ${y - 22} Q${x + 20} ${y - 30} ${x + 34} ${y - 22} L${x + 66} ${y - 12} Q${x + 70} ${y} ${x + 66} ${y} Z`} fill={c} {...o} />;
    case 'pot': return <g><path d={`M${x + 8} ${y - 34} L${x + 52} ${y - 34} L${x + 46} ${y} L${x + 14} ${y} Z`} fill={tone(k, ['#C9785B', '#E6DCCB', '#2F3A4A'])} /><circle cx={x + 30} cy={y - 56} r={22} fill={tone(k, ['#6E8B7A', '#7FA36B', '#4F7A5A'])} /><circle cx={x + 18} cy={y - 44} r={14} fill={tone(k + 1, ['#6E8B7A', '#7FA36B', '#4F7A5A'])} /></g>;
    case 'cake': return <g><rect x={x + 6} y={y - 8} width={64} height={8} rx={3} fill="#E6DCCB" /><rect x={x + 10} y={y - 46} width={56} height={38} rx={8} fill={tone(k, ['#F3E1B8', '#E9C9C3', '#8C6A4F', '#F6F2EA'])} /><rect x={x + 10} y={y - 30} width={56} height={6} fill={tone(k + 1, ['#B4677A', '#C9785B', '#F6F2EA'])} /><circle cx={x + 38} cy={y - 50} r={6} fill="#B4492F" /></g>;
    case 'bread': return <ellipse cx={x + 30} cy={y - 16} rx={28} ry={16} fill={tone(k, ['#C9934E', '#B07A3E', '#D9A96A'])} {...o} />;
    case 'sweet': return <g>{[0, 1, 2].map((i) => <circle key={i} cx={x + 8 + i * 13} cy={y - 8} r={7} fill={tone(k + i, ['#F3E1B8', '#E2734A', '#F6F2EA', '#D9A441', '#B4677A'])} {...o} />)}<circle cx={x + 21} cy={y - 20} r={7} fill={tone(k + 4, ['#F3E1B8', '#E2734A', '#F6F2EA', '#D9A441'])} {...o} /></g>;
    case 'jewel': return <g><path d={`M${x + 6} ${y} L${x + 30} ${y - 54} L${x + 54} ${y} Z`} fill="#2E2A33" /><path d={`M${x + 18} ${y - 34} Q${x + 30} ${y - 14} ${x + 42} ${y - 34}`} stroke={GOLD} strokeWidth={4} fill="none" /><circle cx={x + 30} cy={y - 21} r={5} fill={tone(k, ['#E2734A', '#4B9A7C', '#9DB4CF'])} /></g>;
    case 'watch': return <g><rect x={x + 16} y={y - 50} width={12} height={50} rx={4} fill={tone(k, ['#3A2A22', '#15171C', '#C9C3B8'])} /><circle cx={x + 22} cy={y - 26} r={14} fill={GOLD} /><circle cx={x + 22} cy={y - 26} r={10} fill={k % 2 ? '#F6F3EC' : '#1F2633'} /></g>;
    case 'bag': return <g><path d={`M${x + 18} ${y - 44} Q${x + 33} ${y - 66} ${x + 48} ${y - 44}`} stroke={c} strokeWidth={5} fill="none" /><path d={`M${x + 6} ${y - 44} L${x + 60} ${y - 44} L${x + 64} ${y} L${x + 2} ${y} Z`} fill={c} {...o} /><rect x={x + 28} y={y - 30} width={10} height={7} rx={2} fill={GOLD} /></g>;
    case 'toy': return k % 3 === 0 ? <g><rect x={x} y={y - 40} width={40} height={40} rx={6} fill={c} {...o} /><text x={x + 20} y={y - 12} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={24} fill="#fff">{'ABC'[k % 3]}</text></g>
      : k % 3 === 1 ? <circle cx={x + 22} cy={y - 22} r={22} fill={c} {...o} />
      : <g><circle cx={x + 22} cy={y - 22} r={20} fill="#B07A3E" /><circle cx={x + 22} cy={y - 50} r={14} fill="#B07A3E" /><circle cx={x + 12} cy={y - 62} r={6} fill="#B07A3E" /><circle cx={x + 32} cy={y - 62} r={6} fill="#B07A3E" /></g>;
    case 'ball': return <g><circle cx={x + 22} cy={y - 22} r={22} fill={tone(k, ['#F6F2EA', '#E2734A', '#D9A441'])} {...o} /><path d={`M${x + 4} ${y - 30} Q${x + 22} ${y - 10} ${x + 40} ${y - 30}`} stroke={P.ink} strokeWidth={2} fill="none" /></g>;
    case 'gadget': return k % 2 ? <g><path d={`M${x + 4} ${y - 18} Q${x + 22} ${y - 58} ${x + 40} ${y - 18}`} stroke={c} strokeWidth={7} fill="none" /><rect x={x} y={y - 22} width={12} height={20} rx={5} fill={c} /><rect x={x + 32} y={y - 22} width={12} height={20} rx={5} fill={c} /></g>
      : <g><rect x={x + 4} y={y - 50} width={36} height={50} rx={5} fill="#E6E8EC" {...o} /><rect x={x + 10} y={y - 44} width={24} height={30} rx={3} fill={c} /></g>;
    case 'phone': return <g><rect x={x + 4} y={y - 60} width={30} height={56} rx={6} fill={P.ink} /><rect x={x + 7} y={y - 55} width={24} height={44} rx={3} fill={tone(k, ['#9DB4CF', '#C5F82A', '#E2734A', '#6E8B7A'])} /><rect x={x} y={y - 4} width={38} height={4} rx={2} fill={P.steel} /></g>;
    case 'laptop': return <g><rect x={x + 8} y={y - 56} width={74} height={50} rx={4} fill={P.ink} /><rect x={x + 13} y={y - 51} width={64} height={40} rx={2} fill={tone(k, ['#9DB4CF', '#6E8B7A', '#4B5D7C'])} /><path d={`M${x} ${y - 6} L${x + 90} ${y - 6} L${x + 84} ${y} L${x + 6} ${y} Z`} fill={P.steel} /></g>;
    case 'camera': return <g><rect x={x} y={y - 34} width={50} height={34} rx={6} fill={P.ink} /><rect x={x + 8} y={y - 42} width={16} height={8} rx={2} fill={P.ink} /><circle cx={x + 28} cy={y - 17} r={11} fill="#3A4558" stroke={P.steel} strokeWidth={3} /></g>;
    case 'cup': return <g><rect x={x + 2} y={y - 32} width={28} height={32} rx={5} fill={c} {...o} /><path d={`M${x + 30} ${y - 26} q10 2 0 14`} stroke={c} strokeWidth={4} fill="none" /></g>;
    case 'lamp': return <g><path d={`M${x + 10} ${y - 70} L${x + 46} ${y - 70} L${x + 54} ${y - 40} L${x + 2} ${y - 40} Z`} fill={tone(k, ['#F3E1B8', '#E6DCCB', '#D9A441'])} {...o} /><rect x={x + 25} y={y - 40} width={6} height={30} fill={GOLD} /><rect x={x + 14} y={y - 10} width={28} height={10} rx={3} fill={GOLD} /></g>;
    case 'frame': return <g><rect x={x} y={y - 64} width={56} height={64} rx={3} fill={tone(k, [GOLD, P.ink, '#8C6A4F'])} /><rect x={x + 7} y={y - 57} width={42} height={50} fill={tone(k + 2, ['#9DB4CF', '#A3B18A', '#E9C9C3'])} /></g>;
    case 'card': return <g><rect x={x} y={y - 44} width={30} height={44} rx={2} fill="#F6F2EA" {...o} /><circle cx={x + 15} cy={y - 26} r={8} fill={c} /></g>;
    case 'pharma': return <g><rect x={x} y={y - 30 - (k % 2) * 10} width={30} height={30 + (k % 2) * 10} rx={3} fill="#F6F7F9" {...o} /><rect x={x + 11} y={y - 24} width={8} height={18} fill={tone(k, ['#2F8F4E', '#4B5D7C', '#E5484D'])} /><rect x={x + 6} y={y - 19} width={18} height={8} fill={tone(k, ['#2F8F4E', '#4B5D7C', '#E5484D'])} /></g>;
    case 'petfood': return <g><path d={`M${x + 4} ${y} L${x + 2} ${y - 56} L${x + 44} ${y - 56} L${x + 42} ${y} Z`} fill={c} {...o} /><circle cx={x + 23} cy={y - 30} r={10} fill="rgba(255,255,255,0.6)" /></g>;
    case 'tool': return <g><rect x={x + 16} y={y - 50} width={6} height={50} fill={WOOD} /><rect x={x + 6} y={y - 58} width={26} height={12} rx={3} fill={P.steel} /></g>;
  }
};

// Wall shelving holding any product kind: back panel, optional header, `rows` shelves.
export const WallShelves: React.FC<{ x: number; width?: number; rows?: number; kind: Kind; top?: number; back?: string; header?: string; dark?: boolean; seed?: number }> = ({ x, width = 600, rows = 4, kind, top = FLOOR - 640, back: backIn, header, dark, seed = 0 }) => {
  const t = useArt();
  const back = backIn ?? t.shelfBack;
  const h0 = header ? 64 : 20;
  const gap = (FLOOR - 40 - top - h0) / rows;
  const iw = ITEM_W[kind];
  const n = Math.max(1, Math.floor((width - 24) / iw));
  return (
    <g>
      <rect x={x} y={top} width={width} height={FLOOR - 20 - top} rx={8} fill={back} />
      {header ? <g><rect x={x} y={top} width={width} height={52} rx={8} fill={dark ? P.ink : t.header} /><text x={x + width / 2} y={top + 35} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={24} letterSpacing={4} fill={dark ? P.lime : t.headerText}>{header}</text></g> : null}
      {Array.from({ length: rows }, (_, r) => {
        const y = top + h0 + gap * (r + 1);
        return (
          <g key={r}>
            {Array.from({ length: n }, (_, i) => <Item key={i} kind={kind} x={x + 14 + i * iw + (iw - (ITEM_W[kind] - 6)) / 2} y={y - 4} k={i + r * 3 + seed} />)}
            <rect x={x - 6} y={y - 4} width={width + 12} height={10} rx={3} fill={dark ? '#3A3D45' : t.wood} />
          </g>
        );
      })}
    </g>
  );
};

// Pegboard with hanging items (accessories, phone cases, tools, cards).
export const PegWall: React.FC<{ x: number; width?: number; kind?: 'card' | 'tool' | 'gadget'; header?: string }> = ({ x, width = 480, kind = 'card', header }) => {
  const top = FLOOR - 600, cols = Math.floor(width / 70), rows = 4;
  return (
    <g>
      <rect x={x} y={top} width={width} height={480} rx={8} fill="#E8DCC6" />
      {Array.from({ length: 12 }, (_, r) => Array.from({ length: Math.floor(width / 30) }, (_, c) => <circle key={`${r}-${c}`} cx={x + 15 + c * 30} cy={top + 20 + r * 38} r={3} fill="rgba(21,23,28,0.12)" />))}
      {header ? <g><rect x={x} y={top - 54} width={width} height={50} rx={8} fill={P.ink} /><text x={x + width / 2} y={top - 20} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={24} letterSpacing={4} fill={P.lime}>{header}</text></g> : null}
      {Array.from({ length: rows * cols }, (_, i) => {
        const cx = x + 20 + (i % cols) * 70, cy = top + 40 + Math.floor(i / cols) * 112;
        return (
          <g key={i}>
            <line x1={cx + 20} y1={cy} x2={cx + 20} y2={cy + 14} stroke={P.steel} strokeWidth={3} />
            {kind === 'card' ? <g><rect x={cx + 2} y={cy + 12} width={36} height={58} rx={4} fill="#F6F2EA" stroke="rgba(21,23,28,0.14)" strokeWidth={2} /><rect x={cx + 8} y={cy + 22} width={24} height={30} rx={3} fill={tone(i)} /></g>
              : kind === 'tool' ? <Item kind="tool" x={cx} y={cy + 76} k={i} />
              : <Item kind="gadget" x={cx} y={cy + 70} k={i} />}
          </g>
        );
      })}
    </g>
  );
};

// Display table (wood top, legs) with products on top.
export const DisplayTable: React.FC<{ x: number; width?: number; kind: Kind; seed?: number }> = ({ x, width = 360, kind, seed = 0 }) => {
  const t = useArt();
  const top = FLOOR - 190, iw = ITEM_W[kind], n = Math.max(1, Math.floor((width - 30) / iw));
  return (
    <g>
      <rect x={x + 20} y={top + 20} width={14} height={170} fill={t.dark} />
      <rect x={x + width - 34} y={top + 20} width={14} height={170} fill={t.dark} />
      {Array.from({ length: n }, (_, i) => <Item key={i} kind={kind} x={x + 16 + i * iw} y={top} k={i + seed} />)}
      <rect x={x} y={top} width={width} height={22} rx={6} fill={t.wood} />
    </g>
  );
};

// Glass-topped service case on a base: bakery, sweets, jewellery, phones, pharmacy counter.
export const GlassCase: React.FC<{ x: number; width?: number; kind: Kind; base?: string; header?: string }> = ({ x, width = 460, kind, base: baseIn }) => {
  const t = useArt();
  const base = baseIn ?? t.caseBase;
  const top = FLOOR - 260, iw = ITEM_W[kind], n = Math.max(1, Math.floor((width - 30) / iw));
  return (
    <g>
      <rect x={x} y={top + 110} width={width} height={150} rx={8} fill={base} />
      <rect x={x} y={top} width={width} height={114} rx={8} fill="rgba(226,234,236,0.6)" stroke="#BFC9CC" strokeWidth={3} />
      {Array.from({ length: n }, (_, i) => <Item key={i} kind={kind} x={x + 16 + i * iw} y={top + 96} k={i + 1} />)}
      <rect x={x + 6} y={top + 96} width={width - 12} height={8} rx={3} fill="#EADFCB" />
      <path d={`M${x + 30} ${top + 10} L${x + 80} ${top + 90}`} stroke="rgba(255,255,255,0.8)" strokeWidth={6} strokeLinecap="round" />
      <rect x={x - 8} y={top - 10} width={width + 16} height={14} rx={5} fill={base} />
    </g>
  );
};

// Fresh produce: tiered, tilted crates of fruit or vegetables.
export const Crates: React.FC<{ x: number; width?: number }> = ({ x, width = 520 }) => {
  const n = Math.floor(width / 130);
  const fruit = [['#E5484D', '#D9A441'], ['#7FA36B', '#4F7A5A'], ['#E2734A', '#D9A441'], ['#8E3B46', '#B4677A'], ['#D9A441', '#F3E1B8']];
  return (
    <g>
      {[0, 1].map((tier) => Array.from({ length: n }, (_, i) => {
        const cx = x + i * 130, y = FLOOR - 120 - tier * 150;
        const [a, b] = fruit[(i + tier * 2) % fruit.length];
        return (
          <g key={`${tier}-${i}`}>
            {Array.from({ length: 6 }, (_, j) => <circle key={j} cx={cx + 22 + (j % 3) * 38} cy={y - 14 - Math.floor(j / 3) * 20} r={18} fill={j % 2 ? a : b} />)}
            <path d={`M${cx} ${y - 10} L${cx + 122} ${y - 10} L${cx + 116} ${y + 50} L${cx + 6} ${y + 50} Z`} fill={WOOD} stroke="#9C7D55" strokeWidth={3} />
            <rect x={cx + 36} y={y + 10} width={50} height={20} rx={4} fill="#F6F2EA" />
          </g>
        );
      }))}
      <rect x={x - 10} y={FLOOR - 70} width={n * 130 + 10} height={66} fill="#8C6A4F" />
    </g>
  );
};

// Chiller wall: glass doors with bottles and packs, light strip on top.
export const ChillerWall: React.FC<{ x: number; doors?: number; header?: string }> = ({ x, doors = 4, header = 'DAIRY · CHILLED' }) => {
  const top = FLOOR - 620, dw = 150;
  return (
    <g>
      <rect x={x} y={top - 50} width={doors * dw + 20} height={50} rx={8} fill={P.ink} />
      <text x={x + (doors * dw + 20) / 2} y={top - 16} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={24} letterSpacing={4} fill={P.lime}>{header}</text>
      <rect x={x} y={top} width={doors * dw + 20} height={FLOOR - top - 10} rx={8} fill="#D7DADF" />
      {Array.from({ length: doors }, (_, d) => (
        <g key={d}>
          <rect x={x + 10 + d * dw} y={top + 10} width={dw - 10} height={FLOOR - top - 40} rx={6} fill="#EAF3F7" stroke="#B9C6CC" strokeWidth={3} />
          {[0, 1, 2, 3].map((r) => (
            <g key={r}>
              {Array.from({ length: 4 }, (_, i) => <Item key={i} kind={(d + r) % 2 ? 'bottle' : 'pack'} x={x + 18 + d * dw + i * 32} y={top + 130 + r * 130} k={d + r + i} />)}
              <rect x={x + 14 + d * dw} y={top + 130 + r * 130} width={dw - 18} height={5} fill="#B9C6CC" />
            </g>
          ))}
          <rect x={x + dw * (d + 1) - 24} y={top + 230} width={6} height={90} rx={3} fill={P.steel} />
          <path d={`M${x + 24 + d * dw} ${top + 30} L${x + 60 + d * dw} ${top + 200}`} stroke="rgba(255,255,255,0.8)" strokeWidth={6} strokeLinecap="round" />
        </g>
      ))}
    </g>
  );
};

// Chalk-style menu board on the wall.
export const MenuBoard: React.FC<{ x: number; y?: number; width?: number; title?: string }> = ({ x, y = FLOOR - 640, width = 420, title = 'MENU' }) => (
  <g>
    <rect x={x} y={y} width={width} height={250} rx={10} fill="#2B2F38" stroke={DARKWOOD} strokeWidth={8} />
    <text x={x + width / 2} y={y + 50} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={30} letterSpacing={6} fill="#F3E1B8">{title}</text>
    {[0, 1, 2, 3, 4].map((i) => <g key={i}><rect x={x + 30} y={y + 80 + i * 32} width={width * 0.5} height={8} rx={4} fill="rgba(246,242,234,0.7)" /><rect x={x + width - 90} y={y + 80 + i * 32} width={56} height={8} rx={4} fill="rgba(197,248,42,0.8)" /></g>)}
  </g>
);

// Cafe / QSR counter: coffee machine, cups, a small pastry case and a POS.
export const CafeCounter: React.FC<{ x: number; width?: number }> = ({ x, width = 560 }) => {
  const t = useArt();
  const top = FLOOR - 250;
  return (
    <g>
      <rect x={x + width - 150} y={top - 120} width={120} height={120} rx={10} fill="#3A3D45" />
      <rect x={x + width - 136} y={top - 100} width={92} height={40} rx={6} fill={P.steel} />
      <rect x={x + width - 104} y={top - 56} width={12} height={20} fill={P.ink} />
      {[0, 1, 2].map((i) => <Item key={i} kind="cup" x={x + width - 290 + i * 40} y={top} k={i + 2} />)}
      <rect x={x + 30} y={top - 90} width={190} height={90} rx={8} fill="rgba(226,234,236,0.7)" stroke="#BFC9CC" strokeWidth={3} />
      {[0, 1, 2].map((i) => <Item key={i} kind={i % 2 ? 'bread' : 'cake'} x={x + 36 + i * 56} y={top - 8} k={i} />)}
      <rect x={x} y={top} width={width} height={250} rx={10} fill={t.wood} />
      <rect x={x} y={top} width={width} height={18} rx={6} fill={t.dark} />
      <rect x={x + 30} y={top + 60} width={width - 60} height={8} fill="rgba(90,70,54,0.4)" />
    </g>
  );
};

// Furniture showroom vignette: rug, sofa (with side table), floor lamp and a framed print.
export const Lounge: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <ellipse cx={x + 230} cy={FLOOR - 6} rx={300} ry={22} fill="#D9C9B4" />
    <Sofa x={x + 40} width={360} />
    <g transform={`translate(${x - 40} 0)`}>
      <rect x={20} y={FLOOR - 330} width={6} height={326} fill={P.inkSoft} />
      <path d={`M-14 ${FLOOR - 330} L60 ${FLOOR - 330} L46 ${FLOOR - 380} L0 ${FLOOR - 380} Z`} fill="#F3E1B8" />
    </g>
    <Item kind="frame" x={x + 180} y={FLOOR - 380} k={1} />
  </g>
);

// Bed display (home furnishing / mattresses): headboard, mattress, pillows, throw.
export const BedDisplay: React.FC<{ x: number; width?: number; color?: string }> = ({ x, width = 520, color = '#9DB4CF' }) => (
  <g>
    <rect x={x} y={FLOOR - 330} width={width} height={200} rx={20} fill="#B8977E" />
    <rect x={x - 10} y={FLOOR - 170} width={width + 20} height={90} rx={16} fill="#F6F2EA" stroke="rgba(21,23,28,0.12)" strokeWidth={3} />
    <rect x={x + 30} y={FLOOR - 210} width={130} height={54} rx={18} fill="#FFFFFF" stroke="rgba(21,23,28,0.12)" strokeWidth={3} />
    <rect x={x + 180} y={FLOOR - 210} width={130} height={54} rx={18} fill="#FFFFFF" stroke="rgba(21,23,28,0.12)" strokeWidth={3} />
    <path d={`M${x + width * 0.45} ${FLOOR - 172} L${x + width + 10} ${FLOOR - 172} L${x + width + 10} ${FLOOR - 80} L${x + width * 0.55} ${FLOOR - 80} Z`} fill={color} />
    <rect x={x} y={FLOOR - 80} width={width} height={76} rx={6} fill="#8C6A4F" />
  </g>
);

// Tiered plant stand with potted plants.
export const PlantStand: React.FC<{ x: number; width?: number }> = ({ x, width = 420 }) => (
  <g>
    {[0, 1, 2].map((t) => (
      <g key={t}>
        {Array.from({ length: Math.floor((width - t * 80) / 70) }, (_, i) => <Item key={i} kind="pot" x={x + t * 40 + i * 70} y={FLOOR - 60 - t * 140} k={i + t} />)}
        <rect x={x + t * 40 - 10} y={FLOOR - 60 - t * 140} width={width - t * 80 + 10} height={12} rx={4} fill={WOOD} />
      </g>
    ))}
    <rect x={x} y={FLOOR - 50} width={10} height={50} fill={DARKWOOD} />
    <rect x={x + width - 10} y={FLOOR - 50} width={10} height={50} fill={DARKWOOD} />
  </g>
);

// Paint colour-swatch wall.
export const SwatchWall: React.FC<{ x: number; width?: number; header?: string }> = ({ x, width = 520, header = 'COLOUR STUDIO' }) => {
  const cols = Math.floor(width / 52), rows = 7, top = FLOOR - 620;
  const hue = ['#E5484D', '#E2734A', '#D9A441', '#A3B18A', '#6E8B7A', '#4B9A7C', '#9DB4CF', '#4B5D7C', '#7E2D3A', '#B4677A', '#E9C9C3', '#F3E1B8'];
  return (
    <g>
      <rect x={x} y={top} width={width} height={460} rx={8} fill="#F6F7F9" />
      <rect x={x} y={top} width={width} height={52} rx={8} fill={P.ink} />
      <text x={x + width / 2} y={top + 35} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={24} letterSpacing={4} fill={P.lime}>{header}</text>
      {Array.from({ length: rows * cols }, (_, i) => <rect key={i} x={x + 12 + (i % cols) * 52} y={top + 66 + Math.floor(i / cols) * 54} width={44} height={44} rx={4} fill={hue[(i % cols) % hue.length]} opacity={0.45 + 0.55 * (Math.floor(i / cols) / rows)} />)}
    </g>
  );
};

// Guitars and violins on wall hooks.
export const InstrumentWall: React.FC<{ x: number; width?: number }> = ({ x, width = 560 }) => {
  const n = Math.floor(width / 110), top = FLOOR - 620;
  return (
    <g>
      <rect x={x} y={top} width={width} height={480} rx={8} fill="#E8DCC6" />
      {Array.from({ length: n }, (_, i) => {
        const cx = x + 55 + i * 110, c = ['#B07A3E', '#7E2D3A', '#15171C', '#C9934E'][i % 4];
        return (
          <g key={i}>
            <rect x={cx - 5} y={top + 30} width={10} height={170} fill={DARKWOOD} />
            <rect x={cx - 10} y={top + 24} width={20} height={26} rx={4} fill={DARKWOOD} />
            <ellipse cx={cx} cy={top + 250} rx={42} ry={50} fill={c} />
            <ellipse cx={cx} cy={top + 330} rx={50} ry={58} fill={c} />
            <circle cx={cx} cy={top + 280} r={14} fill={P.ink} />
          </g>
        );
      })}
    </g>
  );
};

// Flat wall sign (no hanging wires); `icon: 'cross'` draws a green cross (pharmacy).
export const WallSign: React.FC<{ x: number; y?: number; width?: number; text: string; icon?: 'cross' }> = ({ x, y = FLOOR - 700, width = 420, text, icon }) => (
  <g>
    <rect x={x} y={y} width={width} height={64} rx={12} fill={P.ink} />
    {icon === 'cross' ? <g><rect x={x + 26} y={y + 14} width={12} height={36} fill="#2F8F4E" /><rect x={x + 14} y={y + 26} width={36} height={12} fill="#2F8F4E" /></g> : <rect x={x + 22} y={y + 20} width={24} height={24} rx={6} fill={P.lime} />}
    <text x={x + 64} y={y + 42} fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={28} letterSpacing={3} fill={P.surface}>{text}</text>
  </g>
);

// Generic service counter with POS (front layer: drawn over the associate).
export const ServiceCounter: React.FC<{ x: number; width?: number; color?: string }> = ({ x, width = 420, color: colorIn }) => {
  const t = useArt();
  const color = colorIn ?? t.counter;
  const top = FLOOR - 240;
  return (
    <g>
      <rect x={x + width - 130} y={top - 92} width={92} height={64} rx={6} fill={P.ink} />
      <rect x={x + width - 122} y={top - 84} width={76} height={46} rx={3} fill="#3A4558" />
      <rect x={x + width - 92} y={top - 28} width={14} height={28} fill={P.ink} />
      <rect x={x} y={top} width={width} height={240} rx={10} fill={color} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x - 8} y={top - 10} width={width + 16} height={16} rx={6} fill={t.dark} />
    </g>
  );
};

// ---------- the plates

type El = { f: string; x: number; [k: string]: unknown };
export type PlateDef = { name: string; group: string; wall: string; floor: string; back: El[]; front?: El[]; assoc: number; cust: number; poster?: { x: number; y?: number }; lamps?: number[] };

const R = (f: string, x: number, o: Record<string, unknown> = {}): El => ({ f, x, ...o });

export const PLATES: Record<string, PlateDef> = {
  // apparel and accessories
  'fashion-apparel': { name: 'Fashion apparel', group: 'Apparel', wall: '#F6F1EC', floor: '#E7E0D8', assoc: 1100, cust: 1400, poster: { x: 640 }, back: [R('entrance', 40), R('cubbies', 980, { width: 520 }), R('rack', 360), R('foldtable', 1200, { width: 300 })] },
  'ethnic-wear': { name: 'Ethnic wear', group: 'Apparel', wall: '#F7F1EA', floor: '#E8DFD3', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('mannequin', 560, { kind: 'lehenga', color: '#B0284F' }), R('mannequin', 760, { kind: 'sherwani', color: '#E6DCCB' }), R('shelves', 1060, { width: 560, kind: 'cloth', rows: 4, header: 'SAREES · DUPATTAS' })], front: [R('counter', 1080, { width: 420 })] },
  'kids-wear': { name: 'Kids wear', group: 'Apparel', wall: '#F2F6F4', floor: '#E2E8E4', assoc: 1300, cust: 900, poster: { x: 380 }, back: [R('shelves', 600, { width: 480, kind: 'toy', rows: 3, header: 'KIDS', dark: true }), R('rail', 1150, { width: 420 }), R('table', 260, { width: 280, kind: 'cloth' })] },
  'menswear-formal': { name: 'Menswear formal', group: 'Apparel', wall: '#EEF0F3', floor: '#DDE0E5', assoc: 1250, cust: 900, poster: { x: 360 }, back: [R('mannequin', 640, { kind: 'sherwani', color: '#2B3445' }), R('rail', 900, { width: 380 }), R('shelves', 1350, { width: 380, kind: 'cloth', rows: 4, header: 'SHIRTS', dark: true })] },
  'denim-store': { name: 'Denim store', group: 'Apparel', wall: '#EEF1F6', floor: '#D9DEE7', assoc: 1150, cust: 800, poster: { x: 260 }, back: [R('cubbies', 560, { width: 560 }), R('table', 1180, { width: 360, kind: 'cloth', seed: 1 }), R('rack', 1600)] },
  'innerwear': { name: 'Innerwear & loungewear', group: 'Apparel', wall: '#F7F1F3', floor: '#E8E0E2', assoc: 1250, cust: 880, poster: { x: 300 }, back: [R('shelves', 560, { width: 520, kind: 'box', rows: 4, header: 'BASICS' }), R('table', 1150, { width: 300, kind: 'cloth', seed: 4 })], front: [R('counter', 1120, { width: 380, color: '#F7F1F3' })] },
  'sportswear': { name: 'Sportswear', group: 'Apparel', wall: '#F0F2F1', floor: '#DCDFDD', assoc: 1300, cust: 900, poster: { x: 300 }, back: [R('sneakers', 560, { width: 520 }), R('rail', 1180, { width: 380 }), R('pouf', 1000)] },
  'footwear': { name: 'Footwear', group: 'Apparel', wall: '#F7F2EA', floor: '#E8E1D5', assoc: 760, cust: 1100, poster: { x: 1180 }, back: [R('shoewall', 300), R('boxshelf', 1450, { width: 360 }), R('pouf', 1100)] },
  'trial-rooms': { name: 'Trial room area', group: 'Apparel', wall: '#F5F1F3', floor: '#E6E0E2', assoc: 600, cust: 880, poster: { x: 300 }, back: [R('trialrooms', 1000, { count: 3 }), R('rail', 500, { width: 300 })] },
  'luggage': { name: 'Bags & luggage', group: 'Accessories', wall: '#F3F4EF', floor: '#E4E5DE', assoc: 1010, cust: 700, poster: { x: 300 }, back: [R('luggagewall', 600), R('shelves', 1250, { width: 420, kind: 'bag', rows: 3, header: 'BAGS' })] },
  'watches': { name: 'Watch boutique', group: 'Luxury', wall: '#EFE8DE', floor: '#DCD2C4', assoc: 1260, cust: 880, poster: { x: 600, y: 210 }, lamps: [1010, 1260, 1510], back: [R('entrance', 60), R('seating', 360), R('vitrine', 940, { width: 640 })], front: [R('displaycounter', 1040, { width: 440, tray: 2 })] },
  'leather-goods': { name: 'Leather goods boutique', group: 'Luxury', wall: '#EFE8DE', floor: '#DCD2C4', assoc: 1260, cust: 880, poster: { x: 600, y: 210 }, lamps: [1010, 1260, 1510], back: [R('entrance', 60), R('seating', 360), R('vitrine', 940, { width: 640, kind: 'leather' })], front: [R('displaycounter', 1040, { width: 440, tray: 2, kind: 'leather' })] },
  'fine-jewellery': { name: 'Fine jewellery', group: 'Luxury', wall: '#F3ECE2', floor: '#DED4C6', assoc: 1220, cust: 860, poster: { x: 360, y: 220 }, lamps: [900, 1220, 1540], back: [R('shelves', 760, { width: 840, kind: 'jewel', rows: 2, header: 'FINE JEWELLERY', back: '#3A2E2A', top: FLOOR - 600 })], front: [R('glasscase', 960, { width: 520, kind: 'jewel' })] },
  'fashion-jewellery': { name: 'Fashion jewellery & accessories', group: 'Accessories', wall: '#F7F0F2', floor: '#E7DEE1', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('peg', 560, { width: 480, kind: 'card', header: 'ACCESSORIES' }), R('table', 1150, { width: 340, kind: 'jewel' })] },
  'eyewear': { name: 'Eyewear', group: 'Accessories', wall: '#F2F4F5', floor: '#E2E5E7', assoc: 1180, cust: 840, poster: { x: 300 }, back: [R('framewall', 560), R('opticalcounter', 1050)] },
  'perfumery': { name: 'Perfumery', group: 'Beauty', wall: '#F6F0EA', floor: '#E5DDD3', assoc: 1250, cust: 880, poster: { x: 320 }, lamps: [900, 1250], back: [R('shelves', 700, { width: 760, kind: 'perfume', rows: 3, header: 'FRAGRANCE', back: '#F2E9DC' })], front: [R('glasscase', 1000, { width: 440, kind: 'perfume' })] },
  'beauty-cosmetics': { name: 'Beauty & cosmetics', group: 'Beauty', wall: '#F8F1F0', floor: '#E8DEDC', assoc: 1350, cust: 950, poster: { x: 480 }, back: [R('entrance', 60), R('testertable', 380, { width: 400 }), R('beautywall', 1120, { width: 560 })], front: [R('beautycounter', 1120, { width: 460 })] },
  'salon-products': { name: 'Personal care', group: 'Beauty', wall: '#F2F6F7', floor: '#E0E7E9', assoc: 1250, cust: 880, poster: { x: 300 }, back: [R('shelves', 560, { width: 900, kind: 'bottle', rows: 4, header: 'PERSONAL CARE' })] },
  // electronics
  'consumer-electronics': { name: 'Consumer electronics', group: 'Electronics', wall: '#F2F3F6', floor: '#E2E4E9', assoc: 900, cust: 1250, poster: { x: 300 }, back: [R('tvwall', 520), R('demotable', 1150)] },
  'mobile-store': { name: 'Mobile phones', group: 'Electronics', wall: '#EEF0F5', floor: '#DCDFE6', assoc: 1250, cust: 880, poster: { x: 300 }, back: [R('peg', 560, { width: 420, kind: 'gadget', header: 'ACCESSORIES' }), R('shelves', 1300, { width: 360, kind: 'box', rows: 4, dark: true, header: 'BOXED' })], front: [R('glasscase', 980, { width: 440, kind: 'phone', base: '#2F3A4A' })] },
  'laptops': { name: 'Laptops & computers', group: 'Electronics', wall: '#F0F2F5', floor: '#DEE1E7', assoc: 1250, cust: 850, poster: { x: 300 }, back: [R('shelves', 520, { width: 1060, kind: 'box', rows: 2, top: FLOOR - 560, dark: true, header: 'ACCESSORIES' }), R('table', 560, { width: 420, kind: 'laptop' }), R('table', 1120, { width: 420, kind: 'laptop', seed: 2 }), R('sign', 700, { text: 'LAPTOPS · PC', y: FLOOR - 640 })] },
  'large-appliances': { name: 'Large appliances', group: 'Electronics', wall: '#EEF2F4', floor: '#DFE4E7', assoc: 1330, cust: 900, poster: { x: 300 }, back: [R('washer', 520), R('washer', 700, { color: '#E6E8EC' }), R('fridge', 900), R('fridge', 1100, { color: '#C9CDD2' }), R('appliancewall', 1350, { width: 420 })] },
  'kitchen-appliances': { name: 'Kitchen appliances', group: 'Electronics', wall: '#F4F2EE', floor: '#E5E2DC', assoc: 1170, cust: 830, poster: { x: 300 }, back: [R('appliancewall', 560, { width: 900 })] },
  'gadgets-audio': { name: 'Audio & gadgets', group: 'Electronics', wall: '#EEF0F5', floor: '#DCDFE6', assoc: 1160, cust: 690, poster: { x: 300 }, back: [R('headphonewall', 560, { width: 520 }), R('shelves', 1200, { width: 420, kind: 'gadget', rows: 3, dark: true, header: 'GADGETS' })] },
  'camera-store': { name: 'Cameras', group: 'Electronics', wall: '#EFF0F2', floor: '#DCDEE2', assoc: 1250, cust: 880, poster: { x: 300 }, back: [R('shelves', 560, { width: 880, kind: 'camera', rows: 3, dark: true, header: 'CAMERAS · LENSES' })], front: [R('counter', 1050, { width: 420 })] },
  // grocery and food
  'hypermarket-checkout': { name: 'Hypermarket checkout', group: 'Grocery', wall: '#EEF1F4', floor: '#DCE0E5', assoc: 560, cust: 1040, back: [R('impulse', 200), R('checkout', 400, { n: 3, open: true }), R('checkout', 860, { n: 4, open: false })] },
  'supermarket-aisle': { name: 'Supermarket aisle', group: 'Grocery', wall: '#F1F5F3', floor: '#E3E8E5', assoc: 900, cust: 1200, poster: { x: 770 }, back: [R('gondola', 300, { width: 400 }), R('gondola', 1000, { width: 400, seed: 3 }), R('trolley', 760)] },
  'fresh-produce': { name: 'Fresh produce', group: 'Grocery', wall: '#F3F6EE', floor: '#E2E7DB', assoc: 1300, cust: 950, poster: { x: 300 }, back: [R('sign', 640, { text: 'FRESH FRUITS · VEGETABLES', width: 560, y: FLOOR - 660 }), R('crates', 420, { width: 1060 })] },
  'dairy-frozen': { name: 'Dairy & frozen', group: 'Grocery', wall: '#EEF3F6', floor: '#DDE3E8', assoc: 1350, cust: 950, poster: { x: 260 }, back: [R('chiller', 520, { doors: 5 })] },
  'staples-aisle': { name: 'Staples & packaged food', group: 'Grocery', wall: '#F3F5EF', floor: '#E4E7DF', assoc: 900, cust: 1200, poster: { x: 300 }, back: [R('shelves', 560, { width: 900, kind: 'pack', rows: 4, header: 'ATTA · DAL · RICE', dark: true })] },
  'gourmet-deli': { name: 'Gourmet & deli', group: 'Grocery', wall: '#F5F0E8', floor: '#E4DCCF', assoc: 1250, cust: 880, poster: { x: 300 }, back: [R('shelves', 560, { width: 480, kind: 'jar', rows: 4, header: 'GOURMET' }), R('shelves', 1100, { width: 380, kind: 'tin', rows: 4 })], front: [R('glasscase', 1000, { width: 420, kind: 'bread' })] },
  'bakery': { name: 'Bakery', group: 'Food', wall: '#F7EFE6', floor: '#E7DDD0', assoc: 1250, cust: 860, poster: { x: 300 }, back: [R('shelves', 560, { width: 440, kind: 'bread', rows: 3, header: 'FRESH BREAD' }), R('menu', 1080, { title: 'TODAY' })], front: [R('glasscase', 980, { width: 480, kind: 'cake' })] },
  'cafe-qsr': { name: 'Café / QSR counter', group: 'Food', wall: '#F4EEE6', floor: '#E2D9CC', assoc: 1250, cust: 800, poster: { x: 300 }, back: [R('menu', 760, { width: 380, title: 'MENU' }), R('menu', 1160, { width: 380, title: 'COFFEE' })], front: [R('cafecounter', 940, { width: 560 })] },
  'sweets-counter': { name: 'Sweets & snacks counter', group: 'Food', wall: '#FBF2E6', floor: '#EADCC8', assoc: 1250, cust: 860, poster: { x: 300 }, back: [R('shelves', 560, { width: 900, kind: 'tin', rows: 3, header: 'SWEETS · NAMKEEN' })], front: [R('glasscase', 960, { width: 520, kind: 'sweet' })] },
  'beverages': { name: 'Beverages & juices', group: 'Grocery', wall: '#F1F4F0', floor: '#DFE4DC', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('shelves', 560, { width: 900, kind: 'bottle', rows: 4, header: 'JUICES · DRINKS', dark: true })] },
  // home
  'homeware': { name: 'Homeware & kitchen', group: 'Home', wall: '#F7EFE8', floor: '#E7DED4', assoc: 1160, cust: 600, poster: { x: 300 }, back: [R('crockery', 560, { width: 520 }), R('table', 1150, { width: 360, kind: 'cup' })] },
  'furniture': { name: 'Furniture showroom', group: 'Home', wall: '#F3EEE6', floor: '#E0D7CA', assoc: 1300, cust: 1000, poster: { x: 1050 }, back: [R('shelves', 1280, { width: 380, kind: 'frame', rows: 3, top: FLOOR - 640 }), R('lounge', 360), R('table', 1000, { width: 280, kind: 'lamp' })] },
  'home-furnishing': { name: 'Home furnishing', group: 'Home', wall: '#F2EFEA', floor: '#E1DCD3', assoc: 1350, cust: 1050, poster: { x: 1430 }, back: [R('bed', 300, { width: 560 }), R('shelves', 1050, { width: 340, kind: 'cushion', rows: 4 })] },
  'home-decor': { name: 'Home décor & lighting', group: 'Home', wall: '#F5F0EA', floor: '#E4DDD3', assoc: 1250, cust: 900, poster: { x: 300 }, lamps: [700, 900, 1100], back: [R('shelves', 560, { width: 440, kind: 'frame', rows: 3 }), R('table', 1150, { width: 380, kind: 'lamp' })] },
  'home-improvement': { name: 'Paint & home improvement', group: 'Home', wall: '#F2F3F4', floor: '#DEE0E2', assoc: 1300, cust: 950, poster: { x: 300 }, back: [R('swatch', 560, { width: 520 }), R('shelves', 1150, { width: 420, kind: 'paint', rows: 4, dark: true, header: 'PAINTS' })] },
  'hardware-tools': { name: 'Hardware & tools', group: 'Home', wall: '#EFF0EC', floor: '#DCDDD6', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('peg', 560, { width: 520, kind: 'tool', header: 'TOOLS' }), R('shelves', 1180, { width: 380, kind: 'box', rows: 4 })] },
  'garden-plants': { name: 'Garden & plants', group: 'Home', wall: '#F1F5EE', floor: '#DFE5D8', assoc: 1300, cust: 950, poster: { x: 300 }, back: [R('shelves', 520, { width: 1100, kind: 'pot', rows: 2, top: FLOOR - 660, back: '#E6EDE0', header: 'INDOOR PLANTS' }), R('plants', 560, { width: 480 }), R('plants', 1150, { width: 380 })] },
  // health, leisure and others
  'pharmacy': { name: 'Pharmacy', group: 'Health', wall: '#F2F6F7', floor: '#E0E7E9', assoc: 1250, cust: 880, poster: { x: 300 }, back: [R('sign', 640, { text: 'PHARMACY', icon: 'cross', width: 340, y: FLOOR - 700 }), R('shelves', 560, { width: 900, kind: 'pharma', rows: 4, top: FLOOR - 610 })], front: [R('counter', 1020, { width: 460, color: '#F6F7F9' })] },
  'wellness': { name: 'Wellness & nutrition', group: 'Health', wall: '#F2F6F1', floor: '#E0E7DD', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('shelves', 560, { width: 900, kind: 'jar', rows: 4, header: 'WELLNESS', dark: true })] },
  'books-stationery': { name: 'Books & stationery', group: 'Leisure', wall: '#F5F1EA', floor: '#E4DED3', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('shelves', 560, { width: 620, kind: 'book', rows: 5, header: 'BOOKS' }), R('table', 1250, { width: 340, kind: 'book', seed: 3 })] },
  'toys-games': { name: 'Toys & games', group: 'Leisure', wall: '#F4F2F8', floor: '#E2DFEA', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('shelves', 560, { width: 900, kind: 'toy', rows: 4, header: 'TOYS · GAMES', dark: true })] },
  'sports-equipment': { name: 'Sports equipment', group: 'Leisure', wall: '#EFF2F0', floor: '#DCE1DE', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('shelves', 560, { width: 520, kind: 'ball', rows: 4, header: 'SPORTS' }), R('peg', 1150, { width: 380, kind: 'tool' })] },
  'pet-store': { name: 'Pet store', group: 'Leisure', wall: '#F5F1E8', floor: '#E5DECF', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('shelves', 560, { width: 900, kind: 'petfood', rows: 3, header: 'PET CARE' })] },
  'music-instruments': { name: 'Musical instruments', group: 'Leisure', wall: '#F2EEE8', floor: '#E0D9CF', assoc: 1300, cust: 950, poster: { x: 300 }, back: [R('instruments', 520, { width: 660 }), R('shelves', 1260, { width: 360, kind: 'box', rows: 4, header: 'ACCESSORIES', dark: true })] },
  'gifts-cards': { name: 'Gifts & cards', group: 'Leisure', wall: '#F8F0F2', floor: '#E8DEE1', assoc: 1250, cust: 900, poster: { x: 300 }, back: [R('peg', 560, { width: 420, kind: 'card', header: 'CARDS' }), R('table', 1080, { width: 420, kind: 'box', seed: 2 })] },
  'department-store': { name: 'Department store', group: 'Formats', wall: '#F4F3EF', floor: '#E3E1DA', assoc: 1100, cust: 1350, poster: { x: 300 }, back: [R('sign', 520, { text: 'WOMEN · MEN · HOME', width: 520, y: FLOOR - 700 }), R('rack', 520), R('shelves', 980, { width: 340, kind: 'cloth', rows: 4, top: FLOOR - 610 }), R('table', 1420, { width: 300, kind: 'cup' })] },
  'convenience-store': { name: 'Convenience store', group: 'Formats', wall: '#F2F4F1', floor: '#E0E3DD', assoc: 1300, cust: 900, poster: { x: 300 }, back: [R('chiller', 520, { doors: 3, header: 'COLD DRINKS' }), R('shelves', 1020, { width: 280, kind: 'pack', rows: 4 })], front: [R('counter', 1120, { width: 380 })] },
  'help-desk': { name: 'Customer service desk', group: 'Formats', wall: '#F1F3F6', floor: '#E2E5EA', assoc: 760, cust: 1150, poster: { x: 1300 }, back: [R('helpdesk', 420), R('stockdoor', 1500, { title: 'STAFF ONLY', sub: 'Stock room' })] },
};

const SingleFix: React.FC<{ e: El }> = ({ e }) => {
  const a = e as Record<string, any>;
  switch (e.f) {
    case 'entrance': return <Entrance x={e.x} />;
    case 'rack': return <Rack x={e.x} />;
    case 'rail': return <GarmentRail x={e.x} width={a.width} />;
    case 'foldtable': return <FoldTable x={e.x} width={a.width} />;
    case 'cubbies': return <Cubbies x={e.x} width={a.width} />;
    case 'mannequin': return <Mannequin x={e.x} kind={a.kind} color={a.color} />;
    case 'shelves': return <WallShelves x={e.x} width={a.width} rows={a.rows} kind={a.kind} header={a.header} dark={a.dark} back={a.back} top={a.top} seed={a.seed} />;
    case 'table': return <DisplayTable x={e.x} width={a.width} kind={a.kind} seed={a.seed} />;
    case 'peg': return <PegWall x={e.x} width={a.width} kind={a.kind} header={a.header} />;
    case 'glasscase': return <GlassCase x={e.x} width={a.width} kind={a.kind} base={a.base} />;
    case 'crates': return <Crates x={e.x} width={a.width} />;
    case 'chiller': return <ChillerWall x={e.x} doors={a.doors} header={a.header} />;
    case 'menu': return <MenuBoard x={e.x} width={a.width} title={a.title} />;
    case 'cafecounter': return <CafeCounter x={e.x} width={a.width} />;
    case 'lounge': return <Lounge x={e.x} />;
    case 'bed': return <BedDisplay x={e.x} width={a.width} />;
    case 'plants': return <PlantStand x={e.x} width={a.width} />;
    case 'swatch': return <SwatchWall x={e.x} width={a.width} />;
    case 'instruments': return <InstrumentWall x={e.x} width={a.width} />;
    case 'sign': return <WallSign x={e.x} y={a.y} width={a.width} text={a.text} icon={a.icon} />;
    case 'counter': return <ServiceCounter x={e.x} width={a.width} color={a.color} />;
    case 'sneakers': return <SneakerWall x={e.x} width={a.width} />;
    case 'pouf': return <FittingPouf x={e.x} />;
    case 'shoewall': return <ShoeWall x={e.x} />;
    case 'boxshelf': return <BoxShelf x={e.x} width={a.width} />;
    case 'trialrooms': return <TrialRooms x={e.x} count={a.count} open={0} />;
    case 'luggagewall': return <LuggageWall x={e.x} />;
    case 'vitrine': return <VitrineWall x={e.x} width={a.width} kind={a.kind} />;
    case 'displaycounter': return <DisplayCounter x={e.x} width={a.width} tray={a.tray} kind={a.kind} />;
    case 'seating': return <SeatingCorner x={e.x} />;
    case 'framewall': return <FrameWall x={e.x} />;
    case 'opticalcounter': return <OpticalCounter x={e.x} />;
    case 'beautywall': return <BeautyWall x={e.x} width={a.width} />;
    case 'beautycounter': return <BeautyCounter x={e.x} width={a.width} />;
    case 'testertable': return <TesterTable x={e.x} width={a.width} />;
    case 'tvwall': return <TvWall x={e.x} />;
    case 'demotable': return <DemoTable x={e.x} />;
    case 'washer': return <WashingMachine x={e.x} color={a.color} />;
    case 'fridge': return <Fridge x={e.x} color={a.color} />;
    case 'appliancewall': return <ApplianceWall x={e.x} width={a.width} />;
    case 'headphonewall': return <HeadphoneWall x={e.x} width={a.width} />;
    case 'impulse': return <ImpulseRack x={e.x} />;
    case 'checkout': return <CheckoutLane x={e.x} n={a.n} open={a.open} />;
    case 'gondola': return <Gondola x={e.x} width={a.width} seed={a.seed} />;
    case 'trolley': return <Trolley x={e.x} />;
    case 'crockery': return <CrockeryWall x={e.x} width={a.width} />;
    case 'helpdesk': return <HelpDesk x={e.x} />;
    case 'stockdoor': return <StockDoor x={e.x} title={a.title} sub={a.sub} />;
    default: return null;
  }
};

// wall, ceiling and floor treatments for an art direction (set B)
const ArtWall: React.FC<{ a: Art }> = ({ a }) => {
  const W0 = -400, W1 = 2400, top = -200;
  switch (a.wallFx) {
    case 'slats': return <g>{Array.from({ length: 95 }, (_, i) => <rect key={i} x={W0 + i * 30} y={top} width={14} height={FLOOR - top} fill={a.fx} opacity={0.55} />)}</g>;
    case 'tiles': return <g>{Array.from({ length: 30 }, (_, r) => Array.from({ length: 60 }, (_, c) => <rect key={`${r}-${c}`} x={W0 + c * 48 + (r % 2) * 24} y={top + r * 26} width={46} height={24} rx={3} fill="none" stroke={a.fx} strokeWidth={2} />))}<rect x={W0} y={FLOOR - 110} width={W1 - W0} height={14} fill={a.fx2} /></g>;
    case 'brick': return <g>{Array.from({ length: 30 }, (_, r) => Array.from({ length: 48 }, (_, c) => <rect key={`${r}-${c}`} x={W0 + c * 60 + (r % 2) * 30} y={top + r * 34} width={56} height={30} rx={2} fill={a.fx} opacity={0.5} />))}</g>;
    case 'concrete': return <g>{Array.from({ length: 6 }, (_, r) => Array.from({ length: 11 }, (_, c) => <g key={`${r}-${c}`}><rect x={W0 + c * 260} y={top + r * 180} width={258} height={178} fill="none" stroke={a.fx} strokeWidth={3} /><circle cx={W0 + c * 260 + 40} cy={top + r * 180 + 40} r={6} fill={a.fx} /><circle cx={W0 + c * 260 + 218} cy={top + r * 180 + 138} r={6} fill={a.fx} /></g>))}</g>;
    case 'panels': return <g><rect x={W0} y={FLOOR - 260} width={W1 - W0} height={240} fill="rgba(0,0,0,0.18)" />{Array.from({ length: 14 }, (_, i) => <g key={i}><rect x={W0 + 40 + i * 200} y={FLOOR - 240} width={160} height={200} fill="none" stroke={a.fx} strokeWidth={4} /><rect x={W0 + 40 + i * 200} y={top + 240} width={160} height={400} fill="none" stroke={a.fx} strokeWidth={3} opacity={0.6} /></g>)}<rect x={W0} y={FLOOR - 268} width={W1 - W0} height={10} fill={a.fx} /></g>;
    case 'arches': return <g>{[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${-60 + i * 480} ${FLOOR - 20} L${-60 + i * 480} ${FLOOR - 560} A160 160 0 0 1 ${260 + i * 480} ${FLOOR - 560} L${260 + i * 480} ${FLOOR - 20} Z`} fill={a.fx} />)}</g>;
    case 'blocks': return <g><rect x={W0} y={FLOOR - 330} width={W1 - W0} height={310} fill={a.fx} opacity={0.75} /><circle cx={1700} cy={FLOOR - 520} r={260} fill={a.fx2} opacity={0.8} /><rect x={-200} y={top} width={380} height={FLOOR - top} fill={a.fx2} opacity={0.45} /></g>;
    case 'wash': return <g><defs><radialGradient id="artwash"><stop offset="0" stopColor={a.fx} stopOpacity={0.28} /><stop offset="1" stopColor={a.fx} stopOpacity={0} /></radialGradient></defs>{[420, 1000, 1580].map((x) => <ellipse key={x} cx={x} cy={FLOOR - 420} rx={300} ry={420} fill="url(#artwash)" />)}</g>;
    default: return null;
  }
};

const ArtCeiling: React.FC<{ a: Art }> = ({ a }) => {
  switch (a.ceiling) {
    case 'ducts': return <g><rect x={-400} y={30} width={2800} height={46} rx={23} fill="#7E8086" /><rect x={-400} y={46} width={2800} height={6} fill="rgba(255,255,255,0.25)" />{Array.from({ length: 9 }, (_, i) => <g key={i}><line x1={160 + i * 220} y1={76} x2={160 + i * 220} y2={190} stroke="#15171C" strokeWidth={3} /><circle cx={160 + i * 220} cy={202} r={13} fill="#F6D9A0" stroke="#15171C" strokeWidth={3} /></g>)}</g>;
    case 'cove': return <g><defs><linearGradient id="artcove" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFF4D6" stopOpacity={0.9} /><stop offset="1" stopColor="#FFF4D6" stopOpacity={0} /></linearGradient></defs><rect x={-400} y={-200} width={2800} height={300} fill="url(#artcove)" /></g>;
    case 'chandelier': return <g>{[560, 1440].map((x) => <g key={x}><line x1={x} y1={-200} x2={x} y2={90} stroke={a.fx} strokeWidth={4} /><path d={`M${x - 90} 110 Q${x} 170 ${x + 90} 110`} stroke={a.fx} strokeWidth={6} fill="none" />{[-90, -45, 0, 45, 90].map((d) => <g key={d}><line x1={x + d} y1={118} x2={x + d} y2={96} stroke={a.fx} strokeWidth={3} /><ellipse cx={x + d} cy={86} rx={9} ry={14} fill="#FFE6A8" /></g>)}{[-60, -20, 20, 60].map((d) => <circle key={d} cx={x + d} cy={150} r={5} fill="#F6E7B8" />)}</g>)}</g>;
    case 'neon': return <g><rect x={-400} y={-200} width={2800} height={250} fill="#141A28" />{[40, 70].map((y, i) => <rect key={y} x={-400} y={y} width={2800} height={5} fill={i ? a.fx2 : a.fx} opacity={0.9} />)}<rect x={-400} y={36} width={2800} height={14} fill={a.fx} opacity={0.15} /></g>;
    case 'beams': return <g>{Array.from({ length: 12 }, (_, i) => <rect key={i} x={-400 + i * 240} y={-200} width={36} height={270} fill={a.wood} opacity={0.9} />)}<rect x={-400} y={50} width={2800} height={28} fill={a.dark} /></g>;
    case 'pendants': return <g>{[420, 780, 1140, 1500].map((x) => <g key={x}><line x1={x} y1={-200} x2={x} y2={140} stroke="#3A3D45" strokeWidth={3} /><path d={`M${x - 40} 190 Q${x} 120 ${x + 40} 190 Z`} fill={a.wood} /><ellipse cx={x} cy={190} rx={40} ry={6} fill="#FFF0C8" /></g>)}</g>;
    case 'panels': return <g>{Array.from({ length: 6 }, (_, i) => <rect key={i} x={20 + i * 340} y={24} width={260} height={22} rx={6} fill="#FFFFFF" stroke="#D5DAD4" strokeWidth={3} />)}</g>;
    default: return <g><rect x={120} y={22} width={1760} height={10} rx={5} fill="#3A3D45" />{Array.from({ length: 8 }, (_, i) => <g key={i} transform={`translate(${210 + i * 225} 32)`}><rect x={-4} y={0} width={8} height={16} fill="#3A3D45" /><path d="M-16 16 L16 16 L22 52 L-22 52 Z" fill="#3A3D45" /><ellipse cx={0} cy={52} rx={22} ry={5} fill="#F6E7B8" /></g>)}</g>;
  }
};

const ArtFloor: React.FC<{ a: Art }> = ({ a }) => {
  const shade = 'rgba(0,0,0,0.08)', light = 'rgba(255,255,255,0.12)';
  switch (a.floorFx) {
    case 'planks': return <g>{Array.from({ length: 8 }, (_, r) => Array.from({ length: 14 }, (_, c) => <rect key={`${r}-${c}`} x={-400 + c * 220 + (r % 2) * 110} y={FLOOR + r * 34} width={4} height={34} fill={shade} />))}{Array.from({ length: 8 }, (_, r) => <rect key={r} x={-400} y={FLOOR + r * 34} width={2800} height={2} fill={shade} />)}</g>;
    case 'checker': return <g>{Array.from({ length: 6 }, (_, r) => Array.from({ length: 40 }, (_, c) => ((r + c) % 2 ? <rect key={`${r}-${c}`} x={-400 + c * 70} y={FLOOR + r * 50} width={70} height={50} fill="rgba(47,143,78,0.16)" /> : null)))}</g>;
    case 'terrazzo': return <g>{Array.from({ length: 160 }, (_, i) => <circle key={i} cx={-300 + ((i * 97) % 2600)} cy={FLOOR + 12 + ((i * 53) % 200)} r={2 + (i % 4)} fill={['#E9B7C1', '#7FB5A0', '#F3D6B8', '#B9BBC2'][i % 4]} opacity={0.7} />)}</g>;
    case 'tile': return <g>{Array.from({ length: 24 }, (_, c) => <rect key={c} x={-400 + c * 120} y={FLOOR} width={3} height={400} fill={shade} />)}{[60, 140, 220].map((y) => <rect key={y} x={-400} y={FLOOR + y} width={2800} height={3} fill={shade} />)}</g>;
    case 'gloss': return <g><defs><linearGradient id="artgloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#43E0F0" stopOpacity={0.12} /><stop offset="1" stopColor="#43E0F0" stopOpacity={0} /></linearGradient></defs><rect x={-400} y={FLOOR} width={2800} height={400} fill="url(#artgloss)" /></g>;
    case 'concrete': return <g>{Array.from({ length: 9 }, (_, i) => <rect key={i} x={-400 + i * 320} y={FLOOR} width={3} height={400} fill={shade} />)}<rect x={-400} y={FLOOR + 90} width={2800} height={3} fill={light} /></g>;
    default: return null;
  }
};

const artOf = (id?: string, art?: string): Art | undefined => (art ? ART[art === 'auto' ? ART_FOR[id ?? ''] ?? 'bold' : art] : undefined);

export const PlateLayer: React.FC<{ id?: string; layer: 'back' | 'front'; art?: string }> = ({ id, layer, art }) => {
  const p = PLATES[id ?? ''] ?? PLATES['fashion-apparel'];
  const a = artOf(id, art);
  if (layer === 'front') return <ArtCtx.Provider value={a ?? null}><g>{(p.front ?? []).map((e, i) => <SingleFix key={i} e={e} />)}</g></ArtCtx.Provider>;
  // dressing shared by every plate: ceiling, floor pattern, an entrance on the left and a staff door with a
  // plant on the right wherever the recipe leaves room; set B swaps in the art direction's treatments
  const els = [...p.back, ...(p.front ?? [])];
  const left = Math.min(...els.map((e) => e.x));
  const widthOf = (e: El) => {
    const o = e as Record<string, unknown>;
    return e.f === 'trialrooms' ? ((o.count as number) ?? 3) * 240 + 12 : ((o.width as number) ?? 400);
  };
  const right = Math.max(...els.map((e) => e.x + widthOf(e)));
  const hasEntrance = els.some((e) => e.f === 'entrance');
  return (
    <ArtCtx.Provider value={a ?? null}>
      <g>
        {a ? <ArtWall a={a} /> : null}
        {a ? <ArtFloor a={a} /> : <g>{Array.from({ length: 9 }, (_, i) => <rect key={i} x={-400 + i * 320} y={FLOOR} width={4} height={400} fill="rgba(21,23,28,0.05)" />)}<rect x={-400} y={FLOOR + 60} width={2800} height={3} fill="rgba(21,23,28,0.05)" /></g>}
        {p.lamps ? null : <ArtCeiling a={a ?? { ...ART.bold, ceiling: 'track' }} />}
        {!hasEntrance && left >= 320 ? <Entrance x={40} /> : null}
        {/* kept inside the catalogue frame (world x up to ~1870), so the door's sign is never cut */}
        {right < 1650 ? <g><StockDoor x={1670} title="STAFF ONLY" sub="Stock room" />{right < 1580 ? <Item kind="pot" x={1590} y={FLOOR - 4} k={1} /> : null}</g> : null}
        {p.poster ? <BrandPoster x={p.poster.x} y={p.poster.y} /> : null}
        {p.back.map((e, i) => <SingleFix key={i} e={e} />)}
        {(p.lamps ?? []).map((lx) => <PendantLamp key={lx} x={lx} drop={150} />)}
      </g>
    </ArtCtx.Provider>
  );
};

export const plateTheme = (id?: string, art?: string) => {
  const p = PLATES[id ?? ''] ?? PLATES['fashion-apparel'];
  const a = artOf(id, art);
  return a ? { wall: a.wall, floor: a.floor } : { wall: p.wall, floor: p.floor };
};
export const plateAssocX = (id?: string) => (PLATES[id ?? ''] ?? PLATES['fashion-apparel']).assoc;
