# Third-party material

`src/vp8_tables.blood` has the tables of numbers from the reference decoder in [RFC 6386](https://www.rfc-editor.org/rfc/rfc6386), which come under this licence:

> Copyright (c) 2010, 2011, Google Inc.  All rights reserved.
>
> Redistribution and use in source and binary forms, with or without
> modification, are permitted provided that the following conditions
> are met:
>
> - Redistributions of source code must retain the above copyright
>    notice, this list of conditions and the following disclaimer.
>
> - Redistributions in binary form must reproduce the above copyright
>    notice, this list of conditions and the following disclaimer in
>    the documentation and/or other materials provided with the
>    distribution.
>
> - Neither the name of Google nor the names of its contributors may
>    be used to endorse or promote products derived from this software
>    without specific prior written permission.
>
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
> "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
> LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
> A PARTICULAR PURPOSE ARE DISCLAIMED.  IN NO EVENT SHALL THE COPYRIGHT
> HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
> INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,
> BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS
> OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED
> AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
> LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY
> WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
> POSSIBILITY OF SUCH DAMAGE.

`src/aac_tables.blood` has the code and band tables from `aac_rom.c` of [vo-aacenc](https://sourceforge.net/projects/opencore-amr/files/vo-aacenc/), rearranged for decoding:

> Copyright 2003-2010, VisualOn, Inc.
>
> Licensed under the Apache License, Version 2.0. Its text is in [licenses/Apache-2.0.txt](licenses/Apache-2.0.txt).

These numbers are copied from libavcodec, a part of [FFmpeg](https://ffmpeg.org), which is under the GNU Lesser General Public License, version 2.1 or later:

- in `src/dts_tables.blood`: `GUESSES`, `HIGHS`, `LOW_EXACT`, `JOINT`, and the step tables and filters where the standard's rounding differs
- in `src/dts_turn.blood`: the constant tables of the transforms
- in `src/dts_lossless.blood`: `LIFTS`
- in `src/truehd.blood`: `NOISE`

No code was copied. `src/truehd.blood` is written anew, but after what FFmpeg's decoder does. Anyone who wants to publish Bloodamp should first settle what that licence asks for here.
