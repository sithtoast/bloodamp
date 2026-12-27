# Changelog

## Unreleased

- Plays music and films from the web, by the address of the file: on the command line, typed at the top of the file browser (`u`), pasted into the window, or dropped on it as a link on Linux and macOS. Servers need TLS 1.3 for `https`. The [README](https://github.com/sithtoast/bloodamp#from-the-web) says what else it takes.
- On Windows the graphics chip scales and colours films too, through Vulkan, with the same result as before. A 1080p VP9 film at 60 pictures a second takes half the processor time it did in a window, and less than a third on the whole screen. It takes more memory, for the graphics driver. Without Vulkan, or if the chip can't go on, films are drawn as before.
- On Windows the window is dark from the start, and no longer white for a moment when it opens.

## 0.1.1 - 2026-12-26

The first download for macOS, and films that need less of the processor.

- On macOS the graphics chip scales and colours films, with the same result as before. A 1080p film at 60 pictures a second takes less than a third of the processor time it did.
- A Mac app, `Bloodamp.app`, to double-click. It opens the window with the file browser, plays files that are opened with it in the Finder or dropped on its icon, and shows a box if it can't start. It needs Apple silicon and macOS 15 or later.
- On Windows, films take about an eighth less processor time. On Linux, VP9 and AV1 films take less too.

## 0.1.0 - 2026-12-24

The first release, for Linux and Windows.

- Plays music: WAV, FLAC, MP3, Opus, Ogg Vorbis, AAC in M4A files, and tracker music (MOD, S3M, XM and IT).
- Plays films: MP4, QuickTime, WebM and Matroska, with H.264, H.265, VP8, VP9 or AV1 pictures. Their sound can be AAC, MP3, FLAC, Vorbis, Opus, AC-3, E-AC-3, DTS, DTS-HD Master Audio, TrueHD or MLP, with up to 7.1 channels. HDR films are brought down to what a common screen shows.
- Shows text subtitles, from films and from `.srt` files, and lets you choose the audio track.
- Has a window with a spectrum, a list of songs, a file browser, drag and drop, and full screen. On Linux it plays in the terminal too.
- Every decoder is written in Blood, and there's no C code. Where official test files exist, they were compared with those. The [README](https://github.com/sithtoast/bloodamp#readme) lists what isn't supported yet.
