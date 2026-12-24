#!/usr/bin/env python3
"""Checks ./bloodamp's AC-3 against libavcodec 61, which it finds on this machine. Name files of raw AC-3, or folders
of them, such as those in https://samples.ffmpeg.org/A-codecs/AC3/ and its a52dec-streams/. Each is put into a small
Matroska file first. What's too quiet to be written is replaced by noise, which differs from player to player, so the
two can't be the same: this looks at how alike they are."""
import array, ctypes as C, math, os, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor

BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bloodamp")
KBPS = (32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 384, 448, 512, 576, 640)
# For each arrangement of channels, without a low one and with: which of libavcodec's each of ours should be. Ours
# has silent ones where a layout isn't one that players know. A single one behind is split over two.
BACK = math.sqrt(.5)
SAME = {n: [(i, 1) for i in range(n)] for n in range(1, 7)}
MAPS = [(SAME[2], [(0, 1), (1, 1), None, None, None, None]), (SAME[1], [None, None, (0, 1), (1, 1), None, None]),
        (SAME[2], [(0, 1), (1, 1), None, (2, 1), None, None]), (SAME[3], SAME[4] + [None, None]),
        ([(0, 1), (1, 1), (2, BACK), (2, BACK)], [(0, 1), (1, 1), None, (2, 1), (3, BACK), (3, BACK)]),
        ([(0, 1), (1, 1), (2, 1), (3, BACK), (3, BACK)], SAME[4] + [(4, BACK), (4, BACK)]),
        (SAME[4], [(0, 1), (1, 1), None, (2, 1), (3, 1), (4, 1)]), (SAME[5], SAME[6])]

class Packet(C.Structure):
    _fields_ = [("buf", C.c_void_p), ("pts", C.c_int64), ("dts", C.c_int64), ("data", C.c_void_p), ("size", C.c_int)]

class Frame(C.Structure):
    _fields_ = [("data", C.c_void_p * 8), ("linesize", C.c_int * 8), ("planes", C.POINTER(C.c_void_p)), ("w", C.c_int), ("h", C.c_int), ("frames", C.c_int)]

