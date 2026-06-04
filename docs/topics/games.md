# Games

*Games — playing, finding, writing, and specific titles.*

**129 threads · 837 messages · 2021-05-11 → 2026-05-15**

The group's game discussions split between three recurring activities: **preserving old games**, **getting Spectrum/2068 games to actually run**, and **understanding how they were coded**. Adam Trionfo drove much of the archiving work, digitizing and disassembling titles like Dan Tandberg's *Starblasters* and *Timeblasters* (Calliope Software), JRC's *Diamond Mike* (whose author John Coffey later joined the group), and *Q*Bert* (a 2068 cartridge that, the group confirmed, was never released on tape — though they have the ROM and discussed reverse-engineering it back to tape). A repeated technical takeaway: many "BASIC" type-ins turn out to be mostly Z80 machine code (Timeblasters held ~4K of ML), and the practical disassembly toolchain that emerged was dz80 with LUA scripts, the EightyOne emulator's debugger, and Ryan Gray's/Tim Swenson's `.P`-file listing utilities (zx81-utils, zx81list.c).

Loading and conversion was the single most common pain point, and the group converged on concrete advice: FUSE loads marginal WAV files far more reliably than standalone tzx/wav tools (it appears to auto-adjust parameters mid-file), so the workflow is to massage audio in Audacity until FUSE loads it, use a tape-header utility to recover autostart lines and code addresses, then re-save. For autorun games with `ON ERR` that block breaking to BASIC, use MERGE instead of LOAD, or break and resave on real hardware via an Oliger. Ryan Gray documented concatenating `.tap`/`.tzx` files (`cat`, `copy /b`, or `tzxmerge`) to repeat levels — work that came directly out of the multi-thread effort to get David Anderson's conversion of *The Crown* loading from the Pico (where level-transition bugs persisted even after the load itself worked).

Finding and running games for the native 2068 was a persistent open problem. Adam's recurring question — are there RPGs, or anything that uses the 2068's real features? — got the consistent answer that almost nothing was written for native mode; the practical path is 100%-BASIC Spectrum type-ins (which run as-is) or cross-compiling with z88dk. Greg Skuza's batch of "2068" games turned out to be Spectrum programs lightly modified for the AY sound chip and 2068 joystick but still needing the Spectrum ROM — the common 1980s setup, with Johnny Red explaining the 2068's HOME/EXROM paging that makes such conversions fiddly. Bright spots for genuinely 2068-specific games are rare and notable: *Hi-Color Hero* (peteshobby), which exercises Timex high-color mode and exposed a Pico ROM hi-res bug that Gustavo's firmware fix addresses, and François Lanciault's *Tetris*. *Elite* was a saga of its own — defeated by Lenslock copy protection until Adam found the un-protected version on the *Supreme Challenge* compilation, with a later tangent into its procedural "Goat Soup" universe generator.

Several threads drifted into games from elsewhere: a Modems/VoIP thread ended with Jon's PicoWifiModem reaching the Magnum BBS and its buried Infocom text-adventure library; an assembler-monitor question turned into Adam's deep dive on saving François' *Tetris*; and a book thread about Shaun McClure's *A Guide to TS 1000/1500 Games* spun off into David's AI-built image-conversion web apps (Retro Pixel Converter / PixelPaste), with Josef Jelinek supplying detailed color-math bug reports. New homebrew also surfaced — Greg Bennett's *ZXWordle* for the ZX81 and Eduardo Fuentes' fully-translated, Redcode-94-compliant *Core War* (Batcode) for the 2068, which delighted David.

## Key threads

