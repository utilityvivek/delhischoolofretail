import { Config } from '@remotion/cli/config';

Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(92);
Config.setCodec('h264');
Config.setCrf(18);
Config.setPixelFormat('yuv420p');
Config.setAudioCodec('aac');
Config.setConcurrency(null);

// Remotion downloads its own headless Chrome. Where that is blocked (CI,
// sandboxes) point it at an existing one instead:
//   REMOTION_BROWSER_EXECUTABLE=/path/to/headless_shell npm run render ...
if (process.env.REMOTION_BROWSER_EXECUTABLE) {
  Config.setBrowserExecutable(process.env.REMOTION_BROWSER_EXECUTABLE);
}
