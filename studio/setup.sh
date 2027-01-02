#!/bin/sh
# Run from studio/. Creates world.json and downloads the narration model (not committed).
set -e
pip install --break-system-packages cairocffi kokoro-onnx soundfile opencv-python-headless scipy pocketsphinx shapely pyproj rdata pandas
npm i --no-save world-atlas@2 topojson-client@3 us-atlas@3 three
node -e 'const t=require("topojson-client"),fs=require("fs");const w=JSON.parse(fs.readFileSync("node_modules/world-atlas/countries-50m.json"));fs.writeFileSync("world.json",JSON.stringify(t.feature(w,w.objects.countries)))'
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -f $f ] || curl -fsSL -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
node -e 'const t=require("topojson-client"),fs=require("fs");const w=JSON.parse(fs.readFileSync("node_modules/us-atlas/states-10m.json"));fs.writeFileSync("states.json",JSON.stringify(t.feature(w,w.objects.states)))'
# Blueprint fonts for stairs.py (open source, turned into TTF)
pip install --break-system-packages -q brotli fonttools; npm i --no-save @fontsource/saira-condensed @fontsource/share-tech-mono @fontsource/saira-stencil-one @fontsource/press-start-2p @fontsource/pixelify-sans @fontsource/bangers @fontsource/righteous all-the-cities
mkdir -p ~/.fonts; python3 -c "
import glob,os
from fontTools.ttLib import TTFont
for p in glob.glob('node_modules/@fontsource/*/files/*latin-[4678]00-normal.woff2'):
    if '-ext-' not in p:f=TTFont(p);f.flavor=None;f.save(os.path.expanduser('~/.fonts/'+os.path.basename(p)[:-6]+'.ttf'))"
fc-cache -f
