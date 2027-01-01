# From the web

[Back to the README](../README.md)

- [Files](#files)
- [Radio stations](#radio-stations)
- [HLS](#hls)

## Files

An address has to be that of the file itself, starting with `https://` or `http://`. The page around it won't do. A film starts as soon as its beginning is there, and can be moved about in if its server allows that. Music is fetched whole first. If the connection breaks, Bloodamp tries again for a while and then pauses, and Space has another go. Nothing is written to disk.

Fetching is done by Blood's own packages, so that's all Blood too. They're young, and their encryption hasn't been checked by outside experts: don't rely on it for anything secret. They only know TLS 1.3 and IPv4, so some older servers can't be reached.

## Radio stations

The address of a radio station plays too, or that of the `.pls` or `.m3u` file that most stations offer. If that has one station on several servers, Bloodamp takes the first that works. If it has several songs or stations, they're all added to the list. Stations can send MP3, MP2, AAC, AAC+ (HE-AAC), or Vorbis, Opus or FLAC in Ogg, and the window shows what they say is on.

What a station sent stays in memory for a while: about an hour of one with 128 kbps, and less of one with more. So you can go back in it with the arrow keys or the bar, and `0` goes to the start of what's there. The time on the right says how far behind you are, and you can go forward again until only a few seconds are left. Pause holds it for about as long, and goes on from where you were. Choosing the station again goes back to what's on now.

## HLS

HLS streams (`.m3u8`) play as sound, whether they're on the air or finished. If one has several qualities, it takes the best without pictures, or else the sound of the smallest film. In a finished one you can jump anywhere, and one that's on the air is like a station.
