# Changelog

## 0.8.0 - 2027-01-02

Album art, audiobooks that go on where you stopped, and a window of glass on the Mac.

- On a Mac, the window has no title bar any more. Films go up to its top edge, and the controls, the list and the browser lie on macOS's own glass, over what plays. That's from macOS 26 on. Older ones have dark panels in the same places. The spectrum takes the whole width, with its reflection below it.
- A song's cover is beside its title, and on a Mac it's also behind everything, soft and dark. It's the one in the file, or a picture beside it called `cover`, `folder`, `front`, `album` or `albumart`. Nothing is looked up on the web. The JPEG and PNG decoders are written in Blood, like the rest.
- Labels below the title say what a song's file is: its kind, bits, rate, bitrate and channels, and `Hi-Res` for more than a CD has.
- Audiobooks (.m4b) and iPhone ringtones (.m4r) are found in folders and the browser. An audiobook goes on where you stopped, and so does other sound that lasts half an hour or more. `0` goes to its start.
- [Chapters](docs/playing.md#audiobooks-and-chapters) of audiobooks and films, from MP4 and Matroska files, are in a menu, and the time bar has a gap where each starts. `]` and `[` go to the next and the previous one. In music and audiobooks that have them, Next and Previous do, too.
- The button with two crossing arrows, or `r`, [shuffles the list](docs/playing.md#the-list), and puts it back in the order it had.
- Songs can be taken out of the list, and added to a playlist, with two buttons at the end of their row. `p` can also add the list to a playlist that's there, or replace it.
- On a Mac, the browser has your cloud drives in one place, such as iCloud Drive, OneDrive, Google Drive and Dropbox. A file that's only in the cloud is fetched when it's played.

## 0.7.1 - 2027-01-01

Files and stations on the web play over IPv6, too.

- A web address whose server is reached over IPv6 plays now. Before, Bloodamp said "its server can't be reached" when that was the only way there.
- Built with [Blood](https://github.com/anomalyco/blood) 0.0.30. To build it yourself, you need that version, and on a Mac also Apple's Clang 17 or newer, from Xcode's Command Line Tools. Films, music and the window are as in 0.7.0.

## 0.7.0 - 2027-01-01

Pausing and jumping no longer skip pictures on Linux, and FLAC plays with up to 32 bits.

- Pictures are decoded by [Angiogram](https://github.com/sithtoast/angiogram) 0.10.0 now. That's for NVIDIA's chips on Windows: in Angiogram's own test, films in AV1 ended the program with a GeForce RTX 5090, and a rare kind, stored narrower than it's shown, looked wrong. Both are right now.
- MKV, WebM, MP4 and MOV files are opened by [Cannula](https://github.com/sithtoast/cannula) 0.1.0 now, a package that began as the readers here. Films look and sound just as before. `i` in the window lists it, too.
- MPEG-4 films in MKV play under more of the names that old programs gave it, such as `M4S2` and `3IV2`.
- FLAC with 25 to 32 bits a sample plays, alone and in films. Sound is decoded by [Korotkoff](https://github.com/sithtoast/korotkoff) 0.5.0 now, and all other sound is just as before.
- `i` shows Angiogram, Korotkoff and Ferritin on top and in gold now, and a click on one opens its page on GitHub in your web browser. A click on the drop above them swaps the gold for red, and back. Bloodamp remembers which it was.
- The statistics of a film name the graphics chip that draws it, such as "AMD Radeon RX 7900 XTX, with Vulkan".
- On Linux, pausing a film, going on, and jumping in it no longer leave out pictures. The clock that pictures follow stands still until the sound goes on, as on Mac and Windows since 0.6.0, and it's more exact.
- On Linux, a window that others cover, or that's minimized, no longer holds up the player for up to a second at a time, and what nobody could see there no longer counts as skipped. Once it's back, the film runs smoothly again after about half a second instead of two.
- Uses [Ferritin](https://github.com/sithtoast/ferritin) 0.3.5.

## 0.6.0 - 2026-12-30

The video chip decodes films on Windows, too.

- On Windows, too, the video chip decodes H.264, H.265, VP9 and AV1 where it can, with AMD, Intel and probably NVIDIA, which wasn't tried. The label beside the controls, the statistics, `--chip` and `c` work as on Linux. Interlaced films stay with the processor. The [README](README.md#the-video-chip) says what to watch for.
- Pictures are decoded by [Angiogram](https://github.com/sithtoast/angiogram) 0.9.0 now. With AMD's and Intel's chips on Linux, very short pieces of a VP9 film, as in a small one where nothing moves, are no longer lost.
- `c` no longer names and remembers a video chip that can't decode the film after all, such as an interlaced one, and no longer skips pictures then.
- On Mac and Windows, pausing a film could leave out a picture, most often on a Mac. The clock that pictures follow now stands still while it's paused, and goes on from there once the sound does. Several very quick pauses in a row can still leave out a picture or two.
- The tests also run on a computer without any fonts. Some of them stopped with an error there. Bloodamp itself always said that it needs a font.

## 0.5.0 - 2026-12-30

The video chip decodes films on Mac and Linux, films on slow disks and shares play without skipped pictures, and settings are remembered.

- H.265, VP8, VP9 and AV1 are decoded by [Angiogram](https://github.com/sithtoast/angiogram) 0.8.0 now, as all other pictures were already. They look just as before.
- The computer's video chip decodes films where it can, which leaves the processor with far less to do: H.264, H.265 and AV1 on a Mac, and H.264, H.265, VP9 and AV1 with NVIDIA, AMD and Intel on Linux. Fedora's own drivers for AMD and Intel leave out H.264 and H.265, and RPM Fusion's have them. On Windows it's the processor as before. If the chip fails, or a film is damaged, the processor goes on from the same picture.
- A label beside a film's controls says whose video chip decodes it: green for NVIDIA, red for AMD, blue for Intel and light grey for Apple, with the sign of a chip. There's none while the processor does it.
- With several video chips on Linux, `--chip amd`, `intel` or `nvidia` says which to begin with, and `c` changes to the next one while a film plays.
- Remembers the volume, the video chip that was chosen, whether the statistics are shown, and the last folder in the browser.
- Favorite folders: the star beside the path in the browser, or `*`, puts the folder in view among the buttons at the top.
- A folder on a slow disk or another computer no longer holds up the window and what's playing while the browser looks into it.
- The browser remembers what was in the last folders and shows them at once. The round arrow beside the star, or F5, reads the folder in view again, and one that was read more than five minutes ago is read again by itself.
- Films on a slow disk or another computer play on without skipped pictures when that takes a few seconds to answer: about the next 64 MB of a film are read ahead, as with films on the web. If even that isn't enough, the film waits instead of falling behind.
- The volume is even now: at 50% it sounds about half as loud as at 100%. It was much quieter than that before, and so was everything else between silence and 100%.
- `t`, or a click on one of the labels beside a film's controls, shows all there is to say about a film while it plays: what its pictures and sound are, whether the video chip or the processor decodes it and why, how long a picture takes, and how many were skipped. On a Mac that's also Film Statistics in the View menu.

## 0.4.0 - 2026-12-29

Apple Lossless, AAC+, playlists, radio and HLS, and the graphics chip on Linux.

- Plays ALAC (Apple Lossless) in M4A, MP4, QuickTime and Matroska files, with 16 to 32 bits and up to 8 channels.
- Plays HE-AAC (AAC+) with its high tones, in files, on the radio and in HLS, and version 2 of it in stereo. It sounded dull before.
- Opens playlists: M3U, PLS, and the XML that Apple's Music exports. `p` in the window saves the list as one, as does Save Playlist in the File menu on macOS.
- Plays radio stations on the web, MP3, MP2, AAC, AAC+, or Vorbis, Opus and FLAC in Ogg, and shows what they say is on. Very old SHOUTcast servers work too.
- Goes back in a station to what was just on, for as long as that's kept in memory, and forward again.
- Plays the sound of HLS streams, on the air or finished, and jumps anywhere in finished ones.
- Adds the songs of a playlist on the web to the list.
- On Linux the graphics chip can draw the window too, films included, as on macOS and Windows. It needs a driver with Vulkan 1.1, `libvulkan.so.1` and `libxcb.so.1`. Without those, or if the only driver draws with the processor, everything goes on as before. So far it was tried with one real chip, from NVIDIA.

## 0.3.1 - 2026-12-28

Labels for what a film is, menus on macOS, folders by their path, and what Bloodamp is made with.

- The controls of a film say whether it's SD, HD or UHD, whether it's HDR, and what its sound is, such as TrueHD 7.1.
- `i` in the window says which version of Bloodamp this is, and which versions of Angiogram, Korotkoff and Ferritin it's made with, beside the packages' sign.
- The box for a web address at the top of the browser takes the path of a folder too, and goes there, or of a file.
- On Linux, what takes Shift can be typed into that box too, such as `~`, `:` and capitals.
- On Linux and macOS, folders that are links to other folders show up in the browser and open.
- On macOS the menu bar has File, Playback and View menus with what the keys do, and About Bloodamp.

## 0.3.0 - 2026-12-28

More kinds of films, interlaced ones without combs, and MP2.

- Plays films with MPEG-4 (Xvid, DivX) and VC-1 pictures, in Matroska, MP4 and QuickTime files. Interlaced ones become whole pictures, twice as many a second.
- Interlaced H.264 films, as from TV, become whole pictures too, without combs at the edges of what moves.
- Plays MP2, in films and as files of its own (`.mp2`).
- The sound decoders are packages of their own now, [Korotkoff](https://github.com/sithtoast/korotkoff) and [Korotkoff LGPL](https://github.com/sithtoast/korotkoff-lgpl). They sound just as before.

## 0.2.0 - 2026-12-27

Files from the web, films drawn by the graphics chip, and the first download for macOS.

- Plays music and films from the web, by the address of the file: on the command line, typed at the top of the file browser (`u`), pasted into the window, or dropped on it as a link on Linux and macOS. Servers need TLS 1.3 for `https`. The [README](https://github.com/sithtoast/bloodamp#from-the-web) says what else it takes.
- On macOS the graphics chip scales and colours films, with the same result as before. A 1080p film at 60 pictures a second takes less than a third of the processor time it did.
- On Windows it does too, through Vulkan. A 1080p VP9 film at 60 pictures a second takes half the processor time it did in a window, and less than a third on the whole screen. It takes more memory, for the graphics driver. Without Vulkan, or if the chip can't go on, films are drawn as before.
- A Mac app, `Bloodamp.app`, to double-click. It opens the window with the file browser, plays files that are opened with it in the Finder or dropped on its icon, and shows a box if it can't start. It needs Apple silicon and macOS 15 or later.
- Films need less of the processor where the chip doesn't draw them too: about an eighth less on Windows, and less for VP9 and AV1 on Linux.
- On Windows the window is dark from the start, and no longer white for a moment when it opens.

## 0.1.0 - 2026-12-24

The first release, for Linux and Windows.

- Plays music: WAV, FLAC, MP3, Opus, Ogg Vorbis, AAC in M4A files, and tracker music (MOD, S3M, XM and IT).
- Plays films: MP4, QuickTime, WebM and Matroska, with H.264, H.265, VP8, VP9 or AV1 pictures. Their sound can be AAC, MP3, FLAC, Vorbis, Opus, AC-3, E-AC-3, DTS, DTS-HD Master Audio, TrueHD or MLP, with up to 7.1 channels. HDR films are brought down to what a common screen shows.
- Shows text subtitles, from films and from `.srt` files, and lets you choose the audio track.
- Has a window with a spectrum, a list of songs, a file browser, drag and drop, and full screen. On Linux it plays in the terminal too.
- Every decoder is written in Blood, and there's no C code. Where official test files exist, they were compared with those. The [README](https://github.com/sithtoast/bloodamp#readme) lists what isn't supported yet.
