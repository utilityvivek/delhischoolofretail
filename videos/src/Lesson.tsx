import React from 'react';
import { AbsoluteFill, Html5Audio, Sequence, staticFile, useVideoConfig } from 'remotion';
import { C, OUTRO_S } from './brand';
import { SceneProvider } from './context';
import { bodyStartFrame, sceneWindows } from './timeline';
import { musicVolume, sfxCues } from './sound';
import type { Lesson as LessonT, Scene } from './types';
import { Intro } from './scenes/Intro';
import { Outro } from './scenes/Outro';
import { IntroMinimal, IntroReveal, OutroMinimal, OutroReveal } from './scenes/Openers';
import { Shell } from './scenes/Shell';
import { Hook } from './scenes/Hook';
import { TagScene } from './scenes/TagScene';
import { BigNumber } from './scenes/BigNumber';
import { Points } from './scenes/Points';
import { Chat } from './scenes/Chat';
import { Compare } from './scenes/Compare';
import { Recap } from './scenes/Recap';
import { Story } from './scenes/Story';
import { Huddle } from './scenes/Huddle';
import { Film } from './scenes/Film';
import { Shots } from './scenes/Shots';
import { DressCode, Homework, PackBag, ShiftClock } from './scenes/FirstWeek';
import { StoreMap, TenSeconds } from './scenes/StoreMap';
import { Report } from './scenes/Report';
import { Pace } from './scenes/Pace';
import { Flow } from './scenes/Flow';
import { Chain } from './scenes/Chain';
import { Checklist } from './scenes/Checklist';
import { Tree } from './scenes/Tree';
import { Funnel } from './scenes/Funnel';
import { Receipt } from './scenes/Receipt';
import { Waterfall } from './scenes/Waterfall';
import { Timeline } from './scenes/Timeline';
import { Split } from './scenes/Split';
import { Fab } from './scenes/Fab';
import { Quiz } from './scenes/Quiz';
import { Match } from './scenes/Match';
import { Tiles } from './scenes/Tiles';
import { Filter } from './scenes/Filter';
import { Options } from './scenes/Options';
import { Stamps } from './scenes/Stamps';
import { Orbit } from './scenes/Orbit';
import { Journey } from './scenes/Journey';
import { Rewrite } from './scenes/Rewrite';
import { Ladder } from './scenes/Ladder';
import { Balance } from './scenes/Balance';
import { Calc } from './scenes/Calc';
import { Signals } from './scenes/Signals';
import { Decode } from './scenes/Decode';
import { Strike } from './scenes/Strike';
import { ScriptCard } from './scenes/ScriptCard';
import { Tabs } from './scenes/Tabs';
import { Narrow } from './scenes/Narrow';
import { Rank } from './scenes/Rank';
import { Versus } from './scenes/Versus';
import { Phone } from './scenes/Phone';
import { Gauge } from './scenes/Gauge';
import { Spectrum } from './scenes/Spectrum';
import { FlipCards } from './scenes/FlipCards';
import { Timer } from './scenes/Timer';
import { Form } from './scenes/Form';
import { Swipe } from './scenes/Swipe';
import { Loop } from './scenes/Loop';
import { Tower } from './scenes/Tower';
import { NoteCard } from './scenes/NoteCard';
import { CounterTop, Devices, Drawer, OpenSign, PosScreen, Printer } from './scenes/Counter';
import { BarcodeFix, BarcodeRecap, ScanBeam, ScanPath, SkuSplit, TrolleyScan } from './scenes/Scan';
import { CardTerminal, KeyRecap, Mismatch, Reconcile, Tender, UpiPay } from './scenes/Pay';
import { MerchantCheck, PendingHold, PinFlow, StampRecap, TwoScreens } from './scenes/Upi';
import { CoinRecap, CountUp, NoteDrop, OneDeal, StepRail } from './scenes/Cash';
import { MythFlip, NoteCheck, PosterRecap, SuspectFlow, WrongWays } from './scenes/NoteCheck';
import { VoidPos, VoidTime } from './scenes/Void';
import { RefundRoute } from './scenes/Returns';
import { AuditLog, BillBuild, CouponCheck, CouponRecap, ForkPath, SavingSay, Stakes } from './scenes/Offer';
import { DocColour } from './scenes/Colour';
import { DocStorefront } from './scenes/Storefront';
import { DocMannequin } from './scenes/MannequinStudio';
import { DocRecap } from './scenes/Whiteboard';
import { DocSigns } from './scenes/Signs';
import { VoxLook, VoxPhoto, VoxTitle, VoxFold, VoxStack, VoxRail, VoxFaceout, VoxIfThen, VoxList } from './scenes/Vox';
import { Chapter, DocAxis, DocPhone, DocWeek, DocBox, DocHourglass, DocQueue, DocReceipt, DocTally, DocRoute, DocSwitch, DocKeys, DocMatch, DocChallan, DocPlan, DocShelf, DocFifo, DocFace, DocMrp, DocCount, DocTransfer, DocWindow, DocPlano, DocZones, DocBoard, DocHours, DocEcho, DocFlow, DocHandover, DocPanel, DocRadio, DocBuild, DocCard, DocChrome, DocContact, DocInsert, DocLedger, DocMemo, DocPass, DocPodium, DocRedact, DocSop, DocStat, DocShell, DocShot, DocSplit, DocSubtitles, DocTrio, Slate, StepCard } from './scenes/Doc';
import { Captions } from './components/Captions';
import { Copyright, FullHeader, ProgressBar } from './components/Chrome';
import { BrandHeader, type HeaderVariant } from './components/BrandHeader';

