import React from 'react';
import { Easing, Img, interpolate, spring, staticFile } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useScene } from '../context';
import { P } from './palette';
import { Person, type Arms, type Look, type Mouth, type PersonPose } from './Person';
import { CAST, DEFAULT_CAST, PERSON_VARIANT, managerLook } from './cast';
import { PlateLayer, plateAssocX, plateTheme } from './Plates';
import { STORE_BRANDING } from './branding';
import { blinkAt, ease, gazeAt, hash, lipsAt, smooth, speaking, voiceTime } from './alive';
import { TeeTable, SaleCounter, type SaleScreen, CrockeryWall, PendantLamp, TillDesk, HeadphoneWall, LoadedTrolley, ScanCounter, AlertPill, BagShelf, CashDesk, WallClock, cashDeskSpots, EyeTestCorner, OrderDesk, PickupShelf, CheckoutLane, ImpulseRack, QueueLine, BeautyCounter, BeautyWall, TesterTable, VitrineWall, DisplayCounter, SeatingCorner, BoxShelf, FittingPouf, SneakerWall, StockDoor, AisleShelf, AlterationCounter, BrandBanner, BrandPoster, CounterDecal, Cubbies, PolicyBoard, DeliveryBoard, DeliveryDesk, Fridge, WashingMachine, ApplianceWall, BillingCounter, GarmentRail, HangSign, Mannequin, Sofa, Bubble, CompareCounter, DemoTable, FrameWall, HelpDesk, OpticalCounter, QueueFigures, ReturnsShelf, Entrance, FLOOR, FoldTable, Gondola, LuggagePlinth, LuggageWall, Rack, Room, ShoeWall, Storefront, TrialBench, TrialRooms, Trolley, TvWall, ShopFront, Backroom } from './Fixtures';

// A small scene engine: a fixed set (store or mall) plus two actors whose
// position and pose change on script lines ("beats"). The camera follows the
// actors so the same scene frames well in 16:9 and in a 9:16 reel.

export type Actor = { x?: number; snap?: boolean; look?: Look; mouth?: Mouth; arms?: Arms; visible?: boolean }; // snap: place at x without walking
export type Beat = {
  at?: string; // script line id; omitted = scene start
  delay?: number; // seconds after that line starts
  associate?: Actor;
  customer?: Actor;
  manager?: Actor; // optional third person: a store manager who walks in
  folding?: boolean; // associate busy folding at the table
  bubble?: { who: 'associate' | 'customer' | 'manager'; text: string } | null;
  camera?: number | null; // world x to centre on; null = follow the actors
};
export type SetName = 'store' | 'mall' | 'footwear' | 'supermarket' | 'electronics' | 'trialroom' | 'luggage' | 'appliances' | 'optical' | 'billing' | 'helpdesk' | 'grocery' | 'ethnic' | 'whitegoods' | 'fashion' | 'sports' | 'beauty' | 'checkout' | 'eyewear' | 'cashdesk' | 'scanlane' | 'gadget' | 'homeware' | 'sale' | 'shopfront' | 'backroom' | 'boutique' | 'plate';
export type Visual = {
  set: SetName;
  cast?: { associate?: string; customer?: string; manager?: string }; // names from cast.ts
  plainManager?: boolean; // the third person is another customer or associate, not a manager in a blazer
  wall?: string; // override the set's wall tint
  beats: Beat[];
  label?: string; // small pill in the corner, e.g. "Pehli baar"
  watchTray?: number; // boutique: pieces presented on the velvet tray (0 = none)
  boutique?: 'watches' | 'leather'; // boutique stock: watches (default) or leather goods
  plate?: string; // set 'plate': which store plate (ids in Plates.tsx, e.g. 'pharmacy', 'bakery')
  plateArt?: string; // set B art direction: 'auto' (the plate's own) or noir, industrial, terracotta, fresh, pastel, tech, nordic, heritage, bold
  clearTop?: boolean; // the corner label is out of the way: speech bubbles may use the full height
  measure?: { x1: number; x2: number; text: string; at?: string; y?: number }; // y: world height of the line (default below the feet)
  zoom?: number;
  trialOpen?: number; // trialroom set: which cubicle's curtain is open
  focusY?: number; // world y to centre vertically (default frames the whole set)
  price?: string; // grocery set: the readable shelf-edge price
  laneOpen?: boolean; // checkout set: lane 3 open
  queue?: number; // checkout / scanlane / billing: background shoppers waiting (billing: 0 hides them)
  clock?: string; // cashdesk set: wall clock time, e.g. "10:02"
  alerts?: { at?: string; items: { spot: 'drawer' | 'printer' | 'card'; text: string; delay?: number }[] }; // cashdesk: red warning pills
  printing?: { at?: string; delay?: number; tear?: number }; // cashdesk: a receipt rises from the printer; tear: seconds after `at` it is torn off
  trolley?: boolean; // scanlane: the customer's loaded trolley (water pack and atta bag on the bottom tray)
  lowerRing?: { at?: string; delay?: number }; // scanlane: ring the trolley's bottom tray
  reel?: { zoom?: number; camera?: number; focusY?: number }; // framing override for square / portrait frames
  soundSay?: { text: string; at?: string; delay?: number }; // gadget set: the soundbox announces a payment
  appCard?: { amount: string; status?: string; time?: string; at?: string; delay?: number }; // the store's merchant app confirms the payment (card in the stage corner)
  tray?: { notes: string[]; at?: string; delay?: number }[]; // homeware: what lies in the change tray, state by state
  pole?: { text: string; at?: string; delay?: number }[]; // homeware: the customer display text, state by state
  screen?: (SaleScreen & { at?: string; delay?: number })[]; // sale: the customer display (lines, total, savings pill), state by state
  items?: { n: number; at?: string; delay?: number }[]; // sale: folded tees lying on the counter, state by state
  offer?: { text: string; sub?: string }; // sale: the table standee
  shutter?: { v: number; at?: string; delay?: number }[]; // shopfront: how far the shutter is down (0 up, 1 shut), state by state; the first is the start
  lightsOff?: { at?: string; delay?: number }; // shopfront: the store lights go out
  padlock?: { at?: string; delay?: number }; // shopfront: the padlock snaps on the shutter
  cartons?: number; // backroom: delivered cartons stacked on the floor (default 9)
  messy?: { at?: string; delay?: number; clean?: { at?: string; delay?: number } }; // backroom: boxes strewn across the floor and racks jumbled (from its cue; `clean` tidies it)
  shelfGap?: { label?: string; at?: string; delay?: number; refill?: { at?: string; delay?: number } }; // grocery: an empty slot on the bottom row (shown from its cue; `refill` fills it)
  rackLabels?: boolean; // backroom: bay signs (A MEN, B WOMEN) and shelf numbers on the racks
  openBox?: { at?: string; delay?: number }; // backroom: a cut-open carton of garments appears on the receiving table
  torn?: boolean; // backroom: one carton in the stack is torn (appliance: its corner is crushed)
  backroomKind?: 'apparel' | 'appliance' | 'footwear'; // backroom: brown apparel cartons (default) or white appliance boxes on a pallet
};

