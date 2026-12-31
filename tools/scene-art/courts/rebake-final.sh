#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
export SCENE_WORK="$PWD/work"
export SCENE_NO_OIDN=1
export TOOLS_PATH="${TOOLS_PATH:-/tmp/diamond-chase/node_modules}"
export CHROME_PATH="${CHROME_PATH:-/tmp/chromium}"
node tools/scene-art/pose-diamond.mjs chase=lord-15-chase:sit martha=lord-15-martha:stand charlie=lord-15-charlie:stand > logs/revised-pose.log 2>&1
blender -b -t 4 --python tools/scene-art/courts/diamond-actors.py -- "$PWD/work" 0 1 2 > logs/revised-actors.log 2>&1
python tools/scene-art/courts/pack_revised_actors.py 0 1 2 > logs/revised-pack.log
sha256sum -c logs/background-original-sha256.txt logs/ava-original-sha256.txt
sha256sum work/models/*.glb work/figures/*.glb > logs/revised-input-sha256.txt
NODE_PATH="$TOOLS_PATH" node tools/scene-art/courts/proof_diamond.cjs
python tools/scene-art/courts/contact_sheet.py
python - <<'PY'
import json
x=json.load(open('logs/fit-tests.json'));issues=[(t['w'],t['h'],t['label'],a) for t in x for a in t['metrics'] if a['clipX'] or a['overFooter']]
print(len(x),'screen layouts',sum(len(t['metrics']) for t in x),'actor layers',len(issues),'issues')
assert not issues,issues
PY
