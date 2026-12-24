import type { IconName } from './components/Icon';
import type { Visual } from './illustrations/Illustration';
import type { Arms } from './illustrations/Person';

// A spoken line of the script. Times are seconds from the start of the
// voiceover file (the lesson body starts right after the branded intro).
export type Line = {
  id: string;
  text: string; // exactly what is said; used for captions
  start: number;
  end: number;
  marks?: [number, number, number][]; // spoken words: start, end, letters (set by align)
  // multi-voice lessons (scripts/dialogue.py)
  who?: string; // cast id of the character speaking; absent = the narrator
  name?: string; // shown before the caption
  to?: string; // who they are talking to
  gest?: Arms; // gesture while speaking
  lip?: Lip; // mouth shapes, 30 a second
  chorus?: Record<string, Lip>; // several people saying the same words
};
export type Lip = { o: string; w: string };

type Cue = { at?: string; delay?: number; w?: string };
export type FilmCue = Cue;
export type FilmSet = 'street' | 'staff' | 'home' | 'floor' | 'shop' | 'stock' | 'exit' | 'mart' | 'cartons' | 'diary' | 'tag' | 'pos' | 'shelf' | 'roster' | 'kurtas' | 'label' | 'aisle' | 'pack' | 'fifo' | 'bay' | 'price' | 'crate' | 'till' | 'packing' | 'mrp' | 'upi' | 'cash' | 'bill' | 'return' | 'login' | 'bags' | 'road' | 'lift' | 'rest' | 'ladder' | 'safestore' | 'stockroom' | 'fire' | 'sum' | 'salary' | 'slip' | 'jar' | 'hospital' | 'certificate';
export type FilmTone = 'day' | 'night' | 'dim' | 'flash' | 'cctv' | 'evening' | 'alarm';
export type FilmItem = 'phone' | 'shirt' | 'file' | 'slip' | 'diary' | 'shirts' | 'kurta' | 'packet' | 'carrybag' | 'carton' | 'water';
type TextCue = Cue & { icon?: IconName; text: string; no?: boolean; swap?: Cue & { text: string } };
export type HuddleShot = Cue & {
  kind: 'wide' | 'cu' | 'group' | 'demo';
  who?: string; // cu / group: who the camera is on
  label?: string; title?: string; // wide: corner pill and big title
  q?: { n: number; text: string; hl?: string }; // the question, beside the person asking
  a?: { head: string; hl?: string; items: (Cue & { icon: IconName; text: string })[] }; // the answer, beside the trainer
  visual?: Visual; // demo: what it looks like on the floor
  chips?: (Cue & { icon: IconName; text: string })[]; // demo: steps ticked as they are said
  words?: (Cue & { icon: IconName; text: string })[]; // wide: closing words over the team
  high?: boolean; // wide: leave room above for `words`
};

type SceneBase = {
  // the line id this scene starts on; it runs until the next scene starts
  from: string;
  lead?: number; // seconds the scene comes in before that line, so people are in place when they speak
};

