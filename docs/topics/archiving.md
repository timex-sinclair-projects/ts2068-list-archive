# Tape & library archiving (TAP/TZX)

*Software preservation and tape/library archiving — TAP/TZX, dumping collections, digitizing tapes.*

**120 threads · 1179 messages · 2020-08-08 → 2026-06-04**

Software preservation is one of the group's longest-running efforts, anchored by **Adam Trionfo** and **David Anderson** with steady help from **Ryan Gray**, **Larry Lorenson**, **Michael Hart**, **Jon**, **Carl Miles** and **Joe VandeZande**. The settled workflow recurs across nearly every thread: record both sides of a cassette as a raw **WAV** (decent level, mono is fine), then convert to **TZX/TAP** for emulators and modern hardware, and verify by loading on a real T/S 2068 or under emulation. The hard-won lesson is that standalone command-line converters (TZXTools, MAKETZX, the zx81stuff.org.uk "ZX81 Tape Converter," tzxwav) frequently choke on imperfect recordings while **FUSE's "Save As" is the most reliable fallback** because it adaptively re-tunes its decode parameters mid-load. The standard recipe: massage the WAV in **Audacity** until FUSE will load each piece, run a second FUSE instance with the tape-header-reading utility (from the Fort Worth user-group library tape) to recover auto-start lines and CODE addresses/lengths, then save back out clean. Several threads call out that **the TS2068 ear jack is "deaf"** — putting a powered speaker between the source and the EAR input is the routine fix when WAV-on-phone loaders fail.

For **ZX81/TS1000 audio** — which FUSE and Zesarux handle poorly — the recommended tools are **EightyOne** (its WAV viewer has load-time tweaking), Larry Lorenson's find of mvindahl's `zx81-dat-tape-reader` (which keys on the 3.2kHz frequency instead of amplitude, needs Node.js), `tape2wav` for one-shot .p-to-.tap conversion, and Tim Swenson / Ryan Gray's `zx81list.c` and `zx81-utils` for listing .P-file BASIC. Practical hardware tips recur: use a deck with a TONE control; insert a powered speaker before the EAR jack; and Carl Miles gave a primer on sticking to Type I "Normal Position" tapes for shoebox recorders, with the **Radio Shack Realistic Minisette-9** (and the GE 3-5361/3-5360 "Silver Signature" deck) being the closest commercial cousins to the original TS2020. Archived material is uploaded to **archive.org** and indexed on **timexsinclair.com**, with David adopting the **TOSEC naming convention** for filenames.

The biggest preservation wins were the wholesale digitizing of **user-group library tapes** — CATS Tapes 8 and 9, the Fort Worth TSUG tapes (FW-TSUG-II WAVs still being cleaned up by Michael Hart two years later, with the first seven files level-checked and posted to a shared Drive), and the multi-year "T/S 2068 Library Tape Archiving Process" thread (2022–2026). David's batch-archiving weekend ("A plethora of programs") recovered Tech-Draw, Sprites 2068, QED, PC-DRAW and Quicksilver Spectrum-to-2068 conversions. A standout human-interest strand is the **Dan Tandberg / Calliope Software** recovery: Adam tracked down the author of Starblasters/Timeblasters/Metagraphics/Rampager, drove to his house to collect surviving tapes (Mazeball turned out blank), partially disassembled Timeblasters (dz80 with LUA scripts; Larry Lorenson helped map ~4K of hidden machine code), and corresponded with Tandberg directly. Parallel oral-history hunts include Adam's outreach to the **New Mexico Timex circle** (Art Colgate, Ray Kingsley, Sinware, the QZX newsletter via Alex Burr), and Carl Miles unearthing his own 1985 **TS2068 Diagnostic Cartridge** sources — EXROM disassembly, hand-written Z80, Tasword help files — and scanning them in grayscale to two Dropbox parts.

