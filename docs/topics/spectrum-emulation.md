# Spectrum emulation & software

*Emulation — running Spectrum software on TS hardware, running TS software in emulators (FUSE), and file formats.*

**99 threads · 1030 messages · 2020-10-27 → 2026-05-23**

Emulation and the related task of getting Spectrum/Timex software running on real hardware are deeply intertwined in this group, and the practical workflow that emerged is well-documented. The recurring problem is converting digitized tapes (WAV) into clean TAP/TZX files. Consensus settled on a multi-tool pipeline: command-line `tzxtools` (tzxwav, tzxplay, tzxmerge) for the bulk work, but with FUSE's "Save As" used as the reliable fallback when the standalone converters choke on a noisy WAV. Ryan Gray repeatedly demonstrated the deepest technique — massaging files in Audacity until FUSE will load them, running a second FUSE instance with a tape-header reader to recover autostart lines and CODE addresses/lengths, then writing the pieces back out. He also found `tape2wav` (leiradel) to extract audio buried inside stubborn TZX files, and shared `tzxmerge`/`cat`/`copy /b` recipes for concatenating tapes so emulators that auto-rewind keep serving up level data (this surfaced while fixing 'The Crown').

The group runs a clear set of emulators, each with a niche. Warajevo (under DOSBox) is several members' primary TS2068-mode emulator (Jeff K/qwertyfan2000); FUSE (Philip Kendall) is favored for tape recovery; ZEsarUX (Cesar Hernandez) for general use and virtual-2040-printer output; and EightyOne (Michael Wynne, now maintained by charlierobson on GitHub) for ZX81/.P files and its WAV-tweaking loader. A recurring beginner pain point — Paul Anderson couldn't get Warajevo running — exposed a documentation gap, and the group resolved to write emulator setup guides (David Anderson volunteered to record a FUSE/Windows install with OBS; Tim Swenson handles DOS/Linux builds). Persistent ZEsarUX friction also recurs: Tim Swenson kept hitting it (switching .tap files without autorun, extracting an embedded CODE block like MCSPRITES, loading bytes below RAMTOP), with Ryan and Johnny Red answering via the debug-menu LOAD Binary Block / SAVE CODE approach.

