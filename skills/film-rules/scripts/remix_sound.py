#!/usr/bin/env python3
"""Mix the two sound layers again and put them under the film. The picture is copied, not encoded.

usage: remix_sound.py FILM MUSIC NATURAL_SOUNDS OUT [--natural-gain 0.9]

Edit only one of the two layers in final/, then run this. Both must be as long as the film."""
import argparse
import os
import sys
import tempfile

from filmlib import NATURAL_GAIN, ffmpeg, fresh, mix, need, need_ffmpeg, packets, probe, video

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('film')
a.add_argument('music')
a.add_argument('natural')
a.add_argument('out')
a.add_argument('--natural-gain', type=float, default=NATURAL_GAIN)
o = a.parse_args()
need_ffmpeg()
need(o.film, o.music, o.natural)
fresh(o.out)
length = float(len(packets(o.film)) / video(o.film)['fps'])
for layer in (o.music, o.natural):
    d = float(probe(layer)['format']['duration'])
    if abs(d - length) > 0.25:
        sys.exit(f'{layer} is {d:.2f} s long and the film {length:.2f} s. Bring it to the same length first.')
with tempfile.TemporaryDirectory() as tmp:
    mix(o.music, o.natural, tmp + '/mix.m4a', o.natural_gain)
    ffmpeg('-i', o.film, '-i', tmp + '/mix.m4a', '-map', '0:v:0', '-map', '1:a:0', '-c', 'copy', '-movflags', '+faststart', o.out)
print(f'{o.out}: new sound, same picture ({os.path.getsize(o.out) / 1e6:.1f} MB)')
