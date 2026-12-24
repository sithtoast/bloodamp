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

`src/opus_tables.blood` has the tables of numbers from the reference decoder in [RFC 6716](https://www.rfc-editor.org/rfc/rfc6716). `opus_voice.blood`, `opus_fill.blood`, `opus_share.blood`, `opus_bands.blood`, `opus_music.blood` and `opus_guess.blood` are written in Blood after its code, so they come under its licence too:

> Copyright 1994-2011 IETF Trust, Xiph.Org, Skype Limited, Octasic,
>                     Jean-Marc Valin, Timothy B. Terriberry,
>                     CSIRO, Gregory Maxwell, Mark Borgerding,
>                     Erik de Castro Lopo. All rights reserved.
>
> This file is extracted from RFC6716. Please see that RFC for additional
> information.
>
> Redistribution and use in source and binary forms, with or without
> modification, are permitted provided that the following conditions
> are met:
>
> - Redistributions of source code must retain the above copyright
> notice, this list of conditions and the following disclaimer.
>
> - Redistributions in binary form must reproduce the above copyright
> notice, this list of conditions and the following disclaimer in the
> documentation and/or other materials provided with the distribution.
>
> - Neither the name of Internet Society, IETF or IETF Trust, nor the
> names of specific contributors, may be used to endorse or promote
> products derived from this software without specific prior written
> permission.
>
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
> ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
> LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
> A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER
> OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
> EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
> PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
> PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF
> LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING
> NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
> SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

The tables in `src/av1_tables.blood`, and the small ones in the other files whose names start with `av1`, come from the [AV1 Bitstream & Decoding Process Specification](https://aomediacodec.github.io/av1-spec/):

> Copyright 2018, The Alliance for Open Media
>
> Licensing information is available at http://aomedia.org/license/
>
> The MATERIALS ARE PROVIDED "AS IS." The Alliance for Open Media, its members,
> and its contributors expressly disclaim any warranties (express, implied, or
> otherwise), including implied warranties of merchantability, non-infringement,
> fitness for a particular purpose, or title, related to the materials. The
> entire risk as to implementing or otherwise using the materials is assumed by
> the implementer and user. IN NO EVENT WILL THE ALLIANCE FOR OPEN MEDIA, ITS
> MEMBERS, OR CONTRIBUTORS BE LIABLE TO ANY OTHER PARTY FOR LOST PROFITS OR ANY
> FORM OF INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES OF ANY
> CHARACTER FROM ANY CAUSES OF ACTION OF ANY KIND WITH RESPECT TO THIS
> DELIVERABLE OR ITS GOVERNING AGREEMENT, WHETHER BASED ON BREACH OF CONTRACT,
> TORT (INCLUDING NEGLIGENCE), OR OTHERWISE, AND WHETHER OR NOT THE OTHER MEMBER
> HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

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
