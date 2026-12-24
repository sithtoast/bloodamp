#!/usr/bin/env python3
"""Checks the H.264 decoder against the official test clips, picture by picture.
Name the folder that has them as they come, in .zip files, from the folders AVCv1 and FRExt of
https://www.itu.int/wftp3/av-arch/jvt-site/draft_conformance/ and, if only some are wanted, parts of their names."""
import glob, os, shutil, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor

# Decodes a bare stream, and writes every picture in the order they're to be seen.
PROGRAM = """namespace bloodamp

priv fn take(mut v: bloodamp.h264.Decoder, mut p: bloodamp.vp8.Picture, mut out: Vec<u8>) {
    while v.picture(mut p) is .Some(_) { out.push_bytes(p.y); out.push_bytes(p.u); out.push_bytes(p.v) }
}

pub fn main() -> u8 {
    provide { std.sys.Host } {
        let a: Vec<str> = std.os.args()
        if a.len() != 2 { std.sys.Stdio.eprintln("frames IN.264 OUT.yuv"); return 2 }
        let d: Vec<u8> = std.sys.Fs.read(a[0]) ?? []
        let v: bloodamp.h264.Decoder = bloodamp.h264.decoder()
        let p: bloodamp.vp8.Picture = bloodamp.vp8.Picture {}
        let out: Vec<u8> = []
        let from: u64 = 0
        let i: u64 = 0
        while i <= d.len() {
            let end: bool = i + 3 > d.len()
            if !end && (d[i] != 0 || d[i + 1] != 0 || d[i + 2] != 1) { i += 1; continue }
            if from > 0 { v.decode_part(d[from..if end { d.len() } else { i }], 0) }
            take(mut v, mut p, mut out)
            if end { break }
            i += 3
            from = i
        }
        v.end()
        take(mut v, mut p, mut out)
        std.sys.Stdio.eprintln("${p.w} ${p.h}")
        try { std.sys.Fs.write(a[1], out)?; 0 } catch { _ => 1 }
    }
}
"""
# Kinds that Bloodamp doesn't do: several groups of slices, more than 8 bits for a dot, colour in more dots, a
# second picture that says how transparent the first is, and slices in parts or that switch between streams.
OTHERS = ("FM1_", "FM2_", "FREH10-", "Hi422", "Hi10", "FREXT1_TANDBERG", "FREXT2_TANDBERG", "FREXT3_TANDBERG", "alphaconformance", "CI1_FT", "sp1_", "sp2_")
STREAMS, PICTURES = (".264", ".h264", ".jsv", ".avc", ".26l", ".jvt"), (".yuv", ".qcif")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
files = sorted(glob.glob(os.path.join(sys.argv[1], "*.zip"))) if len(sys.argv) > 1 else []
if not files: sys.exit(__doc__)
files = [f for f in files if not os.path.basename(f).lower().startswith(tuple(x.lower() for x in OTHERS)) and (len(sys.argv) == 2 or any(x in f for x in sys.argv[2:]))]

with tempfile.TemporaryDirectory(dir=os.environ.get("CHECK_TMP")) as tmp:
    # The decoder and a small program around it, as a project of its own.
    tool, src = os.path.join(tmp, "frames"), os.path.join(tmp, "src")
    os.mkdir(src)
    for path in glob.glob(os.path.join(ROOT, "src/vp8*.blood")) + glob.glob(os.path.join(ROOT, "src/h264*.blood")) + [os.path.join(ROOT, "src/dots.blood")]: shutil.copy(path, src)
    with open(os.path.join(src, "main.blood"), "w") as f: f.write(PROGRAM)
    with open(os.path.join(tmp, "package.blood"), "w") as f: f.write('Package { name: "bloodamp", entry: "bloodamp.main", caps: [.Fs, .Env, .Stdio] }\n')
    built = subprocess.run([os.path.abspath(os.path.join(ROOT, "tools/env")), "blood", "build", "bloodamp.main", "-o", tool], cwd=tmp, capture_output=True, text=True)
    if not os.path.exists(tool): sys.exit(built.stdout + built.stderr)
    if os.environ.get("KEEP_TOOL"): shutil.copy(tool, os.environ["KEEP_TOOL"])

    def check(path):
        name = os.path.join(tmp, os.path.basename(path))
        z = zipfile.ZipFile(path)
        stream = [n for n in z.namelist() if n.lower().endswith(STREAMS)][0]
        with open(name + ".in", "wb") as f: f.write(z.read(stream))
        try: run = subprocess.run([tool, name + ".in", name + ".out"], capture_output=True, text=True, timeout=300)
        except subprocess.TimeoutExpired: return 1, 1, "hangs"
        if run.returncode: return 1, 1, "stops: " + run.stderr.strip()[-200:]
        w, h = map(int, run.stderr.split()[-2:])
        data = open(name + ".out", "rb").read()
        os.unlink(name + ".in"); os.unlink(name + ".out")
        size, best = w * h + 2 * ((w + 1) // 2) * ((h + 1) // 2), None
        # Some come twice, with and without pictures that are shown again.
        for n in z.namelist():
            if not n.lower().endswith(PICTURES): continue
            right = z.read(n)
            if not size: return len(right) // 100, 1, "nothing comes out"
            count = len(right) // size
            bad = [i for i in range(count) if data[i * size:(i + 1) * size] != right[i * size:(i + 1) * size]]
            extra = abs(len(data) - len(right)) // size + (len(right) % size != 0)
            result = count, len(bad) + extra, f"{w}x{h}, {len(data) // size} pictures for {count}, first wrong {bad[:1]}"
            if best is None or result[1] < best[1]: best = result
        return best

    with ThreadPoolExecutor(8) as pool: results = list(pool.map(check, files))
for path, (count, wrong, why) in zip(files, results):
    if wrong: print(f"{os.path.basename(path):32} {wrong:4} of {count:4} wrong: {why}")
print(len(files), "files,", sum(r[0] for r in results), "pictures,", sum(r[1] for r in results), "wrong,", sum(not r[1] for r in results), "files right")
sys.exit(any(r[1] for r in results))
