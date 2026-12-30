#!/usr/bin/env python3
"""Checks MPEG-4 (as Xvid and DivX make it) and VC-1 films against FFmpeg, picture by picture: what's in them, the order
and the times, and what comes first after a jump. It does so for interlaced H.264 too, which goes the same way from there on.
It needs FFmpeg, which makes the MPEG-4 and H.264 films.

FFmpeg can't make VC-1. For that, name files or folders with bare streams of the Advanced Profile (.vc1), such as those in
Angiogram's test/vc1 and https://fate-suite.ffmpeg.org/vc1/. Each is put into Matroska in the four ways that films have it."""
import glob, os, re, shutil, struct, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# Has the player's own part for pictures decode a film from a moment on. Writes the pictures, and their times to standard error.
PROGRAM = """namespace bloodamp

pub fn main() -> u8 {
    provide { std.sys.Host, std.tasks.PoolTasks, bloodamp.win.Api, angiogram.Chip } {
        let a: Vec<str> = std.os.args()
        if a.len() != 4 { std.sys.Stdio.eprintln("pictures FILM MILLISECONDS MOST OUT.yuv"); return 2 }
        let at: u64 = std.num.parse_u64(a[1]) ?? 0
        let most: u64 = std.num.parse_u64(a[2]) ?? 0
        let out: Vec<u8> = []
        let code: u8 = 1
        try {
            let wait: bloodamp.wait.Waiter = bloodamp.wait.open()?
            defer wait.close()
            let asks: std.sync.Channel<bloodamp.reel.Ask> = std.sync.Channel.unbounded<bloodamp.reel.Ask>()
            defer asks.release()
            let news: std.sync.Channel<bloodamp.reel.News> = std.sync.Channel.unbounded<bloodamp.reel.News>()
            defer news.release()
            let bell: std.sys.Waker = wait.waker()?
            let event: u64 = wait.event()
            for _ in 0..bloodamp.reel.PICTURES { let _ = asks.send(.Back { p: angiogram.h264.Picture {} }) }
            let _ = asks.send(.Open { path: a[0].clone(), turn: 1, at: at * 1_000_000 })
            scope {
                let t: std.tasks.Task<(), std.tasks.NoError> = fork { bloodamp.reel.work(asks, news, bell, event) }
                let n: u64 = 0
                while n < most {
                    match news.recv_timeout(60_000_000_000) {
                        .Ok(x) => match move x {
                            .Picture { s } => {
                                let bloodamp.reel.Still { at, p, .. } = move s
                                std.sys.Stdio.eprintln("$at ${p.w} ${p.h}")
                                out.push_bytes(p.y)
                                out.push_bytes(p.u)
                                out.push_bytes(p.v)
                                n += 1
                                let _ = asks.send(.Back { p })
                            },
                            .Facts { .. } | .Word { .. } => (),
                            .End { .. } => break,
                        },
                        .Err(_) => { std.sys.Stdio.eprintln("nothing comes any more"); break },
                    }
                }
                let _ = asks.send(.Stop)
                let _ = t.join()
            }
            bell.release()
            std.sys.Fs.write(a[3], out)?
            code = 0
        } catch { std.sys.IoError { .. } => () }
        code
    }
}
"""

def build(tmp, tool):
    """The whole program, with that in place of its own beginning."""
    shutil.copytree(os.path.join(ROOT, "src"), os.path.join(tmp, "src"), ignore=lambda d, names: [n for n in names if n.endswith("_tests.blood")])
    for f in ("package.blood", "package.lock"): shutil.copy(os.path.join(ROOT, f), tmp)
    # The one thing from there that the rest uses.
    main = os.path.join(tmp, "src/main.blood")
    with open(main) as f: ending = re.search(r"^pub fn has_ending.*?^}\n", f.read(), re.S | re.M).group(0)
    with open(main, "w") as f: f.write(PROGRAM + "\n" + ending)
    said = ""
    for what in (["pkg", "fetch"], ["build", "bloodamp.main", "-o", tool]):
        run = subprocess.run([os.path.abspath(os.path.join(ROOT, "tools/env")), "blood", *what], cwd=tmp, capture_output=True, text=True); said += run.stdout + run.stderr
    return None if os.path.exists(tool) else said