// Free wall spots (left x) for the brand poster or banner in each set.
const BRAND_SLOTS: Partial<Record<SetName, { x: number; y?: number; w?: number }[]>> = {
  store: [{ x: 620 }],
  footwear: [{ x: 440 }],
  supermarket: [{ x: 770 }],
  electronics: [{ x: 520 }],
  trialroom: [{ x: 500 }],
  luggage: [{ x: 560 }],
  appliances: [{ x: 1410 }],
  optical: [{ x: 480 }],
  billing: [{ x: 1200 }],
  helpdesk: [{ x: 1180 }],
  grocery: [{ x: 700 }],
  ethnic: [{ x: 455 }, { x: 1570 }],
  whitegoods: [{ x: 560, y: FLOOR - 580 }, { x: 935 }],
  fashion: [{ x: 870 }, { x: 2000, y: FLOOR - 600 }],
  sports: [{ x: 975 }, { x: 1850 }],
  beauty: [{ x: 480 }, { x: 2090 }],
  boutique: [{ x: 600, y: 210 }],
  checkout: [{ x: 300 }, { x: 2230 }],
  eyewear: [{ x: 1360, y: FLOOR - 640, w: 150 }, { x: 2150 }],
  cashdesk: [{ x: 300 }],
  scanlane: [{ x: 1320, y: FLOOR - 560, w: 150 }],
  gadget: [{ x: 1520 }],
  homeware: [{ x: 1480 }],
  sale: [{ x: 1880 }],
  shopfront: [{ x: 1530 }],
  backroom: [{ x: 1000, y: FLOOR - 640, w: 150 }],
};

const WORLD: Record<SetName, number> = { store: 1600, mall: 2400, footwear: 1600, supermarket: 1700, electronics: 1600, trialroom: 1600, luggage: 1600, appliances: 1600, optical: 1600, billing: 1800, helpdesk: 1600, grocery: 2300, ethnic: 2300, whitegoods: 2300, fashion: 2200, sports: 2300, beauty: 2300, checkout: 2500, eyewear: 2400, cashdesk: 1800, scanlane: 2000, gadget: 1800, homeware: 1800, sale: 2140, shopfront: 1800, backroom: 2000, boutique: 2200, plate: 2000 };
// each set has its own wall/floor tint so lessons don't all look alike
const THEME: Record<SetName, { wall: string; floor: string }> = {
  store: { wall: P.wall, floor: P.floor },
  mall: { wall: P.wall, floor: P.floor },
  footwear: { wall: '#F7F2EA', floor: '#E8E1D5' },
  supermarket: { wall: '#F1F5F3', floor: '#E3E8E5' },
  electronics: { wall: '#F2F3F6', floor: '#E2E4E9' },
  trialroom: { wall: '#F5F1F3', floor: '#E6E0E2' },
  luggage: { wall: '#F3F4EF', floor: '#E4E5DE' },
  appliances: { wall: '#F4F2EE', floor: '#E5E2DC' },
  optical: { wall: '#F2F4F5', floor: '#E2E5E7' },
  billing: { wall: '#F5F3EF', floor: '#E6E3DD' },
  helpdesk: { wall: '#F1F3F6', floor: '#E2E5EA' },
  grocery: { wall: '#F3F5EF', floor: '#E4E7DF' },
  ethnic: { wall: '#F7F1EA', floor: '#E8DFD3' },
  whitegoods: { wall: '#EEF2F4', floor: '#DFE4E7' },
  fashion: { wall: '#F6F1EC', floor: '#E7E0D8' },
  sports: { wall: '#F0F2F1', floor: '#DCDFDD' },
  beauty: { wall: '#F8F1F0', floor: '#E8DEDC' },
  checkout: { wall: '#EEF1F4', floor: '#DCE0E5' },
  eyewear: { wall: '#F3F1EC', floor: '#E2DED6' },
  cashdesk: { wall: '#F4F1EA', floor: '#E4DFD5' },
  scanlane: { wall: '#F0F3EE', floor: '#DFE3DC' },
  gadget: { wall: '#EEF0F5', floor: '#DCDFE6' },
  homeware: { wall: '#F7EFE8', floor: '#E7DED4' },
  sale: { wall: '#F3F0F4', floor: '#E2DEE3' },
  shopfront: { wall: '#3E424C', floor: '#555A65' },
  backroom: { wall: '#ECE8E0', floor: '#D8D3C9' },
  boutique: { wall: '#EFE8DE', floor: '#DCD2C4' },
  plate: { wall: '#F6F1EC', floor: '#E7E0D8' },
};
const SPEED = 330; // world units per second when walking