Several threads drifted INTO archiving from other starting points: a "Help me fix a file in The Crown?" request became a deep TZX/TAP debugging clinic (Ryan Gray's tips on concatenating TAP files with `cat`/`copy /b` and `tzxmerge`); an "Adventures in .tap and .tzx" loading-failure thread ended on the "TS2068 is deaf, add a powered speaker" diagnosis; a Timex 1500 "LOAD\"\" yields strange lines" repair thread turned out to be insufficient EAR-input level, not a ULA fault, with David pointing the owner to `tape2wav` to convert .p files; and a "Print Byte Power from the Emulator" thread became Adam's recipe for routing ZEsarUX's virtual 2040 printer to an OCR text file (vs. EightyOne's BMP-only output), which Scott Lorincz and Adam used to argue for making "tape preservation" a recurring Zoom-meeting topic. A sobering subtext is media fragility: a large rescued trove came from **Jack Boatwright** ("the Indiana Jones of preserving Timex/Sinclair stuff"), who shipped boxes of tapes, disks and Oliger hardware to David after a garage fire destroyed most of his collection. Open problems remain: no fully reliable ZX81 audio path, no master list of what's archived vs. still needing work, and Ryan Gray's caution that bad machine translations or low-res scans, once published, can corrupt the historical record going forward.

## Key threads

