#!/usr/bin/env python3
"""Put a new clip into a finished film without encoding the rest again. The sound stays as it is.

usage: patch_film.py FILM NEW_CLIP START_FRAME FRAMES OUT [--from SECOND] [--filter FILTER]

  START_FRAME and FRAMES come from the film map (the first frame is 0).
  --from     where to start in the new clip, in seconds
  --filter   an ffmpeg picture filter for the clip, for example a crop

The film keeps its exact length. Only the stretch between the two nearest key frames is
encoded again. Works on H.264 films with a constant frame rate, such as those of join_film.py."""
import argparse
import os
import sys
import tempfile

from filmlib import encoder, ffmpeg, fit, fresh, has_sound, label, need, need_ffmpeg, packets, video, TIMESCALE

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('film')
a.add_argument('clip')
a.add_argument('start', type=int)
a.add_argument('frames', type=int)
a.add_argument('out')
a.add_argument('--from', dest='begin', type=float, default=0.0)
a.add_argument('--filter', default='')
o = a.parse_args()
need_ffmpeg()
need(o.film, o.clip)
fresh(o.out)
v, c = video(o.film), video(o.clip)
fps = v['fps']
if v['codec'] != 'h264' or v['pix_fmt'] != 'yuv420p':
    sys.exit(f"The film is {v['codec']} {v['pix_fmt']}. This tool needs H.264 yuv420p: join it again with join_film.py.")
before = packets(o.film)
total, first = len(before), min(t for t, _ in before)
times = sorted(t for t, _ in before)
if any(abs(t - first - float(i / fps)) > float(0.5 / fps) for i, t in enumerate(times)):
    sys.exit('The film has no constant frame rate. Join it again with join_film.py.')
start, end = o.start, o.start + o.frames
if start < 0 or o.frames < 1 or end > total:
    sys.exit(f'The film has {total} frames, so frames {start} to {end - 1} do not fit')
length = max((t for t, _ in packets(o.clip)), default=0) + float(1 / c['fps']) - o.begin
if length < float((o.frames - 1) / fps):
    sys.exit(f'The clip has only {max(length, 0):.2f} s from there, and the shot needs {float(o.frames / fps):.2f} s')

keys = sorted(round((t - first) * fps) for t, k in before if k)
a0 = max(k for k in keys if k <= start)
b0 = min([k for k in keys if k >= end] + [total])
half = 0.5 / fps


def at(frame, shift=0):
    return f'{max(0.0, float(frame / fps + shift)):.6f}'


with tempfile.TemporaryDirectory() as tmp:
    parts = []
    if a0:
        parts.append(tmp + '/1.mp4')
        ffmpeg('-i', o.film, '-map', '0:v:0', '-c', 'copy', '-frames:v', a0, '-video_track_timescale', TIMESCALE, parts[-1])
    g, names = [], ''
    # Seeking half a frame early makes the first decoded frame certain, also at 23.976 or 29.97.
    if start > a0:
        g.append(f'[0:v:0]trim=end_frame={start - a0},setpts=PTS-STARTPTS,setsar=1,fps={fps},format=yuv420p[x]')
        names += '[x]'
    extra = o.filter + ',' if o.filter else ''
    g.append(f"[1:v:0]{extra}{fit(v['width'], v['height'], fps, c['colour'], v['colour'])},tpad=stop_mode=clone:stop_duration=1,"
             f'trim=end_frame={o.frames},setpts=PTS-STARTPTS[y]')
    names += '[y]'
    if b0 > end:
        g.append(f'[2:v:0]trim=end_frame={b0 - end},setpts=PTS-STARTPTS,setsar=1,fps={fps},format=yuv420p[z]')
        names += '[z]'
    # A piece of one frame counts as 0 seconds long in concat, so number the frames again.
    g.append(f'{names}concat=n={names.count("[")}:v=1,setpts=N/({fps})/TB,{label(v["colour"])}[v]')
    parts.append(tmp + '/2.mp4')
    ffmpeg('-ss', at(a0, -half), '-i', o.film, '-ss', o.begin, '-i', o.clip, '-ss', at(min(end, total - 1), -half), '-i', o.film,
           '-filter_complex', ';'.join(g), '-map', '[v]', '-frames:v', b0 - a0, '-an', *encoder(), parts[-1])
    if b0 < total:
        parts.append(tmp + '/3.mp4')
        ffmpeg('-ss', at(b0, half / 10), '-i', o.film, '-map', '0:v:0', '-c', 'copy', '-avoid_negative_ts', 'make_zero',
               '-video_track_timescale', TIMESCALE, parts[-1])
    with open(tmp + '/list.txt', 'w', encoding='utf-8') as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
    sound = ['-i', o.film, '-map', '0:v', '-map', '1:a'] if has_sound(o.film) else ['-map', '0:v']
    ffmpeg('-f', 'concat', '-i', tmp + '/list.txt', *sound, '-c', 'copy', '-video_track_timescale', TIMESCALE,
           '-movflags', '+faststart', o.out)

after = sorted(t for t, _ in packets(o.out))
good = len(after) == total and all(abs((t - after[0]) - float(i / fps)) < float(half) for i, t in enumerate(after))
if not good:
    os.remove(o.out)
    sys.exit(f'WRONG LENGTH: {len(after)} frames instead of {total}. The result was removed.')
print(f'{o.out}: {total} frames, as before. Encoded again: frames {a0} to {b0 - 1}. New shot: {start} to {end - 1}.')
