# Linux, Windows and macOS

[Back to the README](../README.md)

What each system needs, how to build Bloodamp there, and what to know.

- [Linux](#linux)
- [Windows](#windows)
- [macOS](#macos)

## Linux

It needs:

- Linux with PulseAudio, or PipeWire's version of it. WSL has this built in.
- For the window: an X display, which Wayland desktops offer through Xwayland, and any common TrueType font
- For the graphics chip to draw the window on Linux: a driver with Vulkan 1.1, `libvulkan.so.1` and `libxcb.so.1`. It works without them too.
- To build on Linux: Blood 0.0.30, which `tools/env` expects in `~/.local/blood-0.0.30`, or in `~/.local/blood`

`tools/build` makes `./bloodamp`, and fetches the packages that it needs the first time.

The graphics chip draws the window here too, through Vulkan and [Ferritin](https://github.com/sithtoast/ferritin), if there's a driver for it. If there's none, if the only one draws with the processor as `llvmpipe` does, or if the chip fails or can't draw a window that large, the processor draws it as before, with the same result.

This is new. So far it was tried with real chips from NVIDIA, AMD and Intel, and with `llvmpipe`, for tests. For such a test, set `BLOODAMP_CHIP=1`, and Bloodamp takes any driver.

## Windows

It needs Windows 10 (version 1703) or later.

`tools/build-windows` tests and builds the Windows version from WSL. The top of the script says what it needs. It makes two programs, which are the same but for one mark in the file:

- `bloodamp.exe` opens the window, with the browser if no files are named. Files can be dropped on its icon too.
- `bloodamp-console.exe` is for a command prompt, where it can print what `--info`, `--wav` and `--help` have to say. It plays in the window as well: there's no player in the terminal on Windows.

Films are drawn by the graphics chip, through Vulkan, which comes with the drivers of most chips. [Ferritin](https://github.com/sithtoast/ferritin) calls it, and is Blood too. On a PC without it, or if the chip fails or can't draw a window that large, the processor draws them, with the same result.

Neither is signed, so Windows may warn before it runs a copy that was downloaded.

## macOS

It needs macOS 15 or later on Apple silicon. From macOS 26 on, the controls lie on the system's own glass, and before that on dark panels.

### Build it

`tools/build` makes `./bloodamp`, which plays in the terminal or, with `--window`, in a window of its own, as on Linux. It needs Blood 0.0.30, which its installer puts in `~/.blood`, and Xcode's Command Line Tools. Films are drawn with [Ferritin](https://github.com/sithtoast/ferritin), which calls Metal and is Blood too. `tools/build` fetches that the first time.

`tools/build-mac` tests, and builds `Bloodamp.app` and the download with it, which it puts in `dist`. The app always opens the window, with the browser if it isn't given files. Open With in the Finder offers it for all the files it plays, and it takes files that are dropped on its icon. It doesn't ask to be the app that they open with, but macOS may still pick it for tracker music (MOD, S3M, XM and IT), which few other apps name. Get Info in the Finder changes that.

An app you build yourself has a signature without a name. That's enough on the Mac that built it, but others refuse it until you allow it in System Settings, under Privacy & Security. The top of the script says how to sign it with a certificate from Apple and have it notarized.

### On a Mac

The green button gives any window a screen of its own, and `f` does so for a film.

The menu bar has what the keys do too: opening files and web addresses, the playback, a film's sounds and subtitles, and the list beside a film. The commonest have keys with Command there, which work wherever the keys on their own go at the time.

The first time Bloodamp looks in Desktop, Documents, Downloads or another disk, macOS asks whether it may. If you say no, it can still play a file that you open from the Finder there, but won't find the subtitles beside it.
