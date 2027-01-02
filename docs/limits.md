# What it doesn't do yet

[Back to the README](../README.md)

What is missing, what has a limit, and what to expect instead.

## From the web

- Pages such as YouTube's, addresses that need a password, and subtitles. Of streams in pieces, DASH, and the pictures in HLS.
- Radio stations that send FLAC without Ogg around it.

## Pictures

- AV1 in the form for pictures with a freely chosen part to look at (large-scale tiles). Of films stored in several sizes at once, the largest is shown.
- H.264 with more than 8 bits a colour, with colour at more than half size (4:2:2 and 4:4:4), or in the slice arrangements that hardly anything but video calls used
- H.265 with colour at more than half size, and Dolby Vision that has no HDR10 or HLG beneath it (profile 5), whose colours come out wrong
- AVI and WMV files, whatever is in them, and pictures in DivX 3 or WMV3 (VC-1 of the simple and main profile)
- A picture as bright as an HDR screen could show it
- MP4 films that are locked (DRM) or that were never finished. Of those edited together from several stretches, only the first starts where it should.
- Every 4K film without a hitch. Without a video chip, H.264 pictures are decoded on one processor core: at 1080p that takes a new computer 7 to 18 ms a picture. So are MPEG-4 and VC-1, at about 7 ms. H.265 uses all cores: 4K takes one with 24 of them about 7 ms, or 9 with HDR. VP9 does too, and takes 3 to 4 ms, and AV1 about 6 or 7.
- Showing pictures in step with the screen's refresh, so fast movement can tear
- A film takes up to 96 MB of memory for what's read ahead of it and what was just seen

## Subtitles

- Subtitles that are pictures, as on Blu-rays and DVDs. The list shows them, but they can't be picked. Styled ones (ASS) show as plain text: of their looks, only slanted letters and a place at the top are kept. Beside a film, only `.srt` files are found.
- Subtitles in scripts written from right to left, such as Arabic and Hebrew, or whose letters join or stack, such as Hindi and Thai: they come out wrong

## The sound of films

- The moving sounds of Atmos and DTS:X. Such films play as the 5.1 or 7.1 that's in them too.
- On macOS, changing from surround loudspeakers to headphones during a film isn't tested. If speech becomes quiet, quit Bloodamp and open the film again.
- DTS beyond its core where that isn't lossless: DTS-HD High Resolution and DTS 96/24 play at the core's quality. DTS Express isn't played at all.
- What E-AC-3 does against the hiss before sudden sounds: such spots sound as they would without it
- Bare files of the sound that films have (.ac3, .eac3, .dts, .thd)

## Music

- An equalizer
- Covers in the rare kinds of JPEG with arithmetic coding or 12 bits a colour
- The rarer kinds of AAC (Main, LTP, xHE-AAC), and bare AAC files (.aac), though stations that send the same are played.
- Opus with more than 8 channels, or with channels that stand for directions rather than loudspeakers (ambisonics)
- Ogg Vorbis with "floor 0", which only the earliest encoders wrote
- S3M files for AdLib cards. In a song that mixes both, only the sampled instruments are heard.
- MOD files with 15 samples, or without a known mark, and XM files from before FastTracker 2.04
- MP2 and MP3 files that change sample rate partway: only the parts at the first rate are played
- Tracker music sounds close to other players, not the same: they all differ in small ways. Songs that rely on a tracker's odder habits can be off.
- Music files are read into memory whole, so a very large WAV takes as much memory as its size

## The window

- Kerning, and scripts written from right to left. Letters that no font at hand has show as boxes.
