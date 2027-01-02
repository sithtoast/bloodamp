# Development

[Back to the README](../README.md)

Where things are, how they are tested, and what they follow.

- [Layout](#layout)
- [Tests](#tests)
- [Where it comes from](#where-it-comes-from)

## Layout

### The player

- `src/player.blood`, `screen.blood`, `main.blood`: the player, the terminal and the command line
- `src/sound.blood`, `desk.blood`, `wait.blood`: the sound output, the window and waiting for either, on all systems. On Linux they use `pulse.blood` and `x11.blood`, on Windows `wave.blood` and `glass.blood`, and on macOS `queue.blood` and `cocoa.blood`. `win.blood` and `mac.blood` list the functions of Windows and macOS that are called.
- `src/settings.blood`: what's remembered from one time to the next
- `src/about.blood`: the version, and those of the packages. A test fails if `package.blood` or `package.lock` says otherwise. `window_about.blood` shows them, and `trinity.blood` draws the packages' sign.

### Music

- Sound comes from [Korotkoff](https://github.com/sithtoast/korotkoff), and DTS, TrueHD and MLP from [Korotkoff LGPL](https://github.com/sithtoast/korotkoff-lgpl). Both are packages that began as the decoders here. `src/song.blood` picks the decoder for a file, and `save.blood` writes what comes out to a file.
- `src/chapters.blood` reads the chapters of audiobooks and films. Cannula leaves those out.
- `src/tracker.blood`: what the four tracker formats have in common. `tracker_load.blood` reads MOD and S3M, `tracker_xm.blood` XM and `tracker_it.blood` IT. `tracker_play.blood` plays the notes and `tracker_mix.blood` mixes them.

### Films

- Pictures come from [Angiogram](https://github.com/sithtoast/angiogram), a package that began as the decoders here. Its `src/h264.blood`, `h265.blood`, `vp8.blood`, `vp9.blood`, `av1.blood`, `mpeg4.blood` and `vc1.blood` are where to start reading.
- MKV, WebM, MP4 and MOV files are opened by [Cannula](https://github.com/sithtoast/cannula), a package that began as the readers here. It takes the packets of pictures, sound and subtitles out, and `src/film.blood` plays the sound in them.
- `src/reel.blood` decodes pictures in the background, `show.blood` picks the one to show by the sound that's heard, and `paint.blood` scales and colours it. `metal.blood` has the graphics chip do that, with the same numbers, and draws the rest of the window over it. Its shader is there twice: as text for Metal, and as numbers for Vulkan, which `spirv-as` makes from `metal.spvasm`. Without a chip that Metal or Vulkan can use, `paint.blood` does it there too.
- `src/older.blood` puts MPEG-4 and VC-1 pictures in the order they're shown, works out when that is, and hands them to `src/whole.blood`. That makes whole pictures of interlaced ones, for H.264 too: one for each of the two moments in them.
- `src/chip.blood` has the video chip decode a film, and says when it can't go on. `stats.blood` makes the lines of the statistics, and `window_stats.blood` draws them.
- `src/words.blood`: subtitles, from films and `.srt` files. `tracks.blood` decides which sound and subtitles a film starts with, `tongue.blood` knows the names of languages, and `window_tracks.blood` shows the menu and draws the subtitles. `window_badges.blood` draws the labels beside a film's controls, and those below a song's title.

### The window

- `src/cover.blood`: finds a song's cover in the background and makes it sharp and soft. `jpeg.blood` and `png.blood` read pictures, and `window_cover.blood` draws it.
- `src/window.blood`: the window's layout, drawing and mouse. `spectrum.blood` works out the bars, `canvas.blood` draws shapes, and `font.blood` reads fonts.
- `src/browse.blood`: what's in folders, and what a drag brought. `finder.blood` looks into them in the background, and `window_browse.blood` shows it. `lists.blood` reads and writes playlists, and `shuffle.blood` mixes up the order of songs.

### From the web

- `src/far.blood`: files on the web, which everything else reads as if they were on this machine, and films on this machine, which are read ahead the same way. `scout.blood` opens both in the background, so the player never waits.
- `src/air.blood`: the sound of radio stations and HLS, read as it's played. `pieces.blood` reads what an HLS stream says about its pieces, and unlocks them, and `pages.blood` takes Ogg apart as it comes.

### Tools

- `tools/pack` tests, builds and packs the downloads for Linux and Windows from WSL, and `tools/build-mac` the app and the download for macOS on a Mac. `tools/readme-*.txt` become their `README.txt`, and `CHANGELOG.md` says what's new.

## Tests

`tools/env blood test` runs the unit tests, once `tools/build` or `blood pkg fetch` has fetched what they need. `tools/build-windows` runs them on Windows. On macOS it's just `blood test`, which `tools/build-mac` runs too.

The decoders are compared with others by scripts of their own. Each says where to get the files it needs.

| Script | Compares | With |
|---|---|---|
| `tools/check.py` | FLAC, MP3, Ogg Vorbis and tracker music | libFLAC, LAME, mpg123, libvorbis and libopenmpt, which all have to be installed |
| `tools/check_vp8.py`, `check_vp9.py`, `check_av1.py` | every picture | the official VP8, VP9 and AV1 test files |
| `tools/check_h264.py`, `check_h265.py` | every picture | the official H.264 and H.265 test files |
| `tools/check_mpeg4_vc1.py` | MPEG-4, VC-1 and interlaced H.264 films | FFmpeg |
| `tools/check_aac.py` | the sound | the official AAC test files |
| `tools/check_alac.py` | every sample | ALAC files that FFmpeg and macOS make |
| `tools/check_opus.py` | the sound | the official Opus test files, by the rules of its standard |
| `tools/check_ac3.py` | AC-3 | libavcodec |
| `tools/check_film_sound.py` | DTS, TrueHD and MLP | libavcodec |
| | E-AC-3 | sound that comes with test files |

## Where it comes from

The MP3 decoder follows [minimp3](https://github.com/lieff/minimp3), and its tables are converted from there. minimp3 is in the public domain (CC0 1.0).

The VP8 decoder follows RFC 6386, and its tables come from the reference decoder there. The AC-3 and E-AC-3 decoders and their tables follow ETSI TS 102 366. The AAC code tables come from VisualOn's encoder, vo-aacenc, and those for the high tones of HE-AAC from Ittiam's decoder, libxaac. The VP9 decoder and its tables follow the VP9 Bitstream & Decoding Process Specification, and those for AV1 the AV1 Bitstream & Decoding Process Specification by the Alliance for Open Media. The ALAC decoder does what [Apple's own](https://github.com/macosforge/alac) does, which is open under the Apache License 2.0. HLS follows RFC 8216. The Opus decoder follows RFC 6716 with the corrections of RFC 8251, and its tables come from the reference decoder there. [THIRD-PARTY.md](../THIRD-PARTY.md) has the licences of the tables from VP8, VP9, Opus, AAC and AV1, and the notice for ALAC.

The DTS decoder follows ETSI TS 102 114, which leaves out some tables and the exact form of others. Those come from libavcodec, a part of [FFmpeg](https://ffmpeg.org). TrueHD has no complete public standard, so that decoder does what FFmpeg's does. THIRD-PARTY.md says what was taken, and under which licence. DTS and Dolby are trademarks of their owners, who have nothing to do with this project.

The H.264 and H.265 decoders follow Recommendations ITU-T H.264 and H.265, and their tables come from there. MPEG-4 follows ISO/IEC 14496-2, and VC-1 SMPTE ST 421:2013. Patents may still cover H.264, H.265 and VC-1 in some countries, which matters mostly to those who sell or hand out players.
