# Machine code, Z80 & assemblers

*Z80 machine code, assemblers, disassemblers, and low-level programming.*

**90 threads · 614 messages · 2021-06-05 → 2026-04-04**

Machine-code discussion on the list centers on three practical needs: getting a Z80 toolchain working, finding documentation for the TS2068 ROM, and bridging assembly into BASIC. On toolchains, the recurring question "what cross-assembler should I use?" has a settled set of answers: **zmac** (favored by Jeff Burrell for its listing files), **Pasmo**, the **z88dk** assembler/C compiler, **PASMO**, Oshonsoft's Z80 Simulator, and the period-authentic **Zeus** assembler (which Softsync released specifically for the 2068). A known limitation people flag is that none of these produce relocatable code. For deploying assembled code, the consensus path is to output a `.tap` (zmac and z88dk can do this) and load it via `LOAD "" CODE` in an emulator (FUSE, Zesarux/DOSBox) or onto real hardware via SD/divMMC.

The single most valuable resource the group produced is **David Anderson's TS2068 ROM disassembly book** (threads #1422 and #2700), built from the old Yahoo-group disassemblies plus Bob Orrfelt's, Lloyd Dreger's, and Wes Brzozowski's bank-switching work, and annotated against the ZX Spectrum ROM disassembly. It is described as the most complete 2068 ROM disassembly short of Timex's own source, and is sold physically and uploaded to archive.org. On calling ROM routines, the practical takeaway (from Tim Swenson) is to **use standard ROM calls rather than the 2068's function dispatcher** — the dispatcher adds overhead and breaks Spectrum portability, and porting Spectrum assembly to the 2068 usually just means changing ROM call addresses. SyncWare News articles and the "Inside the Timex Sinclair 2000" book are pointed to as reference material.