export type Scene = SceneBase &
  (
    | { type: 'hook'; text: string; highlight?: string; kicker?: string; visual?: Visual }
    | { type: 'story'; visual: Visual }
    | {
        type: 'huddle'; // team Q&A: a trainer and staff talking, with its own cuts
        trainer: { id: string; role: string };
        team: { id: string; role?: string }[];
        shots: HuddleShot[];
        acts?: (Cue & { who: string; arms: Arms })[]; // extra gestures
        moods?: (Cue & { who: string; hold: number; happy: number })[];
      }
    | { type: 'shots'; quiet?: boolean; shots: Shot3D[] } // a 3D lesson (src/scenes/Shots.tsx)
    | {
        // a short acted film: actors, camera and props follow cue lists (src/scenes/Film.tsx)
        type: 'film';
        quiet?: boolean; // no whoosh on cuts: the score carries the scene
        set: FilmSet;
        actors: {
          id: string; look?: string; manager?: boolean; x: number; y?: number; k?: number; arms?: Arms; turn?: number; happy?: number; nod?: number; down?: number; item?: FilmItem; in?: FilmSet[]; only?: FilmTone[]; as?: string; show?: Cue; mirror?: boolean; behind?: boolean; // only: just in these looks (a flashback); as: whose voice moves the mouth
          // in: only drawn on these sets; behind: stands behind the counter or table
          keys?: (Cue & { x?: number; k?: number; y?: number; dur?: number; arms?: Arms; turn?: number; happy?: number; brow?: number; nod?: number; down?: number; shake?: number; item?: FilmItem | ''; look?: string })[];
        }[];
        cams: (Cue & { cx: number; cy: number; vh: number; dur?: number; focus?: string[]; set?: FilmSet; tone?: FilmTone; stamp?: string })[]; // set: cut to another place; stamp: CCTV time
        // dur: eased move; without it, a cut
        pages?: (Cue & { n?: string; word: string; hand: 'a' | 'b' | 'neha' | 'rohit'; wrong?: string; right?: string[]; mark?: Cue; strike?: Cue; live?: Cue[]; title?: boolean })[]; // set 'diary': the page open from each cue
        fx?: Record<string, (Cue & { v: number; dur?: number })[]>; // moving props: door, clock (minutes after 9), locker, phonein
        over?: (Cue & {
          kind: 'bubble' | 'label' | 'name' | 'clock' | 'stamp' | 'chips' | 'list' | 'diary' | 'words' | 'slip' | 'term' | 'jargon' | 'call' | 'timer' | 'say' | 'never' | 'lids' | 'three';
          swap?: Cue & { text: string }; n0?: number; n1?: number; dur?: number; // call: becomes a missed call; timer: seconds from n0 to n1 in `dur`
          sub?: string; // term: what the difficult word means
          closed?: boolean; // slip: still folded
          text?: string; hl?: string; who?: string; think?: boolean; side?: 'left' | 'right'; maxW?: number; x?: number; y?: number; wide?: boolean; off?: Cue;
          items?: (TextCue & { x?: number; y?: number; drop?: Cue })[];
        })[];
      }
    | {
        type: 'shiftclock'; // shift time = on the floor and ready; three jobs fill 15 minutes; the clock goes back
        left: string; leftAt: Cue; right: string; rightAt: Cue; tasksAt: Cue; tasks: (Cue & { icon: IconName; text: string })[];
        total: Cue; totalText: string; rewind: Cue; ruleHead: string; ruleAt?: Cue; rule: string; ruleHl?: string; ready: Cue; readyText: string;
      }
    | {
        type: 'packbag'; // papers drop into a backpack and tick off a list, then a message to the store
        title: string; listAt: Cue; items: (Cue & { kind: 'aadhaar' | 'pan' | 'passbook' | 'photo' | 'letter'; text: string })[];
        vary?: Cue & { text: string }; phone: Cue; contact: string; contactSub: string; day: string; typing: Cue; ask: Cue; askText: string;
      }
    | {
        type: 'dresscode'; // the notice, then shirt, trousers, shoes; close-up on worn-in vs brand-new shoes
        noteAt: Cue; unknownAt: Cue; items: (Cue & { text: string })[]; shoesAt: Cue; stand: Cue; standText: string; fresh: Cue; freshText: string; crossAt: Cue; tickAt?: Cue;
      }
    | {
        type: 'storemap'; // the store drawn in a diary: a line walks from place to place, people are named on the way
        stops: (Cue & { place: 'entrance' | 'sections' | 'trial' | 'billing' | 'display' | 'stock' | 'washroom' | 'exit'; label: string; who?: string })[];
        manager?: Cue & { text: string }; alert?: Cue; slip?: Cue & { lines: string[] }; still?: boolean;
      }
    | { type: 'tenseconds'; kicker: string; asks: (Cue & { text: string; hl?: string })[]; start: Cue; seconds?: number }
    | { type: 'homework'; kicker: string; title: string; hl?: string; rows: (Cue & { text: string })[]; noteAt: Cue; note: string }
    | { type: 'tag'; head: string; title: string; price: string; unit?: string; meta?: string }
    | { type: 'bigNumber'; value: string; unit: string; caption?: string; icon?: IconName; countdown?: boolean }
    | { type: 'points'; title?: string; items: { icon: IconName; text: string; at?: string; delay?: number }[]; visual?: Visual }
    | {
        type: 'chat';
        setting: string;
        messages: { who: 'customer' | 'staff'; text: string; at?: string; delay?: number; name?: string }[]; // delay: seconds after `at`
      }
    | {
        type: 'compare';
        bad: { label: string; text: string };
        good: { label: string; text: string; at?: string };
      }
    | { type: 'recap'; head: string; text: string; highlight?: string; variant?: 'tag' | 'ink'; chips?: string[] }
    | {
        type: 'report';
        title: string;
        sub?: string;
        badge?: string;
        rows: { label: string; value: string; note?: string; status?: 'up' | 'down' | 'flat'; at?: string }[];
        focus?: { row: number; at: string }[];
      }
    | { type: 'pace'; title?: string; bars: { label: string; value: number; display?: string; at?: string }[]; note?: { text: string; at?: string } }
    | { type: 'flow'; title?: string; steps: { title: string; text: string; at?: string; delay?: number }[] }
    | {
        type: 'chain';
        labels?: [string, string]; // pill above: before / after switchAt
        switchAt?: string;
        nodes: { label: string; value: string; prev?: string; dir?: 'up' | 'down'; op?: string }[]; // op: sign after the node
        flag?: { node: number; at: string; note: string };
      }
    | { type: 'checklist'; title: string; badge?: string; items: { text: string; at?: string; delay?: number }[]; visual?: Visual }
    | {
        type: 'tree';
        nodes: { id: string; label: string; sub?: string; parent?: string; at?: string; delay?: number }[]; // delay: seconds after `at`
        focus?: { node: string; at: string; title?: string }[];
        chips?: { node: string; text: string; icon?: IconName; at: string; delay?: number }[];
      }
    | {
        type: 'funnel';
        top: { value: string; label: string };
        bottom: { value: string; label: string };
        leaks: { text: string; fix: string; at?: string; fixDelay?: number }[]; // fixDelay: seconds
      }
    | {
        type: 'receipt';
        title?: string;
        sub?: string;
        items: { name: string; price: string; at?: string; delay?: number }[];
        stats?: { label: string; text: string; at?: string; delay?: number }[];
        note?: { text: string; at?: string };
      }
    | {
        type: 'waterfall';
        title?: string;
        bars: { label: string; value: number; display: string; kind: 'base' | 'step' | 'total'; at?: string }[];
        badge?: { text: string; at?: string };
      }
    | { type: 'timeline'; title?: string; items: { time: string; title: string; text?: string; icon?: IconName; at?: string; delay?: number }[] }
    | {
        type: 'split';
        left: { label: string; visual: Visual; tone?: 'bad' | 'good' };
        right: { label: string; visual: Visual; tone?: 'bad' | 'good'; at?: string; delay?: number };
        verdict?: { text: string; at: string; delay?: number; side: 'left' | 'right' };
      }
    | {
        type: 'fab';
        heads: { text: string; at?: string; delay?: number }[];
        rows: { cells: { text: string; at?: string; delay?: number }[] }[];
        ask?: { text: string; at?: string; delay?: number };
      }
    | { type: 'quiz'; kicker?: string; question: string; highlight?: string; answer: string; answerAt: string; answerLabel?: string }
    | {
        type: 'match';
        leftHead: string;
        rightHead: string;
        pairs: { left: string; right: string; at?: string; delay?: number }[];
        order?: number[]; // right-column slot for each pair
      }
    | { type: 'tiles'; title?: string; items: { icon: IconName; title: string; text?: string; at?: string; delay?: number }[] }
    | {
        type: 'filter';
        title?: string;
        countLabel?: string;
        cards: { label: string; sub?: string; price?: string; out?: number }[]; // out: index of the filter that rules it out
        filters?: { text: string; at?: string; delay?: number }[];
        wobble?: string; // line id: shake the wall (too many choices)
        pick?: { index: number; at?: string; delay?: number; label?: string };
      }
    | {
        type: 'options';
        title?: string;
        items: { name: string; points: string[]; at?: string }[];
        pick: { index: number; at: string; label: string; reasons?: string[] };
      }
    | { type: 'stamps'; title?: string; stamp?: string; items: { text: string; at?: string; delay?: number }[] }
    | {
        type: 'orbit';
        title?: string;
        center: { label: string; icon?: IconName };
        items: { label: string; out?: number; win?: boolean }[]; // out: index of the test it fails
        itemsAt?: string;
        tests?: { text: string; at?: string; delay?: number }[];
        examples?: { text: string; at?: string; delay?: number }[];
        win?: { caption: string; at?: string; delay?: number };
      }
    | {
        type: 'journey';
        title?: string;
        stages: { label: string; icon?: IconName }[];
        window: { from: number; to: number; label: string; at?: string; delay?: number };
        early?: { from: number; to: number; label: string; at?: string; delay?: number };
      }
    | {
        type: 'rewrite';
        title?: string;
        bad: { text: string; label?: string; at?: string };
        good: { text: string; label?: string; at?: string; highlights?: string[] };
        note?: { text: string; at?: string };
      }
    | {
        type: 'ladder';
        title?: string;
        steps: { tier: string; label: string; sub?: string; price?: string; at?: string; delay?: number }[];
        marker?: { from?: number; step: number; text: string; at?: string; delay?: number };
      }
    | {
        type: 'balance';
        title?: string;
        left: { label: string; sub?: string; at?: string; delay?: number };
        right: { text: string; at?: string; delay?: number }[];
        verdict?: { text: string; at?: string; delay?: number };
      }
    | {
        type: 'calc';
        title?: string;
        terms: { value: string; label?: string; at?: string; delay?: number }[];
        ops: string[];
        result: { value: string; label?: string; at?: string; delay?: number };
        note?: { text: string; at?: string; delay?: number };
      }
    | {
        type: 'signals';
        title?: string;
        items: { color: 'green' | 'yellow' | 'red'; title: string; text: string; at?: string; delay?: number }[];
        note?: { text: string; at?: string; delay?: number };
      }
    | {
        type: 'decode';
        quote: string;
        items: { icon?: IconName; title: string; text?: string; at?: string; delay?: number }[];
      }
    | {
        type: 'strike';
        title?: string;
        items: { quote: string; reason: string; at?: string; delay?: number; strike?: { at?: string; delay?: number } }[];
      }
    | {
        type: 'scriptcard';
        title?: string;
        head: string;
        rows: { step: string; line: string; at?: string; delay?: number }[];
      }
    | {
        type: 'narrow';
        items: { label: string; sub?: string; color?: string; big?: boolean }[];
        keep: number[];
        narrow: { at?: string; delay?: number };
        counter?: { from: string; to: string };
      }
    | {
        type: 'rank';
        title?: string;
        items: { label: string; sub?: string; icon?: IconName }[];
        picks: { index: number; at?: string; delay?: number }[];
        dim?: { at?: string; delay?: number };
      }
    | {
        type: 'versus';
        left: { name: string; sub?: string; price?: string; color?: string; big?: boolean };
        right: { name: string; sub?: string; price?: string; color?: string; big?: boolean };
        same: { text: string; at?: string; delay?: number }[];
        sameLabel?: string;
        diffs: { label: string; left: string; right: string; pick?: 'left' | 'right'; at?: string; delay?: number }[];
        verdict?: { side: 'left' | 'right'; text: string; at?: string; delay?: number };
      }
    | {
        type: 'phone';
        listing: { title: string; price: string; rows: { k: string; v: string }[] };
        checks: { text: string; row?: number; at?: string; delay?: number }[];
        perks: { text: string; icon?: IconName; at?: string; delay?: number }[];
        note?: { text: string; at?: string; delay?: number };
      }
    | {
        type: 'gauge';
        title?: string;
        zones: [string, string, string];
        start?: number; // needle position 0..1 before any signal
        signals: { text: string; icon?: IconName; value: number; at?: string; delay?: number }[];
        note?: { text: string; at?: string; delay?: number };
      }
    | {
        type: 'spectrum';
        title?: string;
        ends: [string, string]; // pressure end, help end
        items: { quote: string; tag: string; pos: number; at?: string; delay?: number }[];
      }
    | {
        type: 'flipcards';
        title?: string;
        cards: { front: string; sub?: string; icon?: IconName; back: string; at?: string; delay?: number }[];
      }
    | {
        type: 'timer';
        title?: string;
        seconds: number;
        pitch: string; // words reveal across the pitch line
        pitchAt: string; // line id that speaks the pitch
        pitchEnd?: string; // line id that follows it (end of reveal)
        chips?: { text: string; icon?: IconName; at?: string; delay?: number }[];
      }
    | {
        type: 'form';
        title: string;
        fields: { label: string; value: string; at?: string; delay?: number; locked?: boolean }[];
        purpose?: { text: string; at?: string; delay?: number };
        choice?: { label: string; tag: string; at?: string; delay?: number };
        consent: { text: string; at?: string; delay?: number };
        button: string;
        lockText?: string;
      }
    | {
        type: 'swipe';
        title?: string;
        bins: [string, string]; // wrong, right
        cards: { text: string; verdict: 'wrong' | 'right'; note: string; at?: string; delay?: number; stamp?: { at?: string; delay?: number } }[];
      }
    | {
        type: 'loop';
        title?: string;
        nodes: { label: string; icon?: IconName; at?: string; delay?: number }[];
        spin?: { at?: string; delay?: number };
        centerLabel?: string; // e.g. "Visit"
      }
    | {
        type: 'tower';
        title?: string;
        label: string; // what the tower stands for, e.g. "Bharosa"
        blocks: { text: string; at?: string; delay?: number }[];
        crack?: { text: string; fall: number; at?: string; delay?: number };
      }
    | {
        type: 'notecard';
        name: string;
        sub?: string;
        rows: { k: string; v: string; at?: string; delay?: number }[];
        consent?: { text: string; at?: string; delay?: number };
        tip?: { text: string; at?: string; delay?: number };
      }
    | {
        // overhead map of the billing counter: numbered pins drop on each zone
        type: 'countertop';
        title?: string;
        zones: { zone: 'drawer' | 'pos' | 'printer' | 'payment'; label: string; sub?: string; at?: string; delay?: number }[];
      }
    | {
        // float count: an open cash tray fills slot by slot beside a float sheet
        type: 'drawer';
        title: string;
        badge?: string;
        expected: number;
        def?: { text: string; at?: string; delay?: number };
        slots: { d: string; value: number; count: number; coin?: boolean; small?: boolean; at?: string; delay?: number }[];
        small?: { text: string; at?: string; delay?: number }; // rings the small notes and coins
        short?: { slot: number; text: string; at?: string; delay?: number }; // that slot counted one short until `fix`
        fix?: { text: string; at?: string; delay?: number };
        sign?: { names: [string, string]; roles: [string, string]; at?: string; delay?: number };
      }
    | {
        // POS terminal: own-ID login, then the home screen with checked rows
        type: 'posscreen';
        user: string;
        counter: string;
        login: { at?: string; delay?: number };
        wrong?: { text: string; note: string; at?: string; delay?: number };
        home: { at?: string; delay?: number; rows: { k: string; v: string; at?: string; delay?: number }[] };
        tag?: { text: string; at?: string; delay?: number };
      }
    | {
        // receipt printer in profile: roll check, end-of-roll stripe, new roll, test print, spare roll
        type: 'printer';
        check?: { at?: string; delay?: number };
        low: { text: string; at?: string; delay?: number };
        swap: { text: string; at?: string; delay?: number };
        test: { lines: string[]; at?: string; delay?: number };
        spare?: { text: string; at?: string; delay?: number };
      }
    | {
        // payment devices as cards; each check ticks and lights the device
        type: 'devices';
        items: { device: 'card' | 'qr' | 'soundbox'; title: string; checks: { text: string; at?: string; delay?: number }[] }[];
      }
    | {
        // hanging counter sign: checks tick on the closed side, then it flips open
        type: 'opensign';
        closed: string;
        open: string;
        items: { text: string; at?: string; delay?: number }[];
        flip: { at?: string; delay?: number };
      }
    | {
        // scanner close-up beside the POS item list: beep rings, a missed beep, a double scan fixed
        type: 'scanbeam';
        counter: string;
        scans: { name: string; price: string; beep?: boolean; dup?: boolean; at?: string; delay?: number }[];
        checks?: { text: string; at?: string; delay?: number }[];
        fix?: { at?: string; delay?: number };
      }
    | {
        // look-alike items at one price: one scan x3 (stock wrong) vs each scanned (stock right)
        type: 'skusplit';
        price: string;
        items: { name: string; color: string; code: string }[];
        same?: { at?: string; delay?: number };
        diff?: { at?: string; delay?: number };
        qty?: { text: string; at?: string; delay?: number };
        wrong: { at?: string; delay?: number };
        right: { at?: string; delay?: number };
        stock?: { at?: string; delay?: number };
      }
    | {
        // a damaged barcode: no read, two don'ts struck, the digits typed in, a fallback
        type: 'barcodefix';
        code: string;
        fail: { at?: string; delay?: number };
        donts: { text: string; at?: string; delay?: number }[];
        type_: { at?: string; delay?: number };
        found: { text: string; at?: string; delay?: number };
        fallback?: { text: string; at?: string; delay?: number };
      }
    | {
        // a scan line sweeps a loaded trolley; the bottom tray was missed until asked
        type: 'trolleyscan';
        sweep: { at?: string; delay?: number };
        miss: { text: string; at?: string; delay?: number };
        ask?: { text: string; at?: string; delay?: number };
        done?: { at?: string; delay?: number };
      }
    | {
        // top-down lane paths: rushed (searching, rescanning) vs one straight line; a glass wipe
        type: 'scanpath';
        bad: { label: string; notes: string[]; at?: string; delay?: number };
        good: { label: string; notes: string[]; at?: string; delay?: number };
        wipe?: { text: string; at?: string; delay?: number };
      }
    | {
        // recap as a barcode: rules appear as its digit groups, then a laser sweep and a beep
        type: 'barcoderecap';
        items: { text: string; at?: string; delay?: number }[];
        sweep: { at?: string; delay?: number };
        badge: string;
        foot?: string;
      }
    | {
        // the payment the customer made vs the mode keyed on the bill, and the gaps it leaves
        type: 'mismatch';
        paid: { mode: string; amount: string; at?: string; delay?: number };
        billed: { mode: string; at?: string; delay?: number };
        gaps?: { text: string; tone: 'red' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // POS payment screen: total, tender buttons, the rule, a split payment, the opening question
        type: 'tender';
        total: string;
        modes: { mode: 'cash' | 'card' | 'upi'; label: string; at?: string; delay?: number }[];
        rule?: { text: string; at?: string; delay?: number };
        split?: { parts: [string, string][]; at?: string; delay?: number };
        ask?: { text: string; at?: string; delay?: number };
      }
    | {
        // card machine: amount, card in sight, PIN turned to the customer, never ask, approved + slip, decline note
        type: 'cardterminal';
        amount: string;
        enter: { at?: string; delay?: number };
        card: { text: string; at?: string; delay?: number };
        pin: { text: string; at?: string; delay?: number };
        never?: { text: string; at?: string; delay?: number };
        approved: { at?: string; delay?: number };
        decline?: { text: string; at?: string; delay?: number };
      }
    | {
        // UPI: customer's phone scans the store QR, checks amount + name, enters PIN; the store side receives
        type: 'upipay';
        amount: string;
        store: string;
        scan: { at?: string; delay?: number };
        check: { at?: string; delay?: number };
        pin: { at?: string; delay?: number };
        hands?: { text: string; at?: string; delay?: number };
        received: { at?: string; delay?: number };
      }
    | {
        // closing board: each mode's POS total vs the actual; a wrong tender shows as a gap until fixed
        type: 'reconcile';
        amount: string;
        modes?: { at?: string; delay?: number };
        rows: { label: string; pos: number; actual: number; fixedPos?: number; at?: string; delay?: number }[];
        wrong?: { at?: string; delay?: number };
        fix?: { at?: string; delay?: number };
        match?: { text: string; at?: string; delay?: number };
      }
    | {
        // recap as a POS keypad: each rule is a key pressed in turn, then Enter
        type: 'keyrecap';
        keys: { text: string; at?: string; delay?: number }[];
        enter: { text: string; at?: string; delay?: number };
      }
    | {
        // customer's phone "Successful" vs the store's own device; why the screen is not proof
        type: 'twoscreens';
        amount: string;
        rule?: { text: string; at?: string; delay?: number };
        notProof: { at?: string; delay?: number };
        traps: { text: string; at?: string; delay?: number }[];
        store: { text: string; at?: string; delay?: number };
      }
    | {
        // the store's own device: which ones count, then amount / status / time checked; a "nothing came" rule
        type: 'merchantcheck';
        amount: string;
        time: string;
        devices: { text: string; hint?: boolean; at?: string; delay?: number }[];
        checks: { k: string; v: string; at?: string; delay?: number }[];
        none?: { text: string; at?: string; delay?: number };
      }
    | {
        // receiving needs no PIN, entering a PIN sends money out; a collect request on the store phone, declined
        type: 'pinflow';
        inn: { at?: string; delay?: number };
        out: { at?: string; delay?: number };
        request: { amount: string; note?: string; at?: string; delay?: number };
        decline: { text: string; at?: string; delay?: number };
      }
    | {
        // a pending UPI payment: bill on hold, a polite line, check status before a second attempt (double debit), manager
        type: 'pendinghold';
        amount: string;
        hold: { at?: string; delay?: number };
        say: { text: string; at?: string; delay?: number };
        check: { text: string; at?: string; delay?: number };
        double: { at?: string; delay?: number };
        manager?: { text: string; at?: string; delay?: number };
      }
    | {
        // cold open: the customer's note goes straight into the drawer, change goes back, then a dispute nobody can settle
        type: 'notedrop';
        bill: string;
        note: { d: string; at?: string; delay?: number };
        drop: { at?: string; delay?: number };
        change: { items: string[]; text: string; at?: string; delay?: number };
        claim: { who?: string; text: string; at?: string; delay?: number };
        reply: { who?: string; text: string; at?: string; delay?: number };
        doubt: { text: string; at?: string; delay?: number };
        manager?: { text: string; at?: string; delay?: number };
        rule?: { text: string; at?: string; delay?: number };
      }
    | {
        // five-step rail; the first three shown as panels: say the amounts, note on the tray (not the drawer), POS tender + change
        type: 'steprail';
        steps: { label: string; at?: string; delay?: number }[];
        say: { text: string; at?: string; delay?: number }[];
        note: { d: string; at?: string; delay?: number };
        notDrawer?: { text: string; at?: string; delay?: number };
        view?: { text: string; at?: string; delay?: number };
        pos: { bill: string; tender: string; at?: string; delay?: number; change: { text: string; at?: string; delay?: number } };
      }
    | {
        // count up from the bill to the note on a ladder, change laid out coins first, then the note goes in and the drawer shuts
        type: 'countup';
        bill: number;
        paid: number;
        note: string;
        start?: { at?: string; delay?: number };
        hops: { d: string; coin?: boolean; to: number; at?: string; delay?: number }[];
        match?: { text: string; at?: string; delay?: number };
        order?: { items: string[]; at?: string; delay?: number };
        ask?: { text: string; at?: string; delay?: number };
        close?: { text: string; at?: string; delay?: number };
        rail?: { labels: string[]; active: number };
      }
    | {
        // one transaction at a time: requests mid-way are held, the first deal closes, then the request becomes a new deal
        type: 'onedeal';
        deal: { title: string; rows: string[] };
        intrude: { text: string; at?: string; delay?: number }[];
        hold: { text: string; at?: string; delay?: number };
        close: { text: string; at?: string; delay?: number };
        next: { text: string; at?: string; delay?: number };
        restart?: { text: string; at?: string; delay?: number };
        manager?: { text: string; at?: string; delay?: number };
      }
    | {
        // recap as coins landing in a row, then the rule banner
        type: 'coinrecap';
        coins: { text: string; at?: string; delay?: number }[];
        line: { text: string; at?: string; delay?: number };
      }
    | {
        // two wrong reactions struck out, then the right way as three checks (feel / light / tilt)
        type: 'wrongways';
        wrong: { text: string; sub?: string; at?: string; delay?: number; strike?: { at?: string; delay?: number } }[];
        right: { text: string; at?: string; delay?: number; checks: { kind: 'feel' | 'light' | 'tilt'; text: string; at?: string; delay?: number }[] };
      }
    | {
        // a schematic (non-realistic) note checked three ways in turn; zones ring and number as they are named
        type: 'notecheck';
        denom: string;
        steps: { kind: 'feel' | 'light' | 'tilt'; title: string; at?: string; delay?: number; zones: { zone: 'bleed' | 'portrait' | 'see' | 'thread' | 'water' | 'numeral' | 'emblem' | 'idmark' | 'panel'; text: string; at?: string; delay?: number }[] }[];
      }
    | {
        // one feature is not enough (three ticks, a machine chip), then myth cards flip to ASLI
        type: 'mythflip';
        front?: string; // card front label (default "NAKLI HAI?")
        back?: string; // card back badge (default "ASLI")
        rule: { text: string; at?: string; delay?: number };
        tool?: { text: string; at?: string; delay?: number };
        cards: { text: string; sub?: string; at?: string; delay?: number }[];
      }
    | {
        // a doubtful note: what never happens, the law line, the polite request, supervisor, store SOP
        type: 'suspectflow';
        never: { text: string; at?: string; delay?: number }[];
        law?: { text: string; at?: string; delay?: number };
        say: { text: string; at?: string; delay?: number };
        supervisor: { text: string; at?: string; delay?: number };
        hold?: { text: string; at?: string; delay?: number }; // what to do with the note while waiting
        sop?: { text: string; at?: string; delay?: number };
      }
    | {
        // recap as a printed counter poster: three check tiles, then rules tick
        type: 'posterrecap';
        title: string;
        tag: string;
        checks: { kind: 'feel' | 'light' | 'tilt'; text: string; at?: string; delay?: number }[];
        rulesTitle: string;
        rules: { text: string; at?: string; delay?: number }[];
      }
    | {
        // what a missed offer cost: a bill with the offer line missing, then the commission's order counting up
        type: 'stakes';
        bill: { title: string; lines: { text: string; amount: string; missing?: boolean }[]; total: string; at?: string; delay?: number };
        gap: { text: string; at?: string; delay?: number };
        big: { from: number; to: number; dec?: number; label: string; at?: string; delay?: number; parts?: { text: string; at?: string; delay?: number }[] }; // dec: decimals on the final figure
        foot?: { text: string; at?: string; delay?: number };
      }
    | {
        // POS bill that fills as items scan; a skipped free item in the bag, then the offer line and the FREE ring
        type: 'billbuild';
        title?: string;
        chain?: { items: { who: string; text: string }[]; at?: string; delay?: number; gap?: number }; // gap: seconds between chips
        step?: { n: number; text: string; at?: string; delay?: number };
        items: { name: string; price: number; free?: boolean; at?: string; delay?: number }[];
        skip?: { item: number; text: string; noOffer: string; flags: string[]; fixed: string; at?: string; delay?: number };
        offer: { name: string; amount: number; at?: string; delay?: number };
        ring?: { at?: string; delay?: number };
      }
    | {
        // a coupon on the customer's phone: code scanned (a typed amount struck), the POS result, the four usual reasons
        type: 'couponcheck';
        step?: { n: number; text: string; at?: string; delay?: number };
        coupon: { value: string; terms: string[]; code: string; hot?: number; at?: string; delay?: number };
        scan: { at?: string; delay?: number };
        typed?: { text: string; note: string; at?: string; delay?: number; strike?: { at?: string; delay?: number } };
        result: { text: string; reason: string; at?: string; delay?: number };
        reasons: { text: string; icon: string; at?: string; delay?: number }[];
        hitIndex?: number;
        hit?: { at?: string; delay?: number };
      }
    | {
        // the sign says an offer, the POS does not: two blocked roads, the supervisor road and what follows
        type: 'forkpath';
        sign: { kicker: string; text: string; sub: string; at?: string; delay?: number };
        pos: { lines: string[]; miss: string; at?: string; delay?: number };
        neq?: { at?: string; delay?: number };
        paths: { text: string; sub?: string; ok?: boolean; lock?: boolean; at?: string; delay?: number }[];
        after?: { text: string; icon?: string; tone?: 'ink' | 'warn'; at?: string; delay?: number }[];
      }
    | {
        // the POS log: offers, coupons and manual discounts recorded against the login, a lock rule and a shield
        type: 'auditlog';
        title: string;
        login: string;
        rows: { time: string; text: string; tag?: string; tone?: 'ok' | 'lock' | 'no' | 'info'; at?: string; delay?: number }[];
        rule?: { text: string; at?: string; delay?: number };
        shield?: { text: string; at?: string; delay?: number };
      }
    | {
        // the saving said aloud before payment, with the customer display and the receipt's offer line ringed
        type: 'savingsay';
        step?: { n: number; text: string; at?: string; delay?: number };
        say: { who: string; text: string; at?: string; delay?: number };
        screen: { lines: { text: string; amount: string }[]; total: string; save: string; at?: string; delay?: number };
        receipt: { lines: { text: string; amount: string; offer?: boolean }[]; total: string; save: string; at?: string; delay?: number };
        paid?: { text: string; at?: string; delay?: number }; // payment taken: a green pill on the display (the receipt comes after this)
        ring?: { at?: string; delay?: number };
      }
    | {
        // recap on a perforated coupon: a header stub, numbered stubs that tick, then a stamp
        type: 'couponrecap';
        kicker: string;
        title: string;
        stubs: { text: string; sub?: string; at?: string; delay?: number }[];
        stamp?: { text: string; at?: string; delay?: number };
      }
    | {
        // POS bill before payment: a line is selected, a reason menu opens, the line is struck VOID
        // (it stays on screen, logged), the total recounts; side panel with the told-the-customer bubble
        type: 'voidpos';
        title?: string;
        items: { name: string; price: number }[];
        flag?: { item: number; text: string; at?: string; delay?: number };
        steps?: { num: number; text: string; at?: string; delay?: number }[]; // num, not n: align reads n as a word occurrence
        say?: { who: string; text: string; at?: string; delay?: number };
        reasons: string[];
        voids: { item: number; reason: number; select: { at?: string; delay?: number }; done: { at?: string; delay?: number } }[];
        note?: { text: string; sub?: string; at?: string; delay?: number };
        display?: { label: string; at?: string; delay?: number };
      }
    | {
        // the bill's timeline with a payment gate: what the cashier may do before payment, what goes to
        // the supervisor after it; a token moves along the stages
        type: 'voidtime';
        stages: { label: string; icon: IconName }[];
        gate: number;
        marks: { pos: number; at?: string; delay?: number }[];
        before: { title: string; at?: string; delay?: number; rows: { text: string; sub?: string; icon: IconName; at?: string; delay?: number }[] };
        after: { title: string; at?: string; delay?: number; rows: { text: string; sub?: string; icon: IconName; at?: string; delay?: number }[] };
      }
    | {
        // return against the original bill (RETURN stamp), then refund routes back to the paying mode; ok:false strikes a route
        type: 'refundroute';
        title?: string;
        bill: { title: string; date: string; lines: { text: string; amount: string; hot?: boolean }[]; total: string; mode: string; at?: string; delay?: number };
        pos?: { text: string; at?: string; delay?: number };
        routes: { from: string; to: string; sub?: string; ok?: boolean; at?: string; delay?: number }[];
        note?: { text: string; at?: string; delay?: number };
      }
    | {
        // recap as a bill: lines tick, then a CONFIRMED stamp lands
        type: 'stamprecap';
        stamp: string;
        items: { text: string; at?: string; delay?: number }[];
        seal: { at?: string; delay?: number };
      }
    | {
        type: 'docshot';
        visual: Visual;
        push?: [number, number]; // scale from → to across the shot (Ken Burns)
        pan?: [number, number]; // x offset in px from → to
        grade?: 'normal' | 'mono' | 'warm';
        tag?: string; // small corner tag, e.g. "Udaaharan"
        stamp?: { text: string; at?: string; delay?: number };
        lowerThird?: { name: string; role: string; side?: 'left' | 'right'; at?: string; delay?: number }; // side: landscape only
        meter?: { label: string; reelTop?: number; hideValue?: boolean; points: { value: number; at?: string; delay?: number }[] };
        talk?: { rows: { who: string; color: 'coral' | 'lime'; segments: [number, number][] }[]; at?: string; seconds: number };
        notes?: { title?: string; items: { text: string; at?: string; delay?: number }[] };
        reel?: { zoom?: number; camera?: number; focusY?: number }; // framing override for 9:16
        tracker?: { labels: string[]; active: number; steps?: { at?: string; delay?: number }[] }; // small step rail; active = index, labels.length = all done; steps: cue per label (lit as the voice reaches it)
        rewind?: { at?: string; delay?: number }; // from this cue the shot plays backwards at 3x under a VHS rewind look
        // a hanging tag with the promise made in this shot
        promise?: { label?: string; text: string; at?: string; delay?: number };
        // warning flags pinned to the shot (what makes this a case to escalate)
        flags?: { items: { text: string; icon: IconName; tone?: 'red' | 'amber'; at?: string; delay?: number }[] };
        // stopwatch counting up (in minutes, sped up) while the fix happens
        clock?: { label: string; to: number; seconds: number; at?: string; delay?: number };
        // the customer's trips, home to store, each drawn on cue
        trip?: { title?: string; legs: { label: string; tone: 'lime' | 'coral'; at?: string; delay?: number }[] };
        // option cards floating beside the shot; pick lights the chosen one
        options?: { items: { icon: IconName; text: string; at?: string; delay?: number }[]; pick?: { index: number; label?: string; at?: string; delay?: number } };
        // live voice levels: one waveform row per person, loudness from keyframes [seconds, 0..1]
        levels?: { title?: string; rows: { who: string; color: 'coral' | 'lime'; env: [number, number][] }[]; at?: string; delay?: number; seconds: number };
        // freeze frame: the shot stops and greys, callouts ring the evidence
        // (x, y as fractions of the frame; rx, ry for the reel)
        freeze?: { at?: string; delay?: number; callouts: { x: number; y: number; rx?: number; ry?: number; text: string; tone?: 'red' | 'lime'; side?: 'left' | 'right' | 'up' | 'down'; rside?: 'left' | 'right' | 'up' | 'down'; at?: string; delay?: number }[] };
      }
    | {
        // step rail as a title card: reveal = light each step on its cue; active = chapter for that step
        type: 'stepcard';
        steps: string[];
        active?: number;
        reveal?: { at?: string; delay?: number }[];
        kicker?: string;
      }
    | {
        // close-up of a pinned notice: lines get highlighted with margin notes; sticky notes slap on
        type: 'docmemo';
        title: string;
        lines: string[];
        marks?: { line: number; note?: string; at?: string; delay?: number }[];
        stickies?: { text: string; at?: string; delay?: number }[];
        tag?: string;
      }
    | {
        // research result as bars that grow to their values
        type: 'docstat';
        kicker?: string;
        bars: { label: string; value: number; hl?: boolean; at?: string; delay?: number }[];
        caption?: { text: string; at?: string; delay?: number };
        source?: string;
      }
    | {
        // clapperboard title card: "Take 1", "Take 2"
        type: 'slate';
        scene: string;
        take: number;
        title: string;
        tone?: 'red' | 'lime';
      }
    | {
        // a model sentence assembled part by part, each part labelled
        type: 'docbuild';
        kicker?: string;
        parts: { text: string; label: string; at?: string; delay?: number }[];
        foot?: { text: string; at?: string; delay?: number };
      }
    | {
        // phrases that make anger worse, redacted on screen, then the better line
        type: 'docredact';
        kicker?: string;
        rows: { bad: string; good: string; at?: string; delay?: number; fixAt?: string; fixDelay?: number }[];
      }
    | {
        // the same moment two ways, side by side (stacked on reels)
        type: 'docsplit';
        left: { visual: Visual; label: string; tone: 'red' | 'lime'; caption?: string; reel?: { zoom?: number; camera?: number; focusY?: number } };
        right: { visual: Visual; label: string; tone: 'red' | 'lime'; caption?: string; reel?: { zoom?: number; camera?: number; focusY?: number } };
        focus?: { side: 'left' | 'right' | 'both'; at?: string; delay?: number }[];
      }
    | {
        // three tools as big words with icons, lit on cue
        type: 'doctrio';
        kicker?: string;
        items: { icon: IconName; label: string; sub?: string; at?: string; delay?: number }[];
        foot?: { text: string; at?: string; delay?: number };
      }
    | {
        // macro insert shot on a counter: bill against shelf tag, or the tag being replaced
        type: 'docinsert';
        variant: 'compare' | 'swap';
        item: string;
        tag: string; // price on the shelf tag
        bill?: string; // price on the bill (compare)
        next?: string; // corrected price (swap)
        diff?: string; // badge text (compare)
        note?: string; // team note (swap)
        marks?: { at?: string; delay?: number }[];
      }
    | {
        // overhead macro of an open shoebox: the pair with each insole's size; rings, then a badge
        type: 'docbox';
        label: string; // sticker on the box end, e.g. "UK 7 · Walking"
        sizes: [string, string]; // printed on the left and right insole
        mode?: 'mismatch' | 'match';
        color?: string; // shoe upper
        badge?: string; // e.g. "7 ≠ 8"
        marks?: { at?: string; delay?: number }[]; // ring left, ring right, badge
        note?: { text: string; at?: string; delay?: number };
      }
    | {
        // blame passed around: a "Galti" chip hops from the counter to each excuse;
        // own = it comes back home and turns lime
        type: 'docpass';
        kicker?: string;
        chip: string;
        home: { label: string; sub?: string };
        stations: { label: string; icon: IconName; quote: string; at?: string; delay?: number }[];
        caption?: { text: string; at?: string; delay?: number };
        own?: { label: string; at?: string; delay?: number };
        start?: 'home' | 'last'; // own scenes start with the chip at the last station, excuses struck
      }
    | {
        // research ranking as a podium; blocks rise on cue
        type: 'docpodium';
        kicker?: string;
        places: { rank: 1 | 2 | 3; label: string; at?: string; delay?: number }[];
        caption?: { text: string; at?: string; delay?: number };
        source?: string;
      }
    | {
        // a ledger page: what the customer lost against what the store gave back, over a balance beam
        type: 'docledger';
        title: string;
        left: { head: string; rows: { text: string; at?: string; delay?: number }[] };
        right: { head: string; rows: { text: string; at?: string; delay?: number }[] };
        level?: { text: string; at?: string; delay?: number }; // stamp when the beam is level
        extra?: { text: string; note: string; at?: string; delay?: number }; // more than needed: the beam barely moves
        source?: string;
      }
    | {
        // laminated counter SOP card; a new step slides in and the rest renumber
        type: 'docsop';
        title: string;
        steps: string[];
        insert: { index: number; text: string; stamp?: string; at?: string; delay?: number };
        note?: { text: string; at?: string; delay?: number };
      }
    | {
        // recap as a film contact sheet: frames from the lesson, circled in grease pencil on cue
        type: 'doccontact';
        kicker?: string;
        frames: { visual: Visual; caption: string; at?: string; delay?: number }[];
      }
    | {
        // a wall-mounted alarm panel: one lamp per escalation sign lights on cue; a green "handle it yourself" lamp below
        type: 'docpanel';
        title: string;
        lamps: { label: string; sub?: string; tone: 'red' | 'amber' | 'blue' | 'violet'; icon: IconName; at?: string; delay?: number }[];
        calm?: { label: string; sub?: string; at?: string; delay?: number };
      }
    | {
        // the customer's story said again and again (stacked echoes), then a survey number
        type: 'docecho';
        quote: string;
        times: { label: string; at?: string; delay?: number }[];
        stat?: { value: string; text: string; source?: string; at?: string; delay?: number };
      }
    | {
        // walkie-talkie close-up: the LCD shows the channel, lines of the call appear as a radio log
        type: 'docradio';
        channel: string;
        lines: { who: string; text: string; tx?: boolean; at?: string; delay?: number }[];
      }
    | {
        // a handover slip filled row by row, then passed to the manager; a counter of what the customer had to repeat
        type: 'dochandover';
        who: { from: string; to: string };
        stay?: { at?: string; delay?: number }; // the associate's chip joins the manager's: they stay till it's handled
        rows: { label: string; text: string; at?: string; delay?: number }[];
        pass?: { at?: string; delay?: number };
        counter?: { text: string; at?: string; delay?: number };
      }
    | {
        // decision flowchart: each check lights on cue; "haan" goes to the manager, the last "nahi" to handling it yourself
        type: 'docflow';
        kicker?: string;
        checks: { q: string; at?: string; delay?: number }[];
        yes: string;
        no: string;
        foot?: { text: string; at?: string; delay?: number };
      }
    | {
        // top-down checkout map: lanes as rows (columns on reels), customers as dots; a lane opens,
        // a wrong move (the back of the line rushes) and the right move (the front goes) play on cue
        type: 'docqueue';
        kicker?: string;
        lanes: { n: number; open: boolean; count: number }[];
        you?: { lane: number; pos: number; label: string }; // lane index, slot from the front
        open?: { lane: number; at?: string; delay?: number };
        wrong?: { lane: number; to: number; label: string; at?: string; delay?: number };
        right?: { lane: number; to: number; label: string; at?: string; delay?: number };
        caption?: { text: string; at?: string; delay?: number };
      }
    | {
        // an hourglass between two columns: what makes a wait feel long vs short, pair by pair
        type: 'dochourglass';
        title: string;
        left: string;
        right: string;
        pairs: { long: string; short: string; at?: string; delay?: number }[];
        source?: string;
      }
    | {
        // day-end closing sheet on a clipboard: per mode the POS figure and the counted figure, then a
        // tick (mila) or a red gap pill; optional register note, two signatures and a SEALED stamp
        type: 'doctally';
        title: string;
        sub?: string;
        rows: { label: string; pos: number; actual: number; at?: string; delay?: number; check?: { at?: string; delay?: number } }[];
        note?: { text: string; at?: string; delay?: number };
        sign?: { names: [string, string]; roles: [string, string]; at?: string; delay?: number };
        seal?: { text: string; at?: string; delay?: number };
      }
    | {
        // top-down floor plan of the store: the walk route draws stop by stop from the entrance, a dot
        // walks it, each stop gets a status chip (ok / fixed / note) and a wall clock shows the stop's time
        type: 'docroute';
        title?: string;
        stops: {
          label: string;
          sub?: string;
          pos?: [number, number]; // fractions of the plan; defaults follow a U from the entrance
          time?: string;
          at?: string;
          delay?: number;
          status?: { kind: 'ok' | 'fixed' | 'note'; text: string; at?: string; delay?: number };
        }[];
        foot?: { text: string; at?: string; delay?: number };
      }
    | {
        // the store's switch plate: one rocker per system, labelled on cue, flipped on with a lit LED on its
        // own cue, then an optional status chip (ok / fixed / note) under it
        // the back office in close-up: the safe (cash bag goes in, door shuts, drawer left empty) and/or the key
        // cabinet (keys hang on cue, `out` lifts one off its hook) beside the key register (cells written on cue,
        // "~" draws a signature), with red "never" pills
        // documents side by side (PO, invoice, what came): column cards rise on cue, item rows fill across,
        // a status pill per row (ok / short / extra / diff) rings the cells in `ring`, a ribbon `badge`, a sticky `note`
        type: 'docmatch';
        title?: string;
        cols: { label: string; sub?: string; at?: string; delay?: number }[];
        rows: { item: string; vals: string[]; at?: string; delay?: number; ring?: number[]; status?: { kind: 'ok' | 'short' | 'extra' | 'diff'; text: string; at?: string; delay?: number } }[];
        badge?: { text: string; at?: string; delay?: number };
        note?: { text: string; at?: string; delay?: number };
      }
    | {
        // the delivery challan in close-up: header and item lines, a handwritten remark written line by line,
        // two signatures drawn on cue and a red "received subject to remarks" stamp
        // top-down plan of the backroom: zones fill in on cue (x/y/w/h as fractions of the plan), racks with codes,
        // a rack `pick` opens its shelves with a callout, an `aisle` that can be `blocked` (cartons, red X) then `clear`, an exit sign
        // FIFO / FEFO. lane: one shelf lane from the side, customer side on the left; `units` are dated packs and
        // each `state` sets their order front→back (`out` lifts packs above the shelf); positions ease between states.
        // pack: one pack close-up with MFG and EXP lines that ring on cue.
        type: 'docfifo';
        title?: string;
        units?: { id: string; top: string; sub?: string; tone: 'old' | 'new' | 'exp' }[];
        states?: { order: string[]; out?: string[]; at?: string; delay?: number }[];
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
        minMark?: { slot: number; label: string; at?: string; delay?: number }; // a dashed min-level line after this many packs from the front
        pack?: { name: string; mfg: string; exp: string; smudged?: boolean; mfgRing?: { text: string; at?: string; delay?: number }; expRing?: { text: string; at?: string; delay?: number }; pao?: { text: string; label: string; at?: string; delay?: number } }; // smudged: the date can't be read; pao: open-jar period-after-opening symbol
      }
    | {
        type: 'docplan';
        title?: string;
        zones: { label: string; sub?: string; x: number; y: number; w: number; h: number; tone: 'lime' | 'amber' | 'red' | 'blue' | 'grey'; at?: string; delay?: number; on?: { at?: string; delay?: number } }[]; // `w` is the width: cue a zone by voice word through `on`
        racks?: { code: string; sub?: string; x: number; y: number; w: number; h: number; at?: string; delay?: number; on?: { at?: string; delay?: number } }[];
        pick?: { rack: number; shelf: number; shelves: number; text: string; at?: string; delay?: number };
        aisle?: { x: number; y: number; w: number; h: number; label?: string; at?: string; delay?: number; blocked?: { at?: string; delay?: number }; clear?: { text: string; at?: string; delay?: number } };
        exit?: { x: number; y: number; at?: string; delay?: number };
      }
    | {
        // Vox mode: a store shot as a taped print on paper, with hand-drawn circles, arrows and torn-paper notes
        // (`notes` x / y = the point to circle, tx / ty = the label, all fractions of the print; `reel` overrides)
        type: 'voxphoto';
        plain?: boolean; // house style instead of the Vox paper look
        visual: Visual;
        reel?: { zoom?: number; camera?: number; focusY?: number };
        head?: string;
        kicker?: string;
        hl?: string;
        headOn?: { at?: string; delay?: number };
        stamp?: string;
        notes?: VoxNote[];
      }
    | {
        // Vox mode: a big serif statement line by line, `hl` highlighted, then torn paper `chips`
        type: 'voxtitle';
        plain?: boolean; // house style instead of the Vox paper look
        kicker?: string;
        lines: { text: string; hl?: string; at?: string; delay?: number }[];
        chips?: { text: string; at?: string; delay?: number }[];
      }
    | {
        // Vox mode: a T-shirt folded on a board; `steps` light in order and drive the stages:
        // lay face down, board on, sides in, bottom up, flip, logo circled
        type: 'voxfold';
        plain?: boolean; // house style instead of the Vox paper look
        kicker?: string;
        head: string;
        hl?: string;
        color?: string;
        steps: { label: string; at?: string; delay?: number }[];
      }
    | {
        // Vox mode: a folded stack on a table, messy (shuffled, crooked, `extra` pieces over the limit) until `fix`;
        // `notes` add the fold-edge arrow, size tags, the max-height line or the alignment line with a hand label
        type: 'voxstack';
        plain?: boolean; // house style instead of the Vox paper look
        kicker?: string;
        head: string;
        hl?: string;
        items: { size: string; color: string }[]; // standard order, top to bottom
        extra?: number;
        fix?: { at?: string; delay?: number };
        notes?: { kind: 'edge' | 'sizes' | 'height' | 'align'; text: string; at?: string; delay?: number }[];
        stamp?: { text: string; at?: string; delay?: number };
      }
    | {
        // Vox mode: a hanging rail from the front: `wrong` hooks turn on `hooks`, `sort` puts sizes in order, `markers`
        // pop size dividers, `spacing` opens a crowded rail; `zoom` circles one item in close-up whose `fixes` close the
        // buttons, straighten the collar and tuck the tag; `notes` point at an item from above (or below with `low`)
        type: 'voxrail';
        plain?: boolean; // house style instead of the Vox paper look
        kicker?: string;
        head: string;
        hl?: string;
        items: { kind: 'shirt' | 'tee' | 'dress' | 'jacket'; color: string; size: string }[];
        wrong?: number[];
        hooks?: { at?: string; delay?: number };
        sort?: { at?: string; delay?: number };
        markers?: { at?: string; delay?: number };
        spacing?: { at?: string; delay?: number };
        zoom?: { item: number; at?: string; delay?: number; fixes?: { label: string; at?: string; delay?: number }[] };
        notes?: { item?: number; lx?: number; low?: boolean; text: string; tone?: 'red' | 'blue'; at?: string; delay?: number }[];
      }
    | {
        // Vox mode: a face-out arm: the full `look` in front on cue, then the same product behind in `sizes` order
        type: 'voxfaceout';
        plain?: boolean; // house style instead of the Vox paper look
        kicker?: string;
        head: string;
        hl?: string;
        color: string;
        layer?: string;
        sizes: string[];
        look?: { at?: string; delay?: number };
        backs?: { at?: string; delay?: number };
        notes?: { x: number; y: number; tx: number; ty: number; text: string; reel?: { x: number; y: number; tx: number; ty: number }; at?: string; delay?: number }[];
      }
    | {
        // Vox mode: torn "Agar…" cards, each with an arrow to a sticky note of what to do (`then`)
        type: 'voxifthen';
        plain?: boolean; // house style instead of the Vox paper look
        kicker?: string;
        head: string;
        hl?: string;
        rows: { text: string; at?: string; delay?: number; then: { text: string; tone?: 'red' | 'yellow'; at?: string; delay?: number } }[];
      }
    | {
        // Vox mode: recap on a ruled notebook page, each row highlighted and ticked on cue
        type: 'voxlist';
        plain?: boolean; // house style instead of the Vox paper look
        head: string;
        rows: { text: string; at?: string; delay?: number }[];
      }
    | {
        // offer signage on a detailed personal-care bay (shelf 0 shampoo, 1 soap, 2 face wash; slot 0..1 along the
        // shelf): `signs` are `talker` cards at the shelf edge, `wobbler` discs or the `header` board; a `problem`
        // (far / cover / expired / handwritten / torn / extra) is ringed on `mark` and resolved on `fix` (move to
        // `fixTo`, `fixText` / `fixSub` reprint, or `remove`); `pos` compares sign and billing price, `match` fixes it
        type: 'docsigns';
        title?: string;
        bay?: string;
        signs?: { kind: 'talker' | 'wobbler' | 'header'; text: string; sub?: string; color?: string; shelf?: number; slot?: number; problem?: 'far' | 'cover' | 'expired' | 'handwritten' | 'torn' | 'extra'; on?: { at?: string; delay?: number }; mark?: { at?: string; delay?: number }; fix?: { at?: string; delay?: number }; fixTo?: { shelf: number; slot: number }; fixText?: string; fixSub?: string; remove?: boolean }[];
        pos?: { item: string; sign: string; bill: string; at?: string; delay?: number; match?: { at?: string; delay?: number } };
        spot?: { at?: string; delay?: number };
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // the recap whiteboard (owner rule: every lesson's recap uses it): marker title + optional red `sub`, rows
        // written left to right on cue with a marker riding the line, a hand-drawn box ticked green; `star` circles a
        // row in red; `color` red / blue for a row's ink; 7+ rows go in two columns on landscape
        type: 'docrecap';
        title: string;
        sub?: string;
        rows: { text: string; color?: 'red' | 'blue'; star?: boolean; at?: string; delay?: number }[];
      }
    | {
        // a styling studio with one large mannequin: `look` colours per part (bottom churidar, top kurta with `trim`,
        // layer dupatta, shoes juttis, bag potli); parts in `has` are on from the start, `wear` drops parts in on cue;
        // `issues` (creases / baggy / tag) are fixed by `fixes` (creases = steamer sweep); `clip` shows the back-clip
        // close-up; `handle` rings where to hold (body, stand) and crosses head and arms; a side card lists `cards`
        // (look pieces with `stock`: sizes or "none", shown on `stockOn`) or `checks` that tick on cue
        type: 'docmannequin';
        title?: string;
        look: { top?: string; trim?: string; bottom?: string; layer?: string; shoes?: string; bag?: string };
        has?: ('bottom' | 'top' | 'layer' | 'shoes' | 'bag')[];
        wear?: { part: 'bottom' | 'top' | 'layer' | 'shoes' | 'bag'; at?: string; delay?: number }[];
        issues?: ('creases' | 'baggy' | 'tag')[];
        fixes?: { issue: 'creases' | 'baggy' | 'tag'; at?: string; delay?: number }[];
        clip?: { at?: string; delay?: number };
        clipLabel?: string;
        handle?: { at?: string; delay?: number };
        cardTitle?: string;
        cards?: { label: string; part?: 'bottom' | 'top' | 'layer' | 'shoes' | 'bag'; color?: string; stock?: string; stockOn?: { at?: string; delay?: number }; at?: string; delay?: number }[];
        checks?: { text: string; at?: string; delay?: number }[];
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // a detailed mall storefront: lit fascia, a window (`messy` until `fix`, else a three-mannequin festive set
        // with one offer card) and an entrance doorway (`blocked` with cartons until `clear`). Overlays on cue:
        // `triangle`, `focal`, `eyeline`, `wipe` (glass clean), `lights`; inside the door the empty `zone` and a
        // display `table`; `walkers` shoppers pass and after `stop` two pause at the window and one walks in;
        // `focus` / `camera` frame 'all', 'window' or 'door'; `callouts` pin labels (x / y, tx / ty fractions)
        type: 'docstorefront';
        title?: string;
        store?: string;
        window?: 'messy' | 'neat';
        door?: 'blocked' | 'clear';
        theme?: { main: string; second: string; third: string; name: string };
        offerDate?: string;
        fix?: { at?: string; delay?: number };
        clear?: { at?: string; delay?: number };
        lights?: { at?: string; delay?: number };
        wipe?: { at?: string; delay?: number };
        triangle?: { at?: string; delay?: number };
        focal?: { at?: string; delay?: number };
        eyeline?: { at?: string; delay?: number };
        zone?: { at?: string; delay?: number };
        table?: { at?: string; delay?: number };
        walkers?: number;
        stop?: { at?: string; delay?: number };
        focus?: 'all' | 'window' | 'door';
        camera?: { target: 'all' | 'window' | 'door'; at?: string; delay?: number }[];
        callouts?: { x: number; y: number; tx?: number; ty?: number; text: string; tone: 'lime' | 'red'; at?: string; delay?: number }[];
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // a colour-blocked apparel wall: shelves of folded polo stacks over a rail of side-hung polos, one column per
        // colour (`cols`, left to right; `group` marks neutrals kept apart from the light-to-dark run; `pattern: check`
        // for prints). `mixed` starts jumbled and `sort` sends every piece to its column; `blocks` tints the columns
        // and labels them; `groups` bracket a run of columns; `gradient` draws the light-to-dark bar; `eye` runs the
        // customer's eye path; `spot` dims all but some columns; `sizes` tags one column S..XL; `wrong` hangs a piece
        // of colour `col` in column `inCol` until `fix`; `empty` clears a column until `refill`
        type: 'doccolour';
        title?: string;
        header?: string;
        cols: { name: string; hex: string; group?: string; pattern?: 'check' }[];
        stack?: number;
        rail?: number;
        mixed?: boolean;
        sort?: { at?: string; delay?: number };
        blocks?: { at?: string; delay?: number };
        groups?: { first: number; last: number; label: string; at?: string; delay?: number }[];
        gradient?: { at?: string; delay?: number };
        eye?: { at?: string; delay?: number };
        spot?: { cols: number[]; at?: string; delay?: number }[];
        sizes?: { col: number; at?: string; delay?: number };
        wrong?: { col: number; inCol: number; at?: string; delay?: number; fix?: { at?: string; delay?: number } };
        empty?: { col: number; refill?: { at?: string; delay?: number } };
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // shelf height zones on one gondola, 0-7 ft: four `zones` top to bottom (stretch, eye, touch, stoop) whose
        // labels fade in on `on`; `spot` lights one band and dims the rest (zone -1 clears); `items` stand on their
        // zone's shelf (`qty` facings, `kind` box / bag / bottle / jar, `tag` pill, `on` to appear), `bad` rings one
        // red with a label and `move` carries it to another zone; `people` add an adult or child with a dashed eye line
        type: 'doczones';
        title?: string;
        zones: { name: string; sub?: string; tone?: 'lime' | 'amber' | 'red' | 'blue'; on?: { at?: string; delay?: number } }[];
        spot?: { zone: number; at?: string; delay?: number }[];
        items?: { name: string; color: string; zone: number; qty?: number; kind?: 'box' | 'bag' | 'bottle' | 'jar'; tag?: string; on?: { at?: string; delay?: number }; bad?: { text: string; at?: string; delay?: number }; move?: { zone: number; at?: string; delay?: number } }[];
        people?: { kind: 'adult' | 'child'; label: string; at?: string; delay?: number }[];
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // a planogram sheet beside the real shelf. `sheet`: bay, version, date and shelves of blocks (name, code,
        // facings). `actual`: what is on the shelf now (else the sheet's layout); `fill` places the sheet's layout
        // item by item, top shelf first; `checks` marks each actual item (ok / swap / facings / missing); `fix` turns
        // the shelf into the sheet's layout; `reads` ring parts of the sheet with a label; `view: "sheet"` hides the shelf
        type: 'docplano';
        title?: string;
        view?: 'both' | 'sheet';
        sheet: { bay: string; version: string; date: string; shelves: { num: string; items: { name: string; code: string; facings: number; color: string }[] }[] };
        actual?: { items: { name: string; facings: number; color: string; mark?: 'ok' | 'swap' | 'facings' | 'missing' }[] }[];
        fill?: { at?: string; delay?: number; step?: number };
        checks?: { at?: string; delay?: number };
        fix?: { at?: string; delay?: number };
        reads?: { target: 'header' | 'shelfnum' | 'block'; shelf?: number; item?: number; text: string; at?: string; delay?: number }[];
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // storefronts seen from the mall corridor (one or two): a `messy` front (dim, jumbled racks, old sale sign)
        // or a `neat` one (lit window, mannequin in a full look, racks in colour order); `fix` turns a messy front
        // neat on cue; shoppers walk the corridor from `walkers` and, after `stopAt.at`, turn into that store;
        // `callouts` pin labels to points on a front (x / y as fractions)
        type: 'docwindow';
        title?: string;
        stores: { name: string; state: 'messy' | 'neat'; fix?: { at?: string; delay?: number } }[];
        walkers?: { count: number; at?: string; delay?: number; stopAt?: { store: number; at?: string; delay?: number } };
        callouts?: { store: number; x: number; y: number; text: string; tone: 'lime' | 'red'; at?: string; delay?: number }[];
      }
    | {
        // stock moving between two places: a `src` and a `dst` card with stock counters, a carton that travels the
        // dashed route on `move` (arriving on `arrive`), document chips riding on it (`docs`), status chips pinned to
        // either end or the route (`chips`), and counters that tick to new values (`srcCount` / `dstCount`)
        type: 'doctransfer';
        title?: string;
        src: { name: string; sub?: string; stock?: number; icon?: IconName }; // not `from`: that is the scene's start line
        dst: { name: string; sub?: string; stock?: number; icon?: IconName };
        move?: { label: string; at?: string; delay?: number; arrive?: { at?: string; delay?: number } };
        docs?: { text: string; at?: string; delay?: number }[];
        chips?: { text: string; side: 'src' | 'dst' | 'path'; tone: 'red' | 'lime' | 'amber' | 'ink'; at?: string; delay?: number }[];
        srcCount?: { qty: number; at?: string; delay?: number };
        dstCount?: { qty: number; at?: string; delay?: number };
      }
    | {
        // a cycle-count sheet on a clipboard: per row the location `parts` add up into the count cell, the system
        // column stays masked (blind) until `reveal`, `variance` pills show count minus system, a second person's
        // `recount` fills in; a `reasons` card lists what to check (one `found` turns lime) and `approve` stamps it
        type: 'doccount';
        title?: string;
        head: string;
        sub?: string;
        rows: {
          item: string;
          parts?: { label: string; qty: number; at?: string; delay?: number }[]; // qty, not n: align reads n as a word occurrence
          count: number;
          countAt?: { at?: string; delay?: number };
          system: number;
          recount?: { qty: number; by: string; at?: string; delay?: number };
        }[];
        blind?: boolean;
        reveal?: { at?: string; delay?: number };
        variance?: { at?: string; delay?: number };
        reasons?: { title?: string; items: { text: string; at?: string; delay?: number; found?: { text: string; at?: string; delay?: number } }[] };
        approve?: { text: string; by: string; at?: string; delay?: number };
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // MRP and shelf tags. pack: the back label of a pack in close-up (name, net quantity, MRP, "incl. of all taxes"),
        // `mrpRing` / `taxRing` ring those lines; `scale` is a price bar from ₹0 up past the MRP: `low` lights the
        // allowed zone below it, `high` the never zone above, `pin` marks a selling price; a `sticker` slides over the
        // MRP, is struck on `strike` and moves aside on `move` so the MRP shows again.
        // tag: a shelf price tag in close-up whose rows ring on cue.
        type: 'docmrp';
        title?: string;
        view: 'pack' | 'tag';
        pack?: {
          name: string;
          qty: string;
          mrp: string;
          mrpRing?: { text: string; at?: string; delay?: number };
          taxRing?: { text: string; at?: string; delay?: number };
          scale?: { mrp: number; max: number; low?: { text: string; at?: string; delay?: number }; high?: { text: string; at?: string; delay?: number }; pin?: { value: number; text: string; at?: string; delay?: number } };
          sticker?: { text: string; at?: string; delay?: number; strike?: { at?: string; delay?: number }; move?: { at?: string; delay?: number } };
        };
        tag?: { offer?: string; rows: { text: string; size: 's' | 'm' | 'xl'; ring?: { text: string; at?: string; delay?: number } }[] };
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // a shelf bay front-on for facing: products pushed `back` sit small and dark until `pull` brings them to the
        // edge (top shelf first, left to right), `turned` labels face out on `turn`, a `stray` item and `damaged`
        // units fly to the go-back / damage bins on `goback`, crooked price tags straighten on `tags`, `count`
        // numbers a product's facings, `sweep` traces the working order, and `cover` fills an empty slot with the
        // wrong product until its `strike`
        type: 'docface';
        title?: string;
        rows: {
          skus: {
            name: string;
            color: string;
            kind?: 'bottle' | 'box' | 'jar';
            qty: number;
            back?: number[];
            turned?: number[];
            empty?: number[];
            damaged?: number;
            price?: string;
            crooked?: boolean;
            count?: { text: string; at?: string; delay?: number };
            cover?: { name: string; color: string; at?: string; delay?: number; strike?: { at?: string; delay?: number } };
          }[];
          stray?: { after: number; name: string; color: string; kind?: 'bottle' | 'box' | 'jar' };
        }[];
        pull?: { at?: string; delay?: number };
        turn?: { at?: string; delay?: number };
        goback?: { at?: string; delay?: number };
        damage?: { at?: string; delay?: number }; // damaged packs leave on their own cue (default: just after goback)
        tags?: { at?: string; delay?: number };
        sweep?: { at?: string; delay?: number; dur?: number };
        bins?: { at?: string; delay?: number };
        flags?: { text: string; tone: 'red' | 'lime' | 'amber'; at?: string; delay?: number }[];
      }
    | {
        // one shelf front-on: boxes in a row with size labels; `flip` turns the labels to face out, `swap` trades two
        // boxes into order, `flags` pin a pill over a box, the shelf edge carries a location tag
        type: 'docshelf';
        title?: string;
        tag?: string;
        boxes: { size: string; color?: string; blank?: boolean }[]; // blank: label turned inward until `flip`
        flip?: { at?: string; delay?: number };
        swap?: { a: number; b: number; at?: string; delay?: number };
        flags?: { box: number; text: string; tone: 'red' | 'lime'; at?: string; delay?: number }[];
      }
    | {
        type: 'docchallan';
        vendor: string;
        number: string;
        date: string;
        items: { text: string; qty: string }[];
        remark: { text: string; at?: string; delay?: number }[];
        signs?: { names: [string, string]; roles: [string, string]; at?: string; delay?: number; second?: number };
        stamp?: { text: string; at?: string; delay?: number };
      }
    | {
        type: 'dockeys';
        title?: string;
        safe?: { bag?: { at?: string; delay?: number }; shut?: { at?: string; delay?: number }; drawer?: { text: string; at?: string; delay?: number } };
        keys?: { label: string; at?: string; delay?: number; out?: { at?: string; delay?: number } }[];
        holders?: { text: string; at?: string; delay?: number };
        register?: { rows: { cells: { text: string; at?: string; delay?: number }[] }[] };
        never?: { text: string; at?: string; delay?: number }[];
      }
    | {
        type: 'docswitch';
        title?: string;
        switches: {
          label: string;
          sub?: string;
          icon: IconName;
          at?: string;
          delay?: number;
          on?: { at?: string; delay?: number };
          status?: { kind: 'ok' | 'fixed' | 'note'; text: string; at?: string; delay?: number };
        }[];
        foot?: { text: string; at?: string; delay?: number };
      }
    | {
        // the huddle whiteboard: rows written in marker on cue (key in colour, value in black), an optional
        // marker ring round a row and a tick after it
        type: 'docboard';
        title: string;
        sub?: string;
        rows: {
          k: string;
          v: string;
          color?: 'blue' | 'red' | 'green';
          at?: string;
          delay?: number;
          ring?: { at?: string; delay?: number };
          tick?: { at?: string; delay?: number };
        }[];
      }
    | {
        // back-office report on a tablet: hourly footfall bars grow, then the peak band and the prep window
        // (bar index ranges, inclusive) light up on cue; an optional "now" line
        type: 'dochours';
        title: string;
        sub?: string;
        tag?: string;
        hours: string[];
        values: number[];
        bars?: { at?: string; delay?: number };
        peak?: { from: number; to: number; label: string; at?: string; delay?: number };
        prep?: { from: number; to: number; label: string; at?: string; delay?: number };
        now?: { index: number; label: string; at?: string; delay?: number };
      }
    | {
        // a POS receipt printing out line by line as the recap, with a total
        type: 'docreceipt';
        head: string;
        printer?: string; // label on the printer head (default "POS · LANE 2")
        items: { text: string; at?: string; delay?: number }[];
        total?: { label: string; value: string; at?: string; delay?: number };
        foot?: string;
      }
    | {
        // a phone close-up: a message thread, a call screen with live transcript, or a reminder;
        // an optional side card ticks off points as they are said
        type: 'docphone';
        mode: 'message' | 'call' | 'reminder' | 'camera'; // camera: viewfinder on a dented carton, one photo per line (its text = the shot)
        title: string;
        sub?: string;
        lines: { text: string; from?: 'them' | 'me'; photo?: boolean; at?: string; delay?: number }[];
        side?: { title: string; items: { text: string; at?: string; delay?: number }[] };
      }
    | {
        // a scale from losing trust to gaining it; pins drop at their positions, a bracket can join two
        type: 'docaxis';
        kicker?: string;
        ends: [string, string];
        pins: { label: string; pos: number; tone: 'red' | 'lime' | 'grey'; at?: string; delay?: number }[];
        bracket?: { from: number; to: number; text: string; at?: string; delay?: number };
        source?: string;
      }
    | {
        // a week planner page as the recap: entries pinned to days on cue
        type: 'docweek';
        title?: string;
        days: string[];
        entries: { day: number; text: string; tone?: 'lime' | 'coral' | 'ink'; at?: string; delay?: number }[];
      }
    | {
        type: 'chapter';
        num: string;
        title: string;
        sub?: string;
      }
    | {
        type: 'doccard';
        kicker?: string;
        lines: { text: string; at?: string; delay?: number }[];
        numbered?: boolean;
        source?: string;
      }
    | {
        type: 'tabs';
        title?: string;
        tabs: { label: string; icon?: IconName; title: string; text: string; say?: string; at?: string; delay?: number }[];
        note?: { text: string; at?: string; delay?: number };
      }
  );

// 3D lessons: one entry per camera shot, cut on the voice
export type ShotCue = { at?: string; w?: string; pad?: number; n?: number; end?: boolean; delay?: number };
export type ShotItem =
  | { k: 'state'; n: string; on: ShotCue; off?: ShotCue; wipe?: number }
  | { k: 'paper'; n: string; pt?: string; size?: [number, number]; on: ShotCue; off?: ShotCue }
  | { k: 'rain'; box?: [number, number, number, number]; count?: number }
  | { k: 'num'; pt: string; text: string; on: ShotCue; off?: ShotCue }
  | { k: 'rec'; from?: number; on: ShotCue; off?: ShotCue }
  | { k: 'seq'; n: string; layer?: boolean; away?: ShotCue; keys: (ShotCue & { to: number; dur?: number })[] }
  | { k: 'thing'; n: string; x?: number; y?: number; r?: number; d?: number; still?: boolean; under?: boolean; keys?: (ShotCue & { x?: number; y?: number; r?: number; dur?: number; spring?: boolean })[]; states?: (ShotCue & { n: string })[] }
  | { k: 'who'; n: string; as?: string; moods?: (ShotCue & { m: string })[]; seqs?: (ShotCue & { n: string; dur?: number; back?: ShotCue; loop?: number })[] };
export type Shot3D = ShotCue & { shot: string; z?: [number, number]; o?: string; pan?: [number, number, number, number]; tone?: 'flash' | 'dim'; fade?: boolean; items?: ShotItem[]; over?: (ShotCue & { kind: 'term' | 'clock' | 'count' | 'chip'; text: string; sub?: string; side?: 'left' | 'right'; total?: number; every?: number; off?: ShotCue })[] };
export type ShotInfo = { rects: Record<string, number[]>; people: Record<string, { moods: string[]; talks: boolean; pivot: number[] }>; seqs?: Record<string, number>; pts?: Record<string, number[]> };

export type Lesson = {
  shots3d?: Record<string, ShotInfo>; // filled in by the player from each shot's shot.json
  slug: string;
  title: string; // shown in the intro tag
  course: string; // tag header, e.g. "Customer handling"
  lessonLabel?: string; // e.g. "Micro-lesson 1"
  voiceover: string | null; // file inside public/lessons/<slug>/, or null for silent timing
  music?: string; // file inside public/, default music/bed-warm.wav
  musicVolume?: number; // bed level when nobody is speaking (0..1)
  tail?: number; // seconds to hold after the last line before the outro
  brand?: 'tag' | 'reveal' | 'minimal'; // intro/outro style, default 'reveal'
  full?: boolean; // the picture fills the whole frame (landscape): no card, small logo on top, hard cuts
  people?: 'detailed'; // characters with real hands, hairstyles, cloth and walk (PersonRich)
  subtitles?: boolean; // false: no running captions, only difficult words appear on screen
  mixed?: boolean; // the music file is a finished mix (music, effects, room sound) already ducked under the voice
  alive?: boolean; // characters blink, breathe and lip-sync to the voice
  mode?: 'doc'; // documentary look: full-bleed shots, letterbox, grain, plain subtitles
  header?: 'brand' | 'chip' | 'rail' | 'minimal' | 'none'; // default 'brand'
  lines: Line[];
  scenes: Scene[];
};

export type VoxNote = { x: number; y: number; r?: number; tx: number; ty: number; text: string; tone?: 'red' | 'ink' | 'green'; reel?: { x: number; y: number; tx: number; ty: number }; at?: string; delay?: number };
