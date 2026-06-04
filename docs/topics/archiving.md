# Tape & library archiving (TAP/TZX)

*Software preservation and tape/library archiving — TAP/TZX, dumping collections, digitizing tapes.*

**119 threads · 778 messages · 2020-10-27 → 2026-05-24**

Software preservation is one of the group's most active, longest-running efforts, driven mainly by **Adam Trionfo** and **David Anderson**, with steady help from **Ryan Gray**, **Larry Lorenson**, **Michael Hart**, **Jon**, **Joe VandeZande** and others. The consensus workflow is well-established and recurs in nearly every thread: record both sides of a cassette as a raw **WAV** (good level, mono is fine), then convert to **TZX/TAP** for emulators and modern hardware, and verify by loading on a real T/S 2068 or in an emulator. The hard-won lesson is that standalone command-line converters (TZXTools, MAKETZX, the zx81stuff.org.uk "ZX81 Tape Converter," tzxwav) frequently choke on imperfect recordings, while **FUSE's "Save As" is the most reliable fallback** because it adaptively re-tunes its decode parameters mid-load. The standard recipe that emerged: massage the WAV in **Audacity** until FUSE will load each piece, run a second FUSE instance with the tape-header-reading utility (from the Fort Worth user-group library tape) to recover auto-start lines and CODE addresses/lengths, then save back out clean.

For **ZX81/TS1000 audio** — which FUSE and Zesarux handle poorly — the recommended tools are **EightyOne** (its WAV viewer has load-time tweaking), Larry Lorenson's find of mvindahl's `zx81-dat-tape-reader` (which keys on the 3.2kHz frequency instead of amplitude, needs Node.js), and Tim Swenson / Ryan Gray's `zx81list.c` and `zx81-utils` for listing .P-file BASIC. Practical hardware tips recur: the TS2068 ear jack is "deaf," so insert a powered speaker between source and input; use a deck with a TONE control; and Carl Miles gave a detailed primer on sticking to Type I "Normal Position" tapes for shoebox recorders. Archived material is uploaded to **archive.org** and indexed on **timexsinclair.com**, with David adopting the **TOSEC naming convention** for filenames.

The biggest preservation wins were the wholesale digitizing of **user-group library tapes** — CATS Tapes 8 and 9, the Fort Worth TSUG tapes (FW-TSUG-II WAVs still being cleaned up by Michael Hart two years later), and the multi-year "T/S 2068 Library Tape Archiving Process" thread (2022–2026). David's batch-archiving weekend ("A plethora of programs") recovered Tech-Draw, Sprites 2068, QED, PC-DRAW and Quicksilver Spectrum-to-2068 conversions. A standout human-interest strand is the **Dan Tandberg / Calliope Software** recovery: Adam tracked down the author of Starblasters/Timeblasters/Metagraphics/Rampager, drove to his house to collect surviving tapes (Mazeball turned out blank), partially disassembled Timeblasters (dz80 with LUA scripts; Larry Lorenson helped map ~4K of hidden machine code), and corresponded with Tandberg directly — preserving both software and its oral history.

