#!/usr/bin/env python3
"""Cut one approved picture to the sizes of the social media platforms, as PNG files.

usage: social_pack.py PICTURE OUT_FOLDER --for youtube x linkedin
       social_pack.py FILM OUT_FOLDER --at 42.5 --for youtube       a frame of the film
       social_pack.py PICTURE OUT_FOLDER --size banner=2560x1440    any other size
       social_pack.py --list                                        names, sizes and limits

Use a wide picture for the wide sizes and a tall one for the tall sizes. --title puts see-through
lettering on each size separately, away from the edges and the buttons of the apps, so it is never
cut off. Pictures are never enlarged and files are never replaced."""
import argparse
import os
import re
import sys

from filmlib import ffmpeg, fresh, need, need_ffmpeg, probe, video

# name: (width, height, largest file in MB, what it is for). Checked in January 2027.
SIZES = {
    'youtube': (3840, 2160, 50, 'YouTube video thumbnail'),
    'youtube-shorts': (2160, 3840, 50, 'YouTube Shorts thumbnail'),
    'instagram-post': (1080, 1350, 30, 'Instagram post'),
    'instagram-story': (1080, 1920, 30, 'Instagram story or Reel cover'),
    'tiktok': (1080, 1920, None, 'TikTok photo post or video cover'),
    'facebook-post': (1080, 1350, 8, 'Facebook post'),
    'facebook-story': (1080, 1920, 30, 'Facebook story'),
    'x': (1600, 900, 5, 'X post'),
    'linkedin': (1200, 627, 5, 'LinkedIn post'),
    'pinterest': (1000, 1500, 20, 'Pinterest pin'),
    'threads': (1440, 1800, 8, 'Threads post'),
    'bluesky': (1080, 1350, 1, 'Bluesky post'),
    'square': (1080, 1080, None, 'Square, for anywhere else'),
}
SIDE = 0.06          # free edge on every side
TALL = (0.14, 0.20)  # free top and bottom on full-screen tall pictures, where the apps put buttons
SEE_THROUGH = ('rgba', 'argb', 'bgra', 'abgr', 'ya', 'yuva', 'gbrap', 'pal8')


def other_size(text):
    m = re.fullmatch(r'([a-z0-9-]+)=(\d+)x(\d+)', text.lower())
    if not m or not int(m[2]) or not int(m[3]):
        raise argparse.ArgumentTypeError('looks like banner=2560x1440')
    return m[1], (int(m[2]), int(m[3]), None, 'Other size')


def part(text):
    x = float(text)
    if not 0 <= x <= 1:
        raise argparse.ArgumentTypeError('is between 0 and 1')
    return x


a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('picture', nargs='?')
a.add_argument('out', nargs='?')
a.add_argument('--for', dest='names', nargs='+', default=[], choices=SIZES, metavar='NAME')
a.add_argument('--size', type=other_size, action='append', default=[], metavar='NAME=WxH')
a.add_argument('--at', type=float, metavar='SECOND', help='take this moment of a film')
a.add_argument('--focus', type=part, nargs=2, default=(0.5, 0.5), metavar=('X', 'Y'),
               help='the point to keep when cutting: 0 0 is top left, 1 1 is bottom right')
a.add_argument('--title', metavar='PNG', help='lettering with a see-through background')
a.add_argument('--title-at', choices=('top', 'bottom'), default='bottom')
a.add_argument('--list', action='store_true')
o = a.parse_args()
if o.list:
    for name, (w, h, mb, what) in SIZES.items():
        print(f'{name:16} {w} x {h}'.ljust(30) + f'{what}' + (f', up to {mb} MB' if mb else ''))
    sys.exit()
wanted = {**{n: SIZES[n] for n in o.names}, **dict(o.size)}
if not o.picture or not o.out or not wanted:
    a.error('give a picture, a folder, and at least one --for or --size')
need_ffmpeg()
need(o.picture, *([o.title] if o.title else []))
seconds = float(probe(o.picture)['format'].get('duration') or 0)
if o.at is None and seconds > 0.1:
    a.error('this is a film, so say which moment with --at SECOND')
if o.at is not None and not 0 <= o.at < seconds:
    a.error(f'--at must be inside the film, which is {seconds:.1f} s long')
source = video(o.picture)
W, H = source['width'], source['height']
if o.title:
    lettering = video(o.title)
    if not (lettering['pix_fmt'] or '').startswith(SEE_THROUGH):
        sys.exit(f'{o.title} has no see-through background. Remove its background first.')
for name in wanted:
    fresh(os.path.join(o.out, name + '.png'))
os.makedirs(o.out, exist_ok=True)

# Films without colour labels are bt709 from 720 lines up. ffmpeg would guess the older bt601.
matrix = source['colour'][1]
old = ':in_color_matrix=bt709' if o.at is not None and (matrix == 'bt709' or matrix == 'unknown' and H >= 720) else ''

for name, (w, h, mb, what) in wanted.items():
    # the largest piece of the picture with the right shape, around the focus point
    cw, ch = (W, max(1, round(W * h / w))) if W * h < H * w else (max(1, round(H * w / h)), H)
    cw, ch = min(cw, W), min(ch, H)
    x = round(min(max(o.focus[0] * W - cw / 2, 0), W - cw))
    y = round(min(max(o.focus[1] * H - ch / 2, 0), H - ch))
    full = cw >= w - 1 and ch >= h - 1
    tw, th = (w, h) if full else (cw, ch)
    draw = f'[0:v]scale={W}:{H}:flags=accurate_rnd+full_chroma_int{old},format=gbrp,crop={cw}:{ch}:{x}:{y},scale={tw}:{th}:flags=lanczos,setsar=1'
    inputs = (['-ss', o.at] if o.at is not None else []) + ['-i', o.picture]
    if o.title:
        top, bottom = (TALL if h / w > 1.7 else (SIDE, SIDE))
        room = th * (1 - top - bottom)
        s = min(tw * (1 - 2 * SIDE) / lettering['width'], room * 0.3 / lettering['height'], 1)
        lw, lh = max(1, round(lettering['width'] * s)), max(1, round(lettering['height'] * s))
        ly = round(th * top if o.title_at == 'top' else th * (1 - bottom) - lh)
        inputs += ['-i', o.title]
        draw += (f'[p];[1:v]format=rgba,scale={lw}:{lh}:flags=lanczos[t];'
                 f'[p][t]overlay={(tw - lw) // 2}:{ly}:format=gbrp')
    path = os.path.join(o.out, name + '.png')
    ffmpeg(*inputs, '-filter_complex', draw + ',format=rgb24[o]', '-map', '[o]', '-frames:v', 1, '-update', 1, path)
    size = os.path.getsize(path) / 1e6
    print(f'{path}: {tw} x {th}, {size:.1f} MB, {what}')
    lost = 1 - cw * ch / (W * H)
    if lost > 0.35:
        print(f'  look: {lost:.0%} of the picture was cut away. A picture made for this shape is better')
    if not full:
        print(f'  look: {w} x {h} is recommended, but the picture is too small and was not enlarged')
    if mb and size > mb:
        print(f'  look: larger than the limit of {mb} MB. Save a JPG copy for this platform')
