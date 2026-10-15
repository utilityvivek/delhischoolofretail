// Renders the social profile covers and the profile picture to out/social/,
// plus a check sheet with each platform's safe area outlined.
//
//   npm run social
import { execFileSync } from 'node:child_process';
import { mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { ROOT } from './lib/lesson.mjs';

const ALL = {
  youtube: 'youtube-banner-2560x1440', x: 'x-header-1500x500', 'linkedin-company': 'linkedin-company-cover-1128x191',
  'linkedin-profile': 'linkedin-profile-cover-1584x396', facebook: 'facebook-cover-1640x624', profile: 'profile-picture-1080x1080',
};
const dir = join(ROOT, 'out', 'social');
mkdirSync(dir, { recursive: true });
for (const [platform, name] of Object.entries(ALL)) {
  const png = join(dir, `${name}.png`);
  execFileSync('npx', ['remotion', 'still', 'SocialCover', png, `--props=${JSON.stringify({ platform })}`, '--log=error'], { stdio: 'inherit', cwd: ROOT });
  console.log(`✓ out/social/${name}.png`);
}
