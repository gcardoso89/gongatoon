#!/usr/bin/env python3
"""Join the acts of film.json into one film, with music and natural sounds.

usage: join_film.py FILM_FOLDER OUT.mp4 [--crf 16]

Writes OUT.mp4, OUT-music.flac and OUT-natural-sounds.flac. Both sound files are as long as
the film. Prepared acts stay in FILM_FOLDER/.build, so after a change only the changed act is
prepared again. That folder can be deleted at any time.

film.json:
  "acts":  [{"n": "1", "name": "The harbour", "file": "scenes/act-1.mp4", "gain_db": 0}]
           In playing order. The file of an act has natural sound only, no music.
  "music": [{"file": "music/harbour.mp3", "act": "1", "at": 0, "from": 0, "length": null,
             "gain_db": 0, "fade_in": 0, "fade_out": 2}]
           "at": seconds after the act starts. "from": where to start in the piece.
           "length": how many seconds to use; without it, up to the end of the piece or film."""
import argparse
import hashlib
import json
import os
import sys

from filmlib import SOUND_RATE, concat_list, encoder, ffmpeg, film_folder, fit, fresh, has_sound, mix, need, need_ffmpeg, \
    packets, probe, read_film, video

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('folder')
a.add_argument('out')
a.add_argument('--crf', type=int, default=16, help='picture quality: lower is better and larger (default 16)')
o = a.parse_args()
need_ffmpeg()
root = film_folder(o.folder)
film = read_film(root)
fps, acts = film['fps'], film['acts']
if not acts:
    sys.exit('film.json has no acts yet')
stem = os.path.splitext(o.out)[0]
music_out, natural_out = stem + '-music.flac', stem + '-natural-sounds.flac'
for p in (o.out, music_out, natural_out):
    fresh(p)
build = os.path.join(root, '.build')
os.makedirs(build, exist_ok=True)
SOUND = f'aresample={SOUND_RATE},aformat=sample_fmts=fltp:channel_layouts=stereo'


def samples(frames):
    return round(frames * SOUND_RATE / fps)


for x in acts:
    need(os.path.join(root, x['file']))
colours = [video(os.path.join(root, x['file']))['colour'] for x in acts]
# All acts get the colour labels of the first act that has any.
film_colour = next((c for c in colours if c[1] != 'unknown'), colours[0])

pictures, sounds, starts, total = [], [], {}, 0
for x, act_colour in zip(acts, colours):
    src = os.path.join(root, x['file'])
    st = os.stat(src)
    key = json.dumps([x['file'], st.st_mtime_ns, st.st_size, str(fps), film['width'], film['height'], o.crf, x.get('gain_db', 0),
                      film_colour])
    base = os.path.join(build, f"{hashlib.sha1(key.encode()).hexdigest()[:16]}")
    if not os.path.exists(base + '.done'):
        ffmpeg('-i', src, '-map', '0:v:0', '-vf', fit(film['width'], film['height'], fps, act_colour, film_colour), '-an', *encoder(o.crf), base + '.mp4')
        n = len(packets(base + '.mp4'))
        source = ['-i', src, '-map', '0:a:0'] if has_sound(src) else ['-f', 'lavfi', '-i', f'anullsrc=r={SOUND_RATE}:cl=stereo']
        ffmpeg(*source, '-af', f"{SOUND},volume={x.get('gain_db', 0)}dB,apad,atrim=end_sample={samples(n)}", '-c:a', 'pcm_s16le', base + '.wav')
        open(base + '.done', 'w').close()
        print(f"act {x['n']}: prepared, {n} frames")
    else:
        n = len(packets(base + '.mp4'))
        print(f"act {x['n']}: unchanged, {n} frames")
    starts[str(x['n'])] = total
    total += n
    pictures.append(base + '.mp4')
    sounds.append(base + '.wav')

work = os.path.join(build, 'join')
concat_list(work + '-v.txt', pictures)
concat_list(work + '-a.txt', sounds)
ffmpeg('-f', 'concat', '-safe', 0, '-i', work + '-a.txt', '-af', f'apad,atrim=end_sample={samples(total)}', '-c:a', 'flac', natural_out)

inputs, g, names = [], [], ''
for i, m in enumerate(film.get('music', [])):
    src = os.path.join(root, m['file'])
    need(src)
    if str(m['act']) not in starts:
        sys.exit(f"{m['file']}: act {m['act']} is not in film.json")
    begin = samples(starts[str(m['act'])]) + round(m.get('at', 0) * SOUND_RATE)
    if begin < 0 or begin >= samples(total):
        sys.exit(f"{m['file']}: starts outside the film")
    left = min(float(probe(src)['format']['duration']) - m.get('from', 0), (samples(total) - begin) / SOUND_RATE)
    length = min(m.get('length') or left, left)
    if length <= 0:
        sys.exit(f"{m['file']}: nothing is left after second {m.get('from', 0)}")
    fade = ''
    if m.get('fade_in'):
        fade += f",afade=t=in:d={m['fade_in']}"
    if m.get('fade_out'):
        fade += f",afade=t=out:st={max(0, length - m['fade_out'])}:d={m['fade_out']}"
    inputs += ['-i', src]
    g.append(f"[{i}:a:0]{SOUND},atrim=start={m.get('from', 0)}:duration={length},asetpts=PTS-STARTPTS,"
             f"volume={m.get('gain_db', 0)}dB{fade},adelay={begin}S:all=1[m{i}]")
    names += f'[m{i}]'
end = f'apad,atrim=end_sample={samples(total)}[o]'
if names:
    g.append(f'{names}amix={len(inputs) // 2}:normalize=0:duration=longest,{end}')
    ffmpeg(*inputs, '-filter_complex', ';'.join(g), '-map', '[o]', '-ar', SOUND_RATE, '-c:a', 'flac', music_out)
else:
    ffmpeg('-f', 'lavfi', '-i', f'anullsrc=r={SOUND_RATE}:cl=stereo', '-af', f'atrim=end_sample={samples(total)}', '-c:a', 'flac', music_out)

mix(music_out, natural_out, work + '.m4a', film.get('natural_gain', 0.9))
ffmpeg('-f', 'concat', '-safe', 0, '-i', work + '-v.txt', '-i', work + '.m4a', '-map', '0:v:0', '-map', '1:a:0', '-c', 'copy',
       '-movflags', '+faststart', o.out)
n = len(packets(o.out))
if n != total:
    os.remove(o.out)
    sys.exit(f'WRONG LENGTH: {n} frames instead of {total}. The film was removed.')
print(f'{o.out}: {total} frames, {float(total / fps):.2f} s')
for x in acts:
    print(f"  act {x['n']} starts at frame {starts[str(x['n'])]}")