def packets(d):
    """The packets in raw AC-3, up to where the first one's arrangement or rate changes."""
    at, out, first = 0, [], None
    while at + 8 < len(d):
        code, pace = d[at + 4] & 63, d[at + 4] >> 6
        if d[at:at + 2] != b"\x0b\x77" or code > 37 or pace == 3 or d[at + 5] >> 3 > 10: at += 1; continue
        k = KBPS[code >> 1]
        n = 2 * (2 * k, k * 320 // 147 + (code & 1), 3 * k)[pace]
        if at + n > len(d): break
        mode = d[at + 6] >> 5
        shift = 4 - 2 * bool(mode & 1 and mode != 1) - 2 * bool(mode & 4) - 2 * (mode == 2)
        bits = int.from_bytes(d[at + 6:at + 8], "big")
        this = mode, bits >> (8 + shift) & 1, (48000, 44100, 32000)[pace] >> max(0, (d[at + 5] >> 3) - 8)
        first = first or this
        if this != first: break
        out.append(d[at:at + n])
        at += n
    return first, out

def theirs(ps, count):
    codec = C.CDLL("libavcodec.so.61")
    for f in ("avcodec_find_decoder_by_name", "avcodec_alloc_context3", "av_packet_alloc"): getattr(codec, f).restype = C.c_void_p
    util = C.CDLL("libavutil.so.59")
    util.av_frame_alloc.restype = C.c_void_p
    kind = C.c_void_p(codec.avcodec_find_decoder_by_name(b"ac3"))
    x = C.c_void_p(codec.avcodec_alloc_context3(kind))
    assert codec.avcodec_open2(x, kind, None) == 0
    util.av_log_set_level(-8)
    p, f = C.c_void_p(codec.av_packet_alloc()), C.c_void_p(util.av_frame_alloc())
    out = [array.array("f") for _ in range(count)]
    for d in ps:
        assert codec.av_new_packet(p, len(d)) == 0
        C.memmove(Packet.from_address(p.value).data, d, len(d))
        codec.avcodec_send_packet(x, p)
        codec.av_packet_unref(p)
        while codec.avcodec_receive_frame(x, f) == 0:
            a = Frame.from_address(f.value)
            for c in range(count): out[c].frombytes(C.string_at(a.planes[c], a.frames * 4))
    return out

def element(name, *parts):
    b = b"".join(parts)
    return bytes.fromhex(name) + (1 << 56 | len(b)).to_bytes(8, "big") + b

def film(ps, rate):
    import struct
    track = element("ae", element("d7", b"\1"), element("83", b"\2"), element("86", b"A_AC3"), element("e1", element("b5", struct.pack(">f", rate)), element("9f", b"\2")))
    out = [element("1549a966", element("2ad7b1", (1000000).to_bytes(3, "big"))), element("1654ae6b", track)]
    for i in range(0, len(ps), 50):
        start = round(i * 1536000 / rate)
        out.append(element("1f43b675", element("e7", start.to_bytes(5, "big")), *[element("a3", b"\x81", struct.pack(">hB", round((i + k) * 1536000 / rate) - start, 0x80), p) for k, p in enumerate(ps[i:i + 50])]))
    return element("1a45dfa3", element("4282", b"matroska")) + element("18538067", *out)

def check(path):
    name = os.path.basename(path)
    (mode, low, rate), ps = packets(open(path, "rb").read())
    ps = ps[:3000]
    with tempfile.TemporaryDirectory(dir=os.environ.get("CHECK_TMP")) as tmp:
        a, b = os.path.join(tmp, "a.mkv"), os.path.join(tmp, "a.wav")
        open(a, "wb").write(film(ps, rate))
        run = subprocess.run([BIN, "--wav", b, a], capture_output=True, text=True)
        if run.returncode: return name, "failed: " + (run.stderr + run.stdout).strip(), False
        d = open(b, "rb").read()
    d = d[d.index(b"data") + 8:]
    ours = array.array("f", d[:len(d) // 4 * 4])
    layout = MAPS[mode][low]
    want = theirs(ps, (2, 1, 2, 3, 3, 4, 4, 5)[mode] + low)
    if len(ours) != len(want[0]) * len(layout) or len(want[0]) != len(ps) * 1536: return name, f"{len(ours) // len(layout)} frames for {len(want[0])}", False
    alike, louder = 1.0, 0.0
    for c, from_ in enumerate(layout):
        x = ours[c::len(layout)]
        if from_ is None:
            if any(x): return name, f"channel {c} isn't silent", False
            continue
        y, by = want[from_[0]], from_[1]
        xx, yy, xy = sum(v * v for v in x), sum(v * v for v in y) * by * by, sum(v * w for v, w in zip(x, y)) * by
        # Where it's next to silent, much of it is noise, so there it's enough to differ by less than half a 16-bit step.
        if (xx + yy - 2 * xy) / len(y) < 2 ** -32: continue
        alike = min(alike, xy / math.sqrt(xx * yy + 1e-30))
        louder = max(louder, abs(10 * math.log10((xx + 1e-30) / (yy + 1e-30))))
    return name, f"mode {mode}.{low}, {rate} Hz, {len(ps)} packets, alike to {alike:.6f}, loudness within {louder:.3f} dB", alike > .995 and louder < .1

if __name__ == "__main__":
    files = [os.path.join(p, f) for p in sys.argv[1:] if os.path.isdir(p) for f in sorted(os.listdir(p)) if packets(open(os.path.join(p, f), "rb").read(100000))[1]] + [p for p in sys.argv[1:] if not os.path.isdir(p)]
    wrong = 0
    with ProcessPoolExecutor(max_workers=6) as pool:
        for name, what, good in pool.map(check, files):
            print(("ok     " if good else "WRONG  ") + name + ": " + what, flush=True)
            wrong += not good
    print(f"{len(files)} files, {wrong} wrong")
    sys.exit(1 if wrong or not files else 0)
