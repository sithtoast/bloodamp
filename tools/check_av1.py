#!/usr/bin/env python3
"""Checks the AV1 decoder against the official test clips, picture by picture.
Name the folder that has them, as in https://storage.googleapis.com/aom-test-data/ (WebM, MKV or IVF), the folder
with the sums of their pictures (NAME.md5, each line with the width, height, bits and MD5 of one picture as libaom
makes it, in its own size; only its brightness if it has no colours), and, if only some are wanted, parts of names."""
import glob, hashlib, os, shutil, struct, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

# Decodes packets that each start with how long they are, and writes each picture after its size.
PROGRAM = """namespace bloodamp

priv fn take(mut v: bloodamp.av1.Decoder, mut out: Vec<u8>, quiet: bool) needs { std.sys.Host, std.tasks.Tasks } {
    // Only to see how long it takes, they're made as the player does.
    let p: bloodamp.vp8.Picture = bloodamp.vp8.Picture {}
    while quiet { if v.picture(mut p).is_none() { return } }
    loop {
        out.clear()
        let .Some((w, h, deep)) = v.exactly(mut out) else { break }
        std.sys.Stdio.write_out("$w $h $deep ${out.len()}\\n") ?? ()
        let _ = std.sys.Stdio.write_out_or_broken_pipe(out) ?? false
    }
}

pub fn main() -> u8 {
    provide { std.sys.Host, std.tasks.PoolTasks } {
        let a: Vec<str> = std.os.args()
        if a.len() < 1 { std.sys.Stdio.eprintln("pictures PACKETS [quiet]"); return 2 }
        let d: Vec<u8> = std.sys.Fs.read(a[0]) ?? []
        let v: bloodamp.av1.Decoder = bloodamp.av1.decoder(2, 2)
        let out: Vec<u8> = []
        let at: u64 = 0
        while at + 4 <= d.len() {
            let to: u64 = std.num.min(at + 4 + std.bytes.load_u32_le(d, at).to_u64(), d.len())
            v.decode(d[at + 4..to], 0)
            take(mut v, mut out, a.len() > 1)
            at = to
        }
        v.end()
        take(mut v, mut out, a.len() > 1)
        0
    }
}
"""

def number(d, i, size):
    b, n = d[i], 1
    while n <= 8 and not b & (0x80 >> (n - 1)): n += 1
    x = b & (0xff >> n) if size else b
    one = x == 0xff >> n
    for k in range(1, n): x = x << 8 | d[i + k]; one = one and d[i + k] == 255
    return (-1 if size and one else x), i + n

def packets(d):
    if d[:4] == b"DKIF":
        i = struct.unpack("<H", d[6:8])[0]
        while i + 12 <= len(d):
            n = struct.unpack("<I", d[i:i + 4])[0]
            yield d[i + 12:i + 12 + n]
            i += 12 + n
        return
    def walk(i, end):
        while i < end:
            try: what, i = number(d, i, False); size, i = number(d, i, True)
            except IndexError: return
            to = end if size < 0 else min(i + size, end)
            if what in (0x18538067, 0x1F43B675, 0xA0): yield from walk(i, to)
            elif what in (0xA3, 0xA1): yield d[number(d, i, True)[1] + 3:to]
            i = to
    yield from walk(0, len(d))

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
if len(sys.argv) < 3: sys.exit(__doc__)
files = sorted(f for e in ("*.webm", "*.mkv", "*.ivf") for f in glob.glob(os.path.join(sys.argv[1], e)))
files = [f for f in files if len(sys.argv) == 3 or any(x in f for x in sys.argv[3:])]

with tempfile.TemporaryDirectory(dir=os.environ.get("CHECK_TMP")) as tmp:
    # The decoder and a small program around it, as a project of its own.
    tool, src = os.path.join(tmp, "pictures"), os.path.join(tmp, "src")
    os.mkdir(src)
    for part in ("vp8*", "vp9*", "av1*", "h264*", "h265*", "dots"):
        for path in glob.glob(os.path.join(ROOT, "src", part + ".blood")): shutil.copy(path, src)
    with open(os.path.join(src, "main.blood"), "w") as f: f.write(PROGRAM)
    with open(os.path.join(tmp, "package.blood"), "w") as f: f.write('Package { name: "bloodamp", entry: "bloodamp.main", caps: [.Fs, .Net, .Process, .Env, .Stdio, .Tty, .Clock, .Random, .Scheduler] }\n')
    if os.environ.get("USE_TOOL"): shutil.copy(os.environ["USE_TOOL"], tool)
    else:
        built = subprocess.run([os.path.abspath(os.path.join(ROOT, "tools/env")), "blood", "build", "bloodamp.main", "-o", tool], cwd=tmp, capture_output=True, text=True)
        if not os.path.exists(tool): sys.exit(built.stdout + built.stderr)
        if os.environ.get("KEEP_TOOL"): shutil.copy(tool, os.environ["KEEP_TOOL"])

    def check(path):
        name = os.path.basename(path)
        right = os.path.join(sys.argv[2], name + ".md5")
        if not os.path.exists(right): return None
        with open(right) as f: want = [tuple(l.split()) for l in f]
        bare = os.path.join(tmp, name + ".packets")
        with open(path, "rb") as f, open(bare, "wb") as o:
            for p in packets(f.read()): o.write(struct.pack("<I", len(p)) + p)
        run = subprocess.Popen([tool, bare], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        got, start = [], time.time()
        while time.time() - start < 300:
            head = run.stdout.readline().split()
            if len(head) < 4: break
            got.append((*(x.decode() for x in head[:3]), hashlib.md5(run.stdout.read(int(head[3]))).hexdigest()))
        else: run.kill()
        wrong = run.stderr.read().decode()
        if run.wait(): return name, "stops after %d of %d: %s" % (len(got), len(want), wrong.strip()[-300:])
        os.unlink(bare)
        if got == want: return name, None
        bad = [i for i in range(min(len(got), len(want))) if got[i] != want[i]]
        return name, "%d pictures for %d, %d differ, first %s%s" % (len(got), len(want), len(bad), bad[:1], ", sizes differ" if bad and got[bad[0]][:3] != want[bad[0]][:3] else "")

    start = time.time()
    with ThreadPoolExecutor(int(os.environ.get("CHECK_JOBS", "6"))) as pool: found = [x for x in pool.map(check, files) if x]
    for name, wrong in found:
        if wrong: print(name + ": " + wrong)
    print("%d of %d clips are right, in %.0f seconds" % (sum(1 for x in found if not x[1]), len(found), time.time() - start))
    sys.exit(any(x[1] for x in found))
