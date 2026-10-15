import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
export const lessonDir = (slug) => join(ROOT, 'public', 'lessons', slug);

export function readLesson(slug) {
  return JSON.parse(readFileSync(join(lessonDir(slug), 'lesson.json'), 'utf8'));
}

// Keeps lesson.json readable: one line per script line / scene.
export function writeLesson(slug, lesson) {
  const { lines, scenes, ...rest } = lesson;
  const head = JSON.stringify(rest, null, 2).slice(0, -2);
  const list = (arr) => arr.map((x) => '    ' + JSON.stringify(x)).join(',\n');
  const text = `${head},\n  "lines": [\n${list(lines)}\n  ],\n  "scenes": [\n${list(scenes)}\n  ]\n}\n`;
  writeFileSync(join(lessonDir(slug), 'lesson.json'), text);
}
