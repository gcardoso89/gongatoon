"""Shared helpers of the film tools. Needs Python 3.9+ and ffmpeg/ffprobe 5.1+, nothing else."""
import csv
import json
import os
import shutil
import subprocess as sp
import sys
from fractions import Fraction

# One set of picture settings for joining and for swapping a shot, so that both kinds of
# pieces fit together. Closed groups of pictures make every key frame a safe place to cut.
TIMESCALE = 24000
SOUND_RATE = 48000
NATURAL_GAIN = 0.9
MATRICES = ('bt709', 'smpte170m', 'bt470bg')
MAP_COLUMNS = ['act', 'shot', 'start_frame', 'frames', 'part_of_picture', 'what_happens',
               'clip', 'clip_starts_at_seconds', 'job_id', 'changed_in', 'note']


def need_ffmpeg():
    for tool in ('ffmpeg', 'ffprobe'):
        if not shutil.which(tool):
            sys.exit(f'{tool} was not found. Install ffmpeg first (https://ffmpeg.org/download.html).')


def need(*paths):
    for p in paths:
        if not os.path.exists(p):
            sys.exit(f'{p} not found')


def fresh(path):
    """The tools never write over a film: every result gets a new name."""
    if os.path.exists(path):
        sys.exit(f'{path} exists already, choose another name')


def ffmpeg(*args):
    r = sp.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *map(str, args)], stderr=sp.PIPE, text=True)
    if r.returncode:
        sys.exit('ffmpeg failed:\n' + r.stderr.strip())


def probe(path):
    r = sp.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path],
               capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{path} cannot be read:\n{r.stderr.strip()}')
    return json.loads(r.stdout)


def colour(stream):
    """The colour labels of a picture: range, matrix, primaries and transfer."""
    found = [stream.get(k) or 'unknown' for k in ('color_range', 'color_space', 'color_primaries', 'color_transfer')]
    return ['unknown' if x == 'reserved' else x for x in found]


def label(c):
    """The filter that writes colour labels. Pieces joined without encoding share one header, so
    with different labels the later pieces would come out garbled."""
    return 'setparams=range={}:colorspace={}:color_primaries={}:color_trc={}'.format(*c)


def video(path):
    """Size, frame rate and codec of the picture."""
    for s in probe(path)['streams']:
        if s['codec_type'] == 'video' and not s.get('disposition', {}).get('attached_pic'):
            return {'width': s['width'], 'height': s['height'], 'codec': s['codec_name'],
                    'pix_fmt': s.get('pix_fmt'), 'fps': Fraction(s['r_frame_rate']),
                    'average_fps': Fraction(s['avg_frame_rate']), 'colour': colour(s)}
    sys.exit(f'{path} has no picture')


def has_sound(path):
    return any(s['codec_type'] == 'audio' for s in probe(path)['streams'])


def packets(path):
    """(time, is key frame) of every picture packet, in stored order."""
    r = sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=pts_time,flags',
                '-of', 'csv=p=0', path], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{path} cannot be read:\n{r.stderr.strip()}')
    rows = [x.split(',') for x in r.stdout.split()]
    return [(float(x[0]), 'K' in x[1]) for x in rows if x[0] != 'N/A']


def encoder(crf=16):
    return ['-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-g', '48', '-bf', '2',
            '-flags', '+cgop', '-video_track_timescale', str(TIMESCALE)]


def fit(width, height, fps, clip, film):
    """Any clip to the film's size, frame rate and colours, filling the picture.
    clip and film are their colour labels."""
    change = ':out_range=' + ('pc' if film[0] == 'pc' else 'tv')
    if clip[1] != film[1] and clip[1] in MATRICES and film[1] in MATRICES:
        change += f':in_color_matrix={clip[1]}:out_color_matrix={film[1]}'
    return (f'scale={width}:{height}:force_original_aspect_ratio=increase:flags=lanczos{change},'
            f'crop={width}:{height},setsar=1,fps={fps},format=yuv420p,{label(film)},setpts=PTS-STARTPTS')


def concat_list(path, files):
    with open(path, 'w', encoding='utf-8') as f:
        for x in files:
            x = os.path.abspath(x).replace('\\', '/').replace("'", "'\\''")
            f.write(f"file '{x}'\n")


def mix(music, natural, out, natural_gain=NATURAL_GAIN):
    """The film's sound = music + natural sounds, with a soft limiter."""
    ffmpeg('-i', music, '-i', natural, '-filter_complex',
           f'[1:a]volume={natural_gain}[n];[0:a][n]amix=2:normalize=0:duration=longest,'
           'alimiter=limit=0.93:level=0:attack=5:release=80:latency=1[o]',
           '-map', '[o]', '-ar', SOUND_RATE, '-c:a', 'aac', '-b:a', '256k', out)


def clock(frame, fps):
    s = float(Fraction(frame) / fps)
    m = int(s // 60)
    return f'{m}:{s - 60 * m:04.1f}' if s - 60 * m < 59.95 else f'{m + 1}:00.0'


def film_folder(start):
    """The folder that holds film.json."""
    p = os.path.abspath(start)
    if not os.path.exists(os.path.join(p, 'film.json')):
        sys.exit(f'{p} has no film.json. Give the film folder, or create one with new_film.py.')
    return p


def read_film(folder):
    try:
        with open(os.path.join(folder, 'film.json'), encoding='utf-8') as f:
            film = json.load(f)
    except json.JSONDecodeError as e:
        sys.exit(f'film.json is not valid: {e}')
    film['fps'] = Fraction(str(film['fps']))
    return film


def read_map(folder):
    path = os.path.join(folder, 'film-map.csv')
    need(path)
    with open(path, encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        missing = [c for c in MAP_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit('film-map.csv has no column ' + ', '.join(missing))
        rows = [r for r in reader if any((v or '').strip() for v in r.values() if isinstance(v, str))]
    for i, r in enumerate(rows, 2):
        for c in ('start_frame', 'frames'):
            try:
                r[c] = int(r[c])
            except (TypeError, ValueError):
                sys.exit(f'film-map.csv line {i}: {c} must be a whole number')
    return rows