type Resolved = { x: number; look: Look; mouth: Mouth; arms: Arms; visible: boolean; walk?: number };

function resolveActor(key: 'associate' | 'customer' | 'manager', beats: { f: number; b: Beat }[], frame: number, fps: number, init: Resolved): Resolved {
  const st: Resolved = { ...init };
  let x0 = init.x;
  for (const { f, b } of beats) {
    const a = b[key];
    if (!a) continue;
    if (a.x !== undefined && a.snap) {
      if (frame >= f) { st.x = a.x; st.walk = undefined; }
      x0 = a.x;
    } else if (a.x !== undefined) {
      const dx = a.x - x0;
      const dur = Math.max(10, (Math.abs(dx) / SPEED) * fps);
      if (frame >= f) {
        const t = Math.min(1, (frame - f) / dur);
        st.x = x0 + dx * Easing.inOut(Easing.quad)(t);
        st.walk = t < 1 && Math.abs(dx) > 1 ? (frame - f) * 0.32 : undefined;
      }
      x0 = a.x;
    }
    if (frame < f) continue;
    if (a.look) st.look = a.look;
    if (a.mouth) st.mouth = a.mouth;
    if (a.arms) st.arms = a.arms;
    if (a.visible !== undefined) st.visible = a.visible;
  }
  return st;
}