export type BrandStyle = 'tag' | 'reveal' | 'minimal';
export type LessonProps = { lesson: string; data?: LessonT; header?: HeaderVariant | 'none'; brand?: BrandStyle };

const SceneBody: React.FC<{ scene: Scene }> = ({ scene }) => {
  switch (scene.type) {
    case 'hook': return <Hook scene={scene} />;
    case 'tag': return <TagScene scene={scene} />;
    case 'bigNumber': return <BigNumber scene={scene} />;
    case 'points': return <Points scene={scene} />;
    case 'chat': return <Chat scene={scene} />;
    case 'compare': return <Compare scene={scene} />;
    case 'recap': return <Recap scene={scene} />;
    case 'story': return <Story scene={scene} />;
    case 'huddle': return <Huddle scene={scene} />;
    case 'film': return <Film scene={scene} />;
    case 'shots': return <Shots scene={scene} />;
    case 'shiftclock': return <ShiftClock scene={scene} />;
    case 'packbag': return <PackBag scene={scene} />;
    case 'dresscode': return <DressCode scene={scene} />;
    case 'homework': return <Homework scene={scene} />;
    case 'storemap': return <StoreMap scene={scene} />;
    case 'tenseconds': return <TenSeconds scene={scene} />;
    case 'report': return <Report scene={scene} />;
    case 'pace': return <Pace scene={scene} />;
    case 'flow': return <Flow scene={scene} />;
    case 'chain': return <Chain scene={scene} />;
    case 'checklist': return <Checklist scene={scene} />;
    case 'tree': return <Tree scene={scene} />;
    case 'funnel': return <Funnel scene={scene} />;
    case 'receipt': return <Receipt scene={scene} />;
    case 'waterfall': return <Waterfall scene={scene} />;
    case 'timeline': return <Timeline scene={scene} />;
    case 'split': return <Split scene={scene} />;
    case 'fab': return <Fab scene={scene} />;
    case 'quiz': return <Quiz scene={scene} />;
    case 'match': return <Match scene={scene} />;
    case 'tiles': return <Tiles scene={scene} />;
    case 'filter': return <Filter scene={scene} />;
    case 'options': return <Options scene={scene} />;
    case 'stamps': return <Stamps scene={scene} />;
    case 'orbit': return <Orbit scene={scene} />;
    case 'journey': return <Journey scene={scene} />;
    case 'rewrite': return <Rewrite scene={scene} />;
    case 'ladder': return <Ladder scene={scene} />;
    case 'balance': return <Balance scene={scene} />;
    case 'calc': return <Calc scene={scene} />;
    case 'signals': return <Signals scene={scene} />;
    case 'decode': return <Decode scene={scene} />;
    case 'strike': return <Strike scene={scene} />;
    case 'scriptcard': return <ScriptCard scene={scene} />;
    case 'tabs': return <Tabs scene={scene} />;
    case 'narrow': return <Narrow scene={scene} />;
    case 'rank': return <Rank scene={scene} />;
    case 'versus': return <Versus scene={scene} />;
    case 'phone': return <Phone scene={scene} />;
    case 'gauge': return <Gauge scene={scene} />;
    case 'spectrum': return <Spectrum scene={scene} />;
    case 'flipcards': return <FlipCards scene={scene} />;
    case 'timer': return <Timer scene={scene} />;
    case 'form': return <Form scene={scene} />;
    case 'swipe': return <Swipe scene={scene} />;
    case 'loop': return <Loop scene={scene} />;
    case 'tower': return <Tower scene={scene} />;
    case 'notecard': return <NoteCard scene={scene} />;
    case 'countertop': return <CounterTop scene={scene} />;
    case 'drawer': return <Drawer scene={scene} />;
    case 'posscreen': return <PosScreen scene={scene} />;
    case 'printer': return <Printer scene={scene} />;
    case 'devices': return <Devices scene={scene} />;
    case 'opensign': return <OpenSign scene={scene} />;
    case 'scanbeam': return <ScanBeam scene={scene} />;
    case 'skusplit': return <SkuSplit scene={scene} />;
    case 'barcodefix': return <BarcodeFix scene={scene} />;
    case 'trolleyscan': return <TrolleyScan scene={scene} />;
    case 'scanpath': return <ScanPath scene={scene} />;
    case 'barcoderecap': return <BarcodeRecap scene={scene} />;
    case 'mismatch': return <Mismatch scene={scene} />;
    case 'tender': return <Tender scene={scene} />;
    case 'cardterminal': return <CardTerminal scene={scene} />;
    case 'upipay': return <UpiPay scene={scene} />;
    case 'reconcile': return <Reconcile scene={scene} />;
    case 'keyrecap': return <KeyRecap scene={scene} />;
    case 'twoscreens': return <TwoScreens scene={scene} />;
    case 'merchantcheck': return <MerchantCheck scene={scene} />;
    case 'pinflow': return <PinFlow scene={scene} />;
    case 'pendinghold': return <PendingHold scene={scene} />;
    case 'stamprecap': return <StampRecap scene={scene} />;
    case 'notedrop': return <NoteDrop scene={scene} />;
    case 'steprail': return <StepRail scene={scene} />;
    case 'countup': return <CountUp scene={scene} />;
    case 'onedeal': return <OneDeal scene={scene} />;
    case 'coinrecap': return <CoinRecap scene={scene} />;
    case 'wrongways': return <WrongWays scene={scene} />;
    case 'notecheck': return <NoteCheck scene={scene} />;
    case 'mythflip': return <MythFlip scene={scene} />;
    case 'suspectflow': return <SuspectFlow scene={scene} />;
    case 'posterrecap': return <PosterRecap scene={scene} />;
    case 'stakes': return <Stakes scene={scene} />;
    case 'billbuild': return <BillBuild scene={scene} />;
    case 'couponcheck': return <CouponCheck scene={scene} />;
    case 'forkpath': return <ForkPath scene={scene} />;
    case 'auditlog': return <AuditLog scene={scene} />;
    case 'savingsay': return <SavingSay scene={scene} />;
    case 'couponrecap': return <CouponRecap scene={scene} />;
    case 'refundroute': return <RefundRoute scene={scene} />;
    case 'voidpos': return <VoidPos scene={scene} />;
    case 'voidtime': return <VoidTime scene={scene} />;
    case 'docshot': return <DocShot scene={scene} />;
    case 'chapter': return <Chapter scene={scene} />;
    case 'doccard': return <DocCard scene={scene} />;
    case 'stepcard': return <StepCard scene={scene} />;
    case 'docinsert': return <DocInsert scene={scene} />;
    case 'docredact': return <DocRedact scene={scene} />;
    case 'docsplit': return <DocSplit scene={scene} />;
    case 'doctrio': return <DocTrio scene={scene} />;
    case 'slate': return <Slate scene={scene} />;
    case 'docbuild': return <DocBuild scene={scene} />;
    case 'docmemo': return <DocMemo scene={scene} />;
    case 'docstat': return <DocStat scene={scene} />;
    case 'docbox': return <DocBox scene={scene} />;
    case 'docpass': return <DocPass scene={scene} />;
    case 'docpodium': return <DocPodium scene={scene} />;
    case 'docledger': return <DocLedger scene={scene} />;
    case 'docsop': return <DocSop scene={scene} />;
    case 'doccontact': return <DocContact scene={scene} />;
    case 'docpanel': return <DocPanel scene={scene} />;
    case 'docecho': return <DocEcho scene={scene} />;
    case 'docradio': return <DocRadio scene={scene} />;
    case 'dochandover': return <DocHandover scene={scene} />;
    case 'docflow': return <DocFlow scene={scene} />;
    case 'docqueue': return <DocQueue scene={scene} />;
    case 'dochourglass': return <DocHourglass scene={scene} />;
    case 'docreceipt': return <DocReceipt scene={scene} />;
    case 'doctally': return <DocTally scene={scene} />;
    case 'docroute': return <DocRoute scene={scene} />;
    case 'docswitch': return <DocSwitch scene={scene} />;
    case 'dockeys': return <DocKeys scene={scene} />;
    case 'docmatch': return <DocMatch scene={scene} />;
    case 'docchallan': return <DocChallan scene={scene} />;
    case 'docplan': return <DocPlan scene={scene} />;
    case 'docshelf': return <DocShelf scene={scene} />;
    case 'docfifo': return <DocFifo scene={scene} />;
    case 'docface': return <DocFace scene={scene} />;
    case 'docmrp': return <DocMrp scene={scene} />;
    case 'doccount': return <DocCount scene={scene} />;
    case 'doctransfer': return <DocTransfer scene={scene} />;
    case 'docwindow': return <DocWindow scene={scene} />;
    case 'docplano': return <DocPlano scene={scene} />;
    case 'doczones': return <DocZones scene={scene} />;
    case 'doccolour': return <DocColour scene={scene} />;
    case 'docstorefront': return <DocStorefront scene={scene} />;
    case 'docmannequin': return <DocMannequin scene={scene} />;
    case 'docrecap': return <DocRecap scene={scene} />;
    case 'docsigns': return <DocSigns scene={scene} />;
    case 'voxphoto': return <VoxLook.Provider value={!!scene.plain}><VoxPhoto scene={scene} /></VoxLook.Provider>;
    case 'voxtitle': return <VoxLook.Provider value={!!scene.plain}><VoxTitle scene={scene} /></VoxLook.Provider>;
    case 'voxfold': return <VoxLook.Provider value={!!scene.plain}><VoxFold scene={scene} /></VoxLook.Provider>;
    case 'voxstack': return <VoxLook.Provider value={!!scene.plain}><VoxStack scene={scene} /></VoxLook.Provider>;
    case 'voxrail': return <VoxLook.Provider value={!!scene.plain}><VoxRail scene={scene} /></VoxLook.Provider>;
    case 'voxfaceout': return <VoxLook.Provider value={!!scene.plain}><VoxFaceout scene={scene} /></VoxLook.Provider>;
    case 'voxifthen': return <VoxLook.Provider value={!!scene.plain}><VoxIfThen scene={scene} /></VoxLook.Provider>;
    case 'voxlist': return <VoxLook.Provider value={!!scene.plain}><VoxList scene={scene} /></VoxLook.Provider>;
    case 'docboard': return <DocBoard scene={scene} />;
    case 'dochours': return <DocHours scene={scene} />;
    case 'docphone': return <DocPhone scene={scene} />;
    case 'docaxis': return <DocAxis scene={scene} />;
    case 'docweek': return <DocWeek scene={scene} />;
  }
};

