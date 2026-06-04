# Spectrum emulation & software

*Emulation — running Spectrum software on TS hardware, running TS software in emulators (FUSE), and file formats.*

**87 threads · 809 messages · 2020-10-27 → 2026-05-15**

Emulation is the group's everyday workbench for the TS2068/TC2068, and over many threads they've converged on a stable toolkit. The recommended emulators are **FUSE** (Philip Kendall), **ZEsarUX** (Cesar Hernandez), **EightyOne** (Michael Wynne, especially for the ZX81), and the older DOS-based **Warajevo** run under DOSBox; **Speccy** also works once you copy the TS ROM into it. Newcomers (e.g. Paul Anderson in #3080) are pointed straight at this list, with the caveat that each emulator has quirks. There is **no Spectrum-mode disk emulation for the 2068** beyond the FDD3000 in FUSE, so Larken/Oliger/AERCO disk systems can't be exercised in an emulator (David Anderson, #3674/#3679). Known pain points: ZEsarUX and EightyOne are under-documented for *saving* programs (the group even quoted ZEsarUX's author on how to save to a .tap via the Storage > Tape Output menu, #3303), and FUSE crashes when saving a screenshot while OS-64 is running (#6823).

The recurring practical task is **moving software between formats and between emulators and real hardware**. Cartridge ROM images use the .DCK format, which is a raw image plus a 9-byte Timex header encoding AROS/LROS bank-switching settings; the group repeatedly walks through adding/removing those 9 bytes and points to Johnny Red's tscart.html and Jeff Burrell's PowerBASIC/Python DCK utilities. When DCK files fail (Retronerd, #3708), the advice is to inspect the AROS/LROS bytes and ROM addressing. Tape images come as **.TAP and .TZX**; converting WAV captures with tzxwav and fixing broken BASIC headers is a known headache (David's "fix a file in The Crown" saga, #5436, where the fix was to use a real 2068 with an Oliger NMI to break in and re-save). A separate sub-thread (#2256) sought reliable TAP-to-BASIC decoders to pre-flight files before DCK conversion, and clarified that AROS-compliant BASIC can't rely on a pre-initialized variables area.

For cross-development, the consensus Z80 toolchain is **zmac** (favored by Jeff Burrell because it emits a listing file), plus **z88dk** (assembler + C compiler), rmac, and Zeus; zmac and z88dk can output .tap files ready for an emulator or a divMMC SD card (#1055). On the hardware side, the line between "emulation" and "real Spectrum" keeps blurring: **David Anderson's Spectrum-ROM switcher / Twister board** lets a real 2068 run an actual ZX Spectrum ROM, enabling divMMC, esxDOS/UnoDos, and Microdrive/Interface 1 experiments (Adam Trionfo's divMMC report #639; Carl Miles's IF1 clone #8607; Jeff Burrell's FPGA-based 2068-as-Spectrum boot #874). The **TS-Pico** can map a Spectrum or OS-64 ROM into place (#4981), and Stano Hrda's Bratislava demos show native-2068 vs. Spectrum-ROM-assisted coding with AY-port autodetection (#1098).

Still-open or partially-solved items: copy protection (Adam never got Elite past its LensLock check on real hardware or via divMMC snapshots, though it runs fine under pure Spectrum emulation, #876); whether the Pico can load .Z80 snapshots (#5990, left uncertain); printing from an emulator to a text file rather than a BMP image (#961, no clean solution found); and getting correct Z80 flag emulation (Mike Sr.'s C# emulator overflow/half-carry questions, answered in detail by John Mark Mobley, #2881). The group has repeatedly floated a dedicated video meeting and a shared emulator-setup document to consolidate this knowledge.

## Key threads

- [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) ([#874 on groups.io](https://ts2068.groups.io/g/main/message/874)) — Largest thread; Jeff Burrell boots a real TS2068 as a Spectrum via FPGA to run esxDOS/UnoDos, the deepest dive into 2068-as-Spectrum emulation in hardware.
- [I need assistance](../threads/t/i-need-assistance-3080.md) ([#3080 on groups.io](https://ts2068.groups.io/g/main/message/3080)) — The canonical newcomer onboarding thread: which emulators to run (FUSE, ZEsarUX, EightyOne, Warajevo-in-DOSBox, Speccy) and how to get them working.
- [Z80 Cross-Compiler for Spectrum/TS 2068?](../threads/t/z80-cross-compiler-for-spectrum-ts-2068-1055.md) ([#1055 on groups.io](https://ts2068.groups.io/g/main/message/1055)) — Establishes the consensus cross-dev toolchain (zmac, z88dk, rmac, Zeus) and how assembled code reaches an emulator or divMMC.
- [TS2068 working / not working Cartridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) ([#3708 on groups.io](https://ts2068.groups.io/g/main/message/3708)) — Practical guide to why DCK cartridge images succeed or fail under emulation: the 9-byte header and AROS/LROS bank-switching settings.
- [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) ([#5436 on groups.io](https://ts2068.groups.io/g/main/message/5436)) — Detailed real-world WAV-to-TZX/TAP conversion and broken-BASIC-header repair, with the workaround of breaking in on a real 2068 via the Oliger NMI.
- [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) ([#639 on groups.io](https://ts2068.groups.io/g/main/message/639)) — Shows David Anderson's Spectrum-ROM Twister board plus divMMC instantly loading TAP/TZX on a real 2068, the bridge between emulation formats and hardware.
- [Elite?](../threads/t/elite-876.md) ([#876 on groups.io](https://ts2068.groups.io/g/main/message/876)) — Documents the still-open copy-protection problem: Elite runs under Spectrum emulation but the LensLock and Z80 snapshots defeat real-hardware/divMMC attempts.
- [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) ([#2881 on groups.io](https://ts2068.groups.io/g/main/message/2881)) — For anyone writing their own emulator: a worked explanation of correct Z80 overflow and half-carry flag handling.

## All threads (87)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-25 | JEFFREY L BURRELL |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Using Larkin Disks on the T/S 2068](../threads/t/using-larkin-disks-on-the-t-s-2068-3672.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/3672) | 2023-06-07 | Adam Trionfo |
| ⭐ [Demos for the TS2068 from Bratislava - Central Europe](../threads/t/demos-for-the-ts2068-from-bratislava-central-europe-1098.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/1098) | 2022-06-20 | Adam Trionfo |
| ⭐ [First steps in getting Microdrives running on a TS2068...](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8607) | 2025-11-09 | Carl Miles |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [TS 2068 GAMES](../threads/t/ts-2068-games-5990.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5990) | 2024-02-19 | Greg Skuza |
| ⭐ [Z80 Cross-Compiler for Spectrum/TS 2068?](../threads/t/z80-cross-compiler-for-spectrum-ts-2068-1055.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/1055) | 2023-11-18 | Adam Trionfo |
| ⭐ [QuickFont](../threads/t/quickfont-1590.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1590) | 2024-02-12 | Ryan Gray |
| ⭐ [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3676) | 2023-06-08 | Willie Jones |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-16 | Adam Trionfo |
| ⭐ [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| ⭐ [Raspberry Pi 4 Sinclair ZX81 Emulator](../threads/t/raspberry-pi-4-sinclair-zx81-emulator-9082.md) | [12 💬](https://ts2068.groups.io/g/main/message/9082) | 2026-03-31 | John Mobley |
| ⭐ [Emulators](../threads/t/emulators-3299.md) | [12 💬](https://ts2068.groups.io/g/main/message/3299) | 2025-06-24 | Timothy Swenson |
| ⭐ [SE Basic on Timex 2068](../threads/t/se-basic-on-timex-2068-9365.md) | [11 💬](https://ts2068.groups.io/g/main/message/9365) | 2026-05-15 | Michael Hart |
| ⭐ [Help with Timmy Demo for 2068](../threads/t/help-with-timmy-demo-for-2068-188.md) | [11 💬](https://ts2068.groups.io/g/main/message/188) | 2021-10-27 | Adam Trionfo |
| ⭐ [David's image converter and 'The Crown' remastered?](../threads/t/david-s-image-converter-and-the-crown-remastered-9275.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9275) | 2026-04-19 | David Anderson |
| ⭐ [IDE for Sinclair software development](../threads/t/ide-for-sinclair-software-development-4843.md) | [9 💬](https://ts2068.groups.io/g/main/message/4843) | 2023-11-16 | David Anderson |
| ⭐ [New: How to use ZX Spectrum mode on your TS-Pico](../threads/t/new-how-to-use-zx-spectrum-mode-on-your-ts-pico-5444.md) | [8 💬](https://ts2068.groups.io/g/main/message/5444) | 2024-01-05 | David Anderson |
| ⭐ [New Timex-native AY demo - now with famouns FX soundtrack](../threads/t/new-timex-native-ay-demo-now-with-famouns-fx-soundtrack-1184.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1184) | 2022-06-08 | Adam Trionfo |
| ⭐ [Spectrum Cart Conversions to T/S 2068?](../threads/t/spectrum-cart-conversions-to-t-s-2068-622.md) | [7 💬](https://ts2068.groups.io/g/main/message/622) | 2022-01-06 | Kevin Steinhaus |
| ⭐ [Proposal for FPGA based advanced 2068](../threads/t/proposal-for-fpga-based-advanced-2068-51.md) | [7 💬](https://ts2068.groups.io/g/main/message/51) | 2021-05-15 | jburrell7@comcast.net |
| ⭐ [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| ⭐ [Eightyone Emulator](../threads/t/eightyone-emulator-2129.md) | [6 💬](https://ts2068.groups.io/g/main/message/2129) | 2022-10-17 | JEFFREY L BURRELL |
| ⭐ [Support for TS2068 Basic in zmakebas](../threads/t/support-for-ts2068-basic-in-zmakebas-1667.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1667) | 2022-06-30 | Adam Trionfo |
| ⭐ [WAV to TAP](../threads/t/wav-to-tap-1031.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1031) | 2022-03-21 | David Anderson |
| ⭐ [Errors running 1.44 MB FreeDOS Image file with Android IDOSBox and IBochs PC Emu](../threads/t/errors-running-1-44-mb-freedos-image-file-with-android-idosb-3130.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3130) | 2023-04-16 | qwertyfan2000 |
| ⭐ [Fuse, Zesarux, Eightyone emulators](../threads/t/fuse-zesarux-eightyone-emulators-9204.md) | [4 💬](https://ts2068.groups.io/g/main/message/9204) | 2026-04-09 | larry lorenson |
| ⭐ [Lunar Jetman and Jet Set Willy on the TS2068](../threads/t/lunar-jetman-and-jet-set-willy-on-the-ts2068-6204.md) | [4 💬](https://ts2068.groups.io/g/main/message/6204) | 2024-02-27 | Adam Trionfo |
| ⭐ [Jupiter Ace emulation cartridge for real T/S 2068](../threads/t/jupiter-ace-emulation-cartridge-for-real-t-s-2068-8236.md) | [4 💬](https://ts2068.groups.io/g/main/message/8236) | 2025-06-23 | qwertyfan2000 |
| ⭐ [TC2048 Hi-Resolution Graphics](../threads/t/tc2048-hi-resolution-graphics-9115.md) | [3 💬](https://ts2068.groups.io/g/main/message/9115) | 2026-03-24 | Gus Lahoski |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [BasinC Developing Environment for Spectrum](../threads/t/basinc-developing-environment-for-spectrum-1382.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1382) | 2022-05-03 | Adam Trionfo |
| ⭐ [FPGA Board Update](../threads/t/fpga-board-update-442.md) | [3 💬](https://ts2068.groups.io/g/main/message/442) | 2021-11-08 | JEFFREY L BURRELL |
| ⭐ [TAPir program](../threads/t/tapir-program-7309.md) | [3 💬](https://ts2068.groups.io/g/main/message/7309) | 2024-11-15 | Ricardo Calcagno |
| ⭐ [Paper on Converting Spectrum assembly to T/S 2068](../threads/t/paper-on-converting-spectrum-assembly-to-t-s-2068-73.md) | [3 💬](https://ts2068.groups.io/g/main/message/73) | 2021-06-05 | Timothy Swenson |
| ⭐ [A bit of emulated Microdrive fun](../threads/t/a-bit-of-emulated-microdrive-fun-3041.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3041) | 2023-03-25 | Ryan Gray |
| ⭐ [Converting ZX Spectrum Machine Language programs to run on the TS2068](../threads/t/converting-zx-spectrum-machine-language-programs-to-run-on-t-4967.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4967) | 2023-11-22 | Carl Miles |
| ⭐ [Spectrum BASIC "emulators"](../threads/t/spectrum-basic-emulators-4562.md) | [2 💬](https://ts2068.groups.io/g/main/message/4562) | 2023-10-25 | Ryan Gray |
| ⭐ [ZX-Basicus](../threads/t/zx-basicus-7820.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7820) | 2025-03-12 | Ryan Gray |
| ⭐ [Documentation for creating and testing T/S 2068 DCK files with DOSBox](../threads/t/documentation-for-creating-and-testing-t-s-2068-dck-files-wi-7551.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7551) | 2025-01-30 | qwertyfan2000 |
| ⭐ [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-25 | Ryan Gray |
| ⭐ Sinclaude | [1 💬](https://ts2068.groups.io/g/main/message/8391) | 2025-08-11 | David Anderson |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-30 | David Anderson |
| ⭐ Timex/Sinclair emulators-Z-80 IM 2 | [1 💬](https://ts2068.groups.io/g/main/message/7532) | 2025-01-16 | qwertyfan2000 |
| [Spectrum and Times Christmas Demos](../threads/t/spectrum-and-times-christmas-demos-5237.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/5237) | 2023-12-24 | Adam Trionfo |
| [Elite?](../threads/t/elite-876.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/876) | 2023-10-26 | Adam Trionfo |
| [I need assistance](../threads/t/i-need-assistance-3080.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/3080) | 2023-04-11 | David Anderson |
| [LOAD "" CODE with Zesarux](../threads/t/load-code-with-zesarux-5336.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/5336) | 2024-01-01 | David Anderson |
| [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd@gmail.com |
| [A new game](../threads/t/a-new-game-4303.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4303) | 2023-09-22 | David Anderson |
| [Elite without Lens Lock Tech?](../threads/t/elite-without-lens-lock-tech-798.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/798) | 2022-02-22 | Adam Trionfo |
| [Spectrum emulation cartridge](../threads/t/spectrum-emulation-cartridge-11.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/11) | 2021-12-15 | David Anderson |
| [Another 2 demos for TS2068 from Busysoft](../threads/t/another-2-demos-for-ts2068-from-busysoft-1560.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1560) | 2022-08-05 | Adam Trionfo |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [2068 rom.bin file](../threads/t/2068-rom-bin-file-544.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/544) | 2021-12-13 | Willie Jones |
| [Neat YouTube Video about early computer Emulation including the ZX81 / TS1000 an](../threads/t/neat-youtube-video-about-early-computer-emulation-including--2595.md) | [6 💬](https://ts2068.groups.io/g/main/message/2595) | 2023-01-04 | Carl Miles |
| [TS2068 Cartridge Boards - Somethings Wrong](../threads/t/ts2068-cartridge-boards-somethings-wrong-3111.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3111) | 2023-05-15 | David Anderson |
| [TS2068 Keyboard](../threads/t/ts2068-keyboard-7306.md) | [5 💬](https://ts2068.groups.io/g/main/message/7306) | 2024-11-15 | larry lorenson |
| [Loading programs into Fuse and Eightyone](../threads/t/loading-programs-into-fuse-and-eightyone-3337.md) | [5 💬](https://ts2068.groups.io/g/main/message/3337) | 2023-04-30 | larry lorenson |
| [Help with ZX81 Keyboard Stickers on USB Keyboard](../threads/t/help-with-zx81-keyboard-stickers-on-usb-keyboard-2758.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2758) | 2023-01-29 | Ryan Gray |
| [Emulator keyboard](../threads/t/emulator-keyboard-2209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2209) | 2022-10-25 | Ryan Gray |
| [Notorious RPG](../threads/t/notorious-rpg-4920.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4920) | 2023-11-20 | David Anderson |
| [Interesting stuff on ftp.nvg.ntnu.no](../threads/t/interesting-stuff-on-ftp-nvg-ntnu-no-3554.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3554) | 2023-05-18 | David Anderson |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [A reference and a question](../threads/t/a-reference-and-a-question-7528.md) | [3 💬](https://ts2068.groups.io/g/main/message/7528) | 2025-01-09 | Ricardo Calcagno |
| [Keyword reference card v2](../threads/t/keyword-reference-card-v2-3504.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3504) | 2023-05-22 | David Anderson |
| [AI recreations of ZX Spectrum loading screens](../threads/t/ai-recreations-of-zx-spectrum-loading-screens-9322.md) | [2 💬](https://ts2068.groups.io/g/main/message/9322) | 2026-04-28 | Josef Jelinek |
| [Best TS1000/ZX81 Emulator for MACOS and Windows](../threads/t/best-ts1000-zx81-emulator-for-macos-and-windows-924.md) | [2 💬](https://ts2068.groups.io/g/main/message/924) | 2022-03-04 | Jimmy Ipock |
| [PAL Software on my T/S 2068](../threads/t/pal-software-on-my-t-s-2068-676.md) | [2 💬](https://ts2068.groups.io/g/main/message/676) | 2022-01-22 | Adam Trionfo |
| [.SNA Files with Spin Spectrum emulator](../threads/t/sna-files-with-spin-spectrum-emulator-3844.md) | [2 💬](https://ts2068.groups.io/g/main/message/3844) | 2023-06-20 | Adam Trionfo |
| Eightyone program | [1 💬](https://ts2068.groups.io/g/main/message/3245) | 2023-04-22 | larry lorenson |
| [ESPectrum](../threads/t/espectrum-6948.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6948) | 2024-08-20 | David Anderson |
| [New Fuse!](../threads/t/new-fuse-9134.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9134) | 2026-03-26 | David Anderson |
| Spectrum ROM TCC | [1 💬](https://ts2068.groups.io/g/main/message/6535) | 2024-05-07 | RichJ |
| ["Tenebra" - New Rogue-Like Game for T/S 2068](../threads/t/tenebra-new-rogue-like-game-for-t-s-2068-6374.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6374) | 2024-03-18 | Adam Trionfo |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| Atari Game Ports to T/S 2068 and/or ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/1807) | 2022-07-22 | Adam Trionfo |
| I need a ZX Spectrum Emulator ROM | [1 💬](https://ts2068.groups.io/g/main/message/12) | 2020-10-27 | aelfstangard@gmail.com |
| [Byte Power Tape Magazine (Fall 1987)](../threads/t/byte-power-tape-magazine-fall-1987-3440.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3440) | 2023-05-08 | Adam Trionfo |
| eightyone loading issue | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| [Living room gaming](../threads/t/living-room-gaming-5407.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5407) | 2024-01-02 | Adam Trionfo |
| [Eightyone Debug window](../threads/t/eightyone-debug-window-2127.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2127) | 2022-10-16 | JEFFREY L BURRELL |