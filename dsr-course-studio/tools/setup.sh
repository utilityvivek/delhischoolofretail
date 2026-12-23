#!/bin/bash
# setup.sh: everything a new machine needs. About 5 minutes. Safe to run again.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; mkdir -p work
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
PY=$(command -v python3.13 || true); if [ -z "$PY" ]; then pip install -q uv 2>/dev/null; uv python install 3.13 && PY=$(uv python find 3.13); fi
[ -x .venv/bin/python ] || "$PY" -m venv .venv
.venv/bin/python -c "import bpy, skimage, scipy, PIL" 2>/dev/null || .venv/bin/pip install -q "bpy==5.3.1" scikit-image scipy pillow numpy
(cd videos && [ -d node_modules/@remotion ] || npm ci --no-audit --no-fund --silent)
python3 -c "import numpy, PIL" 2>/dev/null || pip install -q numpy pillow
(cd videos/scripts/three-d && node labels.mjs && node poster.mjs && node kit/tex-cast.mjs) # the pictures every shot uses
for t in videos/scripts/three-d/kit/tex-*.mjs; do node "$t" >/dev/null; done
.venv/bin/python -c "import bpy; print('Blender', bpy.app.version_string)"; node -v; ls videos/scripts/three-d/kit/tex | wc -l; echo "SETUP DONE"
