# Films

[Back to the README](../README.md)

What it shows about a film, its subtitles, and the video chip.

- [In the window](#in-the-window)
- [What a film is](#what-a-film-is)
- [Subtitles](#subtitles)
- [The video chip](#the-video-chip)

## In the window

A video fills the window, which takes on its size. The controls show while the mouse moves. In the terminal, only its sound is played.

There are buttons for these at the top right. The one with two lines of text shows all the audio tracks and subtitles to pick from, and is only there if a film has a choice.

## What a film is

At the bottom left, labels say whether the film is SD, HD (from 1280×720) or UHD (from 3840×2160), whether it's HDR, and what its sound is, such as TrueHD 7.1. A small window only shows those it has room for.

`t`, a click on one of those labels, or Film Statistics in the View menu on a Mac, shows more while the film plays: what its pictures and sound are, whether the video chip or the processor decodes it, and why the chip doesn't, if so. It also says how long a picture takes to decode and how much time there is for it, how many are ready ahead, how many were skipped, and which graphics chip draws them, if one does. The times are for the last few seconds, and skipped pictures are counted since the film was opened.

## Subtitles

An `.srt` file belongs to a film if it's in the same folder and has the same name, perhaps with a language after it: `Film.srt` or `Film.en.srt` for `Film.mkv`. Others can be dropped on the film. Subtitles start switched on if they're in a file with exactly the film's name, if the film says they translate its foreign parts, or if it says to show them and they're in another language than the sound. After that, what you choose goes for the next films too, until you quit.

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

This is new. It was tried with real chips on a Mac, and on Linux and Windows 11 with one from Intel and one from AMD (a Radeon RX 7900 XTX), for all four kinds and for changing from one to the other. On Linux, people report that it works with NVIDIA's chips, too. On Windows, nobody has said so yet. Angiogram by itself was tried with both: on Linux with a Quadro P2000, for all but AV1, which that chip doesn't know, and on Windows with a GeForce RTX 5090, 5070 and 3090 Ti, where it decoded all four kinds right.
