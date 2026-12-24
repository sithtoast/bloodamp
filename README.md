# Bloodamp

A music player for the terminal, written in [Blood](https://github.com/anomalyco/blood). The decoders are Blood too, and so is the code that talks to the sound server. The project contains no C code.

It plays:

- WAV, FLAC, MP3 and Ogg Vorbis, and FLAC in an Ogg file
- Tracker music: MOD, S3M, XM and IT

A file is recognized by what's in it, whatever its name. Folders are searched for the usual endings.

## Play

```sh
tools/build
./bloodamp FILE or FOLDER...
```

| Key | Does |
|---|---|
| Space | pause |
| Left, Right | back or forward 5 seconds |
| Up, Down | louder, softer |
| `n`, `b` | next, previous |
| `0` | start of the song |
| `q` | quit |

`--volume` and `--start` set where it begins, `--info` shows what files are, and `--wav OUT` decodes a song to a file. `--help` lists them.

Songs with the same sample rate and number of channels follow each other without a gap. Others have a short pause between them.

## What it needs

- Linux with PulseAudio, or PipeWire's version of it. WSL has this built in.
- To build: Blood 0.0.20, which `tools/env` expects in `~/.local/blood`

## What it doesn't do yet

- Opus, AAC, ALAC and other formats, playlists, an equalizer or a window
- FLAC with 32-bit samples
- Ogg Vorbis with "floor 0", which only the earliest encoders wrote
- S3M files for AdLib cards. In a song that mixes both, only the sampled instruments are heard.
- MOD files with 15 samples, or without a known mark, and XM files from before FastTracker 2.04
- MP3 files that change sample rate partway: only the parts at the first rate are played
- Tracker music sounds close to other players, not the same: they all differ in small ways. Songs that rely on a tracker's odder habits can be off.
- Files are read into memory whole, so a very large WAV takes as much memory as its size

## Layout

- `src/pulse.blood`: sound output
- `src/wav.blood`, `flac.blood`, `mp3.blood`, `mp3_frame.blood`: the decoders. `song.blood` picks one.
- `src/ogg.blood`, `vorbis.blood`, `vorbis_setup.blood`, `vorbis_block.blood`: Ogg files and Vorbis
- `src/tracker.blood`: what the four tracker formats have in common. `tracker_load.blood` reads MOD and S3M, `tracker_xm.blood` XM and `tracker_it.blood` IT. `tracker_play.blood` plays the notes and `tracker_mix.blood` mixes them.
- `src/tags.blood`: titles and artists
- `src/player.blood`, `screen.blood`, `main.blood`: the player, the terminal and the command line

## Tests

`tools/env blood test` runs the unit tests. `tools/check.py` compares the decoders with libFLAC, LAME, mpg123, libvorbis and libopenmpt, and needs all of them installed.

## Credits

The MP3 decoder follows [minimp3](https://github.com/lieff/minimp3), and its tables are converted from there. minimp3 is in the public domain (CC0 1.0).
