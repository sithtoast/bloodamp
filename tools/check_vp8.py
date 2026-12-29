#!/usr/bin/env python3
"""Checks the VP8 decoder against the official test files, picture by picture.
Name the folder that has them, a copy of https://github.com/webmproject/vp8-test-vectors"""
import alone, glob, hashlib, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

# Decodes a file in the bare IVF wrapping the test files have, and writes every picture that's to be seen.
PROGRAM = """namespace bloodamp

pub fn main() -> u8 {
    provide { std.sys.Host } {
        let a: Vec<str> = std.os.args()
        if a.len() != 2 { std.sys.Stdio.eprintln("frames IN.ivf OUT.yuv"); return 2 }
        let d: Vec<u8> = std.sys.Fs.read(a[0]) ?? []
        let v: angiogram.vp8.Decoder = angiogram.vp8.decoder()
        let p: angiogram.h264.Picture = angiogram.h264.Picture {}
        let out: Vec<u8> = []
        let at: u64 = 32
        while at + 12 <= d.len() {
            let to: u64 = std.num.min(at + 12 + std.bytes.load_u32_le(d, at).to_u64(), d.len())
            let packet: [u8] = d[at + 12..to]
            let _ = v.decode(packet)
            if angiogram.vp8.is_shown(packet) || packet.is_empty() {
                v.picture(mut p)
                out.push_bytes(p.y)
                out.push_bytes(p.u)
                out.push_bytes(p.v)
            }
            at = to
        }
        try { std.sys.Fs.write(a[1], out)?; 0 } catch { _ => 1 }
    }
}
"""

files = sorted(glob.glob(os.path.join(sys.argv[1], "*.ivf"))) if len(sys.argv) == 2 else []
if not files: sys.exit(__doc__)

with tempfile.TemporaryDirectory() as tmp:
    # The decoder and a small program around it, as a project of its own.
    tool = os.path.join(tmp, "frames")
    wrong = alone.build(tmp, tool, PROGRAM, ".Fs, .Env, .Stdio, .Scheduler")
    if wrong: sys.exit(wrong)

    def check(path):
        out = os.path.join(tmp, os.path.basename(path) + ".yuv")
        if subprocess.run([tool, path, out]).returncode: return 0, 1
        data, at, wrong = open(out, "rb").read(), 0, 0
        os.unlink(out)
        wanted = [line.split() for line in open(path + ".md5")]
        for md5, name in wanted:
            w, h = map(int, re.search(r"-(\d+)x(\d+)-\d+\.i420", name).groups())
            size = w * h + 2 * ((w + 1) // 2) * ((h + 1) // 2)
            wrong += hashlib.md5(data[at:at + size]).hexdigest() != md5
            at += size
        return len(wanted), wrong + (at != len(data))

    with ThreadPoolExecutor(8) as pool: results = list(pool.map(check, files))
for path, (_, wrong) in zip(files, results):
    if wrong: print(os.path.basename(path), wrong, "wrong")
print(len(files), "files,", sum(n for n, _ in results), "pictures,", sum(w for _, w in results), "wrong")
sys.exit(any(w for _, w in results))