Several threads drifted INTO archiving from other starting points: a "Help me fix a file in The Crown?" request became a deep TZX/TAP debugging clinic (Ryan Gray's tips on concatenating TAP files with `cat`/`copy /b` and `tzxmerge`); the "Modems and VoIP" thread veered into WAV-to-TZX loading advice; and an image-converter thread explored turning photos into SCREEN$ files. A sobering subtext is media fragility: a large rescued trove came from **Jack Boatwright** ("the Indiana Jones of preserving Timex/Sinclair stuff"), who shipped boxes of tapes, disks and Oliger hardware to David after a garage fire destroyed most of his collection — which fed the recurring (inconclusive) "American museum" discussion. Open problems remain: no fully reliable ZX81 audio path, no master list of what's archived vs. still needing work, and Ryan Gray's thoughtful caution that bad machine translations or low-res scans, once published, can corrupt the historical record going forward.

## Key threads

- [Help me fix a file in The Crown?](https://ts2068.groups.io/g/main/message/5477) ([#5477 on groups.io](https://ts2068.groups.io/g/main/message/5477)) — Richest hands-on TAP/TZX debugging clinic: why FUSE out-loads standalone tools, plus Ryan Gray's recipes for concatenating and merging tape files.
- [T/S 2068 Library Tape Archiving Process](https://ts2068.groups.io/g/main/message/2455) ([#2455 on groups.io](https://ts2068.groups.io/g/main/message/2455)) — Flagship multi-year thread documenting the full record-to-WAV-to-TZX workflow on real user-group library tapes.
- [A plethora of programs](https://ts2068.groups.io/g/main/message/3475) ([#3475 on groups.io](https://ts2068.groups.io/g/main/message/3475)) — David's batch-archiving weekend recovering Tech-Draw, Sprites 2068, QED and more, with Ryan's tape2wav/tzxtools chain and TOSEC naming.
- [Archiving "Timeblasters" by Calliope Software](https://ts2068.groups.io/g/main/message/3261) ([#3261 on groups.io](https://ts2068.groups.io/g/main/message/3261)) — Best of the Dan Tandberg recovery threads: archiving plus disassembly notes, capturing both the software and its author's story.
- [zx81 tape recovery](https://ts2068.groups.io/g/main/message/2784) ([#2784 on groups.io](https://ts2068.groups.io/g/main/message/2784)) — Centers on the unsolved ZX81 audio problem and the frequency-based zx81-dat-tape-reader tool, with collaborative debugging to get it running.
- [From Eric Johnson, by way of Jack Boatwright](https://ts2068.groups.io/g/main/message/6555) ([#6555 on groups.io](https://ts2068.groups.io/g/main/message/6555)) — Documents the large physical rescue of tapes and hardware after a garage fire, underscoring the media fragility behind the whole effort.
- [A couple tapes for you to play around with](https://ts2068.groups.io/g/main/message/2636) ([#2636 on groups.io](https://ts2068.groups.io/g/main/message/2636)) — CATS Library Tapes 8 and 9 digitization with concrete MAKETZX/WinTZX/EightyOne advice for cleaning marginal recordings.

## All threads (119)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Regarding Improving Stock Video](../threads/t/regarding-improving-stock-video-1953.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/1953) | 2023-01-15 | Frederic Freakazoid |
| ⭐ [Demos for the TS2068 from Bratislava - Central Europe](../threads/t/demos-for-the-ts2068-from-bratislava-central-europe-1098.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/1098) | 2022-06-20 | Adam Trionfo |
| ⭐ [My New 2068 Toys/RGB Monitor Adapter Works - Hooray!](../threads/t/my-new-2068-toys-rgb-monitor-adapter-works-hooray-530.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/530) | 2024-05-17 | Adam Trionfo |
| ⭐ [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-13 | Kevin |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-17 | Adam Trionfo |
| ⭐ [Timex 1500 LOAD"" issue](../threads/t/timex-1500-load-issue-4167.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/4167) | 2023-08-18 | chapas |
| ⭐ [Beepers: 21 Electronics Projects for the Timex/Sinclair 1000 and 1500 Book](../threads/t/beepers-21-electronics-projects-for-the-timex-sinclair-1000--3630.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3630) | 2023-05-31 | Michael A. Druckenmiller |
| ⭐ ["2068 Buggy Software" Archived](../threads/t/2068-buggy-software-archived-1573.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/1573) | 2022-06-11 | Adam Trionfo |
| ⭐ ["Bubbles" T/S 2068 BASIC Program; was: TS Online User Group Meeting Sunday Decem](../threads/t/bubbles-t-s-2068-basic-program-was-ts-online-user-group-meet-8837.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/8837) | 2025-12-30 | Adam Trionfo |
| ⭐ [VCF Southwest](../threads/t/vcf-southwest-9396.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9396) | 2026-05-24 | Don Crawford |
| ⭐ [old hardware](../threads/t/old-hardware-5654.md) | [9 💬](https://ts2068.groups.io/g/main/message/5654) | 2024-04-11 | Paul Holmgren |
| ⭐ [Ham radio](../threads/t/ham-radio-2549.md) | [8 💬](https://ts2068.groups.io/g/main/message/2549) | 2022-12-29 | Adam Trionfo |
| ⭐ [Zoom meeting this Sunday, May 15, 2pm EDT](../threads/t/zoom-meeting-this-sunday-may-15-2pm-edt-1447.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1447) | 2022-05-16 | David Anderson |
| ⭐ [ZX Spectrum Software Catalog](../threads/t/zx-spectrum-software-catalog-1392.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1392) | 2022-05-05 | Jeff Mazur |
| ⭐ [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-06 | Scott Baker |
| ⭐ [Hi-Color Frogger?](../threads/t/hi-color-frogger-8789.md) | [7 💬](https://ts2068.groups.io/g/main/message/8789) | 2025-11-30 | Joao Encarnado |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| ⭐ [A mystery from the Bill Miller collection](../threads/t/a-mystery-from-the-bill-miller-collection-4654.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4654) | 2023-11-01 | David Anderson |
| ⭐ [ZX81 clone saga continues](../threads/t/zx81-clone-saga-continues-6778.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/6778) | 2024-07-19 | RichJ |
| ⭐ [Don Lancaster](../threads/t/don-lancaster-3929.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3929) | 2023-07-01 | David Anderson |
| ⭐ [Bruce Taylor/HENRY robot](../threads/t/bruce-taylor-henry-robot-7592.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7592) | 2025-01-24 | David Anderson |
| ⭐ [Literature](../threads/t/literature-3404.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3404) | 2023-05-10 | Paul Anderson |
| ⭐ [Loading programs into Fuse and Eightyone](../threads/t/loading-programs-into-fuse-and-eightyone-3337.md) | [5 💬](https://ts2068.groups.io/g/main/message/3337) | 2023-04-30 | larry lorenson |
| ⭐ [Captain Midnight Decoder](../threads/t/captain-midnight-decoder-2694.md) | [4 💬](https://ts2068.groups.io/g/main/message/2694) | 2023-01-22 | John Mobley |
| ⭐ [ts1000 rem line Machine Code in ts2068?](../threads/t/ts1000-rem-line-machine-code-in-ts2068-211.md) | [4 💬](https://ts2068.groups.io/g/main/message/211) | 2021-07-04 | Luis Alberto D'Ardis |
| ⭐ [ZX80 badge for VCF](../threads/t/zx80-badge-for-vcf-7235.md) | [4 💬](https://ts2068.groups.io/g/main/message/7235) | 2024-10-20 | Lee Hart |
| ⭐ [BYTE-BACK MODEM @ EBAY](../threads/t/byte-back-modem-ebay-7080.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7080) | 2024-09-28 | Luis D'Ardis. |
| ⭐ [TS Online User Group Meeting Sunday September 15](../threads/t/ts-online-user-group-meeting-sunday-september-15-7032.md) | [3 💬](https://ts2068.groups.io/g/main/message/7032) | 2024-09-17 | David Anderson |
| ⭐ [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-29 | RichJ |
| ⭐ [TS 1500 faceplate](../threads/t/ts-1500-faceplate-1066.md) | [3 💬](https://ts2068.groups.io/g/main/message/1066) | 2022-03-21 | David Anderson |
| ⭐ [Seeking Quad Density 5 1/4” and 3.5” drives](../threads/t/seeking-quad-density-5-1-4-and-3-5-drives-4020.md) | [3 💬](https://ts2068.groups.io/g/main/message/4020) | 2023-07-17 | joe.vandezande |
| ⭐ [The Price I Pay: A Picture of My New Doggy, Jake](../threads/t/the-price-i-pay-a-picture-of-my-new-doggy-jake-7303.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/7303) | 2024-11-14 | Adam Trionfo |
| ⭐ [TS1500 composite video output](../threads/t/ts1500-composite-video-output-3012.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3012) | 2023-03-20 | Claudius |
| ⭐ [Spectrum board testing](../threads/t/spectrum-board-testing-9159.md) | [2 💬](https://ts2068.groups.io/g/main/message/9159) | 2026-04-02 | Gus Lahoski |
| ⭐ [I Bound Two Timex Reference Books](../threads/t/i-bound-two-timex-reference-books-2247.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2247) | 2022-10-28 | Adam Trionfo |
| ⭐ [EZ-Key keyboard](../threads/t/ez-key-keyboard-1550.md) | [2 💬](https://ts2068.groups.io/g/main/message/1550) | 2022-06-08 | David Anderson |
| ⭐ [Timex Abandons TS2000 Disk Drive; was: New Timex documents uploaded](../threads/t/timex-abandons-ts2000-disk-drive-was-new-timex-documents-upl-5011.md) | [2 💬](https://ts2068.groups.io/g/main/message/5011) | 2023-11-27 | Adam Trionfo |
| ⭐ [TS2068 board repair](../threads/t/ts2068-board-repair-4966.md) | [2 💬](https://ts2068.groups.io/g/main/message/4966) | 2023-11-22 | Ian Baronofsky |
| ⭐ [Received 10 New Cassette Tapes and pulled-out Tape Recorder](../threads/t/received-10-new-cassette-tapes-and-pulled-out-tape-recorder-1040.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1040) | 2022-03-18 | Adam Trionfo |
| ⭐ [Best TS1000/ZX81 Emulator for MACOS and Windows](../threads/t/best-ts1000-zx81-emulator-for-macos-and-windows-924.md) | [2 💬](https://ts2068.groups.io/g/main/message/924) | 2022-03-04 | Jimmy Ipock |
| ⭐ [Scanning/uploading since late April](../threads/t/scanning-uploading-since-late-april-3657.md) | [2 💬](https://ts2068.groups.io/g/main/message/3657) | 2023-05-30 | David Anderson |
| ⭐ [TS Online User Group Meeting Sunday November 17](../threads/t/ts-online-user-group-meeting-sunday-november-17-7301.md) | [2 💬](https://ts2068.groups.io/g/main/message/7301) | 2024-11-18 | David Anderson |
| ⭐ [TS1000 Keyboard Overlay Scan](../threads/t/ts1000-keyboard-overlay-scan-3550.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3550) | 2023-05-16 | Adam Trionfo |
| ⭐ convert p /tzx file to wav zx81 | [1 💬](https://ts2068.groups.io/g/main/message/3272) | 2023-04-23 | larry lorenson |
| ⭐ Great Timex Database | [1 💬](https://ts2068.groups.io/g/main/message/2789) | 2023-02-03 | Adam Trionfo |
| ⭐ List of CATS tapes [↳ #2754](https://ts2068.groups.io/g/main/message/2754) | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-02-01 | David Anderson |
| ⭐ Zoom chat from today’s eeting | [1 💬](https://ts2068.groups.io/g/main/message/2521) | 2022-12-19 | David Anderson |
| ⭐ New User intro and question. | [1 💬](https://ts2068.groups.io/g/main/message/5612) | 2024-01-13 | RichJ |
| ⭐ Z88DK Compiler Switches For Display Modes | [1 💬](https://ts2068.groups.io/g/main/message/3729) | 2023-06-06 | JEFFREY L BURRELL |
| ⭐ [BASIC Program: The Sound of Breaking Glass](../threads/t/basic-program-the-sound-of-breaking-glass-200.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/200) | 2021-07-02 | Adam Trionfo |
| ⭐ eightyone loading issue | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| ⭐ [Premiering Monday: Timex Connection](../threads/t/premiering-monday-timex-connection-3336.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3336) | 2023-04-28 | David Anderson |
| [Archiving "Timeblasters" by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) 📎 | [37 💬](https://ts2068.groups.io/g/main/message/3129) | 2023-05-05 | Adam Trionfo |
| [Using Larkin Disks on the T/S 2068](../threads/t/using-larkin-disks-on-the-t-s-2068-3672.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/3672) | 2023-06-07 | Adam Trionfo |
| [New Mexico Timex Companies; was: ROM code calls in the 2068](../threads/t/new-mexico-timex-companies-was-rom-code-calls-in-the-2068-2770.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/2770) | 2023-05-19 | Adam Trionfo |
| [Next meeting Monday, 8/8](../threads/t/next-meeting-monday-8-8-1825.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/1825) | 2022-08-08 | David Anderson |
| [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-15 | Adam Trionfo |
| [Timex/Sinclair 2020 Cassette Recorder clones](../threads/t/timex-sinclair-2020-cassette-recorder-clones-6247.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6247) | 2024-03-08 | Adam Trionfo |
| [QuickFont](../threads/t/quickfont-1590.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1590) | 2024-02-13 | Ryan Gray |
| [The Timex 1000 isn't a 2068](../threads/t/the-timex-1000-isn-t-a-2068-62.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/62) | 2024-02-02 | Adam Trionfo |
| [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| [Archiving: "More or Less" by Paul Bingham - Is it Archived?](../threads/t/archiving-more-or-less-by-paul-bingham-is-it-archived-931.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/931) | 2022-03-14 | Adam Trionfo |
| [3” disks to borrow?](../threads/t/3-disks-to-borrow-547.md) | [9 💬](https://ts2068.groups.io/g/main/message/547) | 2021-12-19 | Neil C. |
| [The Sinclair QL and HiSoft BASIC for the Atari ST and Amiga](../threads/t/the-sinclair-ql-and-hisoft-basic-for-the-atari-st-and-amiga-8912.md) | [8 💬](https://ts2068.groups.io/g/main/message/8912) | 2026-01-07 | David Anderson |
| [Online User Group Meeting Feb 7 9pm EST](../threads/t/online-user-group-meeting-feb-7-9pm-est-705.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/705) | 2022-02-08 | David Anderson |
| [Timex Connection video](../threads/t/timex-connection-video-3880.md) | [8 💬](https://ts2068.groups.io/g/main/message/3880) | 2023-06-23 | David Anderson |
| [T/S 2068 Cartridge Explorations](../threads/t/t-s-2068-cartridge-explorations-2096.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2096) | 2022-10-09 | Adam Trionfo |
| [T/S 2068 Composite to HDMI Problems](../threads/t/t-s-2068-composite-to-hdmi-problems-2020.md) | [7 💬](https://ts2068.groups.io/g/main/message/2020) | 2022-09-23 | Adam Trionfo |
| [Timex/Sinclair Online User Group Meeting: Sunday, Jan 15](../threads/t/timex-sinclair-online-user-group-meeting-sunday-jan-15-2651.md) | [6 💬](https://ts2068.groups.io/g/main/message/2651) | 2023-01-16 | David Anderson |
| [Inspired by Ryan’s charts](../threads/t/inspired-by-ryan-s-charts-3450.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3450) | 2023-05-09 | David Anderson |
| [Hardwar Picture](../threads/t/hardwar-picture-3282.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3282) | 2023-04-24 | panderson1196 |
| [Timex Sinclair User Group Meeting: Sunday, April 16](../threads/t/timex-sinclair-user-group-meeting-sunday-april-16-3067.md) | [5 💬](https://ts2068.groups.io/g/main/message/3067) | 2023-04-19 | David Anderson |
| [Subroutine parameters via DEFADD trick](../threads/t/subroutine-parameters-via-defadd-trick-8196.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8196) | 2025-06-18 | Ryan Gray |
| [Found this on ebay.](../threads/t/found-this-on-ebay-1018.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1018) | 2022-03-18 | Greg Bennett |
| [Errors running 1.44 MB FreeDOS Image file with Android IDOSBox and IBochs PC Emu](../threads/t/errors-running-1-44-mb-freedos-image-file-with-android-idosb-3130.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3130) | 2023-04-16 | qwertyfan2000 |
| [Centre for Computing History](../threads/t/centre-for-computing-history-6855.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6855) | 2024-07-28 | Ryan Gray |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [Fundraising to support preserving our history](../threads/t/fundraising-to-support-preserving-our-history-2439.md) | [4 💬](https://ts2068.groups.io/g/main/message/2439) | 2022-12-09 | David Anderson |
| [Emulator keyboard](../threads/t/emulator-keyboard-2209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2209) | 2022-10-25 | Ryan Gray |
| [Spiders - Video Art from Synchro-Sette (Vol. 3, no. 2, Feb. 1984)](../threads/t/spiders-video-art-from-synchro-sette-vol-3-no-2-feb-1984-1566.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1566) | 2022-06-09 | Adam Trionfo |
| [Another ZX81 game you may want to check out](../threads/t/another-zx81-game-you-may-want-to-check-out-1149.md) | [4 💬](https://ts2068.groups.io/g/main/message/1149) | 2022-03-30 | Adam Trionfo |
| [Timex Sinclair 2068 - Using Variables both Text and Numerical - Guidance 90 93 2](../threads/t/timex-sinclair-2068-using-variables-both-text-and-numerical--7889.md) | [4 💬](https://ts2068.groups.io/g/main/message/7889) | 2025-04-03 | Ryan Gray |
| [2068 expansion interface mock up](../threads/t/2068-expansion-interface-mock-up-949.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/949) | 2022-03-09 | Willie Jones |
| [TS 2068, Larken disks and 1351 mouse](../threads/t/ts-2068-larken-disks-and-1351-mouse-7801.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7801) | 2025-02-22 | David Anderson |
| [Archived Programs for "30 Music Programs" Book?](../threads/t/archived-programs-for-30-music-programs-book-718.md) | [4 💬](https://ts2068.groups.io/g/main/message/718) | 2022-02-07 | Adam Trionfo |
| [Possible Obituary Al Feng of Platypus Software](../threads/t/possible-obituary-al-feng-of-platypus-software-3195.md) | [3 💬](https://ts2068.groups.io/g/main/message/3195) | 2023-04-20 | Adam Trionfo |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [Timex Sinclair 2020 replacement belts](../threads/t/timex-sinclair-2020-replacement-belts-6813.md) | [3 💬](https://ts2068.groups.io/g/main/message/6813) | 2024-07-22 | Patrick Leclerc |
| [Z80 ML Book by Australian Woman Named To Toni?](../threads/t/z80-ml-book-by-australian-woman-named-to-toni-2829.md) | [3 💬](https://ts2068.groups.io/g/main/message/2829) | 2023-02-17 | Adam Trionfo |
| [Graph-All (Ryan's tape archiving)](../threads/t/graph-all-ryan-s-tape-archiving-2462.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2462) | 2022-12-12 | Ryan Gray |
| [Timex/Sinclair Online User Group 3rd Sunday Aug 21 Meeting](../threads/t/timex-sinclair-online-user-group-3rd-sunday-aug-21-meeting-1869.md) | [3 💬](https://ts2068.groups.io/g/main/message/1869) | 2022-08-18 | David Anderson |
| [Shaded Globe Program - How Does it Work?](../threads/t/shaded-globe-program-how-does-it-work-930.md) [↳ #927](https://ts2068.groups.io/g/main/message/927) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/930) | 2022-03-05 | Adam Trionfo |
| [Timex Sinclair humour in a complete unexpected place.](../threads/t/timex-sinclair-humour-in-a-complete-unexpected-place-3422.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3422) | 2023-05-08 | Mark Scheck |
| [A Day at Infoage](../threads/t/a-day-at-infoage-7014.md) | [2 💬](https://ts2068.groups.io/g/main/message/7014) | 2024-09-13 | SuperMikeNJ |
| [British computers in America ft. Timex Sinclair](../threads/t/british-computers-in-america-ft-timex-sinclair-8744.md) | [2 💬](https://ts2068.groups.io/g/main/message/8744) | 2025-11-14 | T2 |
| [Intro to Timex/Sinclair](../threads/t/intro-to-timex-sinclair-8235.md) | [2 💬](https://ts2068.groups.io/g/main/message/8235) | 2025-07-14 | qwertyfan2000 |
| [Using "Musicola" by Canaan Software](../threads/t/using-musicola-by-canaan-software-1480.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1480) | 2022-05-19 | Adam Trionfo |
| [ZX keyboard beeper](../threads/t/zx-keyboard-beeper-1391.md) | [2 💬](https://ts2068.groups.io/g/main/message/1391) | 2022-05-05 | Jeff Mazur |
| [Giant Cassette Tape Recorder](../threads/t/giant-cassette-tape-recorder-1124.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1124) | 2022-03-29 | Adam Trionfo |
| [Sinclair, ZX, Road Trip](../threads/t/sinclair-zx-road-trip-3660.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3660) | 2023-05-30 | John Mobley |
| [New books uploaded to archive.org](../threads/t/new-books-uploaded-to-archive-org-3641.md) | [2 💬](https://ts2068.groups.io/g/main/message/3641) | 2023-05-28 | David Anderson |
| [Off-topic request: JavaScript help?](../threads/t/off-topic-request-javascript-help-7253.md) | [2 💬](https://ts2068.groups.io/g/main/message/7253) | 2024-10-26 | David Anderson |
| [Attn Thomas Hynes](../threads/t/attn-thomas-hynes-7127.md) | [2 💬](https://ts2068.groups.io/g/main/message/7127) | 2024-10-03 | David Anderson |
| [ESPectrum](../threads/t/espectrum-6948.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6948) | 2024-08-20 | David Anderson |
| New batch of RESDESIGNED TS1510 CLONE External Eprom | [1 💬](https://ts2068.groups.io/g/main/message/9074) | 2026-03-12 | larry lorenson |
| Sinclair Basic and Chat AI | [1 💬](https://ts2068.groups.io/g/main/message/2481) | 2022-12-13 | Mark Scheck |
| Reminder: TS User Group Zoom mtg 9pm EST tonight! | [1 💬](https://ts2068.groups.io/g/main/message/946) | 2022-03-07 | David Anderson |
| Reminder: Timex/Sinclair Online User Group Meeting Monday Sept 4 [↳ #4174](https://ts2068.groups.io/g/main/message/4174) | [1 💬](https://ts2068.groups.io/g/main/message/4219) | 2023-08-27 | David Anderson |
| RCR Episode 266: The Apple II Age (And a word form Timex) | [1 💬](https://ts2068.groups.io/g/main/message/4152) | 2023-08-16 | John Mobley |
| Timex Books "Online" Indicator | [1 💬](https://ts2068.groups.io/g/main/message/3627) | 2023-05-27 | Adam Trionfo |
| LarKen Manual | [1 💬](https://ts2068.groups.io/g/main/message/3605) | 2023-05-22 | Paul Anderson |
| QZX Magazine | [1 💬](https://ts2068.groups.io/g/main/message/3604) | 2023-05-22 | Paul Anderson |
| I need a ZX Spectrum Emulator ROM | [1 💬](https://ts2068.groups.io/g/main/message/12) | 2020-10-27 | aelfstangard |
| [New Text Adventure Game Book?](../threads/t/new-text-adventure-game-book-3966.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/3966) | 2023-07-12 | Adam Trionfo |
| [Timex Meeting Agenda (Mon., Oct. 3, 2022)?](../threads/t/timex-meeting-agenda-mon-oct-3-2022-2063.md) | [5 💬](https://ts2068.groups.io/g/main/message/2063) | 2022-10-02 | qwertyfan2000 |
| [Broken T/S 2068 repair tips request; extra PCB on mobo](../threads/t/broken-t-s-2068-repair-tips-request-extra-pcb-on-mobo-2875.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2875) | 2023-02-23 | qwertyfan2000 |