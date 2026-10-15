import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';

// Minimal PCM WAV reader (16-bit or 32-bit float, any channel count → mono).
export function readWav(buf) {
  if (buf.toString('ascii', 0, 4) !== 'RIFF') throw new Error('Not a WAV file');
  let off = 12, fmt = null;
  while (off < buf.length - 8) {
    const id = buf.toString('ascii', off, off + 4);
    const size = buf.readUInt32LE(off + 4);
    const body = off + 8;
    if (id === 'fmt ') {
      fmt = { format: buf.readUInt16LE(body), channels: buf.readUInt16LE(body + 2), sampleRate: buf.readUInt32LE(body + 4), bits: buf.readUInt16LE(body + 14) };
    } else if (id === 'data' && fmt) {
      // some encoders write 0 or 0xFFFFFFFF as a streaming size
      const end = size === 0 || size === 0xffffffff ? buf.length : Math.min(buf.length, body + size);
      const bps = fmt.bits / 8, frame = bps * fmt.channels;
      const n = Math.floor((end - body) / frame);
      const samples = new Float32Array(n);
      for (let i = 0; i < n; i++) {
        let s = 0;
        for (let c = 0; c < fmt.channels; c++) {
          const p = body + i * frame + c * bps;
          s += fmt.bits === 16 ? buf.readInt16LE(p) / 32768 : fmt.format === 3 ? buf.readFloatLE(p) : buf.readInt32LE(p) / 2147483648;
        }
        samples[i] = s / fmt.channels;
      }
      return { sampleRate: fmt.sampleRate, samples };
    }
    off = body + size + (size % 2);
  }
  throw new Error('WAV has no data chunk');
}

export function writeWav(path, samples, sampleRate) {
  const data = Buffer.alloc(samples.length * 2);
  for (let i = 0; i < samples.length; i++) data.writeInt16LE(Math.round(Math.max(-1, Math.min(1, samples[i])) * 32767), i * 2);
  const h = Buffer.alloc(44);
  h.write('RIFF', 0); h.writeUInt32LE(36 + data.length, 4); h.write('WAVE', 8);
  h.write('fmt ', 12); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(1, 22);
  h.writeUInt32LE(sampleRate, 24); h.writeUInt32LE(sampleRate * 2, 28); h.writeUInt16LE(2, 32); h.writeUInt16LE(16, 34);
  h.write('data', 36); h.writeUInt32LE(data.length, 40);
  mkdirSync(dirname(path), { recursive: true });
  writeFileSync(path, Buffer.concat([h, data]));
}

// Trim leading/trailing silence (TTS clips often carry ~100–300 ms of air).
export function trimSilence({ sampleRate, samples }, threshold = 0.01, keep = 0.04) {
  const win = Math.round(sampleRate * 0.01);
  const loud = (i) => {
    let m = 0;
    for (let k = i; k < Math.min(samples.length, i + win); k++) m = Math.max(m, Math.abs(samples[k]));
    return m > threshold;
  };
  let a = 0, b = samples.length - win;
  while (a < samples.length && !loud(a)) a += win;
  while (b > a && !loud(b)) b -= win;
  const pad = Math.round(keep * sampleRate);
  return { sampleRate, samples: samples.slice(Math.max(0, a - pad), Math.min(samples.length, b + win + pad)) };
}