function minutesLabel(seconds: number) {
  if (seconds < 75) return '1 min';
  return `${Math.round(seconds / 30) / 2} min`;
}

const DOC_NATIVE = (t: string) => t.startsWith('doc') || t.startsWith('vox') || t === 'chapter' || t === 'slate' || t === 'stepcard';

export const Lesson: React.FC<LessonProps> = ({ data, header, brand }) => {
  const { fps, durationInFrames } = useVideoConfig();
  if (!data) return null;
  const lesson = data;
  const body0 = bodyStartFrame(fps);
  const style: BrandStyle = brand ?? lesson.brand ?? 'reveal';
  const outroF = Math.round(OUTRO_S * fps);
  const wins = sceneWindows(lesson, fps);
  const cues = sfxCues(lesson, fps, durationInFrames);
  const music = musicVolume(lesson, fps, durationInFrames);
  const doc = lesson.mode === 'doc';

  return (
    <AbsoluteFill style={{ background: C.paper }}>
      <Sequence durationInFrames={body0 + 2} name="Intro">
        {style === 'reveal' ? <IntroReveal lesson={lesson} minutes={minutesLabel(durationInFrames / fps)} />
          : style === 'minimal' ? <IntroMinimal lesson={lesson} minutes={minutesLabel(durationInFrames / fps)} />
          : <Intro lesson={lesson} minutes={minutesLabel(durationInFrames / fps)} />}
      </Sequence>

      {lesson.scenes.map((scene, i) => (
        <Sequence key={i} from={wins[i].startF} durationInFrames={wins[i].endF - wins[i].startF} name={`${i + 1}. ${scene.type}`}>
          <SceneProvider value={{ lesson, ...wins[i] }}>
            {doc ? (
              <DocShell>
                {DOC_NATIVE(scene.type) ? <SceneBody scene={scene} /> : (
                  // a regular device inside a doc lesson: paper insert, laid out on the stage
                  <AbsoluteFill style={{ background: C.paper }}>
                    <Shell>
                      <SceneBody scene={scene} />
                    </Shell>
                  </AbsoluteFill>
                )}
              </DocShell>
            ) : lesson.full && (scene.type === 'film' || scene.type === 'shots') ? (
              <SceneBody scene={scene} />
            ) : (
              <Shell>
                <SceneBody scene={scene} />
              </Shell>
            )}
          </SceneProvider>
        </Sequence>
      ))}

      {doc ? (
        <>
          <DocChrome category={lesson.course} />
          <DocSubtitles lines={lesson.lines} />
        </>
      ) : (
        <>
          {lesson.full ? <FullHeader /> : (header ?? data.header ?? 'brand') !== 'none' ? (
            <BrandHeader variant={(header ?? data.header ?? 'brand') as HeaderVariant} category={lesson.course} label={lesson.lessonLabel} />
          ) : null}
          {(header ?? data.header ?? 'brand') !== 'rail' ? <ProgressBar /> : null}
          {lesson.subtitles === false ? null : <Captions lines={lesson.lines} />}
        </>
      )}

      <Sequence from={durationInFrames - outroF} name="Outro">
        {style === 'reveal' ? <OutroReveal /> : style === 'minimal' ? <OutroMinimal /> : <Outro />}
      </Sequence>

      <Copyright light={lesson.full} />

      {/* audio */}
      <Html5Audio src={staticFile(lesson.music ?? 'music/bed-warm.wav')} loop volume={music} />
      {lesson.voiceover ? (
        <Sequence from={body0} name="Voiceover">
          <Html5Audio src={staticFile(`lessons/${lesson.slug}/${lesson.voiceover}`)} />
        </Sequence>
      ) : null}
      {cues.map((c, i) => (
        <Sequence key={`sfx${i}`} from={c.frame} durationInFrames={Math.round(fps * 1.8)} name={`sfx ${c.src}`}>
          <Html5Audio src={staticFile(c.src)} volume={c.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
