#!/usr/bin/env python3
"""Checks ./bloodamp's AAC against the official test sounds. Name the folder that has them: .mp4 files in mp4/, and in
wav/ what they should sound like, from the folders compressedMp4 and referencesWav of
https://standards.iso.org/ittf/PubliclyAvailableStandards/ISO_IEC_14496-26_2010_Bitstreams/ and, if only some are
wanted, parts of their names. Sound that has noise put in on purpose can only be as loud as it should be."""
import array, glob, math, os, re, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor

BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bloodamp")
# Where the channels of files that have one for each channel belong: in front, beside, behind and low.
PLACES = {"f": 0, "s": 3, "b": 2, "l": 1}

# These have noise put in.
NOISY = ("al18", "al19")
# And these have 48 channels, where Bloodamp stops at 8.
OTHERS = ("al08_",)

def read(path):
    """Channels of a WAV file as numbers up to 1."""
    d = open(path, "rb").read()
    at, form, data = 12, None, b""
    while at + 8 <= len(d):
        n = int.from_bytes(d[at + 4:at + 8], "little")
        if d[at:at + 4] == b"fmt ": form = d[at + 8:at + 8 + n]
        if d[at:at + 4] == b"data": data = d[at + 8:at + 8 + n]
        at += 8 + n + (n & 1)
    kind, count, bits = (int.from_bytes(form[i:i + 2], "little") for i in (0, 2, 14))
    if kind == 3 or kind == 0xfffe and form[24] == 3: a, top = array.array("f", data[:len(data) // 4 * 4]), 1.0
    elif bits == 16: a, top = array.array("h", data[:len(data) // 2 * 2]), 32768.0
    elif bits == 24:
        n = len(data) // 3
        b = bytearray(n * 4)
        for k in range(3): b[k + 1::4] = data[k:n * 3:3]
        a, top = array.array("i", bytes(b)), 2147483648.0
    else: raise ValueError(f"{path}: {bits} bits")
    return [[x / top for x in a[c::count]] for c in range(count)]

def check(path):
    name = os.path.basename(path)[:-4]
    with tempfile.TemporaryDirectory(dir=os.environ.get("CHECK_TMP")) as tmp:
        out = os.path.join(tmp, "a.wav")
        run = subprocess.run([BIN, "--wav", out, path], capture_output=True, text=True)
        if run.returncode or not os.path.exists(out): return name, "failed: " + (run.stderr + run.stdout).strip(), None
        ours = read(out)
    folder = os.path.join(os.path.dirname(path), "..", "wav")
    refs = [os.path.join(folder, name + ".wav")]
    if not os.path.exists(refs[0]):
        refs = [p for p in glob.glob(os.path.join(folder, name + "_*.wav"))]
        refs.sort(key=lambda p: (PLACES[p[-7]], p))
        # The middle comes first in AAC, and third for players.
        if len(refs) >= 3 and all(p[-7] == "f" for p in refs[:3]): refs[:3] = [refs[1], refs[2], refs[0]]
    if not refs: return name, "no reference", None
    want = [c for p in refs for c in read(p)]
    if len(want) != len(ours): return name, f"{len(ours)} channels for {len(want)}", None
    # Some references leave out the first packets, which only start things up.
    def apart(skip): return sum((x - y) ** 2 for a, b in zip(ours, want) for x, y in zip(a[skip:skip + 60000:3], b[::3]))
    skip = min((0, 1024, 2048), key=apart)
    # And they stop at the loudest that a file can say.
    ours = [[max(-1.0, min(1.0, x)) for x in c[skip:]] for c in ours]
    worst, total, count, loud = 0.0, 0.0, 0, 0.0
    short = min(len(want[0]), len(ours[0]))
    for a, b in zip(ours, want):
        d = [x - y for x, y in zip(a, b)]
        worst = max(worst, max(d), -min(d))
        total += sum(x * x for x in d)
        loud += sum(x * x for x in b)
        count += len(d)
    rms = math.sqrt(total / max(count, 1))
    # What the standard asks for: within a 16-bit step at most, and far less on average.
    good = rms < 2 ** -15 / math.sqrt(12) and worst < 2 ** -14
    if name[:4] in NOISY:
        # As loud over any few seconds, though not the same.
        size, far = 1 << 17, 0.0
        for a, b in zip(ours, want):
            for i in range(0, short - size, size):
                x, y = (sum(v * v for v in c[i:i + size]) for c in (a, b))
                if y > 1e-6: far = max(far, abs(10 * math.log10(max(x, 1e-12) / y)))
        return name, f"{len(ours)} ch {short} frames of noise, off by {far:.2f} dB at most", far < 0.5
    return name, f"{len(ours)} ch {short} frames ({skip} left out, {len(ours[0]) - len(want[0]):+d}), off by {worst * 32768:.4f} at most, {rms * 32768:.5f} rms, of {math.sqrt(loud / max(count, 1)) * 32768:.0f}", good

if __name__ == "__main__":
    files = sorted(glob.glob(os.path.join(sys.argv[1], "mp4", "*.mp4"))) if len(sys.argv) > 1 else []
    if not files: sys.exit(__doc__)
    files = [f for f in files if not os.path.basename(f).startswith(OTHERS) and (len(sys.argv) == 2 or any(x in f for x in sys.argv[2:]))]
    with ProcessPoolExecutor(8) as pool: found = list(pool.map(check, files))
    for name, what, good in found:
        if not good or len(sys.argv) > 2: print(name, "right" if good else "WRONG", what)
    print(f"{len(files)} files, {sum(bool(g) for _, _, g in found)} right")
    sys.exit(not all(g for _, _, g in found))