def el(name, b): return bytes.fromhex(name) + struct.pack(">Q", len(b) | 1 << 56) + b
def num(name, n): return el(name, n.to_bytes(max(1, (n.bit_length() + 7) // 8), "big"))
def matroska(path, codec, setup, w, h, packets):
    """`packets` has the bytes, the milliseconds, and whether nothing before is needed."""
    body = el("1549a966", num("2ad7b1", 1000000) + el("4489", struct.pack(">d", len(packets) * 40.0)))
    body += el("1654ae6b", el("ae", num("d7", 1) + num("73c5", 1) + num("83", 1) + el("86", codec) + (el("63a2", setup) if setup else b"") + el("e0", num("b0", w) + num("ba", h))))
    start, blocks = None, b""
    for data, ms, key in packets:
        if start is None or key or ms - start > 20000:
            if blocks: body += el("1f43b675", num("e7", start) + blocks)
            start, blocks = ms, b""
        blocks += el("a3", b"\x81" + struct.pack(">hB", ms - start, 128 if key else 0) + data)
    body += el("1f43b675", num("e7", start) + blocks)
    with open(path, "wb") as f: f.write(el("1a45dfa3", el("4282", b"matroska")) + el("18538067", body))
def windows(name, w, h, more): return struct.pack("<IiiHH4sIiiII", 40 + len(more), w, h, 1, 24, name, w * h * 3, 0, 0, 0, 0) + more

def units(d):
    at, marks = -1, []
    while (at := d.find(b"\0\0\1", at + 1)) >= 0: marks.append(at)
    return [d[a:b] for a, b in zip(marks, marks[1:] + [len(d)])]
def shown(between):
    """When each picture is shown, counted in pictures, by which are between others."""
    out, t, last = [0] * len(between), 0, None
    for i, b in enumerate(between):
        if b: out[i] = t; t += 1
        else:
            if last is not None: out[last] = t; t += 1
            last = i
    out[last] = t
    return out
def times(between, decoding): return [40 * t for t in (range(len(between)) if decoding else shown(between))]

def ffmpeg(*a):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *a], capture_output=True)
    if r.returncode: sys.exit("FFmpeg: " + r.stderr.decode()[-500:])
    return r.stdout
def right(path): return ffmpeg("-flags", "bitexact", "-idct", "simple", "-i", path, "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-")

def mpeg4(tmp):
    """Films in MPEG-4: their name, file, size, whether they're interlaced, and the right pictures."""
    source = "testsrc2=s=352x288:r=%d,noise=alls=12:allf=t"; out = []
    for name, more in {"plain": "-g 12", "between": "-bf 2 -g 24", "all": "-bf 2 -g 24 -flags +qpel+mv4+aic -mpeg_quant 1", "interlaced": "-g 12 -flags +ildct+ilme", "interlaced between": "-bf 2 -g 24 -flags +ildct+ilme"}.items():
        raw, halves = f"{tmp}/{name}.m4v", "interlaced" in name
        ffmpeg("-f", "lavfi", "-i", source % (50 if halves else 25) + (",tinterlace=interleave_top" if halves else ""), "-frames:v", "75", "-c:v", "mpeg4", "-q:v", "4", *more.split(), "-f", "m4v", raw)
        good, u = right(raw), units(open(raw, "rb").read()); first = next(i for i, x in enumerate(u) if x[3] in (0xb3, 0xb6)); heads = b"".join(u[:first])
        packets, front = [], b""
        for x in u[first:]:
            # The headers come again before each picture to start from.
            if x[3] != 0xb6: front += x if x[3] == 0xb3 else b""; continue
            packets.append((front + x, x[4] >> 6)); front = b""
        between = [k == 2 for _, k in packets]; near = [False] * len(between)
        # FFmpeg 9.0.2 forgets how some blocks moved when it makes interlaced pictures between others, so those are only alike.
        if halves:
            for b, i in zip(between, shown(between)): near[i] = b
        def_ = lambda decoding: [(d, t, k == 0) for (d, k), t in zip(packets, times(between, decoding))]
        ways = {"matroska": (b"V_MPEG4/ISO/ASP", heads, def_(False)), "windows": (b"V_MS/VFW/FOURCC", windows(b"XVID", 352, 288, b""), [(heads + d if k else d, t, k) for d, t, k in def_(True)])}
        if any(between):
            # As DivX put them into AVI: a picture and the one before it in one packet, and then an empty one.
            clock = max(1, (int.from_bytes(vol(heads), "big") - 1).bit_length()); empty = b"\0\0\1\xb6" + int("01" + "0" + "1" + "0" * clock + "1" + "0" + "0" * (8 - (5 + clock + 1) % 8) + "0" * 8, 2).to_bytes((2 + 1 + 1 + clock + 1 + 1 + (8 - (5 + clock + 1) % 8) + 8) // 8, "big")
            packed, i = [], 0
            while i < len(packets):
                d, k = packets[i]; n = i + 1
                while n < len(packets) and packets[n][1] == 2: n += 1
                run = [x for x, _ in packets[i + 1:n]]
                if run: packed += [(d + run[0], k)] + [(x, 2) for x in run[1:]] + [(empty, 1)]
                else: packed.append((d, k))
                i = n
            ways["packed"] = (b"V_MS/VFW/FOURCC", windows(b"DX50", 352, 288, heads), [(d, 40 * i, k == 0) for i, (d, k) in enumerate(packed)])
        for way, (codec, setup, p) in ways.items():
            f = f"{tmp}/{name}-{way}.mkv"; matroska(f, codec, setup, 352, 288, p); out.append((f"MPEG-4 {name}, {way}", f, 352, 288, halves, good, near))
        f = f"{tmp}/{name}.mp4"; ffmpeg("-f", "lavfi", "-i", source % (50 if halves else 25) + (",tinterlace=interleave_top" if halves else ""), "-frames:v", "75", "-c:v", "mpeg4", "-q:v", "4", *more.split(), f)
        out.append((f"MPEG-4 {name}, MP4", f, 352, 288, halves, right(f), near))
    return out
def h264(tmp):
    """The same in H.264: woven pictures with either row first, and whole ones, also in a film that could have had woven ones."""
    source = "testsrc2=s=352x288:r=%d,noise=alls=12:allf=t"; out = []
    for name, more in {"top": "-bf 2 -flags +ildct+ilme", "bottom": "-bf 2 -flags +ildct+ilme -x264-params bff=1", "plain": "-bf 0 -flags +ildct+ilme", "whole": "-bf 2", "whole, marked as interlaced": "-bf 2 -x264-params fake-interlaced=1"}.items():
        halves = "whole" not in name; weave = ",tinterlace=interleave_" + ("bottom" if name == "bottom" else "top") if halves else ""
        for kind in ("mkv", "mp4"):
            f = f"{tmp}/h264 {name}.{kind}"
            ffmpeg("-f", "lavfi", "-i", source % (50 if halves else 25) + weave, "-frames:v", "75", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-g", "24", *more.split(), f)
            out.append((f"H.264 {name}, {kind}", f, 352, 288, halves, right(f), [False] * 75))
    return out
def vol(heads):
    """How many ticks a second has, of an MPEG-4 header."""
    x = next(u for u in units(heads) if 0x20 <= u[3] <= 0x2f)[4:]; b = "".join(f"{v:08b}" for v in x); at = 9
    at += 8 if b[at] == "1" else 1
    at += 20 if b[at:at + 4] == "1111" else 4
    if b[at] == "1": at += 4; at += 80 if b[at] == "1" else 1
    else: at += 1
    at += 3
    return int(b[at:at + 16], 2).to_bytes(2, "big")

def vc1(tmp, path):
    d = open(path, "rb").read(); u = units(d); head = u[0]
    if len(head) < 10 or head[3] != 15: return []
    woven, b = head[9] >> 6 & 1, int.from_bytes(head[6:9], "big"); w, h = ((b >> 12) + 1) * 2, ((b & 4095) + 1) * 2
    parts = [[]]
    for x in u:
        if x[3] in (13, 14, 15) and any(y[3] == 13 for y in parts[-1]): parts.append([])
        parts[-1].append(x)
    def kind(x):
        """The kind of a picture, and whether it's interlaced."""
        b = "".join(f"{v:08b}" for v in x[4:8]); p = 0
        if woven:
            if b[:2] == "11": k = int(b[2:5], 2); return (2 if k > 3 else 0 if k < 2 else 1), True
            p = 1 if b[0] == "0" else 2
        return next(k for k, c in ((1, "0"), (2, "10"), (0, "110"), (2, "1110"), (1, "1111")) if b[p:].startswith(c)), p == 2
    kinds = [kind(next(x for x in p if x[3] == 13)) for p in parts]
    # Those that only say to show the last again come out as pictures too.
    heads = b"".join(x for x in parts[0] if x[3] in (14, 15)); good = right(path); size = w * h * 3 // 2; out = []; name = os.path.basename(path)
    if len(good) != size * len(parts): return [(f"VC-1 {name}", None, w, h, False, b"", [])]
    order = shown([k == 2 for k, _ in kinds]); woven_at = [0] * len(kinds)
    for (_, x), t in zip(kinds, order): woven_at[t] = x
    for decoding in (False, True):
        for bare in (False, True):
            p = [(b"".join(x[4:] if bare and len(q) == 1 else x for x in q), t, k == 0) for q, (k, _), t in zip([[x for x in q if not (bare and x[3] in (14, 15))] for q in parts], kinds, times([k == 2 for k, _ in kinds], decoding))]
            f = f"{tmp}/{name}-{decoding:d}{bare:d}.mkv"; matroska(f, b"V_MS/VFW/FOURCC", windows(b"WVC1", w, h, b"\0" + heads), w, h, p)
            out.append((f"VC-1 {name}, {'times of decoding' if decoding else 'times of showing'}{', without marks' if bare else ''}", f, w, h, woven_at, good, [False] * len(kinds)))
    return out

def rows(p, w, h, odd):
    """Every other row of a picture, of its brightness and its two colours."""
    n, c = w * h, (w // 2) * (h // 2)
    return [b"".join(q[y * s:y * s + s] for y in range(odd, t, 2)) for q, s, t in ((p[:n], w, h), (p[n:n + c], w // 2, h // 2), (p[n + c:], w // 2, h // 2))]

def alike(a, b, near): return a == b or near and all(sum((p - q) ** 2 for p, q in zip(x[::7], y[::7])) < 100 * len(x[::7]) for x, y in zip(a, b))

def check(job):
    tool, (name, f, w, h, woven, good, near) = job
    if f is None: return name, "FFmpeg gives another number of pictures than the file has", 0
    size = w * h * 3 // 2; count = len(good) // size; good = [good[i * size:i * size + size] for i in range(count)]; woven = woven if isinstance(woven, list) else [woven] * count
    def run(ms, most):
        try: r = subprocess.run([tool, f, str(ms), str(most), f + ".out"], capture_output=True, text=True, timeout=300)
        except subprocess.TimeoutExpired: return None, "hangs"
        if r.returncode or "nothing" in r.stderr: return None, "stops: " + r.stderr[-200:]
        d = open(f + ".out", "rb").read(); os.unlink(f + ".out"); at = [int(l.split()[0]) for l in r.stderr.splitlines() if l]
        return [(t, d[i * size:i * size + size]) for i, t in enumerate(at)], ""
    # What should come: each picture and its time, or both of its moments.
    want = [x for i in range(count) for x in ([(i * 40.0, i, None)] if not woven[i] else [(i * 40.0, i, 0), (i * 40.0 + (20 if i + 1 < count else 16.683), i, 1)])]
    top = None; wrong = []
    def same(p, i, half):
        if half is None: return p == good[i]
        return any(alike(rows(p, w, h, half ^ x), rows(good[i], w, h, half ^ x), near[i]) for x in ((0, 1) if top is None else (top,)))
    got, why = run(0, 100000)
    if got is None: return name, why, 0
    if len(got) != len(want): return name, f"{len(got)} pictures instead of {len(want)}", 0
    for x in (0, 1):
        if all(alike(rows(got[k][1], w, h, half ^ x), rows(good[i], w, h, half ^ x), near[i]) for k, (_, i, half) in enumerate(want) if half is not None): top = x; break
    bad = [k for k, (t, i, half) in enumerate(want) if not same(got[k][1], i, half)]
    if bad: wrong.append(f"{len(bad)} pictures of {len(want)} are wrong, the first is {bad[0]}")
    late = [k for k, (t, _, _) in enumerate(want) if abs(got[k][0] / 1e6 - t) > 1]
    if late: wrong.append(f"{len(late)} times are wrong, the first is {got[late[0]][0] / 1e6} ms instead of {want[late[0]][0]}")
    for part in (0.1, 0.37, 0.5, 0.81, 0.97):
        ms = int(count * part) * 40 + 25; there, why = run(ms, 2); k = max(k for k, x in enumerate(want) if x[0] <= ms)
        if there is None: wrong.append(why); continue
        if not there or abs(there[0][0] / 1e6 - want[k][0]) > 1: wrong.append(f"a jump to {ms} ms shows {[x[0] / 1e6 for x in there]}")
        # What was before it counts for its other moment only, so its own rows are the same.
        elif not same(there[0][1], want[k][1], want[k][2]): wrong.append(f"a jump to {ms} ms shows a wrong picture")
    return name, "; ".join(wrong), len(want)

if __name__ == "__main__":
    if any(a.startswith("-") for a in sys.argv[1:]): sys.exit(__doc__)
    with tempfile.TemporaryDirectory(dir=os.environ.get("CHECK_TMP")) as tmp:
        tool = os.environ.get("TOOL") or os.path.join(tmp, "pictures")
        if not os.environ.get("TOOL") or not os.path.exists(tool):
            said = build(os.path.join(tmp, "project"), tool)
            if said: sys.exit(said)
        films = mpeg4(tmp) + h264(tmp)
        for a in sys.argv[1:]:
            for f in sorted(glob.glob(os.path.join(a, "*.vc1"))) if os.path.isdir(a) else [a]: films += vc1(tmp, f)
        with ThreadPoolExecutor(6) as pool: results = list(pool.map(check, [(tool, f) for f in films]))
    for name, why, _ in results:
        if why: print(f"{name}: {why}")
    print(len(results), "films,", sum(n for _, _, n in results), "pictures,", sum(not w for _, w, _ in results), "films right")
    sys.exit(any(w for _, w, _ in results))
