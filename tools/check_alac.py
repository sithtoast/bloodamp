#!/usr/bin/env python3
"""Checks ./bloodamp's ALAC against the sound that went in, to the last bit. It makes its own test files with ffmpeg and,
on a Mac, with Apple's afconvert too. Names of other ALAC files are compared with what ffmpeg makes of them."""
import array, math, os, random, shutil, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor

BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bloodamp")
# Where ffmpeg keeps the channels of 6.1 that Bloodamp has in another order: the one behind comes before those beside.
SIX_ONE = [0, 1, 2, 3, 6, 4, 5]
LAYOUTS = {1: "mono", 2: "stereo", 3: "3.0", 4: "4.0", 5: "5.0", 6: "5.1", 7: "6.1(back)", 8: "7.1(wide)"}

def sound(kind, frames, channels, bits, rate):
    top, low = (1 << (bits - 1)) - 1, -(1 << (bits - 1))
    out = array.array("i")
    for i in range(frames):
        t = i / rate
        for c in range(channels):
            if kind == "music": x = top * (.4 * math.sin(1382 * t) + .2 * math.sin(3480 * t + c) + .3 * math.exp(-((t * 3) % 1) * 25) * random.uniform(-1, 1))
            elif kind == "noise": x = random.randint(low, top)
            elif kind == "square": x = top if (i // (40 + 7 * c)) % 2 else low
            elif kind == "quiet": x = random.choice((0,) * 60 + (1, -1)) if i % 9000 > 5000 else 0
            else: x = 0
            out.append(int(x))
    return out

def run(*a): subprocess.run([str(x) for x in a], check=True, capture_output=True)

def samples(path):
    d = open(path, "rb").read()
    return array.array("f", d[d.index(b"data") + 8:])

def ours(path, tmp):
    run(BIN, "--wav", tmp + "/o.wav", path)
    return samples(tmp + "/o.wav")

def theirs(path, tmp, channels):
    run("ffmpeg", "-v", "error", "-y", "-i", path, "-map", "0:a:0", "-f", "f32le", tmp + "/t.raw")
    a = array.array("f", open(tmp + "/t.raw", "rb").read())
    if channels == 7: a = array.array("f", (a[i + k] for i in range(0, len(a), 7) for k in SIX_ONE))
    return a

def differ(name, a, b):
    """What's wrong with sound `a` that should be `b`, or nothing."""
    if len(b) > 0 and a == b: return None
    at = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), None)
    return f"wrong: {name}: {len(a)} samples for {len(b)}, first different at {at}"

def check_file(path):
    with tempfile.TemporaryDirectory() as tmp:
        n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", path], check=True, capture_output=True, text=True).stdout.split(",")[0])
        return [differ(path, ours(path, tmp), theirs(path, tmp, n))]

def check_made(plan):
    """Makes files of one kind of sound, and checks each."""
    kind, ch, bits, rate = plan
    found = []
    random.seed(repr(plan))
    with tempfile.TemporaryDirectory() as tmp:
        s = sound(kind, 20011, ch, bits, rate)
        open(tmp + "/s.raw", "wb").write(array.array("i", (x << (32 - bits) for x in s)).tobytes())
        if ch == 7: s = array.array("i", (s[i + k] for i in range(0, len(s), 7) for k in SIX_ONE))
        want = array.array("f", (x / (1 << (bits - 1)) for x in s))
        source = ["-f", "s32le", "-ar", rate, "-ac", ch, "-channel_layout", LAYOUTS[ch], "-i", tmp + "/s.raw"]
        for end in ("m4a", "mov", "mkv"):
            run("ffmpeg", "-v", "error", "-y", *source, "-c:a", "alac", "-sample_fmt", "s16p" if bits == 16 else "s32p", tmp + "/a." + end)
            got = ours(tmp + "/a." + end, tmp)
            # Matroska only knows when its last packet starts, to a thousandth of a second.
            found.append(differ(f"ffmpeg {end} {plan}", got[:len(want)] if end == "mkv" else got, want))
        if not shutil.which("afconvert") or ch > 2: return found
        run("ffmpeg", "-v", "error", "-y", *source, "-c:a", "pcm_s32le", tmp + "/s.wav")
        for flag, deep in ((1, 16), (2, 20), (3, 24), (4, 32)):
            if deep < bits: continue
            run("afconvert", "-f", "m4af", "-d", f"alac@{rate}/{flag}", tmp + "/s.wav", tmp + "/b.m4a")
            run("afconvert", "-f", "WAVE", "-d", "LEF32", tmp + "/b.m4a", tmp + "/b.wav")
            found.append(differ(f"Apple in {deep} bits {plan}", ours(tmp + "/b.m4a", tmp), samples(tmp + "/b.wav")))
    return found

if __name__ == "__main__":
    plans = [(k, 2, b, 44100) for k in ("music", "noise", "square", "quiet", "nothing") for b in (16, 24)]
    plans += [("music", c, b, 48000) for c in LAYOUTS for b in (16, 24)] + [("music", 2, 24, 192000), ("music", 1, 16, 8000), ("noise", 6, 24, 96000)]
    # Half of the processor is left for others.
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        found = [x for one in (pool.map(check_file, sys.argv[1:]) if len(sys.argv) > 1 else pool.map(check_made, plans)) for x in one]
    for x in found:
        if x: print(x)
    wrong = sum(x is not None for x in found)
    print(f"{len(found)} files, {wrong} wrong")
    sys.exit(wrong > 0)