export const Illustration: React.FC<{ visual: Visual; width: number; height: number; delay?: number; bare?: boolean }> = ({ visual, width, height, delay = 0, bare = false }) => {
  const { frame, fps, at, lesson, startF } = useScene();
  const worldW = WORLD[visual.set];
  const beats = visual.beats
    .map((b) => ({ f: at(b.at, 0) + Math.round((b.delay ?? 0) * fps), b }))
    .sort((p, q) => p.f - q.f);

  const isStore = visual.set !== 'mall';
  const assocStyle = CAST[visual.cast?.associate ?? DEFAULT_CAST.associate] ?? CAST.ritu;
  const custStyle = CAST[visual.cast?.customer ?? DEFAULT_CAST.customer] ?? CAST.meera;
  const theme = visual.set === 'plate' ? plateTheme(visual.plate, visual.plateArt) : THEME[visual.set];
  const ASSOC_X: Record<SetName, number> = { store: 740, mall: 400, footwear: 630, supermarket: 900, electronics: 640, trialroom: 600, luggage: 620, appliances: 1000, optical: 1100, billing: 830, helpdesk: 760, grocery: 760, ethnic: 1210, whitegoods: 1330, fashion: 1360, sports: 1530, beauty: 1350, checkout: 560, eyewear: 1770, cashdesk: 1060, scanlane: 1060, gadget: 1160, homeware: 1160, sale: 1500, shopfront: 700, backroom: 1180, boutique: 1260, plate: 1200 };
  const assocInit: Resolved = { x: visual.set === 'plate' ? plateAssocX(visual.plate) : ASSOC_X[visual.set], look: 'forward', mouth: 'neutral', arms: 'down', visible: isStore };
  const custInit: Resolved = { x: isStore ? -200 : 400, look: 'forward', mouth: 'neutral', arms: 'bag', visible: true };
  const assoc = resolveActor('associate', beats, frame, fps, assocInit);
  const cust = resolveActor('customer', beats, frame, fps, custInit);
  const hasMgr = beats.some(({ b }) => b.manager);
  const mgrInit: Resolved = { x: worldW + 200, look: 'left', mouth: 'neutral', arms: 'down', visible: hasMgr };
  const mgr = resolveActor('manager', beats, frame, fps, mgrInit);
  const mgrBase = CAST[visual.cast?.manager ?? 'harpreet'] ?? CAST.harpreet;
  const mgrStyle = visual.plainManager ? mgrBase : managerLook(mgrBase);

  let folding = false;
  let bubble: Beat['bubble'] = null;
  let bubbleF = 0;
  let camera: number | null = null;
  for (const { f, b } of beats) {
    if (frame < f) continue;
    if (b.folding !== undefined) folding = b.folding;
    if (b.bubble !== undefined) { bubble = b.bubble; bubbleF = f; }
    if (b.camera !== undefined) camera = b.camera;
  }

  // camera: follow the visible actors, clamped to the set
  // zoom in on the store in wide frames; square/portrait frames keep headroom for speech bubbles
  const tall = height >= width * 0.95;
  const R = tall ? visual.reel : undefined;
  if (R?.camera !== undefined) camera = R.camera;
  const vh = 900 / (R?.zoom ?? visual.zoom ?? (isStore && width / height > 1.2 ? 1.25 : 1));
  const vw = vh * (width / height);
  const xs = [assoc.visible ? assoc.x : null, cust.visible && cust.x > -100 ? cust.x : null, hasMgr && mgr.visible && mgr.x < worldW + 100 ? mgr.x : null].filter((v): v is number => v !== null);
  const follow = xs.length ? xs.reduce((a, b) => a + b, 0) / xs.length : worldW / 2;
  const target = camera ?? follow;
  const cx = vw >= worldW ? worldW / 2 : Math.max(vw / 2 - 60, Math.min(worldW - vw / 2 + 60, target));
  const fy = R?.focusY ?? visual.focusY;
  const vy = fy !== undefined ? fy - vh / 2 : FLOOR + 150 - vh;

  // timed state lists (tray, pole): the last entry whose cue has passed
  const latest = <T extends { at?: string; delay?: number }>(list?: T[]): T | undefined => {
    let cur: T | undefined;
    for (const e of list ?? []) if (frame >= at(e.at, 0) + Math.round((e.delay ?? 0) * fps)) cur = e;
    return cur;
  };
  const talk = (who: 'associate' | 'customer' | 'manager'): Mouth | undefined => (bubble && bubble.who === who && frame - bubbleF < fps * 2.2 ? 'talk' : undefined);
  const bubbleP = spring({ frame: frame - bubbleF, fps, config: SPRING.pop });
  const enter = spring({ frame: frame - delay, fps, config: SPRING.soft });
  const label = spring({ frame: frame - delay - 6, fps, config: SPRING.snappy });

  // lessons marked `alive`: blinking, breathing, blended moves and a mouth that follows the voice
  const living = (key: 'associate' | 'customer' | 'manager', who: string, init: Resolved, now: Resolved, mouth: Mouth): Partial<PersonPose> => {
    if (!lesson.alive) return {};
    const t = voiceTime(startF + frame, fps), seed = hash(who);
    const line = speaking(lesson, who, t), lip = lipsAt(line, who, t);
    const past = (k: number) => resolveActor(key, beats, frame - k, fps, init);
    let from: Arms | undefined, k = 1;
    for (; k <= 11; k++) { const a = past(k).arms; if (a !== now.arms) { from = a; break; } }
    const dir = (l: Look) => (l === 'left' ? -1 : l === 'right' ? 1 : 0);
    return {
      alive: true, mouth: lip ? 'talk' : mouth === 'talk' && line ? 'neutral' : mouth,
      open: lip ? lip.open : 0.12 + 0.45 * Math.abs(Math.sin(frame * 0.42 + seed * 6)) * Math.abs(Math.sin(frame * 0.11)), wide: lip?.wide ?? Math.sin(frame * 0.2) * 0.5,
      blink: folding && key === 'associate' ? 0 : blinkAt(t, seed), gaze: gazeAt(t, seed),
      turn: smooth((u) => dir(past(Math.round((t - u) * fps)).look), t, 0.3), happy: smooth((u) => (past(Math.round((t - u) * fps)).mouth === 'smile' ? 1 : 0.25), t, 0.3),
      breathe: t * 1.9 + seed * 6, lean: now.walk === undefined ? 0.5 * Math.sin(t * 0.8 + seed * 6) : 0,
      ...(from !== undefined ? { from, t: ease(k / 11) } : {}),
    };
  };
  const castId = { associate: visual.cast?.associate ?? DEFAULT_CAST.associate, customer: visual.cast?.customer ?? DEFAULT_CAST.customer, manager: visual.cast?.manager ?? 'harpreet' };
  const assocEl = assoc.visible ? (
    <Person variant={PERSON_VARIANT} style={assocStyle} x={assoc.x} y={FLOOR}
      pose={{ look: folding ? 'down' : assoc.look, mouth: talk('associate') ?? assoc.mouth, arms: folding ? 'fold' : assoc.arms, walk: assoc.walk, talkPhase: frame * 0.9, ...living('associate', castId.associate, assocInit, { ...assoc, arms: assoc.arms }, talk('associate') ?? assoc.mouth), ...(folding ? { from: undefined, t: 1 } : {}) }} />
  ) : null;
  const custEl = cust.visible ? (
    <Person variant={PERSON_VARIANT} style={custStyle} x={cust.x} y={FLOOR}
      pose={{ look: cust.look, mouth: talk('customer') ?? cust.mouth, arms: cust.arms, walk: cust.walk, talkPhase: frame * 0.9, ...living('customer', castId.customer, custInit, cust, talk('customer') ?? cust.mouth) }} />
  ) : null;

  const mgrEl = hasMgr && mgr.visible ? (
    <Person variant={PERSON_VARIANT} style={mgrStyle} x={mgr.x} y={FLOOR}
      pose={{ look: mgr.look, mouth: talk('manager') ?? mgr.mouth, arms: mgr.arms, walk: mgr.walk, talkPhase: frame * 0.9 + 3, ...living('manager', castId.manager, mgrInit, mgr, talk('manager') ?? mgr.mouth) }} />
  ) : null;

  let measureEl: React.ReactNode = null;
  if (visual.measure) {
    const m = visual.measure;
    const mp = interpolate(frame - at(m.at, 0), [0, 20], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
    const y = m.y ?? FLOOR + 70;
    const x2 = m.x1 + (m.x2 - m.x1) * mp;
    // a short line would vanish under the pill, so the pill sits above it
    const py = m.x2 - m.x1 < 400 ? y - 66 : y;
    measureEl = mp > 0 ? (
      <g>
        <line x1={m.x1} y1={y} x2={x2} y2={y} stroke={P.ink} strokeWidth={6} strokeDasharray="18 12" strokeLinecap="round" />
        <line x1={m.x1} y1={y - 22} x2={m.x1} y2={y + 22} stroke={P.ink} strokeWidth={6} strokeLinecap="round" />
        {mp > 0.95 ? <line x1={m.x2} y1={y - 22} x2={m.x2} y2={y + 22} stroke={P.ink} strokeWidth={6} strokeLinecap="round" /> : null}
        <g opacity={Math.max(0, (mp - 0.6) / 0.4)}>
          <rect x={(m.x1 + m.x2) / 2 - 130} y={py - 36} width={260} height={72} rx={36} fill={P.lime} />
          <text x={(m.x1 + m.x2) / 2} y={py + 13} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={38} fill={P.ink}>{m.text}</text>
        </g>
      </g>
    ) : null;
  }

  // shopfront: shutter height eases between states; lights and padlock on their cues
  const cueF = (c?: { at?: string; delay?: number }) => (c ? at(c.at, 0) + Math.round((c.delay ?? 0) * fps) : Infinity);
  let shutterV = visual.shutter?.[0]?.v ?? 0;
  (visual.shutter ?? []).slice(1).forEach((e, i) => {
    const prev = visual.shutter![i].v;
    const f = cueF(e);
    if (frame >= f) shutterV = prev + (e.v - prev) * Easing.inOut(Easing.cubic)(Math.min(1, (frame - f) / (fps * 1.6)));
  });
  const lightsV = visual.lightsOff ? interpolate(frame - cueF(visual.lightsOff), [0, 3, 5, 10], [1, 0.3, 0.7, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 1;
  const padlockV = visual.padlock && frame >= cueF(visual.padlock) ? spring({ frame: frame - cueF(visual.padlock), fps, config: SPRING.pop }) : 0;

  const speaker = bubble ? (bubble.who === 'associate' ? assoc : bubble.who === 'manager' ? mgr : cust) : null;

  return (
    <div
      style={{
        position: 'relative', width, height, overflow: 'hidden', background: P.wall,
        // bare = full-bleed (course hero images), no card frame or entrance
        ...(bare ? {} : {
          borderRadius: 32, border: `2px solid ${C.borderStrong}`, boxShadow: '0 40px 80px -48px rgba(21,23,28,0.35)',
          transform: `translateY(${(1 - enter) * 40}px) scale(${0.96 + 0.04 * enter})`, opacity: Math.min(1, enter * 1.5),
        }),
      }}
    >
      {STORE_BRANDING !== 'none' ? <Img src={staticFile('brand/logo.png')} style={{ position: 'absolute', width: 1, height: 1, opacity: 0 }} /> : null}
      <svg width={width} height={height} viewBox={`${cx - vw / 2} ${vy} ${vw} ${vh}`} style={{ display: 'block' }}>
        <Room width={worldW} wall={visual.wall ?? theme.wall} floor={theme.floor} />
        {STORE_BRANDING === 'poster' ? (BRAND_SLOTS[visual.set] ?? []).map((b, i) => <BrandPoster key={i} x={b.x} y={b.y} w={b.w} />) : null}
        {STORE_BRANDING === 'banner' ? (BRAND_SLOTS[visual.set] ?? []).map((b, i) => <BrandBanner key={i} x={b.x + 20} />) : null}
        {visual.set === 'store' ? (
          <>
            <Entrance x={60} />
            <Rack x={1100} />
            {assocEl}
            <FoldTable x={560} folding={folding ? frame * 0.16 : 0} />
            {custEl}
            {mgrEl}
          </>
        ) : visual.set === 'shopfront' ? (
          <>
            <ShopFront x={260} width={1180} shutter={shutterV} lights={lightsV} padlock={padlockV} />
            {assocEl}
            {custEl}
            {mgrEl}
          </>
        ) : visual.set === 'backroom' ? (
          <>
            <Backroom layer="back" kind={visual.backroomKind ?? 'apparel'} x={0} width={2000} cartons={visual.cartons ?? 9} open={false} torn={!!visual.torn} labels={!!visual.rackLabels} messy={visual.messy ? Math.min(frame >= cueF(visual.messy) ? 1 : 0, 1 - interpolate(frame - cueF(visual.messy.clean), [0, 20], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })) : 0} />
            {custEl}
            {assocEl}
            <Backroom layer="front" kind={visual.backroomKind ?? 'apparel'} x={0} width={2000} cartons={0} open={!!visual.openBox && frame >= cueF(visual.openBox)} torn={false} />
            {mgrEl}
          </>
        ) : visual.set === 'footwear' ? (
          <>
            <Entrance x={60} />
            <ShoeWall x={880} width={640} />
            <TrialBench x={420} />
            {assocEl}
            {custEl}
          </>
        ) : visual.set === 'supermarket' ? (
          <>
            <Gondola x={60} width={520} />
            <Gondola x={1120} width={520} seed={3} />
            <Trolley x={700} />
            {assocEl}
            {custEl}
          </>
        ) : visual.set === 'trialroom' ? (
          <>
            <Rack x={70} width={360} />
            <TrialRooms x={760} open={visual.trialOpen ?? -1} />
            {assocEl}
            {custEl}
            {mgrEl}
          </>
        ) : visual.set === 'fashion' ? (
          <>
            <Entrance x={60} />
            <Rack x={380} width={400} />
            <Cubbies x={1100} width={460} />
            <HangSign x={1120} width={420} y={FLOOR - 690} text="EXCHANGE · RETURNS" />
            <PolicyBoard x={1760} y={FLOOR - 600} />
            {assocEl}
            <BillingCounter x={1110} width={440} />
            {custEl}
            {mgrEl}
            {measureEl}
          </>
        ) : visual.set === 'gadget' ? (
          <>
            <Entrance x={40} width={220} />
            <HeadphoneWall x={300} width={400} />
            <HangSign x={880} width={420} y={FLOOR - 660} text="BILLING · PAY HERE" />
            {assocEl}
            <CashDesk x={780} width={660} />
            {custEl}
            {mgrEl}
            {visual.soundSay ? (() => {
              const f = at(visual.soundSay.at, 0) + Math.round((visual.soundSay.delay ?? 0) * fps);
              if (frame < f) return null;
              const p = spring({ frame: frame - f, fps, config: SPRING.pop });
              const sx = 780 + 192, sy = FLOOR - 264 - 54;
              const w = 40 + visual.soundSay.text.length * 19;
              // once the app card confirms, the soundbox bubble steps back: it is only a hint
              const appF = visual.appCard ? at(visual.appCard.at, 0) + Math.round((visual.appCard.delay ?? 0) * fps) : Infinity;
              const dim = interpolate(frame - appF, [0, 10], [1, 0.45], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
              return (
                <g opacity={Math.min(1, p * 1.6) * dim}>
                  {[0, 1, 2].map((i) => <path key={i} d={`M${sx + 40 + i * 14} ${sy + 4 - i * 8} Q${sx + 54 + i * 18} ${sy + 26} ${sx + 40 + i * 14} ${sy + 48 + i * 8}`} stroke={P.ink} strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.4 + 0.6 * Math.max(0, Math.sin(frame / 5 - i))} />)}
                  <g transform={`translate(${sx} ${sy - 70}) scale(${0.7 + 0.3 * p})`}>
                    <rect x={-w / 2} y={-34} width={w} height={68} rx={34} fill={P.lime} stroke={P.ink} strokeWidth={4} />
                    <text y={12} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={32} fill={P.ink}>{visual.soundSay.text}</text>
                  </g>
                </g>
              );
            })() : null}
          </>
        ) : visual.set === 'scanlane' ? (
          <>
            <Gondola x={40} width={440} />
            <Gondola x={1560} width={420} seed={3} />
            <HangSign x={1060} width={440} y={FLOOR - 660} text="CHECKOUT · BILLING" />
            <QueueLine x={300} count={visual.queue ?? 2} gap={115} />
            {assocEl}
            <ScanCounter x={560} width={980} />
            {custEl}
            {visual.trolley ? <LoadedTrolley x={1260} flip ring={visual.lowerRing ? spring({ frame: frame - at(visual.lowerRing.at, 0) - Math.round((visual.lowerRing.delay ?? 0) * fps), fps, config: SPRING.snappy }) : 0} /> : null}
          </>
        ) : visual.set === 'sale' ? (
          <>
            <Entrance x={40} width={220} />
            <HangSign x={300} width={360} y={FLOOR - 560} text="SEASON SALE" />
            <TeeTable x={330} width={400} offer={visual.offer?.text} sub={visual.offer?.sub} />
            <Rack x={770} width={300} tagText="SALE" />
            <HangSign x={1500} width={260} y={FLOOR - 650} text="BILLING" />
            {assocEl}
            <SaleCounter x={1220} width={600} screen={latest(visual.screen)} items={latest(visual.items)?.n ?? 0} />
            {custEl}
            {mgrEl}
            {measureEl}
          </>
        ) : visual.set === 'homeware' ? (
          <>
            <PendantLamp x={860} drop={150} />
            <PendantLamp x={1200} drop={150} />
            <CrockeryWall x={80} width={540} />
            {assocEl}
            <TillDesk x={700} width={680} tray={latest(visual.tray)?.notes} pole={latest(visual.pole)?.text} />
            {custEl}
            {mgrEl}
          </>
        ) : visual.set === 'cashdesk' ? (
          <>
            <Entrance x={40} width={220} />
            <WallClock x={1580} y={235} r={50} time={visual.clock ?? '09:45'} />
            <BagShelf x={1380} width={400} />
            {assocEl}
            <CashDesk x={680} width={660} print={visual.printing && !(visual.printing.tear !== undefined && frame >= at(visual.printing.at, 0) + Math.round(visual.printing.tear * fps)) ? interpolate(frame - at(visual.printing.at, 0) - Math.round((visual.printing.delay ?? 0) * fps), [0, 40], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 0} />
            {custEl}
            {mgrEl}
            {(visual.alerts?.items ?? []).map((a, i) => {
              const sp: { x: number; y: number; ax?: number; ay?: number } = cashDeskSpots(680)[a.spot];
              const f = at(visual.alerts?.at, 0) + Math.round((a.delay ?? 0) * fps);
              return frame >= f ? <AlertPill key={i} x={sp.x} y={sp.y} ax={sp.ax} ay={sp.ay} text={a.text} p={spring({ frame: frame - f, fps, config: SPRING.pop })} /> : null;
            })}
          </>
        ) : visual.set === 'eyewear' ? (
          <>
            <Entrance x={60} />
            <EyeTestCorner x={360} />
            <FrameWall x={800} width={520} />
            <PickupShelf x={1580} width={380} />
            {assocEl}
            <OrderDesk x={1560} width={420} />
            {custEl}
            {mgrEl}
            {measureEl}
          </>
        ) : visual.set === 'checkout' ? (
          <>
            <HangSign x={1180} width={560} y={FLOOR - 820} text="CHECKOUT · BILLING" />
            <ImpulseRack x={80} width={200} />
            <QueueLine x={1160} count={visual.queue ?? 3} gap={115} />
            {assocEl}
            {custEl}
            {mgrEl}
            <CheckoutLane x={1560} n={2} open />
            <CheckoutLane x={2060} n={3} open={!!visual.laneOpen} />
            {measureEl}
          </>
        ) : visual.set === 'plate' ? (
          <>
            <PlateLayer id={visual.plate} layer="back" art={visual.plateArt} />
            {assocEl}
            <PlateLayer id={visual.plate} layer="front" art={visual.plateArt} />
            {custEl}
            {mgrEl}
            {measureEl}
          </>
        ) : visual.set === 'boutique' ? (
          <>
            <Entrance x={60} />
            <SeatingCorner x={360} />
            {[1010, 1260, 1510].map((lx) => <PendantLamp key={lx} x={lx} drop={150} />)}
            <VitrineWall x={940} width={640} kind={visual.boutique} />
            <StockDoor x={1760} title="PRIVATE VIEWING" sub="By appointment" />
            {assocEl}
            <DisplayCounter x={1040} width={440} tray={visual.watchTray ?? 0} kind={visual.boutique} />
            {custEl}
            {mgrEl}
            {measureEl}
          </>
        ) : visual.set === 'beauty' ? (
          <>
            <Entrance x={60} />
            <TesterTable x={380} width={400} />
            <BeautyWall x={1120} width={560} />
            <StockDoor x={1880} title="STAFF ROOM" sub="Store manager" />
            {assocEl}
            <BeautyCounter x={1120} width={460} />
            {custEl}
            {mgrEl}
            {measureEl}
          </>
        ) : visual.set === 'sports' ? (
          <>
            <Entrance x={60} />
            <SneakerWall x={360} width={560} />
            <FittingPouf x={960} />
            <BoxShelf x={1330} width={460} />
            <HangSign x={1350} width={420} y={FLOOR - 660} text="BILLING · EXCHANGE" />
            <StockDoor x={2060} />
            {assocEl}
            <BillingCounter x={1330} width={460} flip />
            {custEl}
            {mgrEl}
            {measureEl}
          </>
        ) : visual.set === 'whitegoods' ? (
          <>
            <Entrance x={60} />
            {[360, 530, 700, 870].map((wx, i) => <WashingMachine key={wx} x={wx} color={['#F1F1EE', '#D9DCE0', '#F1F1EE', '#3A3D45'][i]} />)}
            <HangSign x={420} width={500} y={FLOOR - 660} text="WASHING MACHINES" />
            <DeliveryBoard x={1210} />
            <HangSign x={1100} width={440} y={FLOOR - 660} text="DELIVERY · INSTALLATION" />
            {assocEl}
            <DeliveryDesk x={1120} width={420} />
            {STORE_BRANDING === 'uniform' ? <CounterDecal x={1180} y={FLOOR - 120} s={54} /> : null}
            {[1760, 1930, 2100].map((fx, i) => <Fridge key={fx} x={fx} color={['#DADDE1', '#3A3D45', '#C9D3DA'][i]} />)}
            {custEl}
            {measureEl}
          </>
        ) : visual.set === 'ethnic' ? (
          <>
            <Entrance x={60} />
            <QueueFigures x={400} count={2} />
            <Mannequin x={720} kind="sherwani" />
            <Mannequin x={880} kind="lehenga" />
            <GarmentRail x={1000} width={420} />
            <HangSign x={1040} width={340} y={FLOOR - 660} text="ALTERATION" />
            {assocEl}
            <AlterationCounter x={1000} width={420} />
            {STORE_BRANDING === 'uniform' ? <CounterDecal x={1060} y={FLOOR - 120} s={54} /> : null}
            <HangSign x={1820} width={300} y={FLOOR - 660} text="SEATING" />
            <Sofa x={1840} width={300} />
            {custEl}
            {measureEl}
          </>
        ) : visual.set === 'grocery' ? (
          <>
            <HangSign x={110} width={300} y={FLOOR - 660} text="BILLING" />
            <BillingCounter x={80} width={400} />
            <Trolley x={560} />
            <HangSign x={1100} width={780} y={FLOOR - 660} text="AISLE 4 · CHAWAL · DAAL · ATTA" />
            <AisleShelf x={1060} width={680} feature={{ col: 4, price: visual.price ?? '₹199' }} gapLabel={visual.shelfGap?.label} gap={visual.shelfGap ? (frame >= cueF(visual.shelfGap) ? 1 : 0) * (1 - interpolate(frame - cueF(visual.shelfGap.refill), [0, 18], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })) : 0} />
            <AisleShelf x={1800} width={460} seed={3} />
            {assocEl}
            {custEl}
          </>
        ) : visual.set === 'helpdesk' ? (
          <>
            <ReturnsShelf x={80} width={400} />
            {assocEl}
            <HelpDesk x={560} width={520} />
            {custEl}
          </>
        ) : visual.set === 'billing' ? (
          <>
            <Entrance x={60} />
            <rect x={500} y={FLOOR - 640} width={680} height={90} rx={14} fill={P.ink} />
            <rect x={530} y={FLOOR - 612} width={40} height={34} rx={8} fill={P.lime} />
            <rect x={590} y={FLOOR - 604} width={250} height={18} rx={6} fill="rgba(255,255,255,0.45)" />
            {(visual.queue ?? 3) > 0 ? <QueueFigures x={1420} count={visual.queue ?? 3} /> : null}
            {assocEl}
            <BillingCounter x={580} width={500} />
            {custEl}
            {mgrEl}
          </>
        ) : visual.set === 'optical' ? (
          <>
            <Entrance x={60} />
            <FrameWall x={880} width={640} />
            <OpticalCounter x={380} width={400} />
            {assocEl}
            {custEl}
          </>
        ) : visual.set === 'appliances' ? (
          <>
            <ApplianceWall x={80} width={640} />
            <CompareCounter x={930} width={440} />
            {assocEl}
            {custEl}
          </>
        ) : visual.set === 'luggage' ? (
          <>
            <Entrance x={60} />
            <LuggageWall x={900} width={620} />
            <LuggagePlinth x={380} />
            {assocEl}
            {custEl}
          </>
        ) : visual.set === 'electronics' ? (
          <>
            <Entrance x={60} />
            <TvWall x={900} width={620} />
            {assocEl}
            <DemoTable x={420} />
            {custEl}
          </>
        ) : (
          <>
            <Storefront x={80} highlight />
            <Storefront x={880} />
            <Storefront x={1680} />
            {assocEl}
            {custEl}
            {measureEl}
          </>
        )}
        {bubble && speaker ? (
          <Bubble x={speaker.x + (bubble.who === 'associate' ? 40 : -40)} y={FLOOR - 470} text={bubble.text} p={bubbleP}
            side={speaker.x > cx ? 'left' : 'right'} maxW={Math.min(620, vw * 0.62)} minY={vy + (visual.clearTop ? 12 : visual.label ? 90 : 24) * (vh / height)}
            minX={cx - vw / 2 + 24 * (vh / height)} maxX={cx + vw / 2 - 24 * (vh / height)} />
        ) : null}
      </svg>
      {visual.appCard ? (() => {
        const ac = visual.appCard;
        const f = at(ac.at, 0) + Math.round((ac.delay ?? 0) * fps);
        if (frame < f) return null;
        const p = spring({ frame: frame - f, fps, config: SPRING.pop });
        const sq = height >= width * 0.95;
        return (
          <div style={{ position: 'absolute', right: 22, bottom: 22, fontFamily: FONT, background: '#1F2633', color: C.surface, borderRadius: 22, border: `3px solid ${C.ink}`, padding: sq ? '14px 20px' : '16px 24px', boxShadow: '0 30px 60px -30px rgba(21,23,28,0.6)', opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 30}px) scale(${0.9 + 0.1 * p})`, transformOrigin: 'bottom right' }}>
            <div style={{ fontSize: 18, fontWeight: 720, color: '#8E9AAD', letterSpacing: '0.08em' }}>MERCHANT APP · STORE</div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 14, marginTop: 6 }}>
              <span style={{ fontSize: sq ? 44 : 48, fontWeight: 840, letterSpacing: '-0.03em' }}>{ac.amount}</span>
              <span style={{ background: '#2F8F4E', borderRadius: 999, padding: '4px 14px', fontSize: 22, fontWeight: 820 }}>{ac.status ?? 'SUCCESS'}</span>
            </div>
            {ac.time ? <div style={{ fontSize: 20, fontWeight: 700, color: '#B9C3D3', marginTop: 4 }}>Received via UPI · {ac.time}</div> : null}
          </div>
        );
      })() : null}
      {visual.label ? (
        <div
          style={{
            position: 'absolute', left: 22, top: 22, fontFamily: FONT, fontSize: 30, fontWeight: 650,
            background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 22px',
            opacity: label, transform: `translateX(${(1 - label) * -20}px)`,
          }}
        >
          {visual.label}
        </div>
      ) : null}
    </div>
  );
};
