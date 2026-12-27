# Animio videos

- `videos/`: finished videos, ready for upload
- `studio/`: scripts that draw the maps, music and narration

Map shapes come from Natural Earth via the `world-atlas` npm package. Narration uses the open Kokoro voice model.

## Making a Short (newer workflow)
1. Write `studio/NAME.txt`: one spoken line per row, as `spoken|caption|pause after`.
2. `python3 narrate.py NAME.txt NAME.wav NAME.json 1.1` makes the voice, then `python3 align.py NAME.wav NAME.json` aligns captions to the spoken words.
3. Draw scenes in `NAME.py` using `kit.py` (text, captions, music, rendering). `python3 NAME.py still 1 5 9` makes a contact sheet; `python3 NAME.py render` makes the video.
4. `sh mix.sh NAME_out.mp4 NAME.wav NAME_final.mp4`.

Examples: `maya.py` (3D laser-scan point cloud), `africa.py` (flat map folding into a globe).
