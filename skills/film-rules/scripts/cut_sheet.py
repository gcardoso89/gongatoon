#!/usr/bin/env python3
"""Put the last frame before and the first frame after every cut side by side.

usage: cut_sheet.py FILM OUT_FOLDER --map FILM_FOLDER       every cut in the film map
       cut_sheet.py CLIP OUT_FOLDER --cuts 96 192 310       first frame of each new shot

Look at each picture and compare it with the handover table on the continuity page."""
import argparse
import os
import sys

from filmlib import clock, ffmpeg, film_folder, need, need_ffmpeg, packets, read_map, video

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('film')
a.add_argument('out')
g = a.add_mutually_exclusive_group(required=True)
g.add_argument('--map', metavar='FILM_FOLDER')
g.add_argument('--cuts', type=int, nargs='+', metavar='FRAME')
o = a.parse_args()
need_ffmpeg()
need(o.film)
fps, total = video(o.film)['fps'], len(packets(o.film))
cuts = sorted(set(o.cuts or [r['start_frame'] for r in read_map(film_folder(o.map))]) - {0})
if not cuts:
    sys.exit('There are no cuts to show')
if cuts[0] < 0 or cuts[-1] >= total:
    sys.exit(f'The film has {total} frames, so a cut at frame {cuts[-1] if cuts[-1] >= total else cuts[0]} is not in it')
os.makedirs(o.out, exist_ok=True)
for c in cuts:
    name = os.path.join(o.out, f'cut-{c:06d}.jpg')
    ffmpeg('-ss', f'{max(0.0, float((c - 1 - 0.5) / fps)):.6f}', '-i', o.film, '-frames:v', 1, '-vf',
           'scale=960:-2,tile=2x1:padding=12:color=white', '-q:v', 3, name)
    print(f'{name}  at {clock(c, fps)}')
