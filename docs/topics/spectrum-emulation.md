# Spectrum emulation & software

*Emulation — running Spectrum software on TS hardware, running TS software in emulators (FUSE), and file formats.*

**157 threads · 1569 messages · 2002-05-28 → 2026-10-06**

Running Spectrum software on the 2068 has two Yahoo-era roots. The first is the 2006 ZX Spectrum ROM in TS2068 thread, a long technical discussion of putting a real Spectrum ROM into the machine. Johnny Red (Joao Encarnado) pointed out that the remaining incompatibility is in hardware, not software: the TS2068 buffers its buses where the Spectrum and TC machines use resistors. Richard Atkinson posted EXROM patches so a Spectrum 128 ROM could boot on a 2068, and Jarek Adamski explained the reset-timing delay needed before writing to port #7FFD. In the second, 2013–19's Switchable ROM modification, Richard (rga24) documented and offered as a service a mod that puts Spectrum 48K and Timex ROMs on EPROMs selected by the channel 2/3 switch. Others pointed to the Twister board, Don Dindang's selectable-ROM board and joystick cards on sellmyretro. Two other threads touch the topic only in passing: the 2009 Zebra Graphics Designer thread (about preservation, where Al Hartman objected to Zebra software being posted) and 2017's How active are TS2068 users? (the Spectrum Next and Twister board).

In the groups.io era the hardware path became the Twister board plus divMMC. Adam Trionfo's 2022 divMMC thread found that TAP/TZX files load instantly through a Spectrum ROM, with occasional boot hangs blamed on the 2068's weak 5V supply. The TS-Pico then took over, shipping a customized Spectrum ROM. In 2023's Question about TS-Pico, David Anderson and Ricardo Calcagno explained how it maps HOME ROM, EXROM and DOCK banks from flash, with OS-64 cartridge loading in the works. In TS 2068 GAMES, Greg Skuza's Z80/SNA/JLO game sets turned out to be Spectrum programs patched to use the 2068's AY ports and joystick under a Spectrum ROM. Johnny Red noted that snapshot loading is complicated by the 2068's paged 24K ROMs and extra system variables. Adam's long Elite saga ended in 2023 with the Lenslock-free Supreme Challenge release, which runs on the 2068 in Spectrum mode.

On the emulator side, the group's toolkit is FUSE (Philip Kendall), ZEsarUX, EightyOne and Warajevo under DOSBox. In 2023's I need assistance, Jeff K described Warajevo as their primary 2068 emulator, and the thread ended with plans for Windows emulator guides. FUSE's adaptive tape loader is the last resort for difficult WAVs. In Help me fix a file in The Crown? (2024), Ryan Gray described massaging audio until FUSE loads it, then re-saving with the help of a header utility and tzxtools (tzxwav/tzxmerge), and he rebuilt The Crown's level tapes as concatenated TAPs. Format work included Zebra FDD 3-inch disk images (CPCDiskXP / Greaseweazle, with TOMATO converting TOS disks to TAP), leiradel's tape2wav for reversing TZX files, Ryan's zx81-utils for .P listings, and Interface 1bis working only in Warajevo. In 2026, Charlie Day's new TimexSinclair ROM alpha test exposed emulator differences: John Stroebel found EightyOne treats the EXROM as eight 8K banks where FUSE mirrors it, and ZEsarUX needed an EXROM patch.

Several threads only drifted in, as cases of testing software in emulators: the Christmas-demo thread (Polish TC/2068 AY demos, plus CRT colour blending versus RGB), Demos from Bratislava (demos that auto-detect TS2068 or TC2048 AY ports), the Diamond Mike archive (too fast under ZEsarUX and FUSE), the image-converter thread (img2spec / SCREEN$ tools), Grimm's Fairy Trails (EightyOne for the ZX81), and LOAD "" CODE in ZEsarUX.

## Key threads

