import React from 'react';
import { AbsoluteFill } from 'remotion';
import { C, FONT } from './brand';
import { Person, RichPeople, type Arms, type PersonPose } from './illustrations/Person';
import { CAST, CAST_META, managerLook } from './illustrations/cast';

// Compare the simple and the detailed drawing, look through the cast, the hand gestures and the walk.
export type PeopleSheetProps = { view: 'compare' | 'cast' | 'gestures' | 'walk' | 'turn'; who?: string[]; rich?: boolean };
const pose = (p: Partial<PersonPose> = {}): PersonPose => ({ alive: true, mouth: 'neutral', happy: 0.6, arms: 'down', talkPhase: 8, ...p });
const look = (id: string) => (id === 'harpreet' ? managerLook(CAST[id]) : CAST[id]);
const NAMES: Record<string, string> = { sharmaji: 'Sharma ji', maa: 'Maa', nikhilday1: 'Nikhil, first day', guard: 'Guard', rohitin: 'Rohit at home' };
const nm = (id: string) => NAMES[id] ?? CAST_META[id]?.name ?? id;
const Cap: React.FC<{ x: number; y: number; s?: number; children: React.ReactNode }> = ({ x, y, s = 26, children }) => <text x={x} y={y} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={s} letterSpacing={-0.5} fill={C.ink}>{children}</text>;
const Head: React.FC<{ t: string }> = ({ t }) => <text x={70} y={92} fontFamily={FONT} fontWeight={790} fontSize={56} letterSpacing={-2} fill={C.ink}>{t}</text>;
const ARMS: Record<string, Arms> = { rohit: 'explain', neha: 'chest', priya: 'clasp', harpreet: 'count3', vikram: 'fold', ritu: 'invite', meera: 'bag', anjali: 'wave', sneha: 'think', kavita: 'namaste', nikhil: 'watch', arjun: 'thumb', sharmaji: 'clasp', maa: 'chest', nikhilday1: 'namaste' };

export const PeopleSheet: React.FC<PeopleSheetProps> = ({ view, who }) => {
  if (view === 'compare') {
    const ids = who ?? ['rohit', 'neha', 'kavita', 'harpreet'];
    return <AbsoluteFill style={{ background: C.paper }}><svg width={1920} height={1080}><rect x={960} width={960} height={1080} fill="#ECEBE3" /><Head t="Before" /><text x={1030} y={92} fontFamily={FONT} fontWeight={790} fontSize={56} letterSpacing={-2} fill={C.ink}>After</text>
      {[false, true].map((r) => <RichPeople.Provider key={String(r)} value={r}>{ids.map((id, i) => <Person key={id} style={look(id)} x={(r ? 960 : 0) + 130 + i * 233} y={990} scale={1.72} pose={pose({ arms: i % 2 ? 'clasp' : 'explain', turn: 0 })} />)}</RichPeople.Provider>)}</svg></AbsoluteFill>;
  }
  if (view === 'cast') {
    const ids = who ?? ['rohit', 'neha', 'priya', 'harpreet', 'vikram', 'ritu', 'nikhilday1', 'meera', 'anjali', 'sneha', 'kavita', 'arjun', 'sharmaji', 'maa'];
    return <AbsoluteFill style={{ background: C.paper }}><svg width={1920} height={1080}><RichPeople.Provider value>{ids.map((id, i) => { const c = i % 7, r = Math.floor(i / 7); return <g key={id}><Person style={look(id)} x={150 + c * 270} y={480 + r * 530} scale={0.98} pose={pose({ arms: ARMS[id] ?? 'down', happy: 0.75, turn: 0 })} /><Cap x={150 + c * 270} y={522 + r * 530}>{nm(id)}</Cap></g>; })}</RichPeople.Provider></svg></AbsoluteFill>;
  }
  if (view === 'gestures') {
    const G: [string, Arms, string][] = [['rohit', 'explain', 'Explaining'], ['harpreet', 'count1', 'One'], ['neha', 'count2', 'Two'], ['vikram', 'count3', 'Three'], ['priya', 'stop', 'Please wait'], ['arjun', 'thumb', 'Well done'], ['sneha', 'think', 'Thinking'], ['rohit', 'welcome', 'Welcome'], ['ritu', 'point', 'Showing the way'], ['neha', 'chest', 'Honestly'], ['harpreet', 'hips', 'Confident'], ['kavita', 'namaste', 'Namaste']];
    return <AbsoluteFill style={{ background: C.paper }}><svg width={1920} height={1080}><RichPeople.Provider value>{G.map(([id, a, t], i) => { const c = i % 6, r = Math.floor(i / 6), x = 160 + c * 320, y = r * 540; return <g key={i}><clipPath id={`g${i}`}><rect x={x - 152} y={y + 14} width={304} height={462} rx={28} /></clipPath><rect x={x - 152} y={y + 14} width={304} height={462} rx={28} fill="#fff" /><g clipPath={`url(#g${i})`}><Person style={look(id)} x={x - (['count1', 'count2', 'count3', 'stop'].includes(a) ? 34 : a === 'point' ? -40 : 0)} y={y + 760} scale={1.4} pose={pose({ arms: a, happy: 0.7 })} /></g><Cap x={x} y={y + 516} s={30}>{t}</Cap></g>; })}</RichPeople.Provider></svg></AbsoluteFill>;
  }
  if (view === 'turn') { // before on top, after below: looking to the front, a little and fully to the side
    const ids = who ?? ['rohit', 'neha', 'harpreet', 'meera'];
    return <AbsoluteFill style={{ background: C.paper }}><svg width={1920} height={1080}>{[false, true].map((r) => <RichPeople.Provider key={String(r)} value={r}><rect y={r ? 540 : 0} width={1920} height={540} fill={r ? '#ECEBE3' : C.paper} />{ids.flatMap((id, i) => [0, 0.85].map((t, j) => { const n = i * 2 + j, x = 120 + n * 240, y0 = r ? 540 : 0; return <g key={id + j}><clipPath id={`t${n}${r}`}><rect x={x - 118} y={y0 + 60} width={236} height={480} /></clipPath><g clipPath={`url(#t${n}${r})`}><Person style={look(id)} x={x} y={y0 + 930} scale={1.62} pose={pose({ turn: (i % 2 ? -1 : 1) * t })} /></g></g>; }))}<text x={40} y={(r ? 540 : 0) + 52} fontFamily={FONT} fontWeight={790} fontSize={40} letterSpacing={-1.5} fill={C.ink}>{r ? 'After' : 'Before'}</text></RichPeople.Provider>)}</svg></AbsoluteFill>;
  }
  return <AbsoluteFill style={{ background: C.paper }}><svg width={1920} height={1080}><RichPeople.Provider value>{[0, 1].map((run) => <g key={run}><rect y={run ? 1010 : 490} width={1920} height={60} fill="#E4E0D5" />{Array.from({ length: 8 }, (_, i) => <Person key={i} style={look(run ? 'rohitin' : ['rohit', 'neha', 'kavita', 'maa'][i % 4])} x={130 + i * 235} y={run ? 1014 : 494} scale={0.98} pose={pose({ walk: (i / 8) * Math.PI * 2, dir: 1, walkAmt: 1, gait: run, stride: run ? 430 : 236, turn: 0.85 })} />)}</g>)}</RichPeople.Provider></svg></AbsoluteFill>;
};