- [Help me fix a file in The Crown?](https://ts2068.groups.io/g/main/message/5477) ([#5477 on groups.io](https://ts2068.groups.io/g/main/message/5477)) — Richest practical thread on WAV-to-TAP/TZX conversion: FUSE vs standalone tools, MERGE-vs-LOAD for autorun games, header utilities, and concatenating tap files to repeat levels.
- [Q*Bert on tape? / Disassembling Q*Bert](https://ts2068.groups.io/g/main/message/2161) ([#2161 on groups.io](https://ts2068.groups.io/g/main/message/2161)) — Confirms Q*Bert never shipped on tape and turns into Adam's detailed Z80 disassembly of the cartridge ROM, including extracting the UDG graphics.
- [Archiving 'Timeblasters' by Calliope Software](https://ts2068.groups.io/g/main/message/3192) ([#3192 on groups.io](https://ts2068.groups.io/g/main/message/3192)) — Shows the archiving-plus-disassembly workflow (dz80 + LUA, EightyOne debugger) and the recurring finding that 'BASIC' games are mostly machine code.
- [RPGs on T/S 2068?](https://ts2068.groups.io/g/main/message/4734) ([#4734 on groups.io](https://ts2068.groups.io/g/main/message/4734)) — Captures the consensus answer to the perennial native-mode-games question: use 100%-BASIC Spectrum type-ins or cross-compile with z88dk.
- [T/S 2068 High Color (Hi-Color Hero)](https://ts2068.groups.io/g/main/message/7651) ([#7651 on groups.io](https://ts2068.groups.io/g/main/message/7651)) — A rare genuinely 2068-specific game that surfaced a Pico ROM hi-res bug and the firmware fix, with emulator-vs-real-hardware loading discussion.
- [Elite?](https://ts2068.groups.io/g/main/message/2745) ([#2745 on groups.io](https://ts2068.groups.io/g/main/message/2745)) — The Elite saga: Lenslock copy protection, the un-protected Supreme Challenge compilation workaround, and the Goat Soup procedural-generation deep dive.
- [Core War](https://ts2068.groups.io/g/main/message/4069) ([#4069 on groups.io](https://ts2068.groups.io/g/main/message/4069)) — Eduardo Fuentes' new homebrew: a Redcode-94-compliant Core War (Batcode) for the 2068, translated and debugged — a notable modern project for the platform.
- [TS 2068 GAMES (Greg Skuza's batch)](https://ts2068.groups.io/g/main/message/6044) ([#6044 on groups.io](https://ts2068.groups.io/g/main/message/6044)) — Clarifies that most circulating '2068 games' are Spectrum programs modified for AY sound/joystick but still needing the Spectrum ROM, with Johnny Red explaining the ROM paging.

## All threads (129)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [My New 2068 Toys/RGB Monitor Adapter Works - Hooray!](../threads/t/my-new-2068-toys-rgb-monitor-adapter-works-hooray-530.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/530) | 2024-05-17 | Adam Trionfo |
| ⭐ [T/S 2068 Power Supply Replacement](../threads/t/t-s-2068-power-supply-replacement-773.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/773) | 2022-02-23 | David Anderson |
| ⭐ [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) [↳ #1252](https://ts2068.groups.io/g/main/message/1252) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) [↳ #6320](https://ts2068.groups.io/g/main/message/6320) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-13 | Kevin |
| ⭐ [A glorious day!](../threads/t/a-glorious-day-66.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/66) | 2022-04-01 | Adam Trionfo |
| ⭐ [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5478) | 2024-01-05 | David Anderson |
| ⭐ [SE Basic on Timex 2068](../threads/t/se-basic-on-timex-2068-9365.md) | [11 💬](https://ts2068.groups.io/g/main/message/9365) | 2026-05-15 | Michael Hart |
| ⭐ [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [Help with Packman Cart for T/S 2068?](../threads/t/help-with-packman-cart-for-t-s-2068-629.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/629) | 2022-02-19 | Adam Trionfo |
| ⭐ [VCF East](../threads/t/vcf-east-9286.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9286) | 2026-04-22 | SuperMikeNJ |
| ⭐ [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-06 | Scott Baker |
| ⭐ [A problem with the DK'TRONICS keyboard.](../threads/t/a-problem-with-the-dk-tronics-keyboard-8072.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8072) | 2025-05-19 | Christian Mann |
| ⭐ [Timex and States and Capitals](../threads/t/timex-and-states-and-capitals-9180.md) | [6 💬](https://ts2068.groups.io/g/main/message/9180) | 2026-04-03 | David Anderson |
| ⭐ [An “art” rogram](../threads/t/an-art-rogram-765.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/765) | 2022-02-16 | Adam Trionfo |
| ⭐ [TS2068 board - faulty unit needed](../threads/t/ts2068-board-faulty-unit-needed-3924.md) [↳ #4036](https://ts2068.groups.io/g/main/message/4036) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3924) | 2023-07-30 | Claudius |
| ⭐ [Benchmarks](../threads/t/benchmarks-5077.md) | [4 💬](https://ts2068.groups.io/g/main/message/5077) | 2023-12-04 | Mark Scheck |
| ⭐ [BYTE-BACK MODEM @ EBAY](../threads/t/byte-back-modem-ebay-7080.md) [↳ #7072](https://ts2068.groups.io/g/main/message/7072) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7080) | 2024-09-28 | Luis D'Ardis. |
| ⭐ [For collectors - Timex Sinclair Command Stick - quantity 2](../threads/t/for-collectors-timex-sinclair-command-stick-quantity-2-7075.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7075) | 2024-09-27 | Thomas Hynes |
| ⭐ [TS Online User Group Meeting Sunday September 15](../threads/t/ts-online-user-group-meeting-sunday-september-15-7032.md) | [3 💬](https://ts2068.groups.io/g/main/message/7032) | 2024-09-17 | David Anderson |
| ⭐ [Video for Game of the Year 2023](../threads/t/video-for-game-of-the-year-2023-6209.md) | [3 💬](https://ts2068.groups.io/g/main/message/6209) | 2024-02-27 | Adam Trionfo |
| ⭐ [TS1500 composite video output](../threads/t/ts1500-composite-video-output-3012.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3012) | 2023-03-20 | Claudius |
| ⭐ [How are things coming with the ability to store data files on the TSPico?](../threads/t/how-are-things-coming-with-the-ability-to-store-data-files-o-9047.md) | [2 💬](https://ts2068.groups.io/g/main/message/9047) | 2026-02-28 | David Ellis |
| ⭐ [I Bound Two Timex Reference Books](../threads/t/i-bound-two-timex-reference-books-2247.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2247) | 2022-10-28 | Adam Trionfo |
| ⭐ [TS2068 board repair](../threads/t/ts2068-board-repair-4966.md) | [2 💬](https://ts2068.groups.io/g/main/message/4966) | 2023-11-22 | Ian Baronofsky |
| ⭐ [TS1000 Keyboard Overlay Scan](../threads/t/ts1000-keyboard-overlay-scan-3550.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3550) | 2023-05-16 | Adam Trionfo |
| ⭐ Spectrum Handheld by hypermegatech | [1 💬](https://ts2068.groups.io/g/main/message/9336) | 2026-04-30 | Adam Trionfo |
| ⭐ List of CATS tapes | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-02-01 | David Anderson |
| ⭐ Zoom chat from today’s eeting | [1 💬](https://ts2068.groups.io/g/main/message/2521) | 2022-12-19 | David Anderson |
| ⭐ Reminder: Timex/Sinclair Online User Group Monday Meeting Dec 5 | [1 💬](https://ts2068.groups.io/g/main/message/2398) | 2022-12-04 | David Anderson |
| ⭐ Pi Day | [1 💬](https://ts2068.groups.io/g/main/message/6340) | 2024-03-14 | John Mobley |
| ⭐ Timex/Sinclair Online User Group 1st Monday Meeting Nov 7 | [1 💬](https://ts2068.groups.io/g/main/message/2243) | 2022-10-27 | David Anderson |
| ⭐ New User intro and question. | [1 💬](https://ts2068.groups.io/g/main/message/5612) | 2024-01-13 | RichJ |
| ⭐ [Saving ML Programs to Tape](../threads/t/saving-ml-programs-to-tape-1256.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1256) | 2022-04-16 | Adam Trionfo |
| ⭐ "Paperboy," or Tim Delivers Again! [↳ #941](https://ts2068.groups.io/g/main/message/941) | [1 💬](https://ts2068.groups.io/g/main/message/951) | 2022-03-08 | Adam Trionfo |
| ⭐ yet anutter 'Fore Sail' | [1 💬](https://ts2068.groups.io/g/main/message/7216) | 2024-10-14 | Paul Holmgren |
| ⭐ eightyone loading issue | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| [Timex Computer 3256 Prototype](../threads/t/timex-computer-3256-prototype-4317.md) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/4317) | 2023-12-09 | Adam Trionfo |
| [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| [Demo Recording of Speech Synthesizer (2068)](../threads/t/demo-recording-of-speech-synthesizer-2068-1321.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/1321) | 2024-04-09 | Adam Trionfo |
| [Spectrum and Times Christmas Demos](../threads/t/spectrum-and-times-christmas-demos-5237.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/5237) | 2023-12-25 | Adam Trionfo |
| [First steps in getting Microdrives running on a TS2068...](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8607) | 2025-11-09 | Carl Miles |
| [LOAD "" CODE with Zesarux](../threads/t/load-code-with-zesarux-5336.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/5336) | 2024-01-01 | David Anderson |
| [Christmas tunes played on the TS 2608](../threads/t/christmas-tunes-played-on-the-ts-2608-7378.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/7378) | 2024-12-06 | Adam Trionfo |
| [Picked these up recently from Argentina...](../threads/t/picked-these-up-recently-from-argentina-6736.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6736) | 2024-07-09 | Carl Miles |
| [T/S 1000 and T/S 2068 - How Compatible?](../threads/t/t-s-1000-and-t-s-2068-how-compatible-2707.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/2707) | 2023-01-29 | Adam Trionfo |
| [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| [zmakebas and BASIC Backslash?](../threads/t/zmakebas-and-basic-backslash-752.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/752) | 2022-02-14 | David Anderson |
| [RLEs from the Chicago Area Timex Sinclair User Group](../threads/t/rles-from-the-chicago-area-timex-sinclair-user-group-6774.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6774) | 2024-07-21 | Adam Trionfo |
| [Repairs](../threads/t/repairs-643.md) | [11 💬](https://ts2068.groups.io/g/main/message/643) | 2022-01-13 | Richard Burt |
| ["Chroma Soft" for T/S 1000: A Review from 1987](../threads/t/chroma-soft-for-t-s-1000-a-review-from-1987-6242.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6242) | 2024-03-07 | Adam Trionfo |
| [Events and Organzations](../threads/t/events-and-organzations-5644.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5644) | 2024-02-26 | John Mobley |
| [Power Circuitry Replacement](../threads/t/power-circuitry-replacement-5314.md) | [9 💬](https://ts2068.groups.io/g/main/message/5314) | 2023-12-26 | David Anderson |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [TS1500 and 16k RAM pack](../threads/t/ts1500-and-16k-ram-pack-3517.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3517) | 2023-05-16 | Ryan Gray |
| [ZX81 Floating Point Calculator](../threads/t/zx81-floating-point-calculator-1835.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1835) | 2022-08-11 | Ryan Gray |
| [Joining Ryan](../threads/t/joining-ryan-4924.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4924) | 2023-11-22 | Ryan Gray |
| [TS2040 Thermal Printer Schematic](../threads/t/ts2040-thermal-printer-schematic-4004.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4004) | 2023-07-12 | Michael A. Druckenmiller |
| [Proposal for FPGA based advanced 2068](../threads/t/proposal-for-fpga-based-advanced-2068-51.md) | [7 💬](https://ts2068.groups.io/g/main/message/51) | 2021-05-15 | jburrell7 |
| [Timex/Sinclair 2068 Quick Facts Sheet](../threads/t/timex-sinclair-2068-quick-facts-sheet-9243.md) | [6 💬](https://ts2068.groups.io/g/main/message/9243) | 2026-04-12 | Joao Encarnado |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| [RGB / HDMI for 1000 / 1500](../threads/t/rgb-hdmi-for-1000-1500-1944.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1944) | 2022-09-05 | Carl Miles |
| [PG Offline Export Options](../threads/t/pg-offline-export-options-1106.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1106) | 2022-03-29 | Adam Trionfo |
| [Timex Sinclair User Group Meeting: Sunday, April 16](../threads/t/timex-sinclair-user-group-meeting-sunday-april-16-3067.md) | [5 💬](https://ts2068.groups.io/g/main/message/3067) | 2023-04-19 | David Anderson |
| [Sinclair BASIC goto](../threads/t/sinclair-basic-goto-3118.md) | [5 💬](https://ts2068.groups.io/g/main/message/3118) | 2023-04-14 | Adam Trionfo |
| [ARCTAN VS COS](../threads/t/arctan-vs-cos-9220.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9220) | 2026-04-12 | Jungle Jim |
| [Timex Name Tags](../threads/t/timex-name-tags-6373.md) | [5 💬](https://ts2068.groups.io/g/main/message/6373) | 2024-03-19 | Adam Trionfo |
| [Support for TS2068 Basic in zmakebas](../threads/t/support-for-ts2068-basic-in-zmakebas-1667.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1667) | 2022-06-30 | Adam Trionfo |
| [TS Online User Group Meeting Sunday July 20](../threads/t/ts-online-user-group-meeting-sunday-july-20-8321.md) [↳ #8320](https://ts2068.groups.io/g/main/message/8320) | [5 💬](https://ts2068.groups.io/g/main/message/8321) | 2025-07-20 | David Anderson |
| [Software you can download for the 2068](../threads/t/software-you-can-download-for-the-2068-1081.md) | [5 💬](https://ts2068.groups.io/g/main/message/1081) | 2022-03-31 | Adam Trionfo |
| [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) | [5 💬](https://ts2068.groups.io/g/main/message/4345) | 2023-09-23 | Floppy Days Podcast - Ra |
| [What is the difference USR and RANDOMIZE USR](../threads/t/what-is-the-difference-usr-and-randomize-usr-3793.md) | [5 💬](https://ts2068.groups.io/g/main/message/3793) | 2023-06-15 | Michael A. Druckenmiller |
| [West Los Angeles ZX Computer Users Group Memo, Jan. 18, 1984](../threads/t/west-los-angeles-zx-computer-users-group-memo-jan-18-1984-201.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/201) | 2021-07-02 | Adam Trionfo |
| [Errors running 1.44 MB FreeDOS Image file with Android IDOSBox and IBochs PC Emu](../threads/t/errors-running-1-44-mb-freedos-image-file-with-android-idosb-3130.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3130) | 2023-04-16 | qwertyfan2000 |
| [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [Help come up with questions for Danny Ross](../threads/t/help-come-up-with-questions-for-danny-ross-2625.md) [↳ #2614](https://ts2068.groups.io/g/main/message/2614) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2625) | 2023-01-08 | David Anderson |
| [MSCRIPT [From Ryan's old tapes]](../threads/t/mscript-from-ryan-s-old-tapes-2544.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2544) | 2022-12-28 | Adam Trionfo |
| [SAVE and LOAD cheat sheets](../threads/t/save-and-load-cheat-sheets-6445.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6445) | 2024-04-06 | RichJ |
| [2026 Vintage Computer Fest attendance and coordination](../threads/t/2026-vintage-computer-fest-attendance-and-coordination-8798.md) | [4 💬](https://ts2068.groups.io/g/main/message/8798) | 2025-12-01 | David Anderson |
| [Adam's T/S 2068 Blog #2 (July 7, 2022) - Chapter 1: “Colour Plotting”](../threads/t/adam-s-t-s-2068-blog-2-july-7-2022-chapter-1-colour-plotting-1768.md) | [4 💬](https://ts2068.groups.io/g/main/message/1768) | 2022-07-23 | Adam Trionfo |
| ["Ant Attack" Played at Timex](../threads/t/ant-attack-played-at-timex-1069.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1069) | 2022-03-31 | Adam Trionfo |
| [Hi-Res Upgrade](../threads/t/hi-res-upgrade-7815.md) | [4 💬](https://ts2068.groups.io/g/main/message/7815) | 2025-03-09 | larry lorenson |
| [Multiple video monitor output](../threads/t/multiple-video-monitor-output-7423.md) | [4 💬](https://ts2068.groups.io/g/main/message/7423) | 2024-12-10 | qwertyfan2000 |
| [Possible Obituary Al Feng of Platypus Software](../threads/t/possible-obituary-al-feng-of-platypus-software-3195.md) | [3 💬](https://ts2068.groups.io/g/main/message/3195) | 2023-04-20 | Adam Trionfo |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [Grimm’s iry Trails with TS 1500](../threads/t/grimm-s-iry-trails-with-ts-1500-2767.md) | [3 💬](https://ts2068.groups.io/g/main/message/2767) | 2023-01-30 | David Anderson |
| [Update on my BASIC Interpreter](../threads/t/update-on-my-basic-interpreter-2581.md) | [3 💬](https://ts2068.groups.io/g/main/message/2581) | 2023-01-02 | tbaaron |
| [Ryan, I hope you don’t mind](../threads/t/ryan-i-hope-you-don-t-mind-6111.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6111) | 2024-02-20 | David Anderson |
| [Keyboard connectors for ZX81/TS1000](../threads/t/keyboard-connectors-for-zx81-ts1000-8626.md) | [3 💬](https://ts2068.groups.io/g/main/message/8626) | 2025-10-21 | T2 |
| [Synchro-Sette Tapes?](../threads/t/synchro-sette-tapes-1565.md) | [3 💬](https://ts2068.groups.io/g/main/message/1565) | 2022-06-09 | Adam Trionfo |
| [Guest Editorial from Dave Franson](../threads/t/guest-editorial-from-dave-franson-7736.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/7736) | 2025-02-10 | David Anderson |
| [TS Online User Group Meeting Monday February 3](../threads/t/ts-online-user-group-meeting-monday-february-3-7669.md) [↳ #7659](https://ts2068.groups.io/g/main/message/7659) | [3 💬](https://ts2068.groups.io/g/main/message/7669) | 2025-02-03 | David Anderson |
| [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| [Next Zoom meeting](../threads/t/next-zoom-meeting-8805.md) | [2 💬](https://ts2068.groups.io/g/main/message/8805) | 2025-12-11 | SuperMikeNJ |
| [One Per Desk Computer/Telecommunications Terminal](../threads/t/one-per-desk-computer-telecommunications-terminal-5418.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5418) | 2024-01-02 | Adam Trionfo |
| [Using "Musicola" by Canaan Software](../threads/t/using-musicola-by-canaan-software-1480.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1480) | 2022-05-19 | Adam Trionfo |
| ZX81/TS1000 tape archive | [1 💬](https://ts2068.groups.io/g/main/message/3269) | 2023-04-22 | David Anderson |
| Timex 2000 Prototype Reproduction Video: Part 1 | [1 💬](https://ts2068.groups.io/g/main/message/6893) | 2024-08-05 | Adam Trionfo |
| TS1510 Clone cartridges | [1 💬](https://ts2068.groups.io/g/main/message/6731) | 2024-07-06 | RichJ |
| Moved: Timex Sinclair Online User Group Meeting Sunday, June 23 | [1 💬](https://ts2068.groups.io/g/main/message/6649) | 2024-06-15 | David Anderson |
| New batch of RESDESIGNED TS1510 CLONE External Eprom | [1 💬](https://ts2068.groups.io/g/main/message/9074) | 2026-03-12 | larry lorenson |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, March 2, 2026  | [1 💬](https://ts2068.groups.io/g/main/message/9039) | 2026-02-24 | Group Notification |
| musing on tape problems | [1 💬](https://ts2068.groups.io/g/main/message/6392) | 2024-03-25 | Paul Holmgren |
| Quicksilva ZX80/ZX81 Hardware | [1 💬](https://ts2068.groups.io/g/main/message/6375) | 2024-03-18 | Adam Trionfo |
| TS Online User Group Meeting Sunday October 19 | [1 💬](https://ts2068.groups.io/g/main/message/8609) | 2025-10-14 | David Anderson |
| OS-64 Archived Programs? | [1 💬](https://ts2068.groups.io/g/main/message/2043) | 2022-09-30 | Adam Trionfo |
| magazine Ham Radio and Timex computer content | [1 💬](https://ts2068.groups.io/g/main/message/5856) | 2024-02-04 | Paul Holmgren |
| Computer parts for sale or trade. | [1 💬](https://ts2068.groups.io/g/main/message/8251) | 2025-06-24 | Christian Mann |
| Next group Zoom meeting: Sunday, Nov 19 | [1 💬](https://ts2068.groups.io/g/main/message/4812) | 2023-11-13 | David Anderson |
| Last update on the 8 bit consoles. | [1 💬](https://ts2068.groups.io/g/main/message/8038) | 2025-05-16 | Christian Mann |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-27 | JEFFREY L BURRELL |
| [Moon Unit calling Thin Muffin](../threads/t/moon-unit-calling-thin-muffin-3991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3991) | 2023-07-08 | David Anderson |
| 2023-06-27 Serial Port Update | [1 💬](https://ts2068.groups.io/g/main/message/3909) | 2023-06-27 | Michael A. Druckenmiller |
| Disk Drive Settings | [1 💬](https://ts2068.groups.io/g/main/message/492) | 2021-11-30 | Neil C. |
| [Data Expansion Forth Worth Newsletter, vol. 3, no. 9 (Audio Comments)](../threads/t/data-expansion-forth-worth-newsletter-vol-3-no-9-audio-comme-3653.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3653) | 2023-05-27 | Adam Trionfo |
| [Saturn Death Introduction for Timex 1000](../threads/t/saturn-death-introduction-for-timex-1000-3645.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3645) | 2023-05-27 | Adam Trionfo |
| [Quick Reference for TS Pico](../threads/t/quick-reference-for-ts-pico-5181.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/5181) | 2023-12-12 | Floppy Days Podcast - Ra |
| [Looking for 2068 Escape (game)](../threads/t/looking-for-2068-escape-game-28.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/28) | 2021-05-11 | mr.ratwell |
| [8bitnews](../threads/t/8bitnews-3813.md) | [7 💬](https://ts2068.groups.io/g/main/message/3813) | 2023-06-17 | Floppy Days Podcast - Ra |
| [VCF West](../threads/t/vcf-west-1812.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1812) | 2022-07-27 | Evie |
| [ZX-81 music video](../threads/t/zx-81-music-video-5410.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5410) | 2024-01-02 | Greg Bennett |
| [Lost Safari Introduction for Timex 1000](../threads/t/lost-safari-introduction-for-timex-1000-3647.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3647) | 2023-05-27 | Adam Trionfo |
| [Ariel Ranieri’s EPROM cartridges](../threads/t/ariel-ranieri-s-eprom-cartridges-2355.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2355) | 2022-11-19 | David Anderson |
| [Billy Skyrme (from Timex) on the TS2068 and TS3068](../threads/t/billy-skyrme-from-timex-on-the-ts2068-and-ts3068-6200.md) | [4 💬](https://ts2068.groups.io/g/main/message/6200) | 2024-02-27 | David Anderson |
| [A bit of emulated Microdrive fun](../threads/t/a-bit-of-emulated-microdrive-fun-3041.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3041) | 2023-03-26 | Ryan Gray |
| [Calling Tim Swenson](../threads/t/calling-tim-swenson-4710.md) | [2 💬](https://ts2068.groups.io/g/main/message/4710) | 2023-11-04 | Kevin |
| [Old West Shootout Introduction for Timex 1000](../threads/t/old-west-shootout-introduction-for-timex-1000-3649.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3649) | 2023-05-27 | Adam Trionfo |
| [The Black Pearl Introduction for Timex 1000](../threads/t/the-black-pearl-introduction-for-timex-1000-3646.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3646) | 2023-05-27 | Adam Trionfo |