#!/usr/bin/env python3
"""Find frozen stretches in a film: the measured cause of "it looks like a slide deck".

Usage: stillness.py film.mp4 [--max-freeze 6] [--floor 0.05]
       stillness.py --selftest

Compares each frame with the one before it, in greyscale at 480 px wide, and prints the
mean difference (0 to 255 scale) as:
  longest freeze     how many times in a row a picture repeats (changes under --floor), and when
  frozen share       share of frame changes under --floor
  nearly still       share under 0.25 (reported, not a pass or fail)
Exit 0 when the longest freeze is at most --max-freeze frames, 1 when it is longer,
2 when the film could not be read. Drifting grain, light or a moving background passes this
check without making a film alive: read it together with a look at the frames.
"""
import argparse, math, os, subprocess, sys, tempfile

FF = ['ffmpeg', '-v', 'error', '-nostdin', '-protocol_whitelist', 'file,pipe']


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-protocol_whitelist', 'file,pipe', '-select_streams', 'v:0',
                          '-show_entries', 'stream=width,height,avg_frame_rate,duration', '-of', 'default=nw=1', path],
                         capture_output=True, text=True, check=True).stdout
    v = dict(l.split('=', 1) for l in out.split())
    a, b = v['avg_frame_rate'].split('/')
    return int(v['width']), int(v['height']), float(a) / float(b), float(v['duration']) if v.get('duration', 'N/A') != 'N/A' else None


def differences(path, w, h):
    """Mean absolute difference between each frame and the one before it."""
    H = max(2, round(480 * h / w))
    size = 480 * H
    out = []
    with tempfile.TemporaryFile() as log:
        with subprocess.Popen(FF + ['-xerror', '-err_detect', 'explode', '-i', path, '-map', '0:v:0', '-vf',
                                    f'scale=480:{H}:flags=area,format=gray,tblend=all_mode=difference',
                                    '-fps_mode', 'passthrough', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'],
                              stdout=subprocess.PIPE, stderr=log) as p:
            while len(frame := p.stdout.read(size)) == size:
                out.append(sum(frame) / size)
        log.seek(0)
        said = log.read().decode(errors='replace').strip()
    # a cut-off file can end early with exit code 0: ffmpeg then only says so on stderr
    if p.returncode or frame or said:
        raise ValueError('ffmpeg could not decode the whole film' + (': ' + said.splitlines()[0] if said else ''))
    return out


def longest(diffs, floor):
    best = start = run = 0
    for i, d in enumerate(diffs):
        run = run + 1 if d < floor else 0
        if run > best:
            best, start = run, i - run + 1
    return best, start


def check(path, floor, limit):
    w, h, fps, length = probe(path)
    d = differences(path, w, h)
    if not d:
        raise ValueError('fewer than two frames')
    # a file cut exactly between two frames gives no error at all, only a short film
    if length and (len(d) + 1.5) / fps < length - 1 / fps:
        raise ValueError(f'only {(len(d) + 1) / fps:.2f} s of {length:.2f} s could be read')
    n, at = longest(d, floor)
    ok = n <= limit
    print(f'{len(d) + 1} frames at {fps:g} fps')
    print(f'longest freeze: {n} frames' + (f', from {at / fps:.2f} s' if n else ''))
    print(f'frozen share (under {floor:g}): {sum(x < floor for x in d) / len(d):.1%}')
    print(f'nearly still (under 0.25): {sum(x < .25 for x in d) / len(d):.1%}')
    print(('PASS' if ok else 'FAIL') + f'  stillness: longest freeze {n}, limit {limit}')
    return ok


def selftest():
    """A moving clip must pass; the same clip with a planted 20-frame freeze must fail,
    and copies cut short must be refused."""
    with tempfile.TemporaryDirectory() as t:
        res = []
        for name, vf in (('moving', 'null'), ('frozen', 'tpad=stop_mode=clone:stop=20')):
            f = os.path.join(t, name + '.mp4')
            subprocess.run(FF + ['-f', 'lavfi', '-i', 'testsrc2=size=640x360:rate=30:duration=2', '-vf', vf,
                                 '-pix_fmt', 'yuv420p', '-y', f], check=True)
            print(f'[{name}]')
            res.append(check(f, .05, 6))
        cut = os.path.join(t, 'cut.mp4')
        subprocess.run(FF + ['-i', f, '-c', 'copy', '-movflags', '+faststart', '-y', cut], check=True)
        packets = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'packet=pos,size', '-of', 'csv=p=0', cut],
                                 capture_output=True, text=True, check=True).stdout.split()
        ends = sorted(sum(map(int, x.strip(',').split(','))) for x in packets)
        with open(cut, 'rb') as c:
            whole = c.read()
        for name, end in (('cut inside a frame', ends[30] - 9), ('cut between frames', ends[30])):
            with open(cut, 'wb') as c:
                c.write(whole[:end])
            try:
                check(cut, .05, 6)
                res.append('accepted')
            except (ValueError, subprocess.CalledProcessError) as e:
                print(f'[{name}] refused: {e}')
                res.append('refused')
        ok = res == [True, False, 'refused', 'refused']
        print('SELFTEST ' + ('PASS' if ok else 'FAIL'))
        return ok


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('film', nargs='?')
    a.add_argument('--max-freeze', type=int, default=6)
    a.add_argument('--floor', type=float, default=.05)
    a.add_argument('--selftest', action='store_true')
    o = a.parse_args()
    if not o.selftest and not o.film:
        a.error('name a film, or use --selftest')
    if not (math.isfinite(o.floor) and o.floor > 0) or o.max_freeze < 0:
        a.error('--floor must be above 0 and --max-freeze 0 or more')
    try:
        sys.exit(0 if (selftest() if o.selftest else check(os.path.abspath(o.film), o.floor, o.max_freeze)) else 1)
    except (OSError, ValueError, KeyError, ZeroDivisionError, subprocess.CalledProcessError) as e:
        print(f'ERROR  {e}', file=sys.stderr)
        sys.exit(2)
