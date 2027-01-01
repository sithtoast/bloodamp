# Bloodamp

A player for music in the terminal, and for music and video in a window, written in [Blood](https://github.com/anomalyco/blood). The decoders are Blood too, and so is the code that plays the sound, opens the window and draws the letters. The project itself contains no C code. [Angiogram](https://github.com/sithtoast/angiogram), which decodes the pictures, has a little on Linux and Windows, where it passes calls on to the video chip's driver. It runs on Linux, Windows and macOS.

It plays:

- WAV, FLAC, MP2, MP3, Opus and Ogg Vorbis, and FLAC in an Ogg file
- Tracker music: MOD, S3M, XM and IT
- Video: MP4 and QuickTime (.mov) files, WebM, and Matroska (.mkv), with H.264, H.265 (HEVC), VP8, VP9, AV1, MPEG-4 (Xvid, DivX) or VC-1 pictures. H.265, VP9 and AV1 can have up to 12 bits a colour, and HDR films (HDR10 and HLG) are brought down to what a common screen shows. Their sound can be AAC (HE-AAC too), MP2, MP3, FLAC, Vorbis, Opus, AC-3 (Dolby Digital), E-AC-3 (Dolby Digital Plus), DTS, DTS-HD Master Audio, TrueHD or MLP, with up to 7.1 channels.
- Text subtitles in MP4 and Matroska films, and in `.srt` files beside them
- M4A: AAC, HE-AAC or Apple Lossless (ALAC) sound on its own
- Playlists: M3U and PLS, and what Apple's Music writes when it exports a playlist or the library as XML
- Radio stations on the web, and streams in pieces (HLS), of which you can hear again what was just on

A file is recognized by what's in it, whatever its name. Folders are searched for the usual endings.

## Download

[Releases](https://github.com/sithtoast/bloodamp/releases) has it ready to run for Linux, Windows and macOS. Unpack the whole folder. There's nothing to install, and `README.txt` in it says how to start and what it needs.

## Play

```sh
tools/build
./bloodamp FILE, FOLDER or WEB ADDRESS...
```

| Key | Does |
|---|---|
| Space | pause |
| Left, Right | back or forward 5 seconds |
| Up, Down | louder, softer |
| `n`, `b` | next, previous |
| `0` | start of the song |
| `q` | quit |

`./bloodamp --window FILE or FOLDER...` opens a window instead, with a spectrum and the list of songs. The keys are the same. Click a song to play it, drag the two sliders, and scroll over the volume to change it. The window stays open when the list is over.

The folder button, or `o`, opens a browser inside the window. Click through the folders and pick a file, or play all the files in a folder at once. The arrow keys, Page Up and Down, Enter and Backspace work there too, a letter goes to the next name that starts with it, and Esc closes it. Files and folders can also be dropped on the window from other programs. Either way they're added to the list, and the first of them plays. Without a file or folder, `./bloodamp --window` starts in the browser.

The star at the end of the path, or `*`, makes the folder in view a favorite, and takes that back. Favorites are the first buttons at the top, as many as there's room for. With nothing playing, the browser opens in the folder that you were in the last time.

The browser remembers what was in the last 40 folders until Bloodamp is closed, so going back to one takes no time, even on another computer. The round arrow beside the star, or F5, reads the folder in view again. One that was read more than five minutes ago is read again by itself, and stays in view until that's done.

`p` saves the list as a playlist, in the folder you go to and under the name you type. On a Mac that's also Save Playlist in the File menu. Songs in the same folder or below it are written without the rest of their path, so the folder can be moved with the playlist in it. A playlist opens like any other file, and its songs are added to the list. In Apple's Music, File > Library has what exports the XML that Bloodamp reads. Songs that are only in the cloud are left out, and those from Apple Music that are locked can't be played.

`i` says which version this is, and which versions of its packages it's made with: Cannula, Angiogram, Korotkoff and Ferritin. A click on one of the three in gold opens its page on GitHub in your web browser, on Linux with `xdg-open`. A click on the drop above them swaps the gold for red, and back. On a Mac that's also About Bloodamp in the menu bar.

At the top of the browser is a box for a web address, which `u` goes to directly. It takes the path of a folder too, and goes there, or of a file, and plays it. That can start with `~` for your own folder, or at the folder in view, as `Films/Old` or `..` do. A copied address can be pasted anywhere in the window with Ctrl+V, or Command+V on a Mac, and it plays. On Linux and macOS a link can also be dropped on the window.

Under WSL, dropping needs a program on the Linux side: Microsoft says that WSL doesn't pass drags from Windows on to Linux windows. The Windows version takes them from Explorer, and the macOS one from Finder.

A video fills the window, which takes on its size. The controls show while the mouse moves. In the terminal, only its sound is played.

| In a video | Does |
|---|---|
| `f`, or a double click | full screen and back. Esc also leaves it. |
| `v` | shows the list of songs beside the picture, and hides it again |
| `s` | the next subtitles, or none |
| `a` | the next audio track. This works in the terminal too. |
| `t` | shows statistics about the film on the picture, and hides them again |
| `c` | has the next video chip decode the film, if there are several |

There are buttons for these at the top right. The one with two lines of text shows all the audio tracks and subtitles to pick from, and is only there if a film has a choice.

At the bottom left, labels say whether the film is SD, HD (from 1280×720) or UHD (from 3840×2160), whether it's HDR, and what its sound is, such as TrueHD 7.1. A small window only shows those it has room for.

`t`, a click on one of those labels, or Film Statistics in the View menu on a Mac, shows more while the film plays: what its pictures and sound are, whether the video chip or the processor decodes it, and why the chip doesn't, if so. It also says how long a picture takes to decode and how much time there is for it, how many are ready ahead, how many were skipped, and which graphics chip draws them, if one does. The times are for the last few seconds, and skipped pictures are counted since the film was opened.

An `.srt` file belongs to a film if it's in the same folder and has the same name, perhaps with a language after it: `Film.srt` or `Film.en.srt` for `Film.mkv`. Others can be dropped on the film. Subtitles start switched on if they're in a file with exactly the film's name, if the film says they translate its foreign parts, or if it says to show them and they're in another language than the sound. After that, what you choose goes for the next films too, until you quit.

## From the web

An address has to be that of the file itself, starting with `https://` or `http://`. The page around it won't do. A film starts as soon as its beginning is there, and can be moved about in if its server allows that. Music is fetched whole first. If the connection breaks, Bloodamp tries again for a while and then pauses, and Space has another go. Nothing is written to disk.

Fetching is done by Blood's own packages, so that's all Blood too. They're young, and their encryption hasn't been checked by outside experts: don't rely on it for anything secret. They only know TLS 1.3 and IPv4, so some older servers can't be reached.

The address of a radio station plays too, or that of the `.pls` or `.m3u` file that most stations offer. If that has one station on several servers, Bloodamp takes the first that works. If it has several songs or stations, they're all added to the list. Stations can send MP3, MP2, AAC, AAC+ (HE-AAC), or Vorbis, Opus or FLAC in Ogg, and the window shows what they say is on.

What a station sent stays in memory for a while: about an hour of one with 128 kbps, and less of one with more. So you can go back in it with the arrow keys or the bar, and `0` goes to the start of what's there. The time on the right says how far behind you are, and you can go forward again until only a few seconds are left. Pause holds it for about as long, and goes on from where you were. Choosing the station again goes back to what's on now.

HLS streams (`.m3u8`) play as sound, whether they're on the air or finished. If one has several qualities, it takes the best without pictures, or else the sound of the smallest film. In a finished one you can jump anywhere, and one that's on the air is like a station.

## Other options

`--volume` and `--start` set how loud and where it begins, `--chip` says [whose video chip](#the-video-chip) to use, `--info` shows what files are, and `--wav OUT` decodes a song to a file, of up to 4 GB. `--help` lists them.

Songs with the same sample rate and number of channels follow each other without a gap. Others have a short pause between them.

## What it remembers

The volume, the video chip you chose, whether the statistics are shown, gold or red in `i`, your favorite folders and the last one in the browser are there again the next time. `--volume` and `--chip` only count for that one time. They're in a text file, which you can change while Bloodamp isn't running, or delete to begin anew:

- Linux: `~/.config/bloodamp/settings.txt`, or in `$XDG_CONFIG_HOME`
- macOS: `~/Library/Application Support/Bloodamp/settings.txt`
- Windows: `%APPDATA%\Bloodamp\settings.txt`

## The video chip

Most computers have a chip that decodes films, and Bloodamp uses it through [Angiogram](https://github.com/sithtoast/angiogram) for these:

| | H.264 | H.265 | VP9 | AV1 |
| --- | --- | --- | --- | --- |
| macOS | yes, unless it's interlaced | yes | no | yes, from the M3 on |
| Linux with NVIDIA | yes | yes | yes | yes |
| Linux with AMD or Intel | yes, unless it's interlaced | yes | yes | yes |
| Windows | yes, unless it's interlaced | yes | yes | yes |

It also depends on the chip: older ones know fewer kinds. The processor decodes everything else, such as VP8, MPEG-4 and VC-1. While the chip does it, a label with the sign of a chip and its maker's name and colour is beside the film's controls: green for NVIDIA, red for AMD, blue for Intel and light grey for Apple.

With several chips on Linux or Windows, the first that can decode a film does it. On Linux, NVIDIA's comes first. `--chip amd`, `--chip intel` or `--chip nvidia` begins with another. `c` goes on to the next one while a film plays, from the same picture, and says what it's called. The picture may stop for a moment then. Bloodamp remembers what you chose with `c`. If that one can't decode a film, the first that can does, and if none can, `c` says so.

The pictures should be the same either way. For H.264 and H.265, the processor decodes the first one too, and does the whole film if they differ. It also goes on, from the same picture, if the chip fails or a part of the film is damaged. On Windows, the chips don't say when a part of an H.264 or H.265 film is damaged, so the damage is shown until the next keyframe, which is mostly a few seconds. With an AMD chip there, some pictures can also be wrong if two or more films in AV1 play at once, and in rare cases after damaged H.264. HDR is still brought down to what a common screen shows by the processor, so a 4K film with HDR gains less than others.

This is new. It was tried with real chips on a Mac, and on Linux and Windows 11 with one from Intel and one from AMD (a Radeon RX 7900 XTX), for all four kinds and for changing from one to the other. With NVIDIA, Bloodamp was only tried on Linux, with a stand-in for the driver. On Windows, Angiogram by itself was tried with a GeForce RTX 5090, 5070 and 3090 Ti, and decoded all four kinds right.

## Windows

`tools/build-windows` tests and builds the Windows version from WSL. The top of the script says what it needs. It makes two programs, which are the same but for one mark in the file:

- `bloodamp.exe` opens the window, with the browser if no files are named. Files can be dropped on its icon too.
- `bloodamp-console.exe` is for a command prompt, where it can print what `--info`, `--wav` and `--help` have to say. It plays in the window as well: there's no player in the terminal on Windows.

Films are drawn by the graphics chip, through Vulkan, which comes with the drivers of most chips. [Ferritin](https://github.com/sithtoast/ferritin) calls it, and is Blood too. On a PC without it, or if the chip fails or can't draw a window that large, the processor draws them, with the same result.

Neither is signed, so Windows may warn before it runs a copy that was downloaded.

## Linux

The graphics chip draws the window here too, through Vulkan and [Ferritin](https://github.com/sithtoast/ferritin), if there's a driver for it. If there's none, if the only one draws with the processor as `llvmpipe` does, or if the chip fails or can't draw a window that large, the processor draws it as before, with the same result.

This is new. So far it was tried with one real chip, from NVIDIA, and with `llvmpipe`, for tests. For such a test, set `BLOODAMP_CHIP=1`, and Bloodamp takes any driver.

## macOS

`tools/build` makes `./bloodamp`, which plays in the terminal or, with `--window`, in a window of its own, as on Linux. It needs Blood 0.0.22, which its installer puts in `~/.blood`, and Xcode's Command Line Tools. Films are drawn with [Ferritin](https://github.com/sithtoast/ferritin), which calls Metal and is Blood too. `tools/build` fetches that the first time. The green button gives any window a screen of its own, and `f` does so for a film.

The menu bar has what the keys do too: opening files and web addresses, the playback, a film's sounds and subtitles, and the list beside a film. The commonest have keys with Command there, which work wherever the keys on their own go at the time.

`tools/build-mac` tests, and builds `Bloodamp.app` and the download with it, which it puts in `dist`. The app always opens the window, with the browser if it isn't given files. Open With in the Finder offers it for all the files it plays, and it takes files that are dropped on its icon. It doesn't ask to be the app that they open with, but macOS may still pick it for tracker music (MOD, S3M, XM and IT), which few other apps name. Get Info in the Finder changes that.

The first time Bloodamp looks in Desktop, Documents, Downloads or another disk, macOS asks whether it may. If you say no, it can still play a file that you open from the Finder there, but won't find the subtitles beside it.

An app you build yourself has a signature without a name. That's enough on the Mac that built it, but others refuse it until you allow it in System Settings, under Privacy & Security. The top of the script says how to sign it with a certificate from Apple and have it notarized.

## What it needs

- Windows 10 (version 1703) or later, macOS 15 or later on Apple silicon, or Linux as follows

- Linux with PulseAudio, or PipeWire's version of it. WSL has this built in.
- For the window: an X display, which Wayland desktops offer through Xwayland, and any common TrueType font
- For the graphics chip to draw the window on Linux: a driver with Vulkan 1.1, `libvulkan.so.1` and `libxcb.so.1`. It works without them too.
- To build on Linux: Blood 0.0.22, which `tools/env` expects in `~/.local/blood`

## What it doesn't do yet

- From the web: pages such as YouTube's, addresses that need a password, and subtitles. Of streams in pieces, DASH, and the pictures in HLS.
- Radio stations that send FLAC without Ogg around it.
- An equalizer
- The rarer kinds of AAC (Main, LTP, xHE-AAC), and bare AAC files (.aac), though stations that send the same are played.
- Bare files of the sound that films have (.ac3, .eac3, .dts, .thd)
- The moving sounds of Atmos and DTS:X. Such films play as the 5.1 or 7.1 that's in them too.
- On macOS, changing from surround loudspeakers to headphones during a film isn't tested. If speech becomes quiet, quit Bloodamp and open the film again.
- DTS beyond its core where that isn't lossless: DTS-HD High Resolution and DTS 96/24 play at the core's quality. DTS Express isn't played at all.
- What E-AC-3 does against the hiss before sudden sounds: such spots sound as they would without it
- AV1 in the form for pictures with a freely chosen part to look at (large-scale tiles). Of films stored in several sizes at once, the largest is shown.
- Opus with more than 8 channels, or with channels that stand for directions rather than loudspeakers (ambisonics)
- H.264 with more than 8 bits a colour, with colour at more than half size (4:2:2 and 4:4:4), or in the slice arrangements that hardly anything but video calls used
- H.265 with colour at more than half size, and Dolby Vision that has no HDR10 or HLG beneath it (profile 5), whose colours come out wrong
- AVI and WMV files, whatever is in them, and pictures in DivX 3 or WMV3 (VC-1 of the simple and main profile)
- A picture as bright as an HDR screen could show it
- MP4 films that are locked (DRM) or that were never finished. Of those edited together from several stretches, only the first starts where it should.
- Every 4K film without a hitch. Without a video chip, H.264 pictures are decoded on one processor core: at 1080p that takes a new computer 7 to 18 ms a picture. So are MPEG-4 and VC-1, at about 7 ms. H.265 uses all cores: 4K takes one with 24 of them about 7 ms, or 9 with HDR. VP9 does too, and takes 3 to 4 ms, and AV1 about 6 or 7.
- Subtitles that are pictures, as on Blu-rays and DVDs. The list shows them, but they can't be picked. Styled ones (ASS) show as plain text: of their looks, only slanted letters and a place at the top are kept. Beside a film, only `.srt` files are found.
- Subtitles in scripts written from right to left, such as Arabic and Hebrew, or whose letters join or stack, such as Hindi and Thai: they come out wrong
- Showing pictures in step with the screen's refresh, so fast movement can tear
- Ogg Vorbis with "floor 0", which only the earliest encoders wrote
- S3M files for AdLib cards. In a song that mixes both, only the sampled instruments are heard.
- MOD files with 15 samples, or without a known mark, and XM files from before FastTracker 2.04
- MP2 and MP3 files that change sample rate partway: only the parts at the first rate are played
- Tracker music sounds close to other players, not the same: they all differ in small ways. Songs that rely on a tracker's odder habits can be off.
- In the window: kerning, and scripts written from right to left. Letters that no font at hand has show as boxes.
- A film takes up to 96 MB of memory for what's read ahead of it and what was just seen
- Music files are read into memory whole, so a very large WAV takes as much memory as its size

## Layout

- `src/sound.blood`, `desk.blood`, `wait.blood`: the sound output, the window and waiting for either, on all systems. On Linux they use `pulse.blood` and `x11.blood`, on Windows `wave.blood` and `glass.blood`, and on macOS `queue.blood` and `cocoa.blood`. `win.blood` and `mac.blood` list the functions of Windows and macOS that are called.
- Sound comes from [Korotkoff](https://github.com/sithtoast/korotkoff), and DTS, TrueHD and MLP from [Korotkoff LGPL](https://github.com/sithtoast/korotkoff-lgpl). Both are packages that began as the decoders here. `src/song.blood` picks the decoder for a file, and `save.blood` writes what comes out to a file.
- `src/tracker.blood`: what the four tracker formats have in common. `tracker_load.blood` reads MOD and S3M, `tracker_xm.blood` XM and `tracker_it.blood` IT. `tracker_play.blood` plays the notes and `tracker_mix.blood` mixes them.
- `src/window.blood`: the window's layout, drawing and mouse. `spectrum.blood` works out the bars, `canvas.blood` draws shapes, and `font.blood` reads fonts.
- MKV, WebM, MP4 and MOV files are opened by [Cannula](https://github.com/sithtoast/cannula), a package that began as the readers here. It takes the packets of pictures, sound and subtitles out, and `src/film.blood` plays the sound in them.
- `src/far.blood`: files on the web, which everything else reads as if they were on this machine, and films on this machine, which are read ahead the same way. `scout.blood` opens both in the background, so the player never waits.
- `src/air.blood`: the sound of radio stations and HLS, read as it's played. `pieces.blood` reads what an HLS stream says about its pieces, and unlocks them, and `pages.blood` takes Ogg apart as it comes.
- `src/words.blood`: subtitles, from films and `.srt` files. `tracks.blood` decides which sound and subtitles a film starts with, `tongue.blood` knows the names of languages, and `window_tracks.blood` shows the menu and draws the subtitles. `window_badges.blood` draws the labels beside a film's controls.
- `src/about.blood`: the version, and those of the packages. A test fails if `package.blood` or `package.lock` says otherwise. `window_about.blood` shows them, and `trinity.blood` draws the packages' sign.
- Pictures come from [Angiogram](https://github.com/sithtoast/angiogram), a package that began as the decoders here. Its `src/h264.blood`, `h265.blood`, `vp8.blood`, `vp9.blood`, `av1.blood`, `mpeg4.blood` and `vc1.blood` are where to start reading.
- `src/older.blood` puts MPEG-4 and VC-1 pictures in the order they're shown, works out when that is, and hands them to `src/whole.blood`. That makes whole pictures of interlaced ones, for H.264 too: one for each of the two moments in them.
- `src/settings.blood`: what's remembered from one time to the next
- `src/browse.blood`: what's in folders, and what a drag brought. `finder.blood` looks into them in the background, and `window_browse.blood` shows it. `lists.blood` reads and writes playlists.
- `src/chip.blood` has the video chip decode a film, and says when it can't go on. `stats.blood` makes the lines of the statistics, and `window_stats.blood` draws them.
- `src/reel.blood` decodes pictures in the background, `show.blood` picks the one to show by the sound that's heard, and `paint.blood` scales and colours it. `metal.blood` has the graphics chip do that, with the same numbers, and draws the rest of the window over it. Its shader is there twice: as text for Metal, and as numbers for Vulkan, which `spirv-as` makes from `metal.spvasm`. Without a chip that Metal or Vulkan can use, `paint.blood` does it there too.
- `src/player.blood`, `screen.blood`, `main.blood`: the player, the terminal and the command line
- `tools/pack` tests, builds and packs the downloads for Linux and Windows from WSL, and `tools/build-mac` the app and the download for macOS on a Mac. `tools/readme-*.txt` become their `README.txt`, and `CHANGELOG.md` says what's new.

## Tests

`tools/env blood test` runs the unit tests, once `tools/build` or `blood pkg fetch` has fetched what they need, `tools/build-windows` runs them on Windows, and on macOS it's just `blood test`, which `tools/build-mac` runs too. `tools/check.py` compares the decoders with libFLAC, LAME, mpg123, libvorbis and libopenmpt, and needs all of them installed. `tools/check_vp8.py`, `tools/check_vp9.py` and `tools/check_av1.py` compare every picture of the official VP8, VP9 and AV1 test files, `tools/check_h264.py` and `tools/check_h265.py` do the same for H.264 and H.265, `tools/check_mpeg4_vc1.py` compares MPEG-4, VC-1 and interlaced H.264 films with FFmpeg, `tools/check_aac.py` compares sound with the official AAC test files, `tools/check_alac.py` compares every sample of ALAC files that FFmpeg and macOS make, `tools/check_opus.py` does so for Opus by the rules of its standard, `tools/check_ac3.py` compares AC-3 with libavcodec, and `tools/check_film_sound.py` does so for DTS, TrueHD and MLP, and compares E-AC-3 with sound that comes with test files. Each says where to get the files it needs.

## Credits

The MP3 decoder follows [minimp3](https://github.com/lieff/minimp3), and its tables are converted from there. minimp3 is in the public domain (CC0 1.0).

The VP8 decoder follows RFC 6386, and its tables come from the reference decoder there. The AC-3 and E-AC-3 decoders and their tables follow ETSI TS 102 366. The AAC code tables come from VisualOn's encoder, vo-aacenc, and those for the high tones of HE-AAC from Ittiam's decoder, libxaac. The VP9 decoder and its tables follow the VP9 Bitstream & Decoding Process Specification, and those for AV1 the AV1 Bitstream & Decoding Process Specification by the Alliance for Open Media. The ALAC decoder does what [Apple's own](https://github.com/macosforge/alac) does, which is open under the Apache License 2.0. HLS follows RFC 8216. The Opus decoder follows RFC 6716 with the corrections of RFC 8251, and its tables come from the reference decoder there. [THIRD-PARTY.md](THIRD-PARTY.md) has the licences of the tables from VP8, VP9, Opus, AAC and AV1, and the notice for ALAC.

The DTS decoder follows ETSI TS 102 114, which leaves out some tables and the exact form of others. Those come from libavcodec, a part of [FFmpeg](https://ffmpeg.org). TrueHD has no complete public standard, so that decoder does what FFmpeg's does. THIRD-PARTY.md says what was taken, and under which licence. DTS and Dolby are trademarks of their owners, who have nothing to do with this project.

The H.264 and H.265 decoders follow Recommendations ITU-T H.264 and H.265, and their tables come from there. MPEG-4 follows ISO/IEC 14496-2, and VC-1 SMPTE ST 421:2013. Patents may still cover H.264, H.265 and VC-1 in some countries, which matters mostly to those who sell or hand out players.

## Licence

Copyright (C) 2026 William Holt

Bloodamp is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It comes without any warranty. [LICENSE](LICENSE) has the full text.

Some parts come from others, under licences that allow this. [THIRD-PARTY.md](THIRD-PARTY.md) has their notices, and [PATENTS-AV1.txt](PATENTS-AV1.txt) the Alliance for Open Media's patent licence for AV1. Whoever hands out a built program has to pass all of these on with it, the folder `licenses` too, and offer the source code it was built from.
