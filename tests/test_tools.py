"""Tests of the film tools with small made-up films. Run: python3 -m unittest discover tests"""
import csv
import json
import os
import re
import shutil
import subprocess as sp
import sys
import tempfile
import unittest

SCRIPTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'skills', 'film-rules', 'scripts')
sys.path.insert(0, SCRIPTS)
from filmlib import MAP_COLUMNS, packets, probe, video  # noqa: E402


def ff(*a):
    sp.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *map(str, a)], check=True)


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def tool(name, *a, ok=True):
    r = sp.run([sys.executable, os.path.join(SCRIPTS, name), *map(str, a)], capture_output=True, text=True)
    if ok and r.returncode:
        raise AssertionError(f'{name} failed:\n{r.stdout}{r.stderr}')
    return r


def pictures(path):
    r = sp.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-map', '0:v', '-fps_mode', 'passthrough', '-f', 'framemd5', '-'],
               capture_output=True, text=True, check=True)
    return [x.split(',')[-1].strip() for x in r.stdout.splitlines() if x and not x.startswith('#')]


def likeness(a, a0, b, b0, n):
    """Lowest PSNR over n frames of a from a0, compared with b from b0."""
    r = sp.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', a, '-i', b, '-filter_complex',
                f'[0:v]trim=start_frame={a0}:end_frame={a0 + n},setpts=N/TB/25,format=yuv420p[x];'
                f'[1:v]trim=start_frame={b0}:end_frame={b0 + n},scale=320:180,setpts=N/TB/25,format=yuv420p[y];'
                '[x][y]psnr=stats_file=-', '-f', 'null', '-'], capture_output=True, text=True, check=True)
    s = [float(x) for x in re.findall(r'psnr_avg:(\S+)', r.stdout)]
    assert len(s) == n, (len(s), n)
    return min(s)


def clip(path, source, frames, fps, tone=None, extra=()):
    snd = ['-f', 'lavfi', '-i', f'sine=f={tone}:r=48000'] if tone else []
    ff('-f', 'lavfi', '-i', f'{source}=s=320x180:r={fps}', *snd, '-frames:v', frames, '-shortest', '-pix_fmt', 'yuv420p', '-crf', 12, *extra, path)


def level(path, start, freq):
    r = sp.run(['ffmpeg', '-nostdin', '-i', path, '-af', f'atrim={start}:{start + 0.3},bandpass=f={freq}:w=30,volumedetect',
                '-vn', '-f', 'null', '-'], capture_output=True, text=True)
    return float(re.search(r'max_volume: (\S+) dB', r.stderr).group(1))


