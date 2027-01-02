<img src="docs/banner.svg" width="100%" alt="Bloodamp plays music and films. Every decoder is written in Blood. For Linux, Windows and Mac, with nothing to install.">

<div align="center">

[`DOWNLOAD`](https://github.com/sithtoast/bloodamp/releases) &nbsp; [`PLAYING`](docs/playing.md) &nbsp; [`FILMS`](docs/films.md) &nbsp; [`SYSTEMS`](docs/systems.md) &nbsp; [`DEVELOPMENT`](docs/development.md) &nbsp; [`CHANGELOG`](CHANGELOG.md)

</div>

Bloodamp plays music in the terminal, and music and films in a window. It's written in [Blood](https://blood-lang.org). The decoders are Blood too, and so is the code that plays the sound, opens the window and draws the letters.

- **It knows a file by what's in it**, whatever its name. Name a folder, and it finds what it can play in there.
- **The video chip decodes films** where it can. Where it can't, or stops on the way, the processor goes on from the same picture.
- **It plays from the web, too:** files, radio stations and HLS streams. You can go back to what a station just played.
- **There's nothing to install.** It's a folder that you unpack.

## PLAY

[Download it](https://github.com/sithtoast/bloodamp/releases) for Linux, Windows or macOS, and unpack the whole folder. `README.txt` in it says how to start.

Or build it on Linux or a Mac, with Blood 0.0.30. [Systems](docs/systems.md) says what else that needs, and how to build it for Windows.

```sh
tools/build
./bloodamp --window FILE, FOLDER or WEB ADDRESS...
```

Without `--window` it plays in the terminal, and only the sound of films.

| Key | Does |
|---|---|
| Space | pause |
| Left, Right | back or forward 5 seconds |
| Up, Down | louder, softer |
| `n`, `b` | next, previous. In music and audiobooks with [chapters](docs/playing.md#audiobooks-and-chapters), that's the chapter. |
| `]`, `[` | next and previous chapter, in films too |
| `0` | start of the song |
| `r` | [shuffles](docs/playing.md#the-list) the list, and puts it back in order |
| `q` | quit |

And in the window:

| Key | Does |
|---|---|
| `o` | opens the [browser](docs/playing.md#the-browser), to pick files and folders |
| `u` | goes to the box for a web address or the path of a folder |
| `p` | saves the list as a [playlist](docs/playing.md#playlists), or adds it to one |
| `i` | says which version this is, and what it's made with |

| With a film | Does |
|---|---|
| `f`, or a double click | full screen and back. Esc also leaves it. |
| `v` | shows the list of songs beside the picture, and hides it again |
| `s` | the next subtitles, or none |
| `a` | the next audio track. This works in the terminal too. |
| `t` | shows [statistics](docs/films.md#what-a-film-is) about the film on the picture, and hides them again |
| `c` | has the next video chip decode the film, if there are several |

## WHAT IT PLAYS

| Kind | What |
|---|---|
| **Music** | WAV, FLAC, MP2, MP3, Opus and Ogg Vorbis, and FLAC in an Ogg file |
| **M4A** | AAC, HE-AAC or Apple Lossless (ALAC), also as iPhone ringtones (.m4r) and audiobooks (.m4b) |
| **Tracker music** | MOD, S3M, XM and IT |
| **Films** | MP4, QuickTime (.mov), WebM and Matroska (.mkv) |
| **Their pictures** | H.264, H.265 (HEVC), VP8, VP9, AV1, MPEG-4 (Xvid, DivX) and VC-1. H.265, VP9 and AV1 can have up to 12 bits a colour. HDR films (HDR10 and HLG) are brought down to what a common screen shows. |
| **Their sound** | AAC (HE-AAC too), MP2, MP3, FLAC, Vorbis, Opus, AC-3 (Dolby Digital), E-AC-3 (Dolby Digital Plus), DTS, DTS-HD Master Audio, TrueHD and MLP, with up to 7.1 channels |
| **Subtitles** | text in MP4 and Matroska films, and `.srt` files beside them |
| **Playlists** | M3U and PLS, and the XML that Apple's Music exports |
| **From the web** | files, radio stations, and the sound of HLS streams |

## THE VIDEO CHIP

<img src="docs/chips.svg" width="100%" alt="What the video chip decodes on a Mac, on Linux with NVIDIA, on Linux with AMD or Intel, and on Windows. The table below says the same.">

<details>
<summary>The same as a table</summary>
<br>

| | Mac | Linux, NVIDIA | Linux, AMD or Intel | Windows |
|---|:---:|:---:|:---:|:---:|
| H.264 | chip | chip | chip | chip |
| H.265 | chip | chip | chip | chip |
| AV1 | chip, from the M3 on | chip | chip | chip |
| VP9 | Blood | chip | chip | chip |
| VP8, MPEG-4, VC-1 | Blood | Blood | Blood | Blood |

</details>

*Chip* means the video chip, if it and its driver can do it. *Blood* means the decoders in Blood, on the processor. Interlaced H.264 only goes to NVIDIA's chips on Linux. A label beside the film's controls says whose chip it is. [The video chip](docs/films.md#the-video-chip) has what to watch for, how to choose between several, and what was tried with a real one.

The graphics chip draws the window as well, with Metal on a Mac and with Vulkan elsewhere. Without one, the processor does it, with the same result.

## FROM THE WEB

Give it the address of the file itself, of a radio station, or of an HLS stream. A film starts as soon as its beginning is there, and nothing is written to disk. [From the web](docs/web.md) has the details.

> [!WARNING]
> Fetching is done by Blood's own packages. They're young, and their encryption hasn't been checked by outside experts: don't rely on it for anything secret.

## WHAT IT NEEDS

| System | Needs |
|---|---|
| Linux | PulseAudio or PipeWire. For the window, an X display, which Wayland desktops offer too, and any common TrueType font. |
| Windows | Windows 10 (version 1703) or later |
| macOS | macOS 15 or later on Apple silicon |

The downloads for Linux and Windows need an Intel or AMD processor with AVX2, which most made since about 2015 have. [Systems](docs/systems.md) has what the graphics chip needs on Linux, and what to know on each of them.

## WHAT IT CAN'T DO

- **Show HDR** as bright as an HDR screen could.
- **Show the pictures of HLS streams**, or play DASH, or pages such as YouTube's.
- **Play films that are locked** (DRM), or AVI and WMV files.
- **Show subtitles that are pictures**, as on Blu-rays and DVDs, or those in scripts such as Arabic, Hebrew, Hindi and Thai.
- **Change the sound** with an equalizer.

That's only what most people would miss. [What it doesn't do yet](docs/limits.md) has all of it.

## MADE WITH

Each of these is a package of its own, which other programs can use too:

- [Angiogram](https://github.com/sithtoast/angiogram) decodes the pictures.
- [Korotkoff](https://github.com/sithtoast/korotkoff) decodes the sound, and [Korotkoff LGPL](https://github.com/sithtoast/korotkoff-lgpl) DTS, TrueHD and MLP.
- [Ferritin](https://github.com/sithtoast/ferritin) draws with Metal and Vulkan.
- [Cannula](https://github.com/sithtoast/cannula) opens MKV, WebM, MP4 and MOV files.

Bloodamp itself contains no C code. Angiogram has a little on Linux and Windows, where it passes calls on to the video chip's driver.

## LICENCE

Copyright (C) 2026 William Holt

Bloodamp is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It comes without any warranty. [LICENSE](LICENSE) has the full text.

Some parts come from others, under licences that allow this. [THIRD-PARTY.md](THIRD-PARTY.md) has their notices, and [PATENTS-AV1.txt](PATENTS-AV1.txt) the Alliance for Open Media's patent licence for AV1. Whoever hands out a built program has to pass all of these on with it, the folder `licenses` too, and offer the source code it was built from.

[Where it comes from](docs/development.md#where-it-comes-from) says which standards the decoders follow, and whose work they build on. Patents may still cover H.264, H.265 and VC-1 in some countries. DTS and Dolby are trademarks of their owners, who have nothing to do with this project.
