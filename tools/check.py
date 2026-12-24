#!/usr/bin/env python3
"""Checks ./bloodamp's decoders against libFLAC, LAME, mpg123, libvorbis and libopenmpt, which it finds on this machine.
It makes its own test files. Nothing here is part of the player."""
import array, ctypes as C, math, os, random, struct, subprocess, sys, tempfile

BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bloodamp")
FLAC, LAME, MPG = (C.CDLL(n) for n in ("libFLAC.so.14", "libmp3lame.so.0", "libmpg123.so.0"))
VORBIS, ENC, FILE, OGG = (C.CDLL(n) for n in ("libvorbis.so.0", "libvorbisenc.so.2", "libvorbisfile.so.3", "libogg.so.0"))
MPT = C.CDLL("libopenmpt.so.0")
random.seed(1)

def music(frames, channels, bits, rate):
    top, out = (1 << (bits - 1)) - 1, array.array("i")
    for i in range(frames):
        t = i / rate
        hit = math.exp(-((t * 3) % 1) * 25) * random.uniform(-1, 1)
        for c in range(channels):
            out.append(int(top * (.4 * math.sin(1382 * t) + .2 * math.sin(3480 * t + c) + .3 * hit)))
    return out

def make_flac(path, s, channels, bits, rate, level, block):
    def call(name, *a):
        f = getattr(FLAC, "FLAC__stream_encoder_" + name)
        f.argtypes = [C.c_void_p] + [C.c_uint32] * len(a)
        return f(enc, *a)
    FLAC.FLAC__stream_encoder_new.restype = C.c_void_p
    enc = FLAC.FLAC__stream_encoder_new()
    for k, v in (("channels", channels), ("bits_per_sample", bits), ("sample_rate", rate), ("compression_level", level), ("streamable_subset", 0), ("blocksize", block)):
        call("set_" + k, v)
    assert FLAC.FLAC__stream_encoder_init_file(C.c_void_p(enc), path.encode(), None, None) == 0
    assert FLAC.FLAC__stream_encoder_process_interleaved(C.c_void_p(enc), C.c_void_p(s.buffer_info()[0]), C.c_uint32(len(s) // channels))
    assert call("finish")

def make_mp3(path, s, channels, rate, kbps, vbr):
    LAME.lame_init.restype = C.c_void_p
    h = C.c_void_p(LAME.lame_init())
    for k, v in (("in_samplerate", rate), ("out_samplerate", rate), ("num_channels", 2), ("brate", kbps)) + ((("mode", 3),) if channels == 1 else ()) + ((("VBR", 4), ("VBR_q", 4)) if vbr else ()):
        getattr(LAME, "lame_set_" + k)(h, v)
    assert LAME.lame_init_params(h) >= 0
    left, right = (array.array("h", s[c::2]) for c in (0, 1))
    buf = C.create_string_buffer(len(s) * 2 + 20000)
    n = LAME.lame_encode_buffer(h, C.c_void_p(left.buffer_info()[0]), C.c_void_p(right.buffer_info()[0]), len(left), buf, len(buf))
    out = bytearray(buf.raw[:n])
    n = LAME.lame_encode_flush(h, buf, len(buf))
    out += buf.raw[:n]
    n = LAME.lame_get_lametag_frame(h, buf, C.c_size_t(len(buf)))
    out[:n] = buf.raw[:n]
    open(path, "wb").write(out)

def mpg123(path):
    MPG.mpg123_new.restype = C.c_void_p
    h = C.c_void_p(MPG.mpg123_new(b"generic", None))
    MPG.mpg123_param(h, 2, 0x420, C.c_double(0))  # quiet, floats
    assert MPG.mpg123_open(h, path.encode()) == 0
    out, buf, n, code = bytearray(), C.create_string_buffer(65536), C.c_size_t(), 0
    while code in (0, -11):
        code = MPG.mpg123_read(h, buf, C.c_size_t(65536), C.byref(n))
        out += buf.raw[:n.value]
    return array.array("f", bytes(out))

def ours(path, out):
    subprocess.run([BIN, "--wav", out, path], check=True, capture_output=True)
    return array.array("f", open(out, "rb").read()[44:])

class Page(C.Structure):
    _fields_ = [("head", C.c_void_p), ("head_len", C.c_long), ("body", C.c_void_p), ("body_len", C.c_long)]

def make_ogg(path, s, channels, rate, quality):
    info, notes, state, block, stream = (C.create_string_buffer(n) for n in (256, 256, 1024, 1024, 1024))
    packets, page, out = [C.create_string_buffer(128) for _ in range(3)], Page(), bytearray()
    VORBIS.vorbis_analysis_buffer.restype = C.POINTER(C.POINTER(C.c_float))
    VORBIS.vorbis_info_init(info)
    assert ENC.vorbis_encode_init_vbr(info, C.c_long(channels), C.c_long(rate), C.c_float(quality)) == 0
    VORBIS.vorbis_comment_init(notes)
    VORBIS.vorbis_analysis_init(state, info)
    VORBIS.vorbis_block_init(state, block)
    OGG.ogg_stream_init(stream, 7)
    VORBIS.vorbis_analysis_headerout(state, notes, *packets)
    for p in packets:
        OGG.ogg_stream_packetin(stream, p)
    def pages(which):
        while getattr(OGG, which)(stream, C.byref(page)):
            out.extend(C.string_at(page.head, page.head_len) + C.string_at(page.body, page.body_len))
    pages("ogg_stream_flush")
    frames, at = len(s) // channels, 0
    while True:
        k = min(1024, frames - at)
        if k:
            buf = VORBIS.vorbis_analysis_buffer(state, k)
            for c in range(channels):
                for i in range(k):
                    buf[c][i] = s[(at + i) * channels + c] / 32768
        VORBIS.vorbis_analysis_wrote(state, k)
        at += k
        while VORBIS.vorbis_analysis_blockout(state, block) == 1:
            VORBIS.vorbis_analysis(block, None)
            VORBIS.vorbis_bitrate_addblock(block)
            while VORBIS.vorbis_bitrate_flushpacket(state, packets[0]):
                OGG.ogg_stream_packetin(stream, packets[0])
                pages("ogg_stream_pageout")
        if not k:
            break
    pages("ogg_stream_flush")
    open(path, "wb").write(out)

def vorbisfile(path, channels):
    f, part, pcm, out = C.create_string_buffer(2048), C.c_int(), C.POINTER(C.POINTER(C.c_float))(), array.array("f")
    FILE.ov_read_float.restype = C.c_long
    assert FILE.ov_fopen(path.encode(), f) == 0
    while (n := FILE.ov_read_float(f, C.byref(pcm), 4096, C.byref(part))) > 0:
        for i in range(n):
            out.extend(pcm[c][i] for c in range(channels))
    FILE.ov_clear(f)
    return out

WAVE = bytes(int(90 * math.sin(i * math.pi / 32) + 30 * math.sin(i * math.pi / 8)) & 255 for i in range(64))
# (row, channel): note as semitones above the middle C, effect, its number. Slides, vibrato, arpeggio, volume, a loop and a tempo.
SCORE = {(0, 0): (0, 0, 0), (8, 0): (4, 4, 0x46), (9, 0): (None, 4, 0), (16, 0): (7, 0, 0x37), (17, 0): (None, 0, 0x37), (20, 1): (-5, 12, 32), (24, 1): (2, 3, 8), (25, 1): (None, 3, 0),
         (30, 1): (None, 14, 0x60), (32, 0): (12, 10, 4), (33, 0): (None, 10, 4), (35, 1): (None, 14, 0x61), (40, 0): (0, 15, 140), (48, 1): (5, 1, 2), (49, 1): (None, 1, 2)}

def make_mod(path):
    head = b"check".ljust(20, b"\0") + b"sine".ljust(22, b"\0") + struct.pack(">HBBHH", 32, 0, 64, 0, 32)
    head += (bytes(22) + struct.pack(">HBBHH", 0, 0, 0, 0, 1)) * 30 + bytes([1, 0]) + bytes(128) + b"4CHN"
    cells = b""
    for row in range(64):
        for c in range(4):
            note, fx, arg = SCORE.get((row, c), (None, 0, 0))
            period = 0 if note is None else round(428 / 2 ** (note / 12))
            cells += bytes([period >> 8, period & 255, (0 if note is None else 0x10) | fx, arg])
    open(path, "wb").write(head + cells + WAVE)

def make_xm(path):
    out = b"Extended Module: " + b"check".ljust(20) + b"\x1aFasttracker II clone" + struct.pack("<HI", 0x104, 276) + struct.pack("<8H", 1, 0, 2, 1, 1, 1, 6, 125) + bytes(256)
    cells = b""
    for row in range(64):
        for c in range(2):
            note, fx, arg = SCORE.get((row, c), (None, 0, 0))
            cells += bytes([0 if note is None else 49 + note, note is not None, 0, fx, arg])
    out += struct.pack("<IBHH", 9, 0, 64, len(cells)) + cells
    out += (struct.pack("<I", 263) + bytes(23) + struct.pack("<HI", 1, 40)).ljust(263, b"\0")
    steps = bytes((b - a) & 255 for a, b in zip(b"\0" + WAVE, WAVE))
    open(path, "wb").write(out + struct.pack("<IIIBbBBbB", 64, 0, 64, 64, 0, 1, 128, 0, 0) + bytes(22) + steps)

def openmpt(path):
    d, quiet = open(path, "rb").read(), C.CFUNCTYPE(None, C.c_char_p, C.c_void_p)(lambda a, b: None)
    MPT.openmpt_module_create_from_memory2.restype = C.c_void_p
    MPT.openmpt_module_read_interleaved_float_stereo.restype = C.c_size_t
    m = C.c_void_p(MPT.openmpt_module_create_from_memory2(d, C.c_size_t(len(d)), quiet, None, None, None, None, None, None))
    MPT.openmpt_module_set_render_param(m, 3, 8)  # the same number of points between samples as ours
    MPT.openmpt_module_get_duration_seconds.restype = C.c_double
    frames = round(MPT.openmpt_module_get_duration_seconds(m) * 48000)
    buf, out = (C.c_float * 8192)(), array.array("f")
    while n := MPT.openmpt_module_read_interleaved_float_stereo(m, 48000, C.c_size_t(4096), buf):
        out.extend(buf[:n * 2])
    return out[:frames * 2]  # it adds a short fade after the end

def likeness(a, b):
    """1 when two sounds have the same shape, however loud each is."""
    dot = lambda x, y: sum(map(float.__mul__, x, y))
    return dot(a, b) / math.sqrt(dot(a, a) * dot(b, b) or 1)

MPG.mpg123_init()
wrong = count = 0
with tempfile.TemporaryDirectory() as d:
    for ch, bits, rate, level, block in [(2, 16, 44100, l, 4096) for l in range(9)] + [(1, 8, 8000, 5, 192), (6, 24, 96000, 8, 4608), (8, 20, 48000, 5, 1000), (2, 24, 192000, 8, 65535), (2, 16, 48000, 2, 16)]:
        s = music(20011, ch, bits, rate)
        make_flac(d + "/a.flac", s, ch, bits, rate, min(level, 2) if block < 32 else level, block)
        ok = ours(d + "/a.flac", d + "/a.wav") == array.array("f", (x / (1 << (bits - 1)) for x in s))
        count += 1; wrong += not ok
        if not ok: print("wrong: FLAC", ch, bits, rate, level, block)
    for ch, rate, kbps, vbr in [(2, 44100, k, False) for k in (64, 128, 192, 320)] + [(2, 44100, 0, True), (1, 44100, 64, False), (2, 48000, 128, False), (2, 32000, 128, False), (2, 24000, 64, False), (1, 22050, 32, False), (2, 16000, 32, False), (2, 11025, 32, False), (1, 8000, 16, False)]:
        make_mp3(d + "/a.mp3", music(rate, 2, 15, rate), ch, rate, kbps, vbr)
        a, b = ours(d + "/a.mp3", d + "/a.wav"), mpg123(d + "/a.mp3")
        ok = len(a) == len(b) and max(abs(x - y) for x, y in zip(a, b)) < 1e-5
        count += 1; wrong += not ok
        if not ok: print("wrong: MP3", ch, rate, kbps, vbr, len(a), len(b))
    for ch, rate, quality in [(2, 44100, q / 10) for q in (-1, 2, 5, 10)] + [(1, 44100, .4), (2, 48000, .4), (2, 22050, .3), (1, 8000, .3), (4, 44100, .4)]:
        make_ogg(d + "/a.ogg", music(rate // 2 + 77, ch, 16, rate), ch, rate, quality)
        a, b = ours(d + "/a.ogg", d + "/a.wav"), vorbisfile(d + "/a.ogg", ch)
        ok = len(a) == len(b) > 0 and max(abs(x - y) for x, y in zip(a, b)) < 1e-5
        count += 1; wrong += not ok
        if not ok: print("wrong: Vorbis", ch, rate, quality, len(a), len(b))
    # Players of tracker music never agree to the last bit, so these only have to sound the same.
    for make, name in ((make_mod, "a.mod"), (make_xm, "a.xm")):
        make(d + "/" + name)
        a, b = ours(d + "/" + name, d + "/a.wav"), openmpt(d + "/" + name)
        like = likeness(a, b)
        ok = abs(len(a) - len(b)) < 20 and like > .98
        count += 1; wrong += not ok
        if not ok: print("wrong:", name, len(a), len(b), round(like, 4))
print(f"{count} files, {wrong} wrong")
sys.exit(wrong > 0)
