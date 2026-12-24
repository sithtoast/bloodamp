#!/usr/bin/env python3
"""Checks the Opus decoder against the standard's test recordings.
Name the folder that has them (testvector01.bit and so on, with .dec and m.dec), and the standard's program that compares
two recordings (opus_compare, from RFC 6716's source). The state of the reader has to be the same after every packet, and
the sound as close as the standard asks. If only some are wanted, name parts of their names too."""
import glob, os, shutil, struct, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

# Reads packets that each start with how long they are and how reading them ends, and writes their sound.
PROGRAM = """namespace bloodamp

pub fn main() -> u8 {
    provide { std.sys.Host } {
        let a: Vec<str> = std.os.args()
        if a.len() < 2 { std.sys.Stdio.eprintln("sound PACKETS CHANNELS"); return 2 }
        let d: Vec<u8> = std.sys.Fs.read(a[0]) ?? []
        let v: bloodamp.opus.Decoder = try { bloodamp.opus.plain_decoder(if a[1].eq("1") { 1 } else { 2 })? } catch { _ => return 3 }
        let out: Vec<f32> = []
        let bytes: Vec<u8> = []
        let at: u64 = 0
        let n: u64 = 0
        while at + 8 <= d.len() {
            let len: u64 = std.bytes.load_u32_be(d, at).to_u64()
            let want: u32 = std.bytes.load_u32_be(d, at + 4)
            let to: u64 = std.num.min(at + 8 + len, d.len())
            out.clear()
            let _ = v.feed(d[at + 8..to], mut out)
            if v.ending() != want { std.sys.Stdio.eprintln("packet $n ends at ${v.ending()}, not $want"); return 1 }
            bytes.clear()
            for x in out {
                let y: i32 = std.f32.floor(x * 32768.0 + 0.5).to_i32()
                let z: i32 = if y > 32767 { 32767 } else if y < -32768 { -32768 } else { y }
                bytes.push((z & 255).to_u8())
                bytes.push((z >> 8 & 255).to_u8())
            }
            let _ = std.sys.Stdio.write_out_or_broken_pipe(bytes) ?? false
            n += 1
            at = to
        }
        0
    }
}
"""

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
if len(sys.argv) < 3: sys.exit(__doc__)
files = sorted(f for f in glob.glob(os.path.join(sys.argv[1], "*.bit")) if len(sys.argv) == 3 or any(x in f for x in sys.argv[3:]))

with tempfile.TemporaryDirectory(dir=os.environ.get("CHECK_TMP")) as tmp:
    # The decoder and a small program around it, as a project of its own.
    tool, src = os.path.join(tmp, "sound"), os.path.join(tmp, "src")
    os.mkdir(src)
    for part in ("opus*", "vorbis*", "ogg", "pcm", "tags", "bits"):
        for path in glob.glob(os.path.join(ROOT, "src", part + ".blood")):
            if not path.endswith("_tests.blood"): shutil.copy(path, src)
    with open(os.path.join(src, "main.blood"), "w") as f: f.write(PROGRAM)
    with open(os.path.join(tmp, "package.blood"), "w") as f: f.write('Package { name: "bloodamp", entry: "bloodamp.main", caps: [.Fs, .Net, .Process, .Env, .Stdio, .Tty, .Clock, .Random, .Scheduler] }\n')
    if os.environ.get("USE_TOOL"): shutil.copy(os.environ["USE_TOOL"], tool)
    else:
        built = subprocess.run([os.path.abspath(os.path.join(ROOT, "tools/env")), "blood", "build", "bloodamp.main", "-o", tool], cwd=tmp, capture_output=True, text=True)
        if not os.path.exists(tool): sys.exit(built.stdout + built.stderr)
        if os.environ.get("KEEP_TOOL"): shutil.copy(tool, os.environ["KEEP_TOOL"])

    def check(what):
        path, channels = what
        name = "%s, %s" % (os.path.basename(path)[:-4], "stereo" if channels == 2 else "one channel")
        out = os.path.join(tmp, name + ".sw")
        start = time.time()
        with open(out, "wb") as f: run = subprocess.run([tool, path, str(channels)], stdout=f, stderr=subprocess.PIPE, text=True, timeout=300)
        took = time.time() - start
        if run.returncode: return name, False, run.stderr.strip()[-300:]
        best = ""
        for right in (path[:-4] + ".dec", path[:-4] + "m.dec"):
            if not os.path.exists(right): continue
            r = subprocess.run([sys.argv[2]] + (["-s"] if channels == 2 else []) + [right, out], capture_output=True, text=True)
            said = r.stderr.strip().splitlines()[-1]
            if r.returncode == 0: return name, True, "%s, %.2f s" % (said, took)
            best = best or said
        return name, False, best

    with ThreadPoolExecutor(int(os.environ.get("CHECK_JOBS", "6"))) as pool: found = list(pool.map(check, [(f, c) for f in files for c in (2, 1)]))
    for name, good, said in found: print("%s %s: %s" % ("right" if good else "WRONG", name, said))
    print("%d of %d are right" % (sum(x[1] for x in found), len(found)))
    sys.exit(not all(x[1] for x in found))
