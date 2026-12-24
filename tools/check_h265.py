#!/usr/bin/env python3
"""Checks the H.265 decoder against the official test clips, picture by picture.
Name the folder that has them, as in https://fate-suite.ffmpeg.org/hevc-conformance/, the folder with the sums of
their pictures, from FFmpeg's tests/ref/fate (hevc-conformance-*), and, if only some are wanted, parts of names."""
import glob, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

# Decodes a bare stream, and says how long each picture is and its Adler-32 sum, in the order they're to be seen.
PROGRAM = """namespace bloodamp

@overflow(wrap)
priv fn sum(x: [u8]) -> u32 {
    let a: u32 = 0
    let b: u32 = 0
    let i: u64 = 0
    while i < x.len() {
        let end: u64 = std.num.min(i + 5000, x.len())
        for k in i..end { a += x[k].to_u32(); b += a }
        a %= 65521
        b %= 65521
        i = end
    }
    b << 16 | a
}

priv fn take(mut v: bloodamp.h265.Decoder, mut out: Vec<u8>, quiet: bool) needs { std.sys.Host, std.tasks.Tasks } {
    loop {
        out.clear()
        if !v.exactly(mut out) { break }
        if !quiet { std.sys.Stdio.write_out("${out.len()} ${sum(out)}\\n") ?? () }
    }
}

pub fn main() -> u8 {
    provide { std.sys.Host, std.tasks.PoolTasks } {
        let a: Vec<str> = std.os.args()
        if a.len() < 1 { std.sys.Stdio.eprintln("sums IN.bit [quiet]"); return 2 }
        let d: Vec<u8> = std.sys.Fs.read(a[0]) ?? []
        let v: bloodamp.h265.Decoder = bloodamp.h265.decoder()
        let out: Vec<u8> = []
        let from: u64 = 0
        let i: u64 = 0
        while i <= d.len() {
            let end: bool = i + 3 > d.len()
            if !end && (d[i] != 0 || d[i + 1] != 0 || d[i + 2] != 1) { i += 1; continue }
            if from > 0 { v.decode_part(d[from..if end { d.len() } else { i }], 0) }
            take(mut v, mut out, a.len() > 1)
            if end { break }
            i += 3
            from = i
        }
        v.end()
        take(mut v, mut out, a.len() > 1)
        0
    }
}
"""
# Kinds that Bloodamp doesn't do: colour in more dots than one for every four, and more than 12 bits for a dot.
OTHERS = ("422", "444", "RExt", "GENERAL_16b", "EXTPREC", "TSUNEQBD", "WPP_HIGH_TP", "PERSIST", "ADJUST_IPRED", "EXPLICIT_RDPCM", "IPCM_A_4", "IPCM_B_4", "CCP_", "Bitdepth_A_RExt", "Bitdepth_B_RExt")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
if len(sys.argv) < 3: sys.exit(__doc__)
files = sorted(f for e in ("*.bit", "*.bin") for f in glob.glob(os.path.join(sys.argv[1], e)))
files = [f for f in files if (any(x in f for x in sys.argv[3:]) if len(sys.argv) > 3 else not any(x in os.path.basename(f) for x in OTHERS))]

with tempfile.TemporaryDirectory(dir=os.environ.get("CHECK_TMP")) as tmp:
    # The decoder and a small program around it, as a project of its own.
    tool, src = os.path.join(tmp, "sums"), os.path.join(tmp, "src")
    os.mkdir(src)
    for part in ("vp8*", "h264*", "h265*", "dots"):
        for path in glob.glob(os.path.join(ROOT, "src", part + ".blood")): shutil.copy(path, src)
    with open(os.path.join(src, "main.blood"), "w") as f: f.write(PROGRAM)
    with open(os.path.join(tmp, "package.blood"), "w") as f: f.write('Package { name: "bloodamp", entry: "bloodamp.main", caps: [.Fs, .Net, .Process, .Env, .Stdio, .Tty, .Clock, .Random, .Scheduler] }\n')
    if os.environ.get("USE_TOOL"): shutil.copy(os.environ["USE_TOOL"], tool)
    else:
        built = subprocess.run([os.path.abspath(os.path.join(ROOT, "tools/env")), "blood", "build", "bloodamp.main", "-o", tool], cwd=tmp, capture_output=True, text=True)
        if not os.path.exists(tool): sys.exit(built.stdout + built.stderr)
        if os.environ.get("KEEP_TOOL"): shutil.copy(tool, os.environ["KEEP_TOOL"])

    def check(path):
        name = os.path.splitext(os.path.basename(path))[0]
        right = os.path.join(sys.argv[2], "hevc-conformance-" + name)
        if not os.path.exists(right): return None
        with open(right) as f: want = [l.split(",") for l in f if not l.startswith("#")]
        want = [(int(l[4]), int(l[5].split()[0], 16)) for l in want if len(l) > 5]
        try: run = subprocess.run([tool, path], capture_output=True, text=True, timeout=300)
        except subprocess.TimeoutExpired: return name, "hangs"
        got = [tuple(map(int, l.split())) for l in run.stdout.splitlines()]
        if run.returncode: return name, "stops after %d of %d: %s" % (len(got), len(want), run.stderr.strip()[-300:])
        # Films in three dimensions come with the view for the other eye before each picture, which isn't decoded.
        if name.startswith("MVHEVCS"): want = want[1::2]
        if got == want: return name, None
        bad = [i for i in range(min(len(got), len(want))) if got[i] != want[i]]
        return name, "%d pictures for %d, %d differ, first %s%s" % (len(got), len(want), len(bad), bad[:1], ", sizes differ" if bad and got[bad[0]][0] != want[bad[0]][0] else "")

    start = time.time()
    with ThreadPoolExecutor(int(os.environ.get("CHECK_JOBS", "6"))) as pool: found = [x for x in pool.map(check, files) if x]
    for name, wrong in found:
        if wrong: print(name + ": " + wrong)
    print("%d of %d clips are right, in %.0f seconds" % (sum(1 for x in found if not x[1]), len(found), time.time() - start))
    sys.exit(any(x[1] for x in found))