- [ZX Spectrum ROM in TS2068](https://ts2068.groups.io/g/main/message/2046) ([#2046 on groups.io](https://ts2068.groups.io/g/main/message/2046)) — The foundational Yahoo-era discussion of Spectrum ROMs in the 2068: bus buffering differences, Spectrum 128 EXROM patches and #7FFD reset timing.
- [Switchable Timex Sinclair 2068 ROM modification](https://ts2068.groups.io/g/main/message/1562) ([#1562 on groups.io](https://ts2068.groups.io/g/main/message/1562)) — Documents the EPROM mod that uses the channel switch to select the Spectrum ROM, plus where to buy emulator ROMs and Twister boards.
- [I Got My Spectrum divMMC Today!](https://ts2068.groups.io/g/main/message/1450) ([#1450 on groups.io](https://ts2068.groups.io/g/main/message/1450)) — The modern Spectrum-on-2068 setup (Twister board plus divMMC) and the power limits it runs into.
- [Question about TS-Pico](https://ts2068.groups.io/g/main/message/835) ([#835 on groups.io](https://ts2068.groups.io/g/main/message/835)) — How the TS-Pico maps a custom Spectrum ROM, EXROM and DOCK banks, and the plans for OS-64.
- [Help me fix a file in The Crown?](https://ts2068.groups.io/g/main/message/778) ([#778 on groups.io](https://ts2068.groups.io/g/main/message/778)) — A detailed case study of rescuing a tape through FUSE, tzxtools and TAP concatenation for the Pico.
- [I need assistance](https://ts2068.groups.io/g/main/message/1092) ([#1092 on groups.io](https://ts2068.groups.io/g/main/message/1092)) — A survey of the group's emulators (Warajevo/DOSBox, FUSE, EightyOne, ZEsarUX) and the start of emulator guides.
- [TS 2068 GAMES](https://ts2068.groups.io/g/main/message/728) ([#728 on groups.io](https://ts2068.groups.io/g/main/message/728)) — Spectrum games patched for 2068 AY and joystick, and why snapshot loading is hard with the 2068's paged ROMs.
- [New TimexSinclair ROM - Alpha test](https://ts2068.groups.io/g/main/message/16) ([#16 on groups.io](https://ts2068.groups.io/g/main/message/16)) — A new ROM tested in FUSE, EightyOne and ZEsarUX, exposing differences in how each emulates the EXROM.
- [Elite?](https://ts2068.groups.io/g/main/message/877) ([#877 on groups.io](https://ts2068.groups.io/g/main/message/877)) — Getting Elite to run in Spectrum mode, which finally worked with the Lenslock-free Supreme Challenge release.
- [Zebra FDD 3” sk images](https://ts2068.groups.io/g/main/message/1200) ([#1200 on groups.io](https://ts2068.groups.io/g/main/message/1200)) — Imaging and extracting Zebra FDD disks into formats emulators can load.

## All threads (157)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum ROM in TS2068](../threads/t/zx-spectrum-rom-in-ts2068-1001052.md) 📎 | [75 💬](https://archive.org/details/ts2068messages) | 2006-12-13 | Timex |
| ⭐ [Some news. Also looking for Zebra Systems Graphics designer](../threads/t/some-news-also-looking-for-zebra-systems-graphics-designer-1002351.md) 📎 | [68 💬](https://archive.org/details/ts2068messages) | 2009-08-22 | Timex |
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-22 | Adam Trionfo |
| ⭐ [Tetris for TS2068; was: Monitor And Dissembler TS2068?](../threads/t/tetris-for-ts2068-was-monitor-and-dissembler-ts2068-1189.md) [↳ #2915](https://ts2068.groups.io/g/main/message/2915) 📎 | [54 💬](https://ts2068.groups.io/g/main/message/1189) | 2023-02-26 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) [↳ #2719](https://ts2068.groups.io/g/main/message/2719) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-01-31 | Adam Trionfo |
| ⭐ [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-09 | Adam Trionfo |
| ⭐ [Switchable Timex Sinclair 2068 ROM modification](../threads/t/switchable-timex-sinclair-2068-rom-modification-1003483.md) [↳](../threads/t/switchable-timex-sinclair-2068-rom-modification-1003483.md) 📎 | [26 💬](https://archive.org/details/ts2068messages) | 2019-06-23 | Richard Atkinson |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [Elite?](../threads/t/elite-876.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/876) | 2023-10-26 | Adam Trionfo |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [I need assistance](../threads/t/i-need-assistance-3080.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/3080) | 2023-04-11 | David Anderson |
| ⭐ [LOAD "" CODE with Zesarux](../threads/t/load-code-with-zesarux-5336.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/5336) | 2024-01-01 | David Anderson |
| ⭐ [New TimexSinclair ROM - Alpha test](../threads/t/new-timexsinclair-rom-alpha-test-9721.md) [↳ #9722](https://ts2068.groups.io/g/main/message/9722) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/9721) | 2026-08-27 | Charlie Day |
| ⭐ [TS2068 Spectrum ROM/emulator board/etc](../threads/t/ts2068-spectrum-rom-emulator-board-etc-1002809.md) | [18 💬](https://archive.org/details/ts2068messages) | 2011-05-24 | pxx1_2000_32724 |
| ⭐ [Emulators](../threads/t/emulators-3299.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/3299) | 2026-08-20 | John Stroebel via groups |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [A couple tapes for you to play around with](../threads/t/a-couple-tapes-for-you-to-play-around-with-2628.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2628) | 2023-01-09 | David Anderson |
| ⭐ [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3676) | 2023-06-08 | Willie Jones |
| ⭐ [Spectrum Emulator Cart Emulates...](../threads/t/spectrum-emulator-cart-emulates-1003472.md) | [15 💬](https://archive.org/details/ts2068messages) | 2013-11-10 | Adam Trionfo |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-16 | Adam Trionfo |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [Timex Archive uploaded](../threads/t/timex-archive-uploaded-1002737.md) | [14 💬](https://archive.org/details/ts2068messages) | 2011-04-07 | cheveron |
| ⭐ [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| ⭐ [BATCODE](../threads/t/batcode-7771.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7771) | 2025-02-17 | Timothy Swenson |
| ⭐ [FPGA TS2068](../threads/t/fpga-ts2068-1003800.md) | [12 💬](https://archive.org/details/ts2068messages) | 2016-05-16 | jburrell7 |
| ⭐ [Does anyone know where I can find a  Spectrum  Emulator Cartridge](../threads/t/does-anyone-know-where-i-can-find-a-spectrum-emulator-cartri-1003650.md) | [12 💬](https://archive.org/details/ts2068messages) | 2015-06-25 | Pete Rittwage |
| ⭐ [Raspberry Pi 4 Sinclair ZX81 Emulator](../threads/t/raspberry-pi-4-sinclair-zx81-emulator-9082.md) | [12 💬](https://ts2068.groups.io/g/main/message/9082) | 2026-03-31 | John Mobley |
| ⭐ [Those New Mexico Timex Fans](../threads/t/those-new-mexico-timex-fans-3585.md) [↳ #3610](https://ts2068.groups.io/g/main/message/3610) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3585) | 2023-05-22 | Carl Miles |
| ⭐ [SE Basic on Timex 2068](../threads/t/se-basic-on-timex-2068-9365.md) | [11 💬](https://ts2068.groups.io/g/main/message/9365) | 2026-05-15 | Michael Hart |
| ⭐ [Retro-pixel-converter updates](../threads/t/retro-pixel-converter-updates-9498.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9498) | 2026-06-28 | Josef Jelinek |
| ⭐ [Where to download TS2068 programs?](../threads/t/where-to-download-ts2068-programs-1003822.md) | [10 💬](https://archive.org/details/ts2068messages) | 2015-12-23 | eebuckeye |
| ⭐ [Elite without Lens Lock Tech?](../threads/t/elite-without-lens-lock-tech-798.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/798) | 2022-02-22 | Adam Trionfo |
| ⭐ [TS2068 ROMS](../threads/t/ts2068-roms-9381.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9381) | 2026-05-20 | Joe VandeZande |
| ⭐ [New: How to use ZX Spectrum mode on your TS-Pico](../threads/t/new-how-to-use-zx-spectrum-mode-on-your-ts-pico-5444.md) | [8 💬](https://ts2068.groups.io/g/main/message/5444) | 2024-01-05 | David Anderson |
| ⭐ [Why Use "Out" for Spectrum Cartridge?](../threads/t/why-use-out-for-spectrum-cartridge-1001794.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-03-29 | Glen Goodwin |
| ⭐ [ExRom Question](../threads/t/exrom-question-9695.md) [↳ #9697](https://ts2068.groups.io/g/main/message/9697) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9695) | 2026-08-24 | David Anderson |
| ⭐ [Spectrum Cart Conversions to T/S 2068?](../threads/t/spectrum-cart-conversions-to-t-s-2068-622.md) | [7 💬](https://ts2068.groups.io/g/main/message/622) | 2022-01-06 | Kevin Steinhaus |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [TS2068 Cartridge Boards - Somethings Wrong](../threads/t/ts2068-cartridge-boards-somethings-wrong-3111.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3111) | 2023-05-15 | David Anderson |
| ⭐ [tape2tap utility and Warajevo tape to tap utility -- help needed](../threads/t/tape2tap-utility-and-warajevo-tape-to-tap-utility-help-neede-1003187.md) | [5 💬](https://archive.org/details/ts2068messages) | 2012-03-13 | hatulzabad |
| ⭐ [Support for TS2068 Basic in zmakebas](../threads/t/support-for-ts2068-basic-in-zmakebas-1667.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1667) | 2022-06-30 | Adam Trionfo |
| ⭐ [WAV to TAP](../threads/t/wav-to-tap-1031.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1031) | 2022-03-21 | David Anderson |
| ⭐ [Errors running 1.44 MB FreeDOS Image file with Android IDOSBox and IBochs PC Emu](../threads/t/errors-running-1-44-mb-freedos-image-file-with-android-idosb-3130.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3130) | 2023-04-16 | qwertyfan2000 |
| ⭐ [Fuse, Zesarux, Eightyone emulators](../threads/t/fuse-zesarux-eightyone-emulators-9204.md) | [4 💬](https://ts2068.groups.io/g/main/message/9204) | 2026-04-09 | larry lorenson |
| ⭐ [Twister board schematic](../threads/t/twister-board-schematic-1003489.md) 📎 | [4 💬](https://archive.org/details/ts2068messages) | 2013-11-11 | Phoebus Dokos |
| ⭐ [Lunar Jetman and Jet Set Willy on the TS2068](../threads/t/lunar-jetman-and-jet-set-willy-on-the-ts2068-6204.md) | [4 💬](https://ts2068.groups.io/g/main/message/6204) | 2024-02-27 | Adam Trionfo |
| ⭐ [Jupiter Ace emulation cartridge for real T/S 2068](../threads/t/jupiter-ace-emulation-cartridge-for-real-t-s-2068-8236.md) | [4 💬](https://ts2068.groups.io/g/main/message/8236) | 2025-06-23 | qwertyfan2000 |
| ⭐ [Paper on Converting Spectrum assembly to T/S 2068](../threads/t/paper-on-converting-spectrum-assembly-to-t-s-2068-73.md) | [3 💬](https://ts2068.groups.io/g/main/message/73) | 2021-06-05 | Timothy Swenson |
| ⭐ [TS2068 Emulator Recommendations?](../threads/t/ts2068-emulator-recommendations-1000716.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-07-07 | Bill |
| ⭐ [TC2048 Hi-Resolution Graphics](../threads/t/tc2048-hi-resolution-graphics-9115.md) | [3 💬](https://ts2068.groups.io/g/main/message/9115) | 2026-03-24 | Gus Lahoski |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [BasinC Developing Environment for Spectrum](../threads/t/basinc-developing-environment-for-spectrum-1382.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1382) | 2022-05-03 | Adam Trionfo |
| ⭐ [FPGA Board Update](../threads/t/fpga-board-update-442.md) | [3 💬](https://ts2068.groups.io/g/main/message/442) | 2021-11-08 | JEFFREY L BURRELL |
| ⭐ [TAPir program](../threads/t/tapir-program-7309.md) | [3 💬](https://ts2068.groups.io/g/main/message/7309) | 2024-11-15 | Ricardo Calcagno |
| ⭐ [JLO Disk extensions support added to zmakebas+](../threads/t/jlo-disk-extensions-support-added-to-zmakebas-9700.md) | [2 💬](https://ts2068.groups.io/g/main/message/9700) | 2026-08-20 | Tim H |
| ⭐ [A bit of emulated Microdrive fun](../threads/t/a-bit-of-emulated-microdrive-fun-3041.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3041) | 2023-03-25 | Ryan Gray |
| ⭐ [Questions about Spectrum Compatibility and 97% Figure](../threads/t/questions-about-spectrum-compatibility-and-97-figure-1000790.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-10-28 | Bill Loguidice |
| ⭐ [Converting ZX Spectrum Machine Language programs to run on the TS2068](../threads/t/converting-zx-spectrum-machine-language-programs-to-run-on-t-4967.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4967) | 2023-11-22 | Carl Miles |
| ⭐ [Spectrum BASIC "emulators"](../threads/t/spectrum-basic-emulators-4562.md) | [2 💬](https://ts2068.groups.io/g/main/message/4562) | 2023-10-25 | Ryan Gray |
| ⭐ [ZX-Basicus](../threads/t/zx-basicus-7820.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7820) | 2025-03-12 | Ryan Gray |
| ⭐ [Documentation for creating and testing T/S 2068 DCK files with DOSBox](../threads/t/documentation-for-creating-and-testing-t-s-2068-dck-files-wi-7551.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7551) | 2025-01-30 | qwertyfan2000 |
| ⭐ [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-25 | Ryan Gray |
| ⭐ [SNA to LROS cartridge converter](../threads/t/sna-to-lros-cartridge-converter-1002994.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-08-11 | cheveron |
| ⭐ Sinclaude | [1 💬](https://ts2068.groups.io/g/main/message/8391) | 2025-08-11 | David Anderson |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-30 | David Anderson |
| ⭐ Timex/Sinclair emulators-Z-80 IM 2 | [1 💬](https://ts2068.groups.io/g/main/message/7532) | 2025-01-16 | qwertyfan2000 |
| [Spectrum and Times Christmas Demos](../threads/t/spectrum-and-times-christmas-demos-5237.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/5237) | 2023-12-24 | Adam Trionfo |
| [How active are TS2068 users?](../threads/t/how-active-are-ts2068-users-1003894.md) [↳](../threads/t/how-active-are-ts2068-users-1003894.md) | [33 💬](https://archive.org/details/ts2068messages) | 2017-05-20 | Bill Loguidice |
| [Demos for the TS2068 from Bratislava - Central Europe](../threads/t/demos-for-the-ts2068-from-bratislava-central-europe-1098.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/1098) | 2022-06-20 | Adam Trionfo |
| ["Diamond Mike" for T/S 2068 Archived](../threads/t/diamond-mike-for-t-s-2068-archived-3368.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/3368) | 2024-02-03 | Adam Trionfo |
| [Zebra Systems Videos Posted](../threads/t/zebra-systems-videos-posted-1001981.md) | [28 💬](https://archive.org/details/ts2068messages) | 2008-12-13 | Timex |
| [TS 2068 GAMES](../threads/t/ts-2068-games-5990.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5990) | 2024-02-19 | Greg Skuza |
| [A new book](../threads/t/a-new-book-9217.md) [↳ #9246](https://ts2068.groups.io/g/main/message/9246) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/9217) | 2026-04-12 | David Anderson |
| [Blast From the Past](../threads/t/blast-from-the-past-1003203.md) | [18 💬](https://archive.org/details/ts2068messages) | 2013-05-13 | lvnmgk |
| [Spectrum Emulator](../threads/t/spectrum-emulator-1001063.md) | [17 💬](https://archive.org/details/ts2068messages) | 2006-11-29 | Jarek Adamski |
| [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| [Winky II board](../threads/t/winky-ii-board-1002087.md) | [11 💬](https://archive.org/details/ts2068messages) | 2009-03-03 | consocius |
| [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd |
| [Help with Timmy Demo for 2068](../threads/t/help-with-timmy-demo-for-2068-188.md) | [11 💬](https://ts2068.groups.io/g/main/message/188) | 2021-10-27 | Adam Trionfo |
| [Spectrum Emulator options](../threads/t/spectrum-emulator-options-1000312.md) | [10 💬](https://archive.org/details/ts2068messages) | 2004-06-05 | Johnny Red |
| [A new game](../threads/t/a-new-game-4303.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4303) | 2023-09-22 | David Anderson |
| [Spectrum emulation cartridge](../threads/t/spectrum-emulation-cartridge-11.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/11) | 2021-12-15 | David Anderson |
| [Does anyone know where I can find a Spectrum Emulator Cartridge?](../threads/t/does-anyone-know-where-i-can-find-a-spectrum-emulator-cartri-1003643.md) | [9 💬](https://archive.org/details/ts2068messages) | 2015-06-23 | jhiggins327 |
| [IDE for Sinclair software development](../threads/t/ide-for-sinclair-software-development-4843.md) | [9 💬](https://ts2068.groups.io/g/main/message/4843) | 2023-11-16 | David Anderson |
| [TS 2068 emulator](../threads/t/ts-2068-emulator-1001027.md) | [8 💬](https://archive.org/details/ts2068messages) | 2006-10-12 | Mauricio Impallari |
| [Simple Needs...](../threads/t/simple-needs-1000461.md) | [8 💬](https://archive.org/details/ts2068messages) | 2004-07-27 | Jack Boatwright |
| [Spectrum Terminal](../threads/t/spectrum-terminal-5647.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5647) | 2024-01-17 | Adam Trionfo |
| [Another 2 demos for TS2068 from Busysoft](../threads/t/another-2-demos-for-ts2068-from-busysoft-1560.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1560) | 2022-08-05 | Adam Trionfo |
| [New Timex-native AY demo - now with famouns FX soundtrack](../threads/t/new-timex-native-ay-demo-now-with-famouns-fx-soundtrack-1184.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1184) | 2022-06-08 | Adam Trionfo |
| [ZX Spectrum Software Catalog](../threads/t/zx-spectrum-software-catalog-1392.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1392) | 2022-05-04 | Jeff Mazur |
| [Link with 81 hires games](../threads/t/link-with-81-hires-games-6854.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6854) | 2024-08-09 | Adam Trionfo |
| [Looking for TS2068 Twister Board](../threads/t/looking-for-ts2068-twister-board-1003585.md) | [7 💬](https://archive.org/details/ts2068messages) | 2014-07-03 | juanjosevelez |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [ZX Spectrum emulator for TS2068 and Timex FDD](../threads/t/zx-spectrum-emulator-for-ts2068-and-timex-fdd-1000439.md) | [7 💬](https://archive.org/details/ts2068messages) | 2004-07-21 | Jarek Adamski |
| [2068 rom.bin file](../threads/t/2068-rom-bin-file-544.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/544) | 2021-12-13 | Willie Jones |
| [Clobber Castle, and old type-in](../threads/t/clobber-castle-and-old-type-in-3110.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3110) | 2023-04-14 | Ryan Gray |
| [Timex/Sinclair 2068 Quick Facts Sheet](../threads/t/timex-sinclair-2068-quick-facts-sheet-9243.md) | [6 💬](https://ts2068.groups.io/g/main/message/9243) | 2026-04-12 | Joao Encarnado |
| [Romswitch - nice surprise](../threads/t/romswitch-nice-surprise-6752.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6752) | 2024-07-10 | John Lech |
| [Spectrum emulator cartridges?](../threads/t/spectrum-emulator-cartridges-1000598.md) | [6 💬](https://archive.org/details/ts2068messages) | 2005-03-08 | Fredrick Meunier |
| [Neat YouTube Video about early computer Emulation including the ZX81 / TS1000 an](../threads/t/neat-youtube-video-about-early-computer-emulation-including--2595.md) | [6 💬](https://ts2068.groups.io/g/main/message/2595) | 2023-01-04 | Carl Miles |
| [Lemon Soft Spectrum emulator](../threads/t/lemon-soft-spectrum-emulator-1003128.md) | [6 💬](https://archive.org/details/ts2068messages) | 2012-02-19 | patohd |
| [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| [Eightyone Emulator](../threads/t/eightyone-emulator-2129.md) | [6 💬](https://ts2068.groups.io/g/main/message/2129) | 2022-10-17 | JEFFREY L BURRELL |
| [New TS2068 emulator in the browser!](../threads/t/new-ts2068-emulator-in-the-browser-9826.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9826) | 2026-10-06 | Josef Jelinek |
| [Loading programs into Fuse and Eightyone](../threads/t/loading-programs-into-fuse-and-eightyone-3337.md) | [5 💬](https://ts2068.groups.io/g/main/message/3337) | 2023-04-30 | larry lorenson |
| [TS2068 Keyboard](../threads/t/ts2068-keyboard-7306.md) | [5 💬](https://ts2068.groups.io/g/main/message/7306) | 2024-11-15 | larry lorenson |
| [Timex Computer 2068 Spectrum emulator](../threads/t/timex-computer-2068-spectrum-emulator-1001181.md) | [4 💬](https://archive.org/details/ts2068messages) | 2007-01-19 | Richard Atkinson |
| [Interesting stuff on ftp.nvg.ntnu.no](../threads/t/interesting-stuff-on-ftp-nvg-ntnu-no-3554.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3554) | 2023-05-18 | David Anderson |
| [TS2068 ZX Emulator Cartridge](../threads/t/ts2068-zx-emulator-cartridge-1003756.md) | [4 💬](https://archive.org/details/ts2068messages) | 2015-09-27 | Rich M |
| [dsk files](../threads/t/dsk-files-1000771.md) | [4 💬](https://archive.org/details/ts2068messages) | 2005-09-13 | mataron_a_kevin |
| [Help with ZX81 Keyboard Stickers on USB Keyboard](../threads/t/help-with-zx81-keyboard-stickers-on-usb-keyboard-2758.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2758) | 2023-01-29 | Ryan Gray |
| [Emulator keyboard](../threads/t/emulator-keyboard-2209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2209) | 2022-10-25 | Ryan Gray |
| [Notorious RPG](../threads/t/notorious-rpg-4920.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4920) | 2023-11-20 | David Anderson |
| [Best TS 2068 Emulator](../threads/t/best-ts-2068-emulator-1001383.md) | [4 💬](https://archive.org/details/ts2068messages) | 2007-12-07 | Adam Trionfo |
| [Keyword reference card v2](../threads/t/keyword-reference-card-v2-3504.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3504) | 2023-05-22 | David Anderson |
| [EMULATORS for ZX81 and TIMEX 1000/1500](../threads/t/emulators-for-zx81-and-timex-1000-1500-1000793.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-11-16 | zx81ab |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [Help with the EightyOne Emulator](../threads/t/help-with-the-eightyone-emulator-1003512.md) | [3 💬](https://archive.org/details/ts2068messages) | 2014-01-01 | Chatul he-Zibad |
| [Emulator woes](../threads/t/emulator-woes-1000515.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-09-16 | hatulzabad |
| [A reference and a question](../threads/t/a-reference-and-a-question-7528.md) | [3 💬](https://ts2068.groups.io/g/main/message/7528) | 2025-01-09 | Ricardo Calcagno |
| [Eightone emulator](../threads/t/eightone-emulator-1001043.md) | [2 💬](https://archive.org/details/ts2068messages) | 2006-10-13 | Stephen Wenzler |
| [OS-62, Westridge 2050 Mode, TS2068 on ebay Ending around Dec. 18, 2005](../threads/t/os-62-westridge-2050-mode-ts2068-on-ebay-ending-around-dec-1-1000866.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-12-15 | Stewart Newfeld |
| [AI recreations of ZX Spectrum loading screens](../threads/t/ai-recreations-of-zx-spectrum-loading-screens-9322.md) | [2 💬](https://ts2068.groups.io/g/main/message/9322) | 2026-04-28 | Josef Jelinek |
| [Warajevo Emulator & DOSBox](../threads/t/warajevo-emulator-dosbox-1003350.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-09-10 | hatulzabad |
| [Timex FDD 3/3000 emulator](../threads/t/timex-fdd-3-3000-emulator-1000540.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-10-25 | Jarek Adamski |
| [IDE harddisk simulation for Warajevo](../threads/t/ide-harddisk-simulation-for-warajevo-1000223.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-05-26 | Jarek Adamski |
| [Best TS1000/ZX81 Emulator for MACOS and Windows](../threads/t/best-ts1000-zx81-emulator-for-macos-and-windows-924.md) | [2 💬](https://ts2068.groups.io/g/main/message/924) | 2022-03-04 | Jimmy Ipock |
| [PAL Software on my T/S 2068](../threads/t/pal-software-on-my-t-s-2068-676.md) | [2 💬](https://ts2068.groups.io/g/main/message/676) | 2022-01-22 | Adam Trionfo |
| [.SNA Files with Spin Spectrum emulator](../threads/t/sna-files-with-spin-spectrum-emulator-3844.md) | [2 💬](https://ts2068.groups.io/g/main/message/3844) | 2023-06-20 | Adam Trionfo |
| I need a ZX Spectrum Emulator ROM | [1 💬](https://ts2068.groups.io/g/main/message/12) | 2020-10-27 | aelfstangard |
| [Byte Power Tape Magazine (Fall 1987)](../threads/t/byte-power-tape-magazine-fall-1987-3440.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3440) | 2023-05-08 | Adam Trionfo |
| eightyone loading issue | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| [MLT format in ZXVGS](../threads/t/mlt-format-in-zxvgs-1000977.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-06-14 | Jarek Adamski |
| [ANN: Spectrum SE 0.39/128 Basic for Spectrum SE](../threads/t/ann-spectrum-se-0-39-128-basic-for-spectrum-se-1000939.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-04-05 | Andrew Owen |
| [Another Spectrum and Timex emultor](../threads/t/another-spectrum-and-timex-emultor-1000927.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-03-09 | Jarek Adamski |
| [The Elwro 800 Junior emulator](../threads/t/the-elwro-800-junior-emulator-1000891.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-02-06 | Jarek Adamski |
| Eightyone program | [1 💬](https://ts2068.groups.io/g/main/message/3245) | 2023-04-22 | larry lorenson |
| [ESPectrum](../threads/t/espectrum-6948.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6948) | 2024-08-20 | David Anderson |
| [TS2068 ZX Emulator + Kempston Cartridge](../threads/t/ts2068-zx-emulator-kempston-cartridge-1003755.md) | [1 💬](https://archive.org/details/ts2068messages) | 2015-09-26 | rolandjuno |
| [Looking for emulator](../threads/t/looking-for-emulator-1000697.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-06-29 | James the Animal Tamer |
| [New Fuse!](../threads/t/new-fuse-9134.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9134) | 2026-03-26 | David Anderson |
| Spectrum ROM TCC | [1 💬](https://ts2068.groups.io/g/main/message/6535) | 2024-05-07 | RichJ |
| [Using Timex Sinclair Basic in an emulator](../threads/t/using-timex-sinclair-basic-in-an-emulator-1003329.md) | [1 💬](https://archive.org/details/ts2068messages) | 2012-07-28 | Mark Scheck |
| [Need ZX Spectrum Emulator ROM](../threads/t/need-zx-spectrum-emulator-rom-1000516.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-09-15 | hatulzabad |
| ["Tenebra" - New Rogue-Like Game for T/S 2068](../threads/t/tenebra-new-rogue-like-game-for-t-s-2068-6374.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6374) | 2024-03-18 | Adam Trionfo |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| Atari Game Ports to T/S 2068 and/or ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/1807) | 2022-07-22 | Adam Trionfo |
| [Warajevo...](../threads/t/warajevo-1000041.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-05-28 | Louis Florit |
| [Zebra Systems ZX Spectrum emulator cartridge](../threads/t/zebra-systems-zx-spectrum-emulator-cartridge-1002049.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-12-19 | zxbruno |
| [Timex 2068 In America Using Spectrum Software](../threads/t/timex-2068-in-america-using-spectrum-software-1001384.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-11-19 | Adam Trionfo |
| [Living room gaming](../threads/t/living-room-gaming-5407.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5407) | 2024-01-02 | Adam Trionfo |
| [Late approval... was Re: [ts2068] Re: TS 2068 emulator](../threads/t/late-approval-was-re-ts2068-re-ts-2068-emulator-1001050.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-10-19 | Louis Florit |
| [Wanted: TS2068 twister boards](../threads/t/wanted-ts2068-twister-boards-1003455.md) | [1 💬](https://archive.org/details/ts2068messages) | 2013-05-02 | rga24us |
| [Eightyone Debug window](../threads/t/eightyone-debug-window-2127.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2127) | 2022-10-16 | JEFFREY L BURRELL |