For getting machine code into a program, the established technique is to store it as decimal values in **DATA statements and POKE it into memory** (David Anderson explicitly advises against stuffing ML into REM statements on the 2068), or to keep a one-line `LOAD "" CODE` loader paired with a separate bytes tape. Mike Druckenmiller and John Mark Mobley wrote helper tools (a C# mnemonic-to-DATA converter) around this workflow. A related toolchain thread is the **zmakebas** path for type-in BASIC: Tim Swenson's `tsmake` pre-processor swaps the 2068-only tokens (SOUND, ON ERR, RESET, STICK, FREE) for Spectrum equivalents before zmakebas produces a tap — with the known gotcha that the backslash is zmakebas's block-graphics escape and must be doubled.

Notable people and projects: David Anderson (ROM disassembly, archiving), Jeff Burrell (FPGA/AROS machine-code boot ROMs, assembler advice), Tim Swenson (ZX81/2068 porting, assembly references at swensont.epizy.com, history writing), John Mark Mobley (Z80/8080 learning, flag math), François Lanciault (Tetris in Zeus), Jon Becker (TSAnim double-buffered video player), Jeremiah Stoddard (Dragon-Warrior-style tile/sprite game as a Z80 learning project), and Ryan Gray (machine-code screen-scroll routines). Still-open or in-progress areas include emulator-author questions about correctly implementing the Z80 overflow and half-carry flags, IM 2 interrupt-driven animation, and whether the TS-Pico can stream video frames fast enough for full-motion playback (hardware limits on simultaneous SD access vs. data send are the current blocker).

## Key threads

- [TS 2068 ROM Disassembly book](../threads/t/ts-2068-rom-disassembly-book-1422.md) ([#1422 on groups.io](https://ts2068.groups.io/g/main/message/1422)) — Origin of David Anderson's annotated 2068 ROM disassembly — the group's gold-standard low-level reference, drawing on Orrfelt, Dreger, and Brzozowski.
- [TS 2068 ROM Disassembly is live](../threads/t/grimm-s-fairy-trails-2700.md) ([#2700 on groups.io](https://ts2068.groups.io/g/main/message/2700)) — Announces the finished, purchasable/archive.org disassembly book; the definitive answer to 'where do I find documented 2068 ROM routines?'
- [Z80 Cross-Compiler for Spectrum/TS 2068?](../threads/t/z80-cross-compiler-for-spectrum-ts-2068-1055.md) ([#1055 on groups.io](https://ts2068.groups.io/g/main/message/1055)) — The canonical toolchain thread: zmac vs rmac vs Zeus vs z88dk, the no-relocatable-code caveat, and how to move assembled code (.tap) onto a Spectrum/2068.
- [ROM code calls in the 2068](../threads/t/new-mexico-timex-companies-was-rom-code-calls-in-the-2068-2770.md) ([#2770 on groups.io](https://ts2068.groups.io/g/main/message/2770)) — Settles the function-dispatcher vs standard ROM-call question — use plain ROM calls for less code and Spectrum portability; ports often only need address changes.
- [Creating a work space for Machine Code in a Basic Line](../threads/t/creating-a-work-space-for-machine-code-in-a-basic-line-3301.md) ([#3301 on groups.io](https://ts2068.groups.io/g/main/message/3301)) — Establishes the standard way to embed ML: DATA statements + POKE rather than REM, with technical-manual references on channels and streams.
- [Thank you, Tim Swenson! (zmakebas / tsmake)](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) ([#736 on groups.io](https://ts2068.groups.io/g/main/message/736)) — Documents the zmakebas + tsmake workflow for converting ASCII BASIC (with 2068 tokens) to tap files, a key bridge for type-in and mixed BASIC/ML listings.
- [Tetris for TS2068; was: Monitor And Dissembler TS2068?](../threads/t/tetris-for-ts2068-was-monitor-and-dissembler-ts2068-1189.md) ([#1189 on groups.io](https://ts2068.groups.io/g/main/message/1189)) — Period assemblers (Zeus, Hot Z 2068) and a real example of mixing BASIC with assembly routines to speed up display.
- [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) ([#2881 on groups.io](https://ts2068.groups.io/g/main/message/2881)) — Practical Z80 internals help — correctly computing overflow and half-carry flags, useful for anyone writing a Z80 emulator or debugging arithmetic.

## All threads (90)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Tetris for TS2068; was: Monitor And Dissembler TS2068?](../threads/t/tetris-for-ts2068-was-monitor-and-dissembler-ts2068-1189.md) 📎 | [54 💬](https://ts2068.groups.io/g/main/message/1189) | 2023-02-26 | Adam Trionfo |
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-01-31 | Adam Trionfo |
| ⭐ [New Mexico Timex Companies; was: ROM code calls in the 2068](../threads/t/new-mexico-timex-companies-was-rom-code-calls-in-the-2068-2770.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/2770) | 2023-05-19 | Adam Trionfo |
| ⭐ [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/736) | 2022-03-07 | Adam Trionfo |
| ⭐ [TSAnim: Full motion video on the T/S 2068 (all 4 frames of it)](../threads/t/tsanim-full-motion-video-on-the-t-s-2068-all-4-frames-of-it-7483.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/7483) | 2025-01-08 | Jon |
| ⭐ [Math help, please :)](../threads/t/math-help-please-4222.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/4222) | 2023-09-05 | David Anderson |
| ⭐ [Z80 Cross-Compiler for Spectrum/TS 2068?](../threads/t/z80-cross-compiler-for-spectrum-ts-2068-1055.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/1055) | 2023-11-18 | Adam Trionfo |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [Creating a work space for Machine Code in a Basic Line](../threads/t/creating-a-work-space-for-machine-code-in-a-basic-line-3301.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/3301) | 2023-04-25 | Michael A. Druckenmiller |
| ⭐ [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-15 | qwertyfan2000 |
| ⭐ [TS 2068 ROM Disassembly book](../threads/t/ts-2068-rom-disassembly-book-1422.md) | [13 💬](https://ts2068.groups.io/g/main/message/1422) | 2022-07-17 | David Anderson |
| ⭐ [Assembly Language Idea and Build Tools Example](../threads/t/assembly-language-idea-and-build-tools-example-4429.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/4429) | 2023-10-12 | John Mobley |
| ⭐ [What makes Z80 special?](../threads/t/what-makes-z80-special-1218.md) | [12 💬](https://ts2068.groups.io/g/main/message/1218) | 2022-04-14 | Adam Trionfo |
| ⭐ [zmakebas and BASIC Backslash?](../threads/t/zmakebas-and-basic-backslash-752.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/752) | 2022-02-14 | David Anderson |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ [Intel 8080 / Zilog Z80 Assembly Language](../threads/t/intel-8080-zilog-z80-assembly-language-8432.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8432) | 2025-09-07 | Adam Trionfo |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [Tricky Z80 Code](../threads/t/tricky-z80-code-8937.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8937) | 2026-01-12 | T2 |
| ⭐ [IDE for Sinclair software development](../threads/t/ide-for-sinclair-software-development-4843.md) | [9 💬](https://ts2068.groups.io/g/main/message/4843) | 2023-11-16 | David Anderson |
| ⭐ [ZXzine Issue #11 Timer in Assembly question](../threads/t/zxzine-issue-11-timer-in-assembly-question-7612.md) | [9 💬](https://ts2068.groups.io/g/main/message/7612) | 2025-01-27 | qwertyfan2000 |
| ⭐ [Undocumented Zilog Z80 Opcodes](../threads/t/undocumented-zilog-z80-opcodes-8950.md) | [8 💬](https://ts2068.groups.io/g/main/message/8950) | 2026-01-12 | John Mobley |
| ⭐ [Z80 Branch Math](../threads/t/z80-branch-math-8511.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/8511) | 2025-09-22 | John Mobley |
| ⭐ [T/S 2068 Cartridge Explorations](../threads/t/t-s-2068-cartridge-explorations-2096.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2096) | 2022-10-09 | Adam Trionfo |
| ⭐ [Serial Port Works](../threads/t/serial-port-works-4023.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4023) | 2023-07-18 | kevin.personal@aerialsea |
| ⭐ [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| ⭐ [Sinclair ZX81 Assembly Language](../threads/t/sinclair-zx81-assembly-language-8552.md) | [6 💬](https://ts2068.groups.io/g/main/message/8552) | 2025-10-10 | John Mobley |
| ⭐ [Old ROM vs. New ROM on ZX81/Timex 1000?](../threads/t/old-rom-vs-new-rom-on-zx81-timex-1000-3204.md) | [5 💬](https://ts2068.groups.io/g/main/message/3204) | 2023-04-20 | Adam Trionfo |
| ⭐ [zx81 assemblers software ts2068 ie Berch, ZXAS, ZX assembler and disassembler](../threads/t/zx81-assemblers-software-ts2068-ie-berch-zxas-zx-assembler-a-8756.md) | [5 💬](https://ts2068.groups.io/g/main/message/8756) | 2025-11-21 | larry lorenson |
| ⭐ [What is the difference USR and RANDOMIZE USR](../threads/t/what-is-the-difference-usr-and-randomize-usr-3793.md) | [5 💬](https://ts2068.groups.io/g/main/message/3793) | 2023-06-15 | Michael A. Druckenmiller |
| ⭐ [Diagnostic Cartridge for T/S 2068](../threads/t/diagnostic-cartridge-for-t-s-2068-2088.md) | [4 💬](https://ts2068.groups.io/g/main/message/2088) | 2022-10-14 | Adam Trionfo |
| ⭐ [Bresenham Line in Z80, pass 2](../threads/t/bresenham-line-in-z80-pass-2-8225.md) | [4 💬](https://ts2068.groups.io/g/main/message/8225) | 2025-06-27 | andydansby@gmail.com |
| ⭐ [TS2068 Memory Map and ROM Disassembly by Bob Orrfelt](../threads/t/ts2068-memory-map-and-rom-disassembly-by-bob-orrfelt-1414.md) | [4 💬](https://ts2068.groups.io/g/main/message/1414) | 2022-05-07 | Adam Trionfo |
| ⭐ [Adventures in AI-assisted assembly programming for the T/S 2068](../threads/t/adventures-in-ai-assisted-assembly-programming-for-the-t-s-2-7473.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7473) | 2024-12-29 | Jon |
| ⭐ [ts1000 rem line Machine Code in ts2068?](../threads/t/ts1000-rem-line-machine-code-in-ts2068-211.md) | [4 💬](https://ts2068.groups.io/g/main/message/211) | 2021-07-04 | Luis Alberto D'Ardis |
| ⭐ [Assemble-able ROM Files](../threads/t/assemble-able-rom-files-1785.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1785) | 2022-07-17 | JEFFREY L BURRELL |
| ⭐ [Paper on Converting Spectrum assembly to T/S 2068](../threads/t/paper-on-converting-spectrum-assembly-to-t-s-2068-73.md) | [3 💬](https://ts2068.groups.io/g/main/message/73) | 2021-06-05 | Timothy Swenson |
| ⭐ [Introduction to 2068 Machine Code by Lloyd Dreger](../threads/t/introduction-to-2068-machine-code-by-lloyd-dreger-3479.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3479) | 2023-05-10 | David Anderson |
| ⭐ [Patching cartridges or ROM using bank switching - an additional resource](../threads/t/patching-cartridges-or-rom-using-bank-switching-an-additiona-9196.md) | [2 💬](https://ts2068.groups.io/g/main/message/9196) | 2026-04-04 | qwertyfan2000 |
| ⭐ [Converting ZX Spectrum Machine Language programs to run on the TS2068](../threads/t/converting-zx-spectrum-machine-language-programs-to-run-on-t-4967.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4967) | 2023-11-22 | Carl Miles |
| ⭐ [ZX81 Expanded Memory](../threads/t/zx81-expanded-memory-7996.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7996) | 2025-05-01 | Timothy Swenson |
| ⭐ [Silversoft ZX81 Compiler](../threads/t/silversoft-zx81-compiler-7668.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7668) | 2025-02-03 | Ryan Gray |
| ⭐ [Documentation for creating and testing T/S 2068 DCK files with DOSBox](../threads/t/documentation-for-creating-and-testing-t-s-2068-dck-files-wi-7551.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7551) | 2025-01-30 | qwertyfan2000 |
| ⭐ [Prototype RPG - "Ten Minute Adventure"](../threads/t/prototype-rpg-ten-minute-adventure-7212.md) | [2 💬](https://ts2068.groups.io/g/main/message/7212) | 2024-10-13 | Jeremiah Stoddard |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ AZ80 assembler modification to output decimal data instead of hex data in LST fi | [1 💬](https://ts2068.groups.io/g/main/message/6894) | 2024-08-04 | qwertyfan2000 |
| ⭐ Bresenham in z80, pass 3 | [1 💬](https://ts2068.groups.io/g/main/message/8297) | 2025-07-08 | andydansby@gmail.com |
| ⭐ Screen Address Calculator | [1 💬](https://ts2068.groups.io/g/main/message/8228) | 2025-06-22 | andydansby@gmail.com |
| ⭐ [Saving ML Programs to Tape](../threads/t/saving-ml-programs-to-tape-1256.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1256) | 2022-04-16 | Adam Trionfo |
| ⭐ [ZX Spectrum machine language book available as download](../threads/t/zx-spectrum-machine-language-book-available-as-download-7832.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7832) | 2025-03-14 | David Anderson |
| ⭐ [DEFADD trick](../threads/t/defadd-trick-7821.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7821) | 2025-03-09 | Ryan Gray |
| ⭐ System Software Question STRMS & CHANS | [1 💬](https://ts2068.groups.io/g/main/message/4211) | 2023-08-25 | Michael A. Druckenmiller |
| ⭐ Timex/Sinclair emulators-Z-80 IM 2 | [1 💬](https://ts2068.groups.io/g/main/message/7532) | 2025-01-16 | qwertyfan2000 |
| ⭐ Z88DK Compiler Switches For Display Modes | [1 💬](https://ts2068.groups.io/g/main/message/3729) | 2023-06-05 | JEFFREY L BURRELL |
| [LOAD "" CODE with Zesarux](../threads/t/load-code-with-zesarux-5336.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/5336) | 2024-01-01 | David Anderson |
| [That "Dragon Warrier-Looking" Game](../threads/t/that-dragon-warrier-looking-game-6243.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6243) | 2024-03-13 | Adam Trionfo |
| [Playing "Thief" by Ryan Gray](../threads/t/playing-thief-by-ryan-gray-2454.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2454) | 2022-12-18 | Adam Trionfo |
| [Forth Programming Language](../threads/t/forth-programming-language-2482.md) | [12 💬](https://ts2068.groups.io/g/main/message/2482) | 2022-12-13 | David Anderson |
| [Time Machine 2068](../threads/t/time-machine-2068-3735.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3735) | 2023-06-07 | David Anderson |
| ["Machine Code Graphics Loop" by Bernard Bush](../threads/t/machine-code-graphics-loop-by-bernard-bush-1522.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/1522) | 2022-05-31 | Adam Trionfo |
| [Hi-Color Frogger?](../threads/t/hi-color-frogger-8789.md) | [7 💬](https://ts2068.groups.io/g/main/message/8789) | 2025-11-30 | Joao Encarnado |
| [2068 Basic compiler / Assembler](../threads/t/2068-basic-compiler-assembler-663.md) | [7 💬](https://ts2068.groups.io/g/main/message/663) | 2022-01-18 | Willie Jones |
| [Assembler Code](../threads/t/assembler-code-8602.md) | [5 💬](https://ts2068.groups.io/g/main/message/8602) | 2025-10-12 | Peter BetBasoo |
| [Book "Introducing Timex Sinclair 2000 Machine Code" by Ian Robertson Sinclair, I](../threads/t/book-introducing-timex-sinclair-2000-machine-code-by-ian-rob-4113.md) | [4 💬](https://ts2068.groups.io/g/main/message/4113) | 2023-08-13 | qwertyfan2000 |
| [Z80 ML Book by Australian Woman Named To Toni?](../threads/t/z80-ml-book-by-australian-woman-named-to-toni-2829.md) | [3 💬](https://ts2068.groups.io/g/main/message/2829) | 2023-02-17 | Adam Trionfo |
| [Hi-res program follow-up](../threads/t/hi-res-program-follow-up-9118.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9118) | 2026-03-25 | Gus Lahoski |
| [TIMEX BASIC and the Great LISP Fiasco!](../threads/t/timex-basic-and-the-great-lisp-fiasco-2321.md) | [3 💬](https://ts2068.groups.io/g/main/message/2321) | 2022-11-17 | tbaaron@outlook.com |
| [Vintage Computing Christmas Challenge 2025](../threads/t/vintage-computing-christmas-challenge-2025-8802.md) | [3 💬](https://ts2068.groups.io/g/main/message/8802) | 2025-12-10 | qwertyfan2000 |
| [T/S 2068, 1500, and 1000 ML Programming and Interfacing Book](../threads/t/t-s-2068-1500-and-1000-ml-programming-and-interfacing-book-8719.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8719) | 2025-11-04 | Adam Trionfo |
| [For the PASCAL afflicted](../threads/t/for-the-pascal-afflicted-8628.md) | [3 💬](https://ts2068.groups.io/g/main/message/8628) | 2025-10-21 | David Anderson |
| [8 Bit Workshop](../threads/t/8-bit-workshop-1997.md) | [3 💬](https://ts2068.groups.io/g/main/message/1997) | 2022-09-14 | David Anderson |
| [Exploring the Bresenham Line routine](../threads/t/exploring-the-bresenham-line-routine-8157.md) | [3 💬](https://ts2068.groups.io/g/main/message/8157) | 2025-06-04 | David Anderson |
| [Sinclair ZX80/ZX81 Memory Map for ROM and ROM Checksum Calculator](../threads/t/sinclair-zx80-zx81-memory-map-for-rom-and-rom-checksum-calcu-2935.md) | [2 💬](https://ts2068.groups.io/g/main/message/2935) | 2023-02-27 | John Mobley |
| [Is this routine used on the TS2068?](../threads/t/is-this-routine-used-on-the-ts2068-9003.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9003) | 2026-01-24 | Ricardo Calcagno |
| [Timex Sinclair Small-C Compiler on ebay](../threads/t/timex-sinclair-small-c-compiler-on-ebay-1887.md) | [2 💬](https://ts2068.groups.io/g/main/message/1887) | 2022-08-22 | Tim H |
| [Linux in TS computers.](../threads/t/linux-in-ts-computers-8205.md) | [2 💬](https://ts2068.groups.io/g/main/message/8205) | 2025-06-11 | Christian Mann |
| [Mastering Machine Code on Your ZX81](../threads/t/mastering-machine-code-on-your-zx81-1361.md) | [2 💬](https://ts2068.groups.io/g/main/message/1361) | 2022-05-02 | Adam Trionfo |
| Eightyone program | [1 💬](https://ts2068.groups.io/g/main/message/3245) | 2023-04-22 | larry lorenson |
| Sinclair ZX81 Assembly Language Part 2 | [1 💬](https://ts2068.groups.io/g/main/message/8793) | 2025-11-28 | John Mobley |
| ZX81-Screen-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8754) | 2025-11-16 | David Anderson |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| Hot Z Assembler/Disassembler Questions | [1 💬](https://ts2068.groups.io/g/main/message/2087) | 2022-10-04 | Adam Trionfo |
| ZX Spectrum Raytracer | [1 💬](https://ts2068.groups.io/g/main/message/5857) | 2024-02-03 | Charlie Day |
| [24 Bit Addressing Concept Maybe](../threads/t/24-bit-addressing-concept-maybe-5040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/5040) | 2023-11-30 | Michael A. Druckenmiller |
| Bresenham Line article | [1 💬](https://ts2068.groups.io/g/main/message/8200) | 2025-06-07 | andydansby@gmail.com |
| Z80 Assembly Reference Card by Micro Logic Corp. (Micro Chart) | [1 💬](https://ts2068.groups.io/g/main/message/1176) | 2022-04-06 | Adam Trionfo |
| ZX Destroyer | [1 💬](https://ts2068.groups.io/g/main/message/3326) | 2023-04-26 | larry lorenson |
| Manual for Ray Kingsley’s Hot-Z 2068 | [1 💬](https://ts2068.groups.io/g/main/message/3319) | 2023-04-25 | David Anderson |
| [Grimm’s iry Trails with TS 1500](../threads/t/grimm-s-iry-trails-with-ts-1500-2767.md) | [3 💬](https://ts2068.groups.io/g/main/message/2767) | 2023-01-30 | David Anderson |
| [Eightyone Debug window](../threads/t/eightyone-debug-window-2127.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2127) | 2022-10-16 | JEFFREY L BURRELL |