#!/usr/bin/env python3
"""List which stretches of the picture and the sound differ between two versions of a film.

usage: check_change.py NEW_FILM OLD_FILM

It compares the stored data, so it takes seconds. After patch_film.py only the changed shot and
the short stretch around it may appear. Two films that were encoded separately differ everywhere:
use --look then, which compares the pictures themselves and takes longer."""
import argparse
import re
import subprocess as sp
import sys

from filmlib import need, need_ffmpeg, video

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('new')
a.add_argument('old')
a.add_argument('--look', action='store_true', help='compare how the pictures look')
o = a.parse_args()
need_ffmpeg()
need(o.new, o.old)
fps = float(video(o.new)['fps'])


def stored(path, kind):
    """(start, length, fingerprint) of every packet in playing order, times in seconds."""
    r = sp.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-map', f'0:{kind}:0?', '-c', 'copy', '-f', 'framemd5', '-'],
               capture_output=True, text=True)
    base, rows = 1.0, []
    for line in r.stdout.splitlines():
        if line.startswith('#tb'):
            n, d = line.split(':')[1].strip().split('/')
            base = int(n) / int(d)
        elif line and not line.startswith('#'):
            x = [y.strip() for y in line.split(',')]
            rows.append((int(x[2]) * base, int(x[3]) * base, x[5]))
    return sorted(rows)


def stretches(flags):
    begin = None
    for i, bad in enumerate(list(flags) + [False]):
        if bad and begin is None:
            begin = i
        elif not bad and begin is not None:
            yield begin, i
            begin = None


differ = False
if o.look:
    r = sp.run(['ffmpeg', '-nostdin', '-v', 'info', '-i', o.new, '-i', o.old, '-filter_complex',
                '[0:v:0]scale=640:360,settb=AVTB,setpts=N/TB/25[a];[1:v:0]scale=640:360,settb=AVTB,setpts=N/TB/25[b];'
                '[a][b]psnr=stats_file=-:eof_action=endall[v]', '-map', '[v]', '-f', 'null', '-'], capture_output=True, text=True)
    scores = [float(x) for x in re.findall(r'psnr_avg:(\S+)', r.stdout)]
    if not scores:
        sys.exit('The pictures could not be compared:\n' + r.stderr[-800:])
    for b, e in stretches(s < 38 for s in scores):
        differ = True
        print(f'picture looks different: frames {b} to {e - 1}, {b / fps:.2f} to {e / fps:.2f} s')
    print(f'picture: {len(scores)} frames compared')
for kind, name in (('v', 'picture'), ('a', 'sound')):
    if kind == 'v' and o.look:
        continue
    new, old = stored(o.new, kind), stored(o.old, kind)
    if len(new) != len(old):
        differ = True
        print(f'{name}: {len(new)} packets in the new film, {len(old)} in the old one')
    if not new:
        continue
    for b, e in stretches(x[2] != y[2] for x, y in zip(new, old)):
        differ = True
        where = f'frames {b} to {e - 1}, ' if kind == 'v' else ''
        t = new[0][0]
        print(f'{name} changed: {where}{new[b][0] - t:.2f} to {new[e - 1][0] + new[e - 1][1] - t:.2f} s')
    print(f'{name}: {min(len(new), len(old))} packets compared')
print('The films differ as listed.' if differ else 'No difference.')
