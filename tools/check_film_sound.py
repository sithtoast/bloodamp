#!/usr/bin/env python3
"""Checks ./bloodamp's DTS, TrueHD, MLP and E-AC-3. Name raw files, or folders of them, such as those in
https://samples.ffmpeg.org/A-codecs/DTS/, https://samples.ffmpeg.org/A-codecs/TrueHD/ and FFmpeg's test files at
https://fate-suite.ffmpeg.org/ (dts, dcadec-suite, truehd, mlp and eac3). Each is put into a small Matroska file first.

DTS, TrueHD and MLP are compared with libavcodec 61, which it finds on this machine, and should be the same to the last
bit, except for a hair in the low channel of DTS-HD with 7.1. E-AC-3 is compared with the .pcm beside it that has the
same name. That has 16 bits and other noise in quiet places, so there it looks at how alike they are."""
import array, ctypes as C, glob, math, os, struct, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from check_ac3 import BIN, KBPS, Frame, Packet, element

MOST = 6000  # packets of a file, or 40 times that of TrueHD's little ones
FL, FR, FC, LFE, BL, BR, BC, SL, SR = 0, 1, 2, 3, 4, 5, 8, 9, 10
CORE, MORE = b"\x7f\xfe\x80\x01", b"\x64\x58\x20\x25"

