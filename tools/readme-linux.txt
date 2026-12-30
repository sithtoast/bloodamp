Bloodamp @VERSION@ for Linux
A player for music and films, written in Blood.

START
Open a terminal in this folder, and type one of these:

  ./bloodamp --window            the window, with a browser to pick files in
  ./bloodamp --window FILE...    the window, playing files or folders
  ./bloodamp FILE...             plays in the terminal, only the sound of films
  ./bloodamp --help              everything else

There's nothing to install, and you can keep the folder anywhere.

WHAT IT NEEDS
- A 64-bit Intel or AMD processor with AVX2, which most made since about 2015 have
- Ubuntu 22.04, Debian 12, Fedora 35 or anything newer
- PulseAudio, or PipeWire with its version of that, as most desktops have
- For the window: an X11 desktop, or a Wayland one with Xwayland, as nearly all have, and a common TrueType font
- If the graphics chip is to draw the window: its driver with Vulkan 1.1, and the libraries
  libvulkan.so.1 and libxcb.so.1. Without them the processor does it.
- If the video chip is to decode films: NVIDIA's driver, or a VA-API driver for AMD or Intel. Without one the
  processor does it. Fedora's own drivers for AMD and Intel leave out H.264 and H.265. RPM Fusion's have them.