class Tools(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="film's test ")
        self.addCleanup(shutil.rmtree, self.d)

    def film(self, fps='24'):
        """Two acts, 100 and 130 frames, two pieces of music."""
        f = os.path.join(self.d, 'film')
        tool('new_film.py', f, 'The Paper Boat', '--fps', fps, '--size', '320x180')
        clip(f + '/scenes/a1.mp4', 'testsrc2', 100, fps, 400)
        clip(f + '/scenes/a2.mp4', 'testsrc', 130, fps)
        ff('-f', 'lavfi', '-i', 'sine=f=1000:d=3', f + '/music/one.mp3')
        ff('-f', 'lavfi', '-i', 'sine=f=3000:d=30', f + '/music/two.mp3')
        film = json.loads(read(f + '/film.json'))
        film['acts'] = [{'n': '1', 'name': 'Harbour', 'file': 'scenes/a1.mp4'}, {'n': '2', 'name': 'Storm', 'file': 'scenes/a2.mp4'}]
        film['music'] = [{'file': 'music/one.mp3', 'act': '1', 'at': 0, 'length': 2, 'fade_out': 0.5},
                         {'file': 'music/two.mp3', 'act': '2', 'at': 1}]
        write(f + '/film.json', json.dumps(film))
        self.map(f, [(1, '1.1', 0, 60, 'scenes/a1.mp4'), (1, '1.2', 60, 40, 'scenes/a1.mp4'), (2, '2.1', 100, 130, 'scenes/a2.mp4')])
        return f

    def map(self, f, rows):
        with open(f + '/film-map.csv', 'w', newline='') as h:
            w = csv.DictWriter(h, MAP_COLUMNS)
            w.writeheader()
            for a, s, b, n, c in rows:
                w.writerow({'act': a, 'shot': s, 'start_frame': b, 'frames': n, 'what_happens': 'x | y', 'clip': c})

    def test_whole_path(self):
        f = self.film()
        out = f + '/final/v1.mp4'
        tool('join_film.py', f, out)
        self.assertEqual(len(packets(out)), 230)
        self.assertGreater(likeness(out, 0, f + '/scenes/a1.mp4', 0, 100), 30)
        self.assertGreater(likeness(out, 100, f + '/scenes/a2.mp4', 0, 130), 30)
        for x in ('-music.flac', '-natural-sounds.flac'):
            d = float(probe(f + '/final/v1' + x)['format']['duration'])
            self.assertAlmostEqual(d, 230 / 24, places=3)
        # music where it belongs: piece one at the start, silence, piece two 1 s into act 2 (5.17 s)
        self.assertGreater(level(out, 0.5, 1000), -30)
        self.assertLess(level(out, 4.3, 3000), -45)
        self.assertGreater(level(out, 5.4, 3000), -30)
        self.assertGreater(level(out, 3.0, 400), -30)
        self.assertLess(level(out, 5.0, 400), -45)
        # the map
        tool('make_map.py', f, '--film', out)
        self.assertIn('x \\| y', read(f + '/FILM-MAP.md'))
        self.map(f, [(1, '1.1', 0, 60, 'scenes/a1.mp4'), (2, '2.1', 101, 130, 'scenes/gone.mp4')])
        r = tool('make_map.py', f, '--film', out, ok=False)
        self.assertEqual(r.returncode, 1)
        for text in ('starts at 101', 'gone.mp4 is missing', '230 frames'):
            self.assertIn(text, r.stdout)
        # one changed act: only that one is prepared again
        clip(f + '/scenes/a2.mp4', 'testsrc2', 130, 24)
        r = tool('join_film.py', f, f + '/final/v2.mp4')
        self.assertIn('act 1: unchanged', r.stdout)
        self.assertIn('act 2: prepared', r.stdout)
        r = tool('check_change.py', '--look', f + '/final/v2.mp4', out)
        self.assertIn('frames 100 to 229', r.stdout)
        # cuts
        tool('cut_sheet.py', out, f + '/cuts', '--cuts', 60, 100, 229)
        self.assertEqual(len(os.listdir(f + '/cuts')), 3)
        # refuses to replace
        self.assertNotEqual(tool('join_film.py', f, out, ok=False).returncode, 0)

    def patch_at(self, fps):
        f = self.film(fps)
        out = f + '/final/v1.mp4'
        tool('join_film.py', f, out)
        old = pictures(out)
        clip(self.d + '/new.mp4', 'smptebars', 80, fps)
        for i, (s, n) in enumerate([(0, 10), (0, 230), (60, 40), (47, 2), (48, 48), (97, 1), (100, 20), (149, 5), (200, 30), (229, 1)]):
            if n > 80:
                self.assertIn('has only', tool('patch_film.py', out, self.d + '/new.mp4', s, n, self.d + '/no.mp4', ok=False).stderr)
                continue
            with self.subTest(fps=fps, start=s, frames=n):
                p = f'{self.d}/p{i}.mp4'
                r = tool('patch_film.py', out, self.d + '/new.mp4', s, n, p)
                a, b = map(int, re.search(r'Encoded again: frames (\d+) to (\d+)', r.stdout).groups())
                new = pictures(p)
                self.assertEqual(len(new), 230)
                self.assertEqual(new[:a], old[:a])
                self.assertEqual(new[b + 1:], old[b + 1:])
                self.assertGreater(likeness(p, s, self.d + '/new.mp4', 0, n), 30)
                if s > a:
                    self.assertGreater(likeness(p, a, out, a, s - a), 33)
                if b + 1 > s + n:
                    self.assertGreater(likeness(p, s + n, out, s + n, b + 1 - s - n), 33)
                c = tool('check_change.py', p, out).stdout
                self.assertNotIn('sound changed', c)
                for x, y in re.findall(r'picture changed: frames (\d+) to (\d+)', c):
                    self.assertTrue(a <= int(x) and int(y) <= b, c)
                os.remove(p)

    def test_patch_24(self):
        self.patch_at('24')

    def test_patch_25(self):
        self.patch_at('25')

    def test_patch_29_97(self):
        self.patch_at('30000/1001')

    def test_patch_23_976(self):
        self.patch_at('24000/1001')

    def test_colours(self):
        """Clips with other colour labels than the film: every frame stays whole."""
        to709 = 'out_color_matrix=bt709:out_range=tv,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709'
        f = self.film()
        clip(f + '/scenes/a1.mp4', 'testsrc2', 100, 24, 400, ['-vf', 'scale=' + to709])
        clip(f + '/scenes/a2.mp4', 'smptebars', 130, 24)  # labelled as bt470bg
        out = f + '/final/v1.mp4'
        tool('join_film.py', f, out)
        self.assertEqual(video(out)['colour'], ['tv', 'bt709', 'bt709', 'bt709'])
        self.assertEqual(len(pictures(out)), 230)
        self.assertGreater(likeness(out, 0, f + '/scenes/a1.mp4', 0, 100), 30)
        # the second act is converted to the film's colours, so compare it with a converted copy
        same = self.d + '/same.mp4'
        clip(same, 'smptebars', 130, 24, None, ['-vf', 'scale=in_color_matrix=bt470bg:' + to709])
        self.assertGreater(likeness(out, 100, same, 0, 130), 30)
        clip(self.d + '/new.mp4', 'smptebars', 80, 24)
        tool('patch_film.py', out, self.d + '/new.mp4', 48, 48, self.d + '/p.mp4')
        self.assertGreater(likeness(self.d + '/p.mp4', 48, same, 0, 48), 30)
        self.assertGreater(likeness(self.d + '/p.mp4', 96, out, 96, 134), 33)

    def test_patch_refuses(self):
        f = self.film()
        out = f + '/final/v1.mp4'
        tool('join_film.py', f, out)
        clip(self.d + '/new.mp4', 'smptebars', 30, 24)
        self.assertIn('230 frames', tool('patch_film.py', out, self.d + '/new.mp4', 220, 20, self.d + '/x.mp4', ok=False).stderr)
        self.assertIn('exists already', tool('patch_film.py', out, self.d + '/new.mp4', 1, 2, out, ok=False).stderr)
        self.assertFalse(os.path.exists(self.d + '/x.mp4'))

    def test_remix(self):
        f = self.film()
        out = f + '/final/v1.mp4'
        tool('join_film.py', f, out)
        ff('-f', 'lavfi', '-i', 'sine=f=5000:r=48000', '-t', 230 / 24, self.d + '/m.flac')
        tool('remix_sound.py', out, self.d + '/m.flac', f + '/final/v1-natural-sounds.flac', self.d + '/r.mp4')
        self.assertEqual(pictures(self.d + '/r.mp4'), pictures(out))
        c = tool('check_change.py', self.d + '/r.mp4', out).stdout
        self.assertIn('sound changed', c)
        self.assertNotIn('picture changed', c)
        r = tool('remix_sound.py', out, f + '/music/one.mp3', self.d + '/m.flac', self.d + '/q.mp4', ok=False)
        self.assertIn('same length', r.stderr)

    def test_social_pack(self):
        d = self.d
        # left half red, right half blue, and a green title with a see-through edge
        ff('-f', 'lavfi', '-i', 'color=red:s=1920x2160,format=rgb24', '-f', 'lavfi', '-i', 'color=blue:s=1920x2160,format=rgb24',
           '-filter_complex', 'hstack', '-frames:v', 1, d + '/wide.png')
        ff('-f', 'lavfi', '-i', 'color=lime:s=400x100,format=rgba,pad=600:100:100:0:color=black@0', '-frames:v', 1, d + '/title.png')

        def pixel(path, x, y):
            return tuple(sp.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-vf', f'format=rgb24,crop=1:1:{x}:{y}',
                                 '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout)

        r = tool('social_pack.py', d + '/wide.png', d + '/s', '--for', 'youtube', 'linkedin', 'instagram-story',
                 '--size', 'banner=2560x1440', '--focus', 1, 0.5, '--title', d + '/title.png').stdout
        for name, size in (('youtube', (3840, 2160)), ('linkedin', (1200, 627)), ('instagram-story', (1080, 1920)), ('banner', (2560, 1440))):
            v = video(f'{d}/s/{name}.png')
            self.assertEqual((v['width'], v['height'], v['codec']), (*size, 'png'))
        self.assertEqual(r.count('was cut away'), 1)
        self.assertEqual(pixel(d + '/s/youtube.png', 5, 5), (255, 0, 0))
        self.assertEqual(pixel(d + '/s/instagram-story.png', 5, 5), (0, 0, 255))      # the focus is on the right
        self.assertEqual(pixel(d + '/s/instagram-story.png', 540, 1500), (0, 255, 0))  # the title is above the buttons
        self.assertEqual(pixel(d + '/s/instagram-story.png', 540, 1560), (0, 0, 255))
        self.assertEqual(pixel(d + '/s/instagram-story.png', 250, 1500), (0, 0, 255))  # its edge is see-through
        self.assertIn('exists already', tool('social_pack.py', d + '/wide.png', d + '/s', '--for', 'x', 'youtube', ok=False).stderr)
        self.assertFalse(os.path.exists(d + '/s/x.png'))
        self.assertIn('see-through', tool('social_pack.py', d + '/wide.png', d + '/s', '--for', 'x', '--title', d + '/wide.png', ok=False).stderr)
        # a frame of a film: right moment, right colours, never enlarged
        ff('-f', 'lavfi', '-i', 'color=black:s=1280x720:r=24:d=1', '-f', 'lavfi', '-i', 'color=0xC83214:s=1280x720:r=24:d=1',
           '-filter_complex', 'concat,scale=out_color_matrix=bt709,format=yuv420p', d + '/film.mp4')
        self.assertIn('--at', tool('social_pack.py', d + '/film.mp4', d + '/f', '--for', 'x', ok=False).stderr)
        self.assertIn('inside', tool('social_pack.py', d + '/film.mp4', d + '/f', '--for', 'x', '--at', 9, ok=False).stderr)
        r = tool('social_pack.py', d + '/film.mp4', d + '/f', '--for', 'x', '--at', 1.5).stdout
        self.assertIn('not enlarged', r)
        self.assertEqual(video(d + '/f/x.png')['width'], 1280)
        for got, meant in zip(pixel(d + '/f/x.png', 640, 360), (0xC8, 0x32, 0x14)):
            self.assertAlmostEqual(got, meant, delta=4)

    def test_social_pack_page_matches_tool(self):
        page = read(os.path.join(SCRIPTS, '..', '..', 'finish-film', 'references', 'social-pack.md'))
        listed = re.findall(r'^([a-z-]+) +(\d+ x \d+) ', tool('social_pack.py', '--list').stdout, re.M)
        self.assertEqual(re.findall(r'^\| `([a-z-]+)` \|.*\| (\d+ x \d+) \|$', page, re.M), listed)
        self.assertGreater(len(listed), 10)

    def test_new_film_has_vibe_card(self):
        f = os.path.join(self.d, 'vibe')
        tool('new_film.py', f, 'The Paper Boat')
        with open(os.path.join(f, 'AGENTS.md'), encoding='utf-8') as page:
            self.assertIn('## Movie vibe', page.read())

    def test_new_film_keeps_files(self):
        f = self.film()
        write(f + '/AGENTS.md', 'mine')
        tool('new_film.py', f, 'Other')
        self.assertEqual(read(f + '/AGENTS.md'), 'mine')
        # the copied tools work on their own
        r = sp.run([sys.executable, f + '/tools/make_map.py', f], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == '__main__':
    unittest.main()