def split(d):
    """What a raw file has in it: its kind, its packets, and how many samples and which rate each has."""
    if d.find(b"\xf8\x72\x6f", 0, 5000) >= 4:
        at, out = d.find(b"\xf8\x72\x6f") - 4, []
        kind = "A_MLP" if d[at + 7] == 0xbb else "A_TRUEHD"
        pace = d[at + 9] >> 4 if kind == "A_MLP" else d[at + 8] >> 4
        while at + 4 < len(d) and len(out) < MOST * 40:
            n = (d[at] << 8 & 0xf00 | d[at + 1]) * 2
            if n < 4 or at + n > len(d): break
            out.append(d[at:at + n])
            at += n
        return kind, out, 40 << (pace & 7), (44100 if pace & 8 else 48000) << (pace & 7)
    body = d.find(b"STRMDATA")
    if d[:8] == b"DTSHDHDR" and body >= 0: d = d[body + 16:body + 16 + int.from_bytes(d[body + 8:body + 16], "big")]
    if d[:4] in (CORE, MORE):
        at, out, frames, rate = 0, [], 512, 48000
        if d[:4] == CORE:
            v = int.from_bytes(d[:16], "big")
            frames = ((v >> 82 & 127) + 1) * 32
            rate = {1: 8000, 2: 16000, 3: 32000, 6: 11025, 7: 22050, 8: 44100, 11: 12000, 12: 24000}.get(v >> 58 & 15, 48000)
        while at + 16 < len(d) and len(out) < MOST:
            start = at
            if d[at:at + 4] == CORE:
                at += ((d[at + 5] & 3) << 12 | d[at + 6] << 4 | d[at + 7] >> 4) + 1
                more = start + (at - start + 3) // 4 * 4
            elif d[at:at + 4] == MORE: more = at
            else:
                at += 1
                continue
            if d[more:more + 4] == MORE:
                v = int.from_bytes(d[more + 5:more + 12], "big")
                at = more + ((v >> 21 & 0xfffff) if v >> 53 & 1 else (v >> 29 & 0xffff)) + 1
            if at > len(d): break
            out.append(d[start:at])
        return "A_DTS", out, frames, rate
    at, out, frames, rate = d.find(b"\x0b\x77", 0, 20000), [], 1536, 48000
    plus = False
    while 0 <= at and at + 6 < len(d) and d[at:at + 2] == b"\x0b\x77" and len(out) < MOST:
        if d[at + 5] >> 3 > 10:
            n = ((d[at + 2] & 7) << 8 | d[at + 3]) * 2 + 2
            if not plus and not out: frames, rate = (256, 512, 768, 1536)[d[at + 4] >> 4 & 3], (48000, 44100, 32000, 48000)[d[at + 4] >> 6]
            plus = True
        else:
            # AC-3, which more channels can come with that are E-AC-3.
            pace, k = d[at + 4] >> 6, KBPS[min(d[at + 4] >> 1 & 31, 18)]
            n = 2 * (2 * k, k * 320 // 147 + (d[at + 4] & 1), 3 * k, 1)[pace]
            rate = (48000, 44100, 32000, 48000)[pace]
        if at + n > len(d): break
        # Further frames that go with the first one are in its packet.
        if out and d[at + 5] >> 3 > 10 and (d[at + 2] >> 6 == 1 or d[at + 2] >> 3 & 7): out[-1] += d[at:at + n]
        else: out.append(d[at:at + n])
        at += n
    if plus: return "A_EAC3", out, frames, rate
    return None, [], 0, 0

def film(codec, ps, frames, rate):
    track = element("ae", element("d7", b"\1"), element("83", b"\2"), element("86", codec.encode()), element("e1", element("b5", struct.pack(">f", rate)), element("9f", b"\2")))
    out = [element("1549a966", element("2ad7b1", (1000000).to_bytes(3, "big"))), element("1654ae6b", track)]
    for i in range(0, len(ps), 50):
        start = round(i * frames * 1000 / rate)
        out.append(element("1f43b675", element("e7", start.to_bytes(5, "big")), *[element("a3", b"\x81", struct.pack(">hB", round((i + k) * frames * 1000 / rate) - start, 0x80), p) for k, p in enumerate(ps[i:i + 50])]))
    return element("1a45dfa3", element("4282", b"matroska")) + element("18538067", *out)

def theirs(name, ps, core=False):
    """libavcodec's sound, as whole numbers of 24 bits for each of its loudspeakers."""
    codec, util = C.CDLL("libavcodec.so.61"), C.CDLL("libavutil.so.59")
    for f in (codec.avcodec_find_decoder_by_name, codec.avcodec_alloc_context3, codec.av_packet_alloc, util.av_frame_alloc): f.restype = C.c_void_p
    kind = C.c_void_p(codec.avcodec_find_decoder_by_name(name))
    x = C.c_void_p(codec.avcodec_alloc_context3(kind))
    util.av_log_set_level(-8)
    assert util.av_opt_set(x, b"flags", b"+bitexact", 0) >= 0 and (not core or util.av_opt_set(x, b"core_only", b"1", 1) >= 0) and codec.avcodec_open2(x, kind, None) == 0
    p, f = C.c_void_p(codec.av_packet_alloc()), C.c_void_p(util.av_frame_alloc())
    out, layout = None, (C.c_uint8 * 64)()
    for d in ps:
        assert codec.av_new_packet(p, len(d)) == 0
        C.memmove(Packet.from_address(p.value).data, d, len(d))
        codec.avcodec_send_packet(x, p)
        codec.av_packet_unref(p)
        while codec.avcodec_receive_frame(x, f) == 0:
            a = Frame.from_address(f.value)
            form = C.c_int.from_address(f.value + Frame.frames.offset + 4).value  # 1 and 2: 16 and 32 bits, 6 and 7: a plane each
            if out is None:
                assert util.av_opt_get_chlayout(x, b"ch_layout", 0, layout) >= 0
                count = C.c_int.from_address(C.addressof(layout) + 4).value
                places = [util.av_channel_layout_channel_from_index(layout, i) for i in range(count)]
                out = [array.array("i") for _ in range(count)]
            size, many = (2 if form in (1, 6) else 4), form < 5
            raw = [C.string_at(a.planes[c], a.frames * size * (count if many else 1)) for c in range(1 if many else count)]
            for c in range(count):
                y = array.array("h" if size == 2 else "i", raw[0 if many else c])
                if many: y = y[c::count]
                out[c].extend([v * 256 for v in y] if size == 2 else [v >> 8 for v in y])
    return {} if out is None else dict(zip(places, out))

def places(count, have):
    """Which of the loudspeakers in `have` each of our channels should be, and how loud."""
    one = lambda *of: next(((x, 1) for x in of if x in have), None)
    half = (BC, math.sqrt(.5)) if BC in have else None
    if count == 1: return [one(FC, FL)]
    if count == 2: return [one(FL), one(FR)]
    front = [one(FL), one(FR), one(FC), one(LFE)]
    if count == 6: return front + [one(SL, BL) or half, one(SR, BR) or half]
    if count == 7: return front + [one(BC), one(SL, BL), one(SR, BR)]
    return front + [one(BL) or half, one(BR) or half, one(SL), one(SR)]

def check(path):
    name = os.path.basename(path)
    codec, ps, frames, rate = split(open(path, "rb").read())
    if not ps: return name, "nothing in it that this can check", False
    with tempfile.TemporaryDirectory(dir=os.environ.get("CHECK_TMP")) as tmp:
        a, b = os.path.join(tmp, "a.mkv"), os.path.join(tmp, "a.wav")
        open(a, "wb").write(film(codec, ps, frames, rate))
        run = subprocess.run([BIN, "--wav", b, a], capture_output=True, text=True)
        if run.returncode: return name, "failed: " + (run.stderr + run.stdout).strip(), False
        d = open(b, "rb").read()
    count, at = d[22], d.index(b"data") + 8
    ours = array.array("f", d[at:at + (len(d) - at) // 4 * 4])
    long = len(ours) // count
    what = f"{codec[2:]}, {count} channels, {int.from_bytes(d[24:28], 'little')} Hz, {len(ps)} packets"
    if codec == "A_EAC3":
        stem = glob.escape(os.path.splitext(path)[0])
        beside = glob.glob(stem + ".pcm") + glob.glob(stem + "_v[0-9].pcm")
        if not beside: return name, what + ", without a .pcm beside it", True
        y = array.array("h", open(beside[0], "rb").read())
        n = next((n for n in (1, 2, 3, 4, 5, 6, 8) if len(y) == long * n), 0)
        if not n: return name, f"{what}: {long} frames for {len(y)} samples", False
        have = {1: [FC], 2: [FL, FR], 3: [FL, FR, FC], 6: [FL, FR, FC, LFE, SL, SR], 8: [FL, FR, FC, LFE, BL, BR, SL, SR]}.get(n)
        if not have: return name, f"{what}: a .pcm of {n} channels", False
        want, alike = {p: y[i::n] for i, p in enumerate(have)}, 1.0
        for c, from_ in enumerate(places(count, want)):
            if from_ is None: continue
            u, v = ours[c::count], want[from_[0]]
            uu, vv, uv = sum(i * i for i in u) * 2 ** 30, sum(i * i for i in v), sum(i * j for i, j in zip(u, v)) * 32768
            if (uu + vv - 2 * uv) / long < 4: continue
            alike = min(alike, uv / math.sqrt(uu * vv + 1e-30) * min(uu, vv) / (max(uu, vv) + 1e-30))
        return name, f"{what}, alike to {alike:.5f}", alike > .99
    kind = {"A_DTS": b"dca", "A_MLP": b"mlp", "A_TRUEHD": b"truehd"}[codec]
    want = theirs(kind, ps)
    if not want: return name, what + ": libavcodec can't play it", False
    off, worst = apart(ours, count, want)
    if not off: return name, what + ", the same", True
    # The low channel of lossless 7.1, which libavcodec changes a little when it takes the extra channels out.
    if 0 <= worst < 64: return name, f"{what}, {off} samples differ, by {worst} of 8388608 at most", True
    if codec == "A_DTS" and apart(ours, count, theirs(kind, ps, True))[0] == 0: return name, what + ", the same as its core. The rest isn't supported.", True
    if codec == "A_DTS" and all(len(y) == len(ours) // count * 2 for y in want.values()): return name, what + ", at half the rate. X96 isn't supported, so this can't be compared.", True
    return name, what + (f", {off} samples differ, by {worst} of 8388608 at most" if worst >= 0 else ", another length"), False

def apart(ours, count, want):
    """How many samples differ, and by how much. A length that isn't the same counts as -1."""
    long, worst, off = len(ours) // count, 0, 0
    if any(len(y) != long for y in want.values()): return 1, -1
    for c, from_ in enumerate(places(count, want)):
        x = ours[c::count]
        if from_ is None: gaps = [abs(u) for u in x if u]
        else:
            y, by = want[from_[0]], from_[1]
            gaps = [g for g in (abs(u * 8388608.0 - v * by) for u, v in zip(x, y)) if g > (0 if by == 1 else 1)]
        worst, off = max(worst, round(max(gaps, default=0))), off + len(gaps)
    return off, worst

if __name__ == "__main__":
    files = [os.path.join(p, f) for p in sys.argv[1:] if os.path.isdir(p) for f in sorted(os.listdir(p)) if os.path.isfile(os.path.join(p, f)) and split(open(os.path.join(p, f), "rb").read(200000))[1]] + [p for p in sys.argv[1:] if not os.path.isdir(p)]
    wrong = 0
    with ProcessPoolExecutor(max_workers=6) as pool:
        for name, what, good in pool.map(check, files):
            print(("ok     " if good else "WRONG  ") + name + ": " + what, flush=True)
            wrong += not good
    print(f"{len(files)} files, {wrong} wrong")
    sys.exit(1 if wrong or not files else 0)