- [Help me fix a file in The Crown?](https://ts2068.groups.io/g/main/message/5477) ([#5477 on groups.io](https://ts2068.groups.io/g/main/message/5477)) — Richest hands-on TAP/TZX debugging clinic: why FUSE out-loads standalone tools, plus Ryan Gray's recipes for concatenating and merging tape files.
- [T/S 2068 Library Tape Archiving Process](https://ts2068.groups.io/g/main/message/2455) ([#2455 on groups.io](https://ts2068.groups.io/g/main/message/2455)) — Flagship multi-year thread documenting the full record-to-WAV-to-TZX workflow on real user-group library tapes, with Michael Hart's FW-TSUG-II share.
- [A plethora of programs](https://ts2068.groups.io/g/main/message/3475) ([#3475 on groups.io](https://ts2068.groups.io/g/main/message/3475)) — David's batch-archiving weekend recovering Tech-Draw, Sprites 2068, QED and more, with Ryan's tape2wav/tzxtools chain and TOSEC naming.
- [Archiving "Timeblasters" by Calliope Software](https://ts2068.groups.io/g/main/message/3261) ([#3261 on groups.io](https://ts2068.groups.io/g/main/message/3261)) — Best of the Dan Tandberg recovery threads: archiving plus disassembly notes, capturing both the software and its author's story.
- [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) ([#2784 on groups.io](https://ts2068.groups.io/g/main/message/2784)) — Centers on the unsolved ZX81 audio problem and the frequency-based zx81-dat-tape-reader tool, with collaborative debugging to get it running.
- [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) ([#6591 on groups.io](https://ts2068.groups.io/g/main/message/6591)) — Carl Miles's 1985 TS2068 Diagnostic Cartridge source materials — EXROM disassembly, hand-written Z80, Tasword help — scanned and shared in two parts.
- [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) ([#2668 on groups.io](https://ts2068.groups.io/g/main/message/2668)) — Drifted into archiving from a loading-failure complaint, ending on the canonical "TS2068 is deaf — insert a powered speaker before the EAR jack" fix.
- [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) ([#961 on groups.io](https://ts2068.groups.io/g/main/message/961)) — Emulator-based preservation angle: ZEsarUX's virtual 2040 prints to OCR/text where EightyOne forces BMP, and the seed of a recurring "tape preservation" Zoom topic.
- [From Eric Johnson, by way of Jack Boatwright](https://ts2068.groups.io/g/main/message/6555) ([#6555 on groups.io](https://ts2068.groups.io/g/main/message/6555)) — Documents the large physical rescue of tapes and hardware after a garage fire, underscoring the media fragility behind the whole effort.
- [A couple tapes for you to play around with](https://ts2068.groups.io/g/main/message/2636) ([#2636 on groups.io](https://ts2068.groups.io/g/main/message/2636)) — CATS Library Tapes 8 and 9 digitization with concrete MAKETZX/WinTZX/EightyOne advice for cleaning marginal recordings.

## All threads (120)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Modems and Voice-Over-IP Lines](../threads/t/modems-and-voice-over-ip-lines-5281.md) 📎 | [84 💬](https://ts2068.groups.io/g/main/message/5281) | 2024-03-12 | Adam Trionfo |
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-22 | Adam Trionfo |
| ⭐ [Local Timex Users; was: I Have Unscanned Timex/Sinclair Books](../threads/t/local-timex-users-was-i-have-unscanned-timex-sinclair-books-87.md) 📎 | [56 💬](https://ts2068.groups.io/g/main/message/87) | 2022-06-07 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) [↳ #2754](https://ts2068.groups.io/g/main/message/2754) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-01-31 | Adam Trionfo |
| ⭐ [Demo Recording of Speech Synthesizer (2068)](../threads/t/demo-recording-of-speech-synthesizer-2068-1321.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/1321) | 2024-04-09 | Adam Trionfo |
| ⭐ [Archiving "Timeblasters" by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) 📎 | [37 💬](https://ts2068.groups.io/g/main/message/3129) | 2023-05-05 | Adam Trionfo |
| ⭐ [Archiving "Metagraphics" by Calliope Software](../threads/t/archiving-metagraphics-by-calliope-software-3128.md) 📎 | [35 💬](https://ts2068.groups.io/g/main/message/3128) | 2023-08-18 | Adam Trionfo |
| ⭐ [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| ⭐ [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-09 | Adam Trionfo |
| ⭐ [Archived "Starblasters" by Dan Tandberg](../threads/t/archived-starblasters-by-dan-tandberg-3061.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/3061) | 2023-05-16 | Adam Trionfo |
| ⭐ [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/2784) | 2024-07-18 | larry lorenson |
| ⭐ [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-14 | Adam Trionfo |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [A couple tapes for you to play around with](../threads/t/a-couple-tapes-for-you-to-play-around-with-2628.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2628) | 2023-01-09 | David Anderson |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-04 | David Anderson |
| ⭐ [From Eric Johnson, by way of Jack Boatwright](../threads/t/from-eric-johnson-by-way-of-jack-boatwright-6541.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/6541) | 2024-05-16 | David Anderson |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [Timex Newsletter Achiving](../threads/t/timex-newsletter-achiving-1368.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/1368) | 2022-05-04 | Adam Trionfo |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-16 | Adam Trionfo |
| ⭐ [Tilez [from Ryan's old tapes]](../threads/t/tilez-from-ryan-s-old-tapes-2627.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2627) | 2023-03-20 | Ryan Gray |
| ⭐ [Help with a wav file?](../threads/t/help-with-a-wav-file-3340.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/3340) | 2023-04-30 | Michael A. Druckenmiller |
| ⭐ [Typed in a 1K "Galaxian" game for fun tonight](../threads/t/typed-in-a-1k-galaxian-game-for-fun-tonight-7020.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7020) | 2024-09-16 | andy |
| ⭐ [Playing "Thief" by Ryan Gray](../threads/t/playing-thief-by-ryan-gray-2454.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2454) | 2022-12-18 | Adam Trionfo |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| ⭐ [Type-In Program Suggestions (Master List?)](../threads/t/type-in-program-suggestions-master-list-185.md) | [8 💬](https://ts2068.groups.io/g/main/message/185) | 2021-07-02 | Adam Trionfo |
| ⭐ [Ottawa-Hull usergroup newsletter indexed](../threads/t/ottawa-hull-usergroup-newsletter-indexed-135.md) | [8 💬](https://ts2068.groups.io/g/main/message/135) | 2021-07-01 | David Anderson |
| ⭐ [Do T/S 2068-Exclusive Type-In Games Exist? ;was: "Sorting TimexSinclair.com Prog](../threads/t/do-t-s-2068-exclusive-type-in-games-exist-was-sorting-timexs-7072.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7072) | 2024-09-27 | Adam Trionfo |
| ⭐ [High resolution scans of SYNC available](../threads/t/high-resolution-scans-of-sync-available-8858.md) | [7 💬](https://ts2068.groups.io/g/main/message/8858) | 2025-12-29 | David Anderson |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [A breakthrough!](../threads/t/a-breakthrough-3936.md) | [6 💬](https://ts2068.groups.io/g/main/message/3936) | 2023-06-30 | David Anderson |
| ⭐ [Example of using Audacity](../threads/t/example-of-using-audacity-2548.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2548) | 2023-01-19 | Richard Burt |
| ⭐ [I give you Space War and Star Trek](../threads/t/i-give-you-space-war-and-star-trek-2239.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2239) | 2022-10-27 | David Anderson |
| ⭐ [Lattice of Coincidence](../threads/t/lattice-of-coincidence-5847.md) | [5 💬](https://ts2068.groups.io/g/main/message/5847) | 2024-02-05 | David Anderson |
| ⭐ [Rescuing 'The Crown'](../threads/t/rescuing-the-crown-4932.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4932) | 2023-11-22 | Jon |
| ⭐ [WAV to TAP](../threads/t/wav-to-tap-1031.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1031) | 2022-03-21 | David Anderson |
| ⭐ [More 2068 programs](../threads/t/more-2068-programs-896.md) | [5 💬](https://ts2068.groups.io/g/main/message/896) | 2022-03-03 | David Anderson |
| ⭐ [MSCRIPT [From Ryan's old tapes]](../threads/t/mscript-from-ryan-s-old-tapes-2544.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2544) | 2022-12-27 | Adam Trionfo |
| ⭐ [Kio's Sinclair ZX Computers Archive](../threads/t/kio-s-sinclair-zx-computers-archive-4620.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4620) | 2023-11-01 | Ryan Gray |
| ⭐ [Software Collection](../threads/t/software-collection-7582.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7582) | 2025-01-22 | Jackson |
| ⭐ [Larken disk imaging is complete!](../threads/t/larken-disk-imaging-is-complete-3659.md) | [4 💬](https://ts2068.groups.io/g/main/message/3659) | 2023-05-30 | David Anderson |
| ⭐ [ZX81 tape conversion walkthrough](../threads/t/zx81-tape-conversion-walkthrough-7294.md) | [4 💬](https://ts2068.groups.io/g/main/message/7294) | 2024-11-13 | Tim H |
| ⭐ [New uploads to Archive.org](../threads/t/new-uploads-to-archive-org-1643.md) | [3 💬](https://ts2068.groups.io/g/main/message/1643) | 2022-06-19 | David Anderson |
| ⭐ [New additions to archive.org](../threads/t/new-additions-to-archive-org-1440.md) | [3 💬](https://ts2068.groups.io/g/main/message/1440) | 2022-05-12 | David Anderson |
| ⭐ [Larken 5 1/4 disk images from Bob Swoger](../threads/t/larken-5-1-4-disk-images-from-bob-swoger-3658.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3658) | 2023-06-01 | David Anderson |
| ⭐ [TAPir program](../threads/t/tapir-program-7309.md) | [3 💬](https://ts2068.groups.io/g/main/message/7309) | 2024-11-15 | Ricardo Calcagno |
| ⭐ [Another Claude story](../threads/t/another-claude-story-9162.md) | [2 💬](https://ts2068.groups.io/g/main/message/9162) | 2026-04-02 | David Anderson |
| ⭐ [Yet another Timex Sinclair newsletters](../threads/t/yet-another-timex-sinclair-newsletters-1575.md) | [2 💬](https://ts2068.groups.io/g/main/message/1575) | 2022-06-10 | François Lanciault |
| ⭐ [Scanning/uploading since late April](../threads/t/scanning-uploading-since-late-april-3657.md) | [2 💬](https://ts2068.groups.io/g/main/message/3657) | 2023-05-30 | David Anderson |
| ⭐ ZX81/TS1000 tape archive | [1 💬](https://ts2068.groups.io/g/main/message/3269) | 2023-04-22 | David Anderson |
| ⭐ List of CATS tapes | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-01-31 | David Anderson |
| ⭐ A "behind the scenes" view of TS 2068 development | [1 💬](https://ts2068.groups.io/g/main/message/8796) | 2025-11-29 | David Anderson |
| ⭐ [Window by David Ellis](../threads/t/window-by-david-ellis-4015.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4015) | 2023-07-15 | David Anderson |
| ⭐ Books, magazines, newsletters, software available on Google Drive | [1 💬](https://ts2068.groups.io/g/main/message/7234) | 2024-10-19 | David Anderson |
| [An American museum?](../threads/t/an-american-museum-6863.md) | [27 💬](https://ts2068.groups.io/g/main/message/6863) | 2024-08-19 | David Anderson |
| [HAM License?](../threads/t/ham-license-5419.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/5419) | 2024-01-30 | Adam Trionfo |
| [Does Anyone Own "Creative Games for the Timex Sinclair 2068?"](../threads/t/does-anyone-own-creative-games-for-the-timex-sinclair-2068-1441.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/1441) | 2022-05-17 | Adam Trionfo |
| [Storage reaching capacity](../threads/t/storage-reaching-capacity-3752.md) | [15 💬](https://ts2068.groups.io/g/main/message/3752) | 2023-06-22 | Michael A. Druckenmiller |
| [Multi-Draw 2068 - How to Use it?](../threads/t/multi-draw-2068-how-to-use-it-909.md) [↳ #927](https://ts2068.groups.io/g/main/message/927) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/909) | 2022-03-04 | Adam Trionfo |
| [Archive.org hacked and down.](../threads/t/archive-org-hacked-and-down-7189.md) | [12 💬](https://ts2068.groups.io/g/main/message/7189) | 2024-10-24 | David Anderson |
| [RLEs from the Chicago Area Timex Sinclair User Group](../threads/t/rles-from-the-chicago-area-timex-sinclair-user-group-6774.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6774) | 2024-07-20 | Adam Trionfo |
| [Loading video games from vinyl records \| ZX Spectrum Thompson Twins Adventure G](../threads/t/loading-video-games-from-vinyl-records-zx-spectrum-thompson--6549.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6549) | 2024-05-20 | Adam Trionfo |
| ["Chroma Soft" for T/S 1000: A Review from 1987](../threads/t/chroma-soft-for-t-s-1000-a-review-from-1987-6242.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6242) | 2024-03-06 | Adam Trionfo |
| [Archiving: "More or Less" by Paul Bingham - Is it Archived?](../threads/t/archiving-more-or-less-by-paul-bingham-is-it-archived-931.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/931) | 2022-03-14 | Adam Trionfo |
| [Archiving "Mazeball" by Calliope Software](../threads/t/archiving-mazeball-by-calliope-software-3155.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3155) | 2023-04-19 | Adam Trionfo |
| [ZX Spectrum Software Catalog](../threads/t/zx-spectrum-software-catalog-1392.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1392) | 2022-05-04 | Jeff Mazur |
| [Link with 81 hires games](../threads/t/link-with-81-hires-games-6854.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6854) | 2024-08-09 | Adam Trionfo |
| [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| [Out of Curiosity - TS 2068 Peripheral](../threads/t/out-of-curiosity-ts-2068-peripheral-7109.md) | [7 💬](https://ts2068.groups.io/g/main/message/7109) | 2024-10-02 | Thomas Hynes |
| [2026 TS Calendar](../threads/t/2026-ts-calendar-8907.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8907) | 2026-01-07 | Ryan Gray |
| [PG Offline Export Options](../threads/t/pg-offline-export-options-1106.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1106) | 2022-03-29 | Adam Trionfo |
| [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [Halley's Comet](../threads/t/halley-s-comet-4155.md) [↳ #4174](https://ts2068.groups.io/g/main/message/4174) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4155) | 2023-08-25 | David Anderson |
| [books listed on the site](../threads/t/books-listed-on-the-site-3614.md) | [6 💬](https://ts2068.groups.io/g/main/message/3614) | 2023-05-25 | David Anderson |
| [TAP to MP3 or WAV](../threads/t/tap-to-mp3-or-wav-4120.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4120) | 2023-08-14 | Michael A. Druckenmiller |
| [How to load .tzx files to Timex 2068](../threads/t/how-to-load-tzx-files-to-timex-2068-561.md) | [5 💬](https://ts2068.groups.io/g/main/message/561) | 2021-12-15 | Willie Jones |
| [A new program …](../threads/t/a-new-program-3409.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3409) | 2023-05-08 | David Anderson |
| [Recovering tape programs](../threads/t/recovering-tape-programs-7002.md) | [4 💬](https://ts2068.groups.io/g/main/message/7002) | 2024-09-12 | larry lorenson |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [Fundraising to support preserving our history](../threads/t/fundraising-to-support-preserving-our-history-2439.md) | [4 💬](https://ts2068.groups.io/g/main/message/2439) | 2022-12-09 | David Anderson |
| [BBS Newsletters Archive Progress](../threads/t/bbs-newsletters-archive-progress-6027.md) | [4 💬](https://ts2068.groups.io/g/main/message/6027) | 2024-02-12 | David Anderson |
| [User group newsletters Info sought](../threads/t/user-group-newsletters-info-sought-7711.md) | [4 💬](https://ts2068.groups.io/g/main/message/7711) | 2025-02-18 | Paul Holmgren |
| [Archived Programs for "30 Music Programs" Book?](../threads/t/archived-programs-for-30-music-programs-book-718.md) | [4 💬](https://ts2068.groups.io/g/main/message/718) | 2022-02-07 | Adam Trionfo |
| [Graph-All (Ryan's tape archiving)](../threads/t/graph-all-ryan-s-tape-archiving-2462.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2462) | 2022-12-12 | Ryan Gray |
| [Big tape collection on eBay](../threads/t/big-tape-collection-on-ebay-2430.md) | [3 💬](https://ts2068.groups.io/g/main/message/2430) | 2022-12-08 | David Anderson |
| [FDD disks successfully imaged](../threads/t/fdd-disks-successfully-imaged-2220.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2220) | 2022-10-25 | David Anderson |
| [Unknown tape format?](../threads/t/unknown-tape-format-8741.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8741) | 2025-11-12 | Jackson |
| [Capital Area Timex Sinclair (CATS) User Group membership file ca 1988](../threads/t/capital-area-timex-sinclair-cats-user-group-membership-file--8284.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8284) | 2025-07-13 | David Anderson |
| [Synchro-Sette Tapes?](../threads/t/synchro-sette-tapes-1565.md) | [3 💬](https://ts2068.groups.io/g/main/message/1565) | 2022-06-09 | Adam Trionfo |
| [Using CDs for the TS computers.](../threads/t/using-cds-for-the-ts-computers-7908.md) | [3 💬](https://ts2068.groups.io/g/main/message/7908) | 2025-04-01 | Christian Mann |
| [Thank You Paul and John](../threads/t/thank-you-paul-and-john-3577.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3577) | 2023-05-19 | David Anderson |
| [Audio digitizing programs?](../threads/t/audio-digitizing-programs-8.md) | [3 💬](https://ts2068.groups.io/g/main/message/8) | 2020-08-08 | David Ellis |
| [Metagraphics and Timeblasters](../threads/t/metagraphics-and-timeblasters-3142.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3142) | 2023-04-16 | David Anderson |
| [It is finished*](../threads/t/it-is-finished-2103.md) | [2 💬](https://ts2068.groups.io/g/main/message/2103) | 2022-10-09 | David Anderson |
| [A brief update](../threads/t/a-brief-update-2013.md) | [2 💬](https://ts2068.groups.io/g/main/message/2013) | 2022-09-22 | David Anderson |
| [118 Timex Programs on a 60-Minutes Tape?](../threads/t/118-timex-programs-on-a-60-minutes-tape-1864.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1864) | 2022-08-17 | Adam Trionfo |
| [Library Disks for LIST User Group?](../threads/t/library-disks-for-list-user-group-1849.md) | [2 💬](https://ts2068.groups.io/g/main/message/1849) | 2022-08-08 | Adam Trionfo |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-17 | qwertyfan2000 |
| [Received 10 New Cassette Tapes and pulled-out Tape Recorder](../threads/t/received-10-new-cassette-tapes-and-pulled-out-tape-recorder-1040.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1040) | 2022-03-18 | Adam Trionfo |
| [New books uploaded to archive.org](../threads/t/new-books-uploaded-to-archive-org-3641.md) | [2 💬](https://ts2068.groups.io/g/main/message/3641) | 2023-05-27 | David Anderson |
| [TS 1000 related video playlist on YouTube](../threads/t/ts-1000-related-video-playlist-on-youtube-3295.md) | [2 💬](https://ts2068.groups.io/g/main/message/3295) | 2023-05-22 | David Anderson |
| ["Mathematically-Minded" Tape?](../threads/t/mathematically-minded-tape-3378.md) | [2 💬](https://ts2068.groups.io/g/main/message/3378) | 2023-05-03 | Adam Trionfo |
| convert p /tzx file to wav zx81 | [1 💬](https://ts2068.groups.io/g/main/message/3272) | 2023-04-23 | larry lorenson |
| Calliope Software/Dan Tandberg Copyrighted Material | [1 💬](https://ts2068.groups.io/g/main/message/3161) | 2023-04-18 | Adam Trionfo |
| [First tape converted](../threads/t/first-tape-converted-6856.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6856) | 2024-07-27 | Joe VandeZande |
| Cassettes and Cartridges Archiving | [1 💬](https://ts2068.groups.io/g/main/message/2828) | 2023-02-16 | John Mobley |
| [Looking for Conquest by Lloyd Dreger](../threads/t/looking-for-conquest-by-lloyd-dreger-9073.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9073) | 2026-03-12 | David Anderson |
| Tape Archiving Ideas? | [1 💬](https://ts2068.groups.io/g/main/message/2659) | 2023-01-16 | Adam Trionfo |
| [Blank Cassette Tapes used by Jacob Bullock](../threads/t/blank-cassette-tapes-used-by-jacob-bullock-1014.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1014) | 2022-03-13 | Adam Trionfo |
| [Help with "Crater 2068 - 2A" was: Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/help-with-crater-2068-2a-was-archived-2068-crater-2b-by-paul-953.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/953) | 2022-03-08 | Adam Trionfo |
| [Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/archived-2068-crater-2b-by-paul-bingman-939.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/939) | 2022-03-04 | Adam Trionfo |
| Andertone email list | [1 💬](https://ts2068.groups.io/g/main/message/3730) | 2023-06-06 | David Anderson |
| [Data Expansion Forth Worth Newsletter, vol. 3, no. 9 (Audio Comments)](../threads/t/data-expansion-forth-worth-newsletter-vol-3-no-9-audio-comme-3653.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3653) | 2023-05-27 | Adam Trionfo |
| QZX Magazine | [1 💬](https://ts2068.groups.io/g/main/message/3604) | 2023-05-22 | Paul Anderson |
| [Byte Power Tape Magazine (Fall 1987)](../threads/t/byte-power-tape-magazine-fall-1987-3440.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3440) | 2023-05-08 | Adam Trionfo |
| [From a parallel universe](../threads/t/from-a-parallel-universe-2054.md) | [6 💬](https://ts2068.groups.io/g/main/message/2054) | 2022-10-02 | David Anderson |
| [Searchable index/topic summary site for the list](../threads/t/searchable-index-topic-summary-site-for-the-list-9468.md) | [2 💬](https://ts2068.groups.io/g/main/message/9468) | 2026-06-04 | David Anderson |
| [Added "Star Wahs" by Dale from Astrogames' Tape A3.](../threads/t/added-star-wahs-by-dale-from-astrogames-tape-a3-2870.md) | [2 💬](https://ts2068.groups.io/g/main/message/2870) | 2023-02-22 | Adam Trionfo |
| [Moon Unit calling Thin Muffin](../threads/t/moon-unit-calling-thin-muffin-3991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3991) | 2023-07-08 | David Anderson |