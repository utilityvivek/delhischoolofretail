import React from 'react';
import { CalculateMetadataFunction, Composition, staticFile } from 'remotion';
import { loadFont } from '@remotion/fonts';
import { FONT } from './brand';
import { Lesson, type LessonProps } from './Lesson';
import { totalFrames } from './timeline';
import { CourseHero, type CourseHeroProps } from './CourseHero';
import { CourseThumb, type CourseThumbProps } from './CourseThumb';
import { CastChart, PremiumChart, type CastChartProps } from './CastChart';
import { Plate, PlateSheet, type PlateProps } from './PlateSheet';
import { GestureOptions } from './GestureOptions';
import { PeopleSheet, type PeopleSheetProps } from './PeopleSheet';
import { Premium, type PremiumProps } from './premium/Premium';
import { Talk3D, type Talk3DProps } from './premium/Talk3D';
import { KpiHero, type KpiHeroProps } from './KpiHero';
import { SocialCover, SOCIAL, type SocialCoverProps } from './SocialCover';
import { SocialPost, type SocialPostProps } from './SocialPost';
import type { Lesson as LessonT } from './types';

loadFont({ family: FONT, url: staticFile('fonts/BricolageGrotesque.ttf'), weight: '200 800' });
loadFont({ family: 'DM Serif Display', url: staticFile('fonts/DMSerifDisplay.woff2'), weight: '400' });
loadFont({ family: 'Kalam', url: staticFile('fonts/Kalam-Bold.woff2'), weight: '700' });
loadFont({ family: 'Patrick Hand', url: staticFile('fonts/PatrickHand.woff2'), weight: '400' });
loadFont({ family: 'Gochi Hand', url: staticFile('fonts/GochiHand.woff2'), weight: '400' });
loadFont({ family: 'Caveat', url: staticFile('fonts/Caveat-Bold.woff2'), weight: '700' });

const FPS = 30;

// Both compositions read the same lesson file: public/lessons/<slug>/lesson.json
const calculateMetadata: CalculateMetadataFunction<LessonProps> = async ({ props }) => {
  const res = await fetch(staticFile(`lessons/${props.lesson}/lesson.json`));
  if (!res.ok) throw new Error(`No lesson at public/lessons/${props.lesson}/lesson.json`);
  const data = (await res.json()) as LessonT;
  data.slug = props.lesson;
  if ((props as { people?: 'detailed' }).people) data.people = (props as { people?: 'detailed' }).people;
  const used = [...new Set(data.scenes.flatMap((q) => (q.type === 'shots' ? q.shots.map((x) => x.shot) : [])))]; // 3D lessons: where every part of a shot sits
  if (used.length) data.shots3d = Object.fromEntries(await Promise.all(used.map(async (id) => [id, await fetch(staticFile(`lessons/${props.lesson}/3d/${id}/shot.json`)).then((r) => r.json()).catch(() => undefined)])));
  return { durationInFrames: totalFrames(data, FPS), props: { ...props, data } };
};

const defaultProps: LessonProps = { lesson: 'sample' };

export const Root: React.FC = () => (
  <>
    <Composition id="Landscape" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={300} defaultProps={defaultProps} calculateMetadata={calculateMetadata} />
    <Composition id="Reel" component={Lesson} width={1080} height={1920} fps={FPS} durationInFrames={300} defaultProps={defaultProps} calculateMetadata={calculateMetadata} />
    <Composition id="CourseHero" component={CourseHero} width={1600} height={600} fps={FPS} durationInFrames={300}
      defaultProps={{ visual: { set: 'store', beats: [] } } as CourseHeroProps} />
    <Composition id="CourseThumb" component={CourseThumb} width={1132} height={640} fps={FPS} durationInFrames={1}
      defaultProps={{ title: 'Course title', category: 'Category', variant: 'ink' } as CourseThumbProps} />
    <Composition id="PremiumSample" component={Premium} width={1920} height={1080} fps={25} durationInFrames={530} defaultProps={{ from: 92.25 } as PremiumProps}
      calculateMetadata={async ({ props }) => ({ props: { ...props, data: (await (await fetch(staticFile('lessons/shelf-ready/lesson.json'))).json()) as LessonT, rects: await fetch(staticFile('premium/rects.json')).then((r) => r.json() as Promise<Record<string, number[]>>).catch(() => ({})) } })} />
    <Composition id="Talk3DSample" component={Talk3D} width={1920} height={1080} fps={25} durationInFrames={255} defaultProps={{ from: 102.97 } as Talk3DProps}
      calculateMetadata={async ({ props }) => { const j = async (f: string) => (await fetch(staticFile(f))).json(); return { props: { ...props, data: (await j('lessons/shelf-ready/lesson.json')) as LessonT, r: { two: await j('premium/talk/two/rects.json'), neha: await j('premium/talk/neha/rects.json'), tag: await j('premium/rects.json') } } }; }} />
    <Composition id="PeopleSheet" component={PeopleSheet} width={1920} height={1080} fps={FPS} durationInFrames={1} defaultProps={{ view: 'compare' } as PeopleSheetProps} />
    <Composition id="GestureOptions" component={GestureOptions} width={1920} height={1080} fps={FPS} durationInFrames={300} defaultProps={{ who: 'neha' }} />
    <Composition id="Plate" component={Plate} width={1920} height={1080} fps={FPS} durationInFrames={1}
      defaultProps={{ id: 'pharmacy' } as PlateProps} />
    <Composition id="PlateSheet" component={PlateSheet} width={3200} height={3560} fps={FPS} durationInFrames={1} defaultProps={{ people: false }} />
    <Composition id="PremiumChart" component={PremiumChart} width={2400} height={1900} fps={FPS} durationInFrames={1}
      defaultProps={{ variant: 'soft', label: 'Luxury retail' } as CastChartProps} />
    <Composition id="CastChart" component={CastChart} width={2400} height={2380} fps={FPS} durationInFrames={1}
      defaultProps={{ variant: 'soft', label: 'Option A · Soft flat' } as CastChartProps} />
    <Composition id="KpiHero" component={KpiHero} width={1600} height={600} fps={FPS} durationInFrames={300}
      defaultProps={{ variant: 'tiles' } as KpiHeroProps} />
    <Composition id="SocialPost" component={SocialPost} width={1080} height={1080} fps={FPS} durationInFrames={90}
      defaultProps={{ variant: 'ink', kicker: 'Kicker', title: 'Headline', line: 'Line' } as SocialPostProps} />
    <Composition id="SocialCover" component={SocialCover} width={1500} height={500} fps={FPS} durationInFrames={1}
      defaultProps={{ platform: 'x' } as SocialCoverProps}
      calculateMetadata={({ props }) => ({ width: SOCIAL[props.platform].w, height: SOCIAL[props.platform].h })} />
  </>
);
