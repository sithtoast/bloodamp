# Third-party material

Bloodamp as a whole is Copyright (C) 2026 William Holt and under the GNU General Public License, version 3 or later, which is in [LICENSE](LICENSE). These parts of it come from others, and their notices have to stay with it.

Pictures are decoded by [Angiogram](https://github.com/sithtoast/angiogram), which every version has in it. Its `vp8_tables.blood` has the tables of numbers from the reference decoder in [RFC 6386](https://www.rfc-editor.org/rfc/rfc6386), which come under this licence:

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

The tables in its `vp9_tables.blood`, and the small ones in `vp9_head.blood` and `vp9_read.blood`, follow the [VP9 Bitstream & Decoding Process Specification](https://storage.googleapis.com/downloads.webmproject.org/docs/vp9/vp9-bitstream-specification-v0.7-20170222-draft.pdf), which is Copyright (C) 2017 Google, Inc. and names no licence. The numbers are also in [libvpx](https://chromium.googlesource.com/webm/libvpx/), Google's own decoder, which comes under this licence:

> Copyright (c) 2010, The WebM Project authors. All rights reserved.
>
> Redistribution and use in source and binary forms, with or without
> modification, are permitted provided that the following conditions are
> met:
>
>   * Redistributions of source code must retain the above copyright
>     notice, this list of conditions and the following disclaimer.
>
>   * Redistributions in binary form must reproduce the above copyright
>     notice, this list of conditions and the following disclaimer in
>     the documentation and/or other materials provided with the
>     distribution.
>
>   * Neither the name of Google, nor the WebM Project, nor the names
>     of its contributors may be used to endorse or promote products
>     derived from this software without specific prior written
>     permission.
>
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
> "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
> LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
> A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
> HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
> SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
> LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
> DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
> THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
> (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
> OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

Google licenses its patents on VP8 and VP9 to everyone who makes, uses or hands out a decoder, on the terms of the [WebM Bitstream Specification License](https://www.webmproject.org/license/bitstream/).

Sound is decoded by [Korotkoff](https://github.com/sithtoast/korotkoff), which every version has in it. Its `opus_tables.blood` has the tables of numbers from the reference decoder in [RFC 6716](https://www.rfc-editor.org/rfc/rfc6716). `opus_voice.blood`, `opus_fill.blood`, `opus_share.blood`, `opus_bands.blood`, `opus_music.blood` and `opus_guess.blood` are written in Blood after its code, so they come under its licence too:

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

The tables in Angiogram's `av1_tables.blood`, and the small ones in its other files whose names start with `av1`, come from the [AV1 Bitstream & Decoding Process Specification](https://aomediacodec.github.io/av1-spec/):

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

Most of those numbers are also in [libaom](https://aomedia.googlesource.com/aom/), the Alliance's own decoder, which comes under this licence:

> Copyright (c) 2016, Alliance for Open Media. All rights reserved.
>
> Redistribution and use in source and binary forms, with or without
> modification, are permitted provided that the following conditions
> are met:
>
> 1. Redistributions of source code must retain the above copyright
>    notice, this list of conditions and the following disclaimer.
>
> 2. Redistributions in binary form must reproduce the above copyright
>    notice, this list of conditions and the following disclaimer in
>    the documentation and/or other materials provided with the
>    distribution.
>
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
> "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
> LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
> FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE
> COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
> INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,
> BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
> LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
> CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
> LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN
> ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
> POSSIBILITY OF SUCH DAMAGE.

The Alliance's members license their patents on AV1 to everyone who makes, uses or hands out a decoder, on the terms in [PATENTS-AV1.txt](PATENTS-AV1.txt). Those ask for that text to come with every copy, source or program.

Korotkoff's `aac_tables.blood` has the code and band tables from `aac_rom.c` of [vo-aacenc](https://sourceforge.net/projects/opencore-amr/files/vo-aacenc/), rearranged for decoding:

> Copyright 2003-2010, VisualOn, Inc.
>
> Licensed under the Apache License, Version 2.0. Its text is in [licenses/Apache-2.0.txt](licenses/Apache-2.0.txt).

Its `sbr_tables.blood` and `sides_tables.blood` have the code tables, the window and the noise for HE-AAC from [libxaac](https://github.com/ittiam-systems/libxaac), rearranged:

> Copyright (C) 2018 The Android Open Source Project
>
> Originally developed and contributed by Ittiam Systems Pvt. Ltd, Bangalore
>
> Licensed under the Apache License, Version 2.0. Its text is in [licenses/Apache-2.0.txt](licenses/Apache-2.0.txt).

Its `alac.blood` is written in Blood, and works as [Apple's own decoder](https://github.com/macosforge/alac) does, which is open under the same license:

> Copyright (c) 2011 Apple Inc. All rights reserved.
>
> Licensed under the Apache License, Version 2.0. Its text is in [licenses/Apache-2.0.txt](licenses/Apache-2.0.txt).

DTS, TrueHD and MLP are decoded by [Korotkoff LGPL](https://github.com/sithtoast/korotkoff-lgpl), which every version has in it too. These numbers in it are copied from libavcodec, a part of [FFmpeg](https://ffmpeg.org):

- in `dts_tables.blood`: `GUESSES`, `HIGHS`, `LOW_EXACT`, `JOINT`, and the step tables and filters where the standard's rounding differs, from `dcadata.c`
- in `dts_turn.blood`: the constant tables of the transforms, from `dcadct.c`
- in `dts_lossless.blood`: `LIFTS`, from `dcadata.c`
- in `truehd.blood`: `NOISE`, from `mlpdec.c`

They were rewritten as Blood in 2026, some of them rearranged. No code was copied, but `truehd.blood` is written after what FFmpeg's decoder in `mlpdec.c` does. Those three files come under this licence:

> Copyright (C) 2004 Gildas Bazin (`dcadata.c`)\
> Copyright (c) 2006 Benjamin Larsson (`dcadata.c`)\
> Copyright (C) 2016 foo86 (`dcadct.c`)\
> Copyright (c) 2007-2008 Ian Caulfield (`mlpdec.c`)
>
> FFmpeg is free software; you can redistribute it and/or
> modify it under the terms of the GNU Lesser General Public
> License as published by the Free Software Foundation; either
> version 2.1 of the License, or (at your option) any later version.
>
> FFmpeg is distributed in the hope that it will be useful,
> but WITHOUT ANY WARRANTY; without even the implied warranty of
> MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
> Lesser General Public License for more details.

The rest of Korotkoff LGPL is Copyright (C) 2026 William Holt, and under the same licence. Its text is in [licenses/LGPL-2.1.txt](licenses/LGPL-2.1.txt). It lets what's under it become part of a program under the GNU General Public License, as Bloodamp is.

Angiogram, Korotkoff, [Cannula](https://github.com/sithtoast/cannula), which opens films, and [Ferritin](https://github.com/sithtoast/ferritin), which draws with Metal and Vulkan, are in every version. All four are under this licence:

> MIT License
>
> Copyright (c) 2026 William Holt
>
> Permission is hereby granted, free of charge, to any person obtaining a copy
> of this software and associated documentation files (the "Software"), to deal
> in the Software without restriction, including without limitation the rights
> to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
> copies of the Software, and to permit persons to whom the Software is
> furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all
> copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
> IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
> FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
> AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
> LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
> SOFTWARE.