A core understanding the group repeatedly confirmed: most 'TS2068' Spectrum-derived games are really Spectrum programs run with a Spectrum ROM (via a Twister board, divMMC, or the TS-Pico's bundled custom Spectrum ROM), often lightly patched for the 2068's AY sound port and joystick. Johnny Red and David Anderson explained the 24K ROM paging quirk (HOME 16K + EXROM 8K) that makes pure-2068 SNA/Z80 snapshots tricky, and noted the TS-Pico can map a Spectrum ROM (or, in progress, a DOCK-bank cartridge ROM like OS-64) to sidestep this. Copy protection is a known wall — Adam Trionfo never beat Elite's Lenslock on real hardware or via divMMC snapshots until finding the unprotected 'Supreme Challenge' compilation version, though it runs fine under pure Spectrum emulation. Loading gotchas are well-mapped too: the 2068 is "a bit deaf" so phone/PlayZX loading needs a powered speaker inline. Mike Sr.'s from-scratch C# Z80 emulator drew detailed help from John Mark Mobley on correct overflow/half-carry flag handling.

Several threads drifted into this topic. An eBay-sourced 'plethora of programs' archiving session became the venue for Ryan's tzxtools/tape2wav breakthrough; Stano Hrda's Bratislava demo-release thread (his friend's ports autodetect US-2068 vs TC2048 AY ports) drifted into Cold War history and 'Gaming the Iron Curtain'; and a Christmas-demos thread turned into a detailed analysis of attribute-clash color rendering on CRT vs LCD. Notable people: Ryan Gray (tape recovery, zx81-utils), David Anderson (archiving, timexsinclair.com, the 2068 ROM disassembly), Adam Trionfo (real-hardware testing), Johnny Red/Joao Encarnado (Portugal — TOMATO, ZEsarUX tips), Tim Swenson (zx81list.c, builds), and Ricardo Calcagno (TS-Pico internals). Open problems remain: no real disk-system emulation for the 2068 (only FDD3000 in FUSE), no good ZX81 WAV-recovery path, and thin Windows emulator documentation.

## Key threads

- [A plethora of programs](https://ts2068.groups.io/g/main/message/3475) ([#3475 on groups.io](https://ts2068.groups.io/g/main/message/3475)) — Ryan Gray's tzxtools + tape2wav breakthrough for converting stubborn TZX/WAV files, the group's de-facto archiving pipeline.
- [Help me fix a file in The Crown?](https://ts2068.groups.io/g/main/message/5477) ([#5477 on groups.io](https://ts2068.groups.io/g/main/message/5477)) — Best deep-dive on the FUSE-massage-in-Audacity tape-recovery method plus tap/tzx concatenation tricks.
- [I need assistance](https://ts2068.groups.io/g/main/message/3081) ([#3081 on groups.io](https://ts2068.groups.io/g/main/message/3081)) — Clearest emulator survey for newcomers (Warajevo/FUSE/EightyOne/ZEsarUX) and the catalyst for writing setup guides.
- [TS 2068 GAMES](https://ts2068.groups.io/g/main/message/6044) ([#6044 on groups.io](https://ts2068.groups.io/g/main/message/6044)) — Johnny Red and David explain that most '2068' games are Spectrum-ROM programs patched for AY/joystick, plus the 24K ROM paging issue.
- [Question about TS-Pico](https://ts2068.groups.io/g/main/message/5004) ([#5004 on groups.io](https://ts2068.groups.io/g/main/message/5004)) — Ricardo Calcagno and David explain the TS-Pico mapping a Spectrum / DOCK-bank ROM, the hardware route to running Spectrum software.
- [LOAD "" CODE with Zesarux](https://ts2068.groups.io/g/main/message/5408) ([#5408 on groups.io](https://ts2068.groups.io/g/main/message/5408)) — Practical ZEsarUX recipes (debug-menu LOAD Binary Block, SAVE CODE, loading below RAMTOP) for getting raw data into the emulator.
- [Z80 TS2068 Emulator Overflow & Half Carry Flags](https://ts2068.groups.io/g/main/message/2907) ([#2907 on groups.io](https://ts2068.groups.io/g/main/message/2907)) — John Mark Mobley's worked explanation of correct Z80 overflow/half-carry handling for anyone writing their own emulator.
- [Demos for the TS2068 from Bratislava](https://ts2068.groups.io/g/main/message/1129) ([#1129 on groups.io](https://ts2068.groups.io/g/main/message/1129)) — Spectrum-coder demos that autodetect US-2068 vs TC2048 AY ports; drifts into ZX Spectrum Cold War history.

## All threads (99)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-23 | Adam Trionfo |
| ⭐ [Tetris for TS2068; was: Monitor And Dissembler TS2068?](../threads/t/tetris-for-ts2068-was-monitor-and-dissembler-ts2068-1189.md) [↳ #2915](https://ts2068.groups.io/g/main/message/2915) 📎 | [54 💬](https://ts2068.groups.io/g/main/message/1189) | 2023-02-27 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) [↳ #2719](https://ts2068.groups.io/g/main/message/2719) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-02-01 | Adam Trionfo |
| ⭐ [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-10 | Adam Trionfo |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [Elite?](../threads/t/elite-876.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/876) | 2023-10-26 | Adam Trionfo |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [I need assistance](../threads/t/i-need-assistance-3080.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/3080) | 2023-04-12 | David Anderson |
| ⭐ [LOAD "" CODE with Zesarux](../threads/t/load-code-with-zesarux-5336.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/5336) | 2024-01-01 | David Anderson |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [A couple tapes for you to play around with](../threads/t/a-couple-tapes-for-you-to-play-around-with-2628.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2628) | 2023-01-09 | David Anderson |
| ⭐ [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3676) | 2023-06-08 | Willie Jones |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-17 | Adam Trionfo |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| ⭐ [BATCODE](../threads/t/batcode-7771.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7771) | 2025-02-17 | Timothy Swenson |
| ⭐ [Raspberry Pi 4 Sinclair ZX81 Emulator](../threads/t/raspberry-pi-4-sinclair-zx81-emulator-9082.md) | [12 💬](https://ts2068.groups.io/g/main/message/9082) | 2026-03-31 | John Mobley |
| ⭐ [Emulators](../threads/t/emulators-3299.md) | [12 💬](https://ts2068.groups.io/g/main/message/3299) | 2025-06-24 | Timothy Swenson |
| ⭐ [Those New Mexico Timex Fans](../threads/t/those-new-mexico-timex-fans-3585.md) [↳ #3610](https://ts2068.groups.io/g/main/message/3610) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3585) | 2023-05-22 | Carl Miles |
| ⭐ [SE Basic on Timex 2068](../threads/t/se-basic-on-timex-2068-9365.md) | [11 💬](https://ts2068.groups.io/g/main/message/9365) | 2026-05-15 | Michael Hart |
| ⭐ [Elite without Lens Lock Tech?](../threads/t/elite-without-lens-lock-tech-798.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/798) | 2022-02-22 | Adam Trionfo |
| ⭐ [TS2068 ROMS](../threads/t/ts2068-roms-9381.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9381) | 2026-05-20 | Joe VandeZande |
| ⭐ [New: How to use ZX Spectrum mode on your TS-Pico](../threads/t/new-how-to-use-zx-spectrum-mode-on-your-ts-pico-5444.md) | [8 💬](https://ts2068.groups.io/g/main/message/5444) | 2024-01-05 | David Anderson |
| ⭐ [Spectrum Cart Conversions to T/S 2068?](../threads/t/spectrum-cart-conversions-to-t-s-2068-622.md) | [7 💬](https://ts2068.groups.io/g/main/message/622) | 2022-01-06 | Kevin Steinhaus |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [TS2068 Cartridge Boards - Somethings Wrong](../threads/t/ts2068-cartridge-boards-somethings-wrong-3111.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3111) | 2023-05-15 | David Anderson |
| ⭐ [Support for TS2068 Basic in zmakebas](../threads/t/support-for-ts2068-basic-in-zmakebas-1667.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1667) | 2022-06-30 | Adam Trionfo |
| ⭐ [WAV to TAP](../threads/t/wav-to-tap-1031.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1031) | 2022-03-21 | David Anderson |
| ⭐ [Errors running 1.44 MB FreeDOS Image file with Android IDOSBox and IBochs PC Emu](../threads/t/errors-running-1-44-mb-freedos-image-file-with-android-idosb-3130.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3130) | 2023-04-16 | qwertyfan2000 |
| ⭐ [Fuse, Zesarux, Eightyone emulators](../threads/t/fuse-zesarux-eightyone-emulators-9204.md) | [4 💬](https://ts2068.groups.io/g/main/message/9204) | 2026-04-09 | larry lorenson |
| ⭐ [Lunar Jetman and Jet Set Willy on the TS2068](../threads/t/lunar-jetman-and-jet-set-willy-on-the-ts2068-6204.md) | [4 💬](https://ts2068.groups.io/g/main/message/6204) | 2024-02-27 | Adam Trionfo |
| ⭐ [Jupiter Ace emulation cartridge for real T/S 2068](../threads/t/jupiter-ace-emulation-cartridge-for-real-t-s-2068-8236.md) | [4 💬](https://ts2068.groups.io/g/main/message/8236) | 2025-06-23 | qwertyfan2000 |
| ⭐ [TC2048 Hi-Resolution Graphics](../threads/t/tc2048-hi-resolution-graphics-9115.md) | [3 💬](https://ts2068.groups.io/g/main/message/9115) | 2026-03-24 | Gus Lahoski |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [BasinC Developing Environment for Spectrum](../threads/t/basinc-developing-environment-for-spectrum-1382.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1382) | 2022-05-04 | Adam Trionfo |
| ⭐ [FPGA Board Update](../threads/t/fpga-board-update-442.md) | [3 💬](https://ts2068.groups.io/g/main/message/442) | 2021-11-08 | JEFFREY L BURRELL |
| ⭐ [TAPir program](../threads/t/tapir-program-7309.md) | [3 💬](https://ts2068.groups.io/g/main/message/7309) | 2024-11-15 | Ricardo Calcagno |
| ⭐ [Paper on Converting Spectrum assembly to T/S 2068](../threads/t/paper-on-converting-spectrum-assembly-to-t-s-2068-73.md) | [3 💬](https://ts2068.groups.io/g/main/message/73) | 2021-06-05 | Timothy Swenson |
| ⭐ [A bit of emulated Microdrive fun](../threads/t/a-bit-of-emulated-microdrive-fun-3041.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3041) | 2023-03-26 | Ryan Gray |
| ⭐ [Converting ZX Spectrum Machine Language programs to run on the TS2068](../threads/t/converting-zx-spectrum-machine-language-programs-to-run-on-t-4967.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4967) | 2023-11-22 | Carl Miles |
| ⭐ [Spectrum BASIC "emulators"](../threads/t/spectrum-basic-emulators-4562.md) | [2 💬](https://ts2068.groups.io/g/main/message/4562) | 2023-10-25 | Ryan Gray |
| ⭐ [ZX-Basicus](../threads/t/zx-basicus-7820.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7820) | 2025-03-12 | Ryan Gray |
| ⭐ [Documentation for creating and testing T/S 2068 DCK files with DOSBox](../threads/t/documentation-for-creating-and-testing-t-s-2068-dck-files-wi-7551.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7551) | 2025-01-30 | qwertyfan2000 |
| ⭐ [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-26 | Ryan Gray |
| ⭐ Sinclaude | [1 💬](https://ts2068.groups.io/g/main/message/8391) | 2025-08-11 | David Anderson |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-31 | David Anderson |
| ⭐ Timex/Sinclair emulators-Z-80 IM 2 | [1 💬](https://ts2068.groups.io/g/main/message/7532) | 2025-01-16 | qwertyfan2000 |
| [Spectrum and Times Christmas Demos](../threads/t/spectrum-and-times-christmas-demos-5237.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/5237) | 2023-12-25 | Adam Trionfo |
| [Demos for the TS2068 from Bratislava - Central Europe](../threads/t/demos-for-the-ts2068-from-bratislava-central-europe-1098.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/1098) | 2022-06-20 | Adam Trionfo |
| ["Diamond Mike" for T/S 2068 Archived](../threads/t/diamond-mike-for-t-s-2068-archived-3368.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/3368) | 2024-02-03 | Adam Trionfo |
| [TS 2068 GAMES](../threads/t/ts-2068-games-5990.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5990) | 2024-02-20 | Greg Skuza |
| [A new book](../threads/t/a-new-book-9217.md) [↳ #9246](https://ts2068.groups.io/g/main/message/9246) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/9217) | 2026-04-12 | David Anderson |
| [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd |
| [Help with Timmy Demo for 2068](../threads/t/help-with-timmy-demo-for-2068-188.md) | [11 💬](https://ts2068.groups.io/g/main/message/188) | 2021-10-27 | Adam Trionfo |
| [A new game](../threads/t/a-new-game-4303.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4303) | 2023-09-22 | David Anderson |
| [Spectrum emulation cartridge](../threads/t/spectrum-emulation-cartridge-11.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/11) | 2021-12-15 | David Anderson |
| [IDE for Sinclair software development](../threads/t/ide-for-sinclair-software-development-4843.md) | [9 💬](https://ts2068.groups.io/g/main/message/4843) | 2023-11-17 | David Anderson |
| [Spectrum Terminal](../threads/t/spectrum-terminal-5647.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5647) | 2024-01-17 | Adam Trionfo |
| [Another 2 demos for TS2068 from Busysoft](../threads/t/another-2-demos-for-ts2068-from-busysoft-1560.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1560) | 2022-08-05 | Adam Trionfo |
| [New Timex-native AY demo - now with famouns FX soundtrack](../threads/t/new-timex-native-ay-demo-now-with-famouns-fx-soundtrack-1184.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1184) | 2022-06-09 | Adam Trionfo |
| [ZX Spectrum Software Catalog](../threads/t/zx-spectrum-software-catalog-1392.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1392) | 2022-05-05 | Jeff Mazur |
| [Link with 81 hires games](../threads/t/link-with-81-hires-games-6854.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6854) | 2024-08-09 | Adam Trionfo |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [2068 rom.bin file](../threads/t/2068-rom-bin-file-544.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/544) | 2021-12-13 | Willie Jones |
| [Clobber Castle, and old type-in](../threads/t/clobber-castle-and-old-type-in-3110.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3110) | 2023-04-14 | Ryan Gray |
| [Timex/Sinclair 2068 Quick Facts Sheet](../threads/t/timex-sinclair-2068-quick-facts-sheet-9243.md) | [6 💬](https://ts2068.groups.io/g/main/message/9243) | 2026-04-12 | Joao Encarnado |
| [Romswitch - nice surprise](../threads/t/romswitch-nice-surprise-6752.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6752) | 2024-07-10 | John Lech |
| [Neat YouTube Video about early computer Emulation including the ZX81 / TS1000 an](../threads/t/neat-youtube-video-about-early-computer-emulation-including--2595.md) | [6 💬](https://ts2068.groups.io/g/main/message/2595) | 2023-01-04 | Carl Miles |
| [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| [Eightyone Emulator](../threads/t/eightyone-emulator-2129.md) | [6 💬](https://ts2068.groups.io/g/main/message/2129) | 2022-10-17 | JEFFREY L BURRELL |
| [TS2068 Keyboard](../threads/t/ts2068-keyboard-7306.md) | [5 💬](https://ts2068.groups.io/g/main/message/7306) | 2024-11-15 | larry lorenson |
| [Loading programs into Fuse and Eightyone](../threads/t/loading-programs-into-fuse-and-eightyone-3337.md) | [5 💬](https://ts2068.groups.io/g/main/message/3337) | 2023-04-30 | larry lorenson |
| [Help with ZX81 Keyboard Stickers on USB Keyboard](../threads/t/help-with-zx81-keyboard-stickers-on-usb-keyboard-2758.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2758) | 2023-01-29 | Ryan Gray |
| [Emulator keyboard](../threads/t/emulator-keyboard-2209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2209) | 2022-10-25 | Ryan Gray |
| [Notorious RPG](../threads/t/notorious-rpg-4920.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4920) | 2023-11-21 | David Anderson |
| [Interesting stuff on ftp.nvg.ntnu.no](../threads/t/interesting-stuff-on-ftp-nvg-ntnu-no-3554.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3554) | 2023-05-19 | David Anderson |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [A reference and a question](../threads/t/a-reference-and-a-question-7528.md) | [3 💬](https://ts2068.groups.io/g/main/message/7528) | 2025-01-09 | Ricardo Calcagno |
| [Keyword reference card v2](../threads/t/keyword-reference-card-v2-3504.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3504) | 2023-05-22 | David Anderson |
| [AI recreations of ZX Spectrum loading screens](../threads/t/ai-recreations-of-zx-spectrum-loading-screens-9322.md) | [2 💬](https://ts2068.groups.io/g/main/message/9322) | 2026-04-28 | Josef Jelinek |
| [Best TS1000/ZX81 Emulator for MACOS and Windows](../threads/t/best-ts1000-zx81-emulator-for-macos-and-windows-924.md) | [2 💬](https://ts2068.groups.io/g/main/message/924) | 2022-03-04 | Jimmy Ipock |
| [PAL Software on my T/S 2068](../threads/t/pal-software-on-my-t-s-2068-676.md) | [2 💬](https://ts2068.groups.io/g/main/message/676) | 2022-01-23 | Adam Trionfo |
| [.SNA Files with Spin Spectrum emulator](../threads/t/sna-files-with-spin-spectrum-emulator-3844.md) | [2 💬](https://ts2068.groups.io/g/main/message/3844) | 2023-06-20 | Adam Trionfo |
| Eightyone program | [1 💬](https://ts2068.groups.io/g/main/message/3245) | 2023-04-22 | larry lorenson |
| [ESPectrum](../threads/t/espectrum-6948.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6948) | 2024-08-20 | David Anderson |
| [New Fuse!](../threads/t/new-fuse-9134.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9134) | 2026-03-26 | David Anderson |
| Spectrum ROM TCC | [1 💬](https://ts2068.groups.io/g/main/message/6535) | 2024-05-08 | RichJ |
| ["Tenebra" - New Rogue-Like Game for T/S 2068](../threads/t/tenebra-new-rogue-like-game-for-t-s-2068-6374.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6374) | 2024-03-18 | Adam Trionfo |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| Atari Game Ports to T/S 2068 and/or ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/1807) | 2022-07-23 | Adam Trionfo |
| I need a ZX Spectrum Emulator ROM | [1 💬](https://ts2068.groups.io/g/main/message/12) | 2020-10-27 | aelfstangard |
| [Byte Power Tape Magazine (Fall 1987)](../threads/t/byte-power-tape-magazine-fall-1987-3440.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3440) | 2023-05-08 | Adam Trionfo |
| eightyone loading issue | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| [Living room gaming](../threads/t/living-room-gaming-5407.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5407) | 2024-01-02 | Adam Trionfo |
| [Eightyone Debug window](../threads/t/eightyone-debug-window-2127.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2127) | 2022-10-16 | JEFFREY L BURRELL |