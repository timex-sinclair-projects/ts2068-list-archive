# Machine code, Z80 & assemblers

*Z80 machine code, assemblers, disassemblers, and low-level programming.*

**135 threads · 1353 messages · 2003-09-18 → 2026-06-29**

The center of gravity in modern TS2068 Z80 work is **disassembly as a path to understanding the machine**. David Anderson's multi-year **TS 2068 ROM Disassembly** project shipped as a physical book in January 2023 (#2700) — the most complete one outside Timex's own source — and grew out of the same itch Adam Trionfo describes: disassembling forces you to learn the hardware. That ethos drove Adam's deep dive on **Q*Bert** (#2011), reverse-engineering the cart ROM UDG-by-UDG to recreate a tape version of a game never released on tape. The same archaeology fueled the long **Timeblasters** investigation (#3129, #3167) — Larry Lorenson, Adam, and others mapping ~4 KB of Z80 buried inside Dan Tandberg's mostly-BASIC game using **dz80 2.0** with LUA scripts and the EightyOne debugger — and surfaced **Rampager** (#3329), Tandberg's never-distributed Z80 monitor/editor for the TS1000, as a tool worth hunting.

On **cross-development tooling**, Jeff Burrell's survey in #1055 is the canonical reference: **zmac** (the 48k.ca build, chosen because it produces a real listing file and emits .tap), **rmac**, **Zeus**, and **z88dk** — with the standing caveat that none produce relocatable code, which bites whenever ML has to coexist with BASIC. **Pasmo** earned Ryan Gray's endorsement during Tim Swenson's ZX81 mouse-cursor debugging (#4222), where `passtest1`/`passtest2` and `mousetest.asm` became the canonical reference for **passing values between BASIC and Z80** on both 2068 and ZX81. **Eduardo Fuentes** used z88dk to bring **Core War / Redcode 94** to the 2068 (#3900, drift-in from a website-updates thread). For period-authentic tooling, LewisB's #1189 revived interest in **Crystal Computing's Zeus** and **Ray Kingsley's Hot Z 2068**, and surfaced Syd Wyncoop's TS1000/TS2068 ML article series with its Hex Loader 2068 BASIC stub.

Recurring how-to questions got concrete answers. **Bitwise ops from BASIC**: Ryan's `DEF FN b(n,x)=INT(x/n)<>2*INT(x/(2*n))` in #3958 lets you bit-test without ML — a thread that drifted in from Mike Druckenmiller's 6850 UART serial-port code. **Where to put loaded code**: Ryan's #5408 answer — load above RAMTOP after CLEAR, or use the allocate-a-big-string trick (as **QuickFont** does) — settled the LOAD CODE pitfall. **Calling ROM routines**: David pointed Jeff K at the function-dispatcher writeup and a SyncWare News article (#2770). **Embedding ML in BASIC**: David's clock program (#2877) is the worked example — CLEAR 65019 reserves a region, the ML clock survives NEW, RANDOMIZE USR toggles it.

Cartridge and DOS work drifts heavily into ML territory. Thread #2138 is nominally "BASIC to cartridge" but is really about adding relocatable Z80 to .dck AROS images; Ryan's **QuickFont** port (#2281) had to detect cartridge-mode at runtime and re-POKE its ML because a DCK program PEEKs RAM not ROM. Math help (#4222) became reverse-engineering of Oliger DOS directory entries. "64 Column Mode Support" (#4481) puzzled out OS-64's memory map, with Ryan documenting how the custom COPY and FDDRS232 drivers slot into display file 1's attribute space. **Jon's TSAnim** (#7483) is the modern showpiece — AI-assisted double-buffered ~8.3 fps video using both display files on real hardware with the Pico. December 2025's #8807 drifted from a Tomahawk loading problem into Tim Swenson and Carl Miles testing **Hi-Z's single-step breakpoint** behavior — discovering breakpoints only persist inside single-step mode and the address display shows internal pointers rather than the user's PC.

## Key threads

- [TS 2068 ROM Disassembly is live](../threads/t/grimm-s-fairy-trails-2700.md) ([#2700 on groups.io](https://ts2068.groups.io/g/main/message/2700)) — David Anderson's multi-year ROM disassembly ships as a physical book — the most complete TS 2068 ROM disassembly outside Timex's own source, and the anchor of the disassembly-as-learning culture.
- [Tetris for TS2068; was: Monitor And Dissembler TS2068?](../threads/t/tetris-for-ts2068-was-monitor-and-dissembler-ts2068-1189.md) ([#1189 on groups.io](https://ts2068.groups.io/g/main/message/1189)) — Revives interest in period assemblers (Zeus, Hot Z 2068) and surfaces Syd Wyncoop's TS1000/TS2068 machine-language article series with its Hex Loader 2068 BASIC stub.
- [Z80 Cross-Compiler for Spectrum/TS 2068?](../threads/t/z80-cross-compiler-for-spectrum-ts-2068-1055.md) ([#1055 on groups.io](https://ts2068.groups.io/g/main/message/1055)) — Jeff Burrell's foundational survey of the modern Z80 toolchain — zmac (48k.ca), rmac, Zeus, z88dk — with the listing-file and relocatable-code tradeoffs everyone now cites.
- [Q*Bert on tape?](../threads/t/q-bert-on-tape-2011.md) ([#2011 on groups.io](https://ts2068.groups.io/g/main/message/2011)) — Adam Trionfo's long Q*Bert disassembly — reverse-engineering the cart ROM UDG-by-UDG to make a tape version of a game never released on tape.
- [Archiving 'Timeblasters' by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) ([#3129 on groups.io](https://ts2068.groups.io/g/main/message/3129)) — Flagship case study for disassembling a 1980s commercial program: ~4 KB of Z80 in a mostly-BASIC game, dissected with dz80 2.0 + LUA in EightyOne.
- [Timex Programming Tools; was: Archiving 1983 'Timeblasters'](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) ([#3167 on groups.io](https://ts2068.groups.io/g/main/message/3167)) — Surfaces Dan Tandberg's never-distributed Rampager monitor/editor and Mike Druckenmiller's plan for a TS2068-native disassembler that emits POKE-style BASIC.
- [Math help, please :) (drifted to ZX81 Z80 debugging help)](../threads/t/math-help-please-4222.md) ([#4222 on groups.io](https://ts2068.groups.io/g/main/message/4222)) — Tim Swenson's passtest/mousetest examples become the canonical reference for BASIC↔Z80 value passing; Pasmo enters the toolchain. Drift-in from an Oliger DOS directory-format question.
- [Core War (drifted from T/S Website Updates - 6-23-2023)](../threads/t/core-war-3900.md) ([#3900 on groups.io](https://ts2068.groups.io/g/main/message/3900)) — Eduardo Fuentes ports Core War / Redcode 94 to the 2068 with z88dk — drift-into-topic from a general website-updates thread, and a showcase of z88dk C-to-Sinclair porting.
- [BASIC to cartridge](../threads/t/basic-to-cartidge-2138.md) ([#2138 on groups.io](https://ts2068.groups.io/g/main/message/2138)) — Jeff Burrell and Jeff K work out embedding relocatable Z80 in .dck AROS carts; Ryan makes QuickFont detect cart-mode and re-POKE its ML — the canonical reference for ML+BASIC on cart.
- [How to do Binary Comparison (BIT Test) in Timex Basic](../threads/t/how-to-do-binary-comparison-bit-test-in-timex-basic-3958.md) ([#3958 on groups.io](https://ts2068.groups.io/g/main/message/3958)) — Drifted from 6850 UART serial-port code into Ryan's DEF FN b() bit-test workaround for the AND/OR Timex BASIC lacks.
- [Math Subroutines Book by Richard Booth](../threads/t/math-subroutines-book-by-richard-booth-3782.md) ([#3782 on groups.io](https://ts2068.groups.io/g/main/message/3782)) — Group typing-in of Booth's 'Applied Sinclair' programs via zmakebas + tsmake preprocessor — the working pattern for ASCII-listing BASIC back onto a real 2068.
- [TSAnim: Full motion video on the T/S 2068](../threads/t/tsanim-full-motion-video-on-the-t-s-2068-all-4-frames-of-it-7483.md) ([#7483 on groups.io](https://ts2068.groups.io/g/main/message/7483)) — Jon's double-buffered ~8.3 fps video player — modern showcase of what dual display files + tight Z80 can do on real hardware with the Pico.
- [Tape Programs on the TS Pico (drifted to Breakpoints in Hot-Z)](../threads/t/tape-programs-on-the-ts-pico-8807.md) ([#8807 on groups.io](https://ts2068.groups.io/g/main/message/8807)) — Dec 2025 thread that drifted from a Tomahawk loading problem into Carl Miles and Tim Swenson reverse-engineering Hi-Z's single-step breakpoint behavior.
- [QuickFont](../threads/t/quickfont-1590.md) ([#1590 on groups.io](https://ts2068.groups.io/g/main/message/1590)) — Ryan Gray's revived 1985 font editor — recurring testbed for ML-in-BASIC integration, cart-mode detection, and zmakebas-as-source.
- [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) ([#874 on groups.io](https://ts2068.groups.io/g/main/message/874)) — Jeff Burrell's FPGA work booting the 2068 as a Spectrum with UnoDos/esxDos, and François Lanciault's argument for re-using Interface 1 / Interface1bis syntax for SD storage.

## All threads (135)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-25 | JEFFREY L BURRELL |
| ⭐ [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) 📎 | [55 💬](https://ts2068.groups.io/g/main/message/2138) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [Tetris for TS2068; was: Monitor And Dissembler TS2068?](../threads/t/tetris-for-ts2068-was-monitor-and-dissembler-ts2068-1189.md) 📎 | [54 💬](https://ts2068.groups.io/g/main/message/1189) | 2023-02-26 | Adam Trionfo |
| ⭐ ["64 Column Mode Support" from T/S BASIC; was: New Timex documents uploaded](../threads/t/64-column-mode-support-from-t-s-basic-was-new-timex-document-4481.md) [↳ #5033](https://ts2068.groups.io/g/main/message/5033) 📎 | [49 💬](https://ts2068.groups.io/g/main/message/4481) | 2023-11-30 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [2068 relay board](../threads/t/2068-relay-board-1589.md) [↳ #1708](https://ts2068.groups.io/g/main/message/1708) 📎 | [43 💬](https://ts2068.groups.io/g/main/message/1589) | 2022-07-06 | Tim H |
| ⭐ [Q*Bert on tape?](../threads/t/q-bert-on-tape-2011.md) [↳ #2044](https://ts2068.groups.io/g/main/message/2044) 📎 | [41 💬](https://ts2068.groups.io/g/main/message/2011) | 2022-10-26 | Adam Trionfo |
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-01-31 | Adam Trionfo |
| ⭐ [Archiving "Timeblasters" by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) [↳ #3400](https://ts2068.groups.io/g/main/message/3400) 📎 | [37 💬](https://ts2068.groups.io/g/main/message/3129) | 2023-05-05 | Adam Trionfo |
| ⭐ [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) [↳ #3185](https://ts2068.groups.io/g/main/message/3185) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| ⭐ [Tape Programs on the TS Pico](../threads/t/tape-programs-on-the-ts-pico-8807.md) [↳ #8852](https://ts2068.groups.io/g/main/message/8852) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/8807) | 2025-12-25 | Paul Anderson |
| ⭐ [Clock program](../threads/t/clock-program-2877.md) [↳ #2884](https://ts2068.groups.io/g/main/message/2884) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/2877) | 2023-03-03 | Adam Trionfo |
| ⭐ [LOAD "" CODE with Zesarux](../threads/t/load-code-with-zesarux-5336.md) [↳ #5386](https://ts2068.groups.io/g/main/message/5386) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/5336) | 2024-01-01 | David Anderson |
| ⭐ [Math Subroutines Book by Richard Booth](../threads/t/math-subroutines-book-by-richard-booth-3782.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/3782) | 2023-06-22 | Adam Trionfo |
| ⭐ [How to do Binary Comparison (BIT Test) in Timex Basic](../threads/t/how-to-do-binary-comparison-bit-test-in-timex-basic-3958.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3958) | 2023-07-26 | kevin.personal |
| ⭐ [New Mexico Timex Companies; was: ROM code calls in the 2068](../threads/t/new-mexico-timex-companies-was-rom-code-calls-in-the-2068-2770.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/2770) | 2023-05-19 | Adam Trionfo |
| ⭐ [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/736) | 2022-03-07 | Adam Trionfo |
| ⭐ [Core War](../threads/t/core-war-3900.md) [↳ #4045](https://ts2068.groups.io/g/main/message/4045) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/3900) | 2023-07-29 | David Anderson |
| ⭐ [TSAnim: Full motion video on the T/S 2068 (all 4 frames of it)](../threads/t/tsanim-full-motion-video-on-the-t-s-2068-all-4-frames-of-it-7483.md) [↳ #7512](https://ts2068.groups.io/g/main/message/7512) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/7483) | 2025-01-08 | Jon |
| ⭐ [Math help, please :)](../threads/t/math-help-please-4222.md) [↳ #4239](https://ts2068.groups.io/g/main/message/4239) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/4222) | 2023-09-05 | David Anderson |
| ⭐ [Z80 Cross-Compiler for Spectrum/TS 2068?](../threads/t/z80-cross-compiler-for-spectrum-ts-2068-1055.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/1055) | 2023-11-18 | Adam Trionfo |
| ⭐ [Help with Androids 2764 and EPROM cart; was Convert Dock File to BIN File?](../threads/t/help-with-androids-2764-and-eprom-cart-was-convert-dock-file-593.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/593) | 2022-01-03 | Adam Trionfo |
| ⭐ [QuickFont](../threads/t/quickfont-1590.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1590) | 2024-02-12 | Ryan Gray |
| ⭐ [Creating a work space for Machine Code in a Basic Line](../threads/t/creating-a-work-space-for-machine-code-in-a-basic-line-3301.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/3301) | 2023-04-25 | Michael A. Druckenmiller |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [That "Dragon Warrier-Looking" Game](../threads/t/that-dragon-warrier-looking-game-6243.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6243) | 2024-03-13 | Adam Trionfo |
| ⭐ [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-15 | qwertyfan2000 |
| ⭐ [TS 2068 ROM Disassembly book](../threads/t/ts-2068-rom-disassembly-book-1422.md) | [13 💬](https://ts2068.groups.io/g/main/message/1422) | 2022-07-17 | David Anderson |
| ⭐ [Assembly Language Idea and Build Tools Example](../threads/t/assembly-language-idea-and-build-tools-example-4429.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/4429) | 2023-10-12 | John Mobley |
| ⭐ [BATCODE](../threads/t/batcode-7771.md) [↳ #7776](https://ts2068.groups.io/g/main/message/7776) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7771) | 2025-02-17 | Timothy Swenson |
| ⭐ [Does anyone know where I can find a  Spectrum  Emulator Cartridge](../threads/t/does-anyone-know-where-i-can-find-a-spectrum-emulator-cartri-1003650.md) [↳](../threads/t/does-anyone-know-where-i-can-find-a-spectrum-emulator-cartri-1003650.md) | [12 💬](https://archive.org/details/ts2068messages) | 2015-06-25 | Pete Rittwage |
| ⭐ [Robotron for ZX81/TS1000](../threads/t/robotron-for-zx81-ts1000-9171.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9171) | 2026-04-03 | Don Crawford |
| ⭐ [What makes Z80 special?](../threads/t/what-makes-z80-special-1218.md) | [12 💬](https://ts2068.groups.io/g/main/message/1218) | 2022-04-14 | Adam Trionfo |
| ⭐ [Need help identifying some eproms](../threads/t/need-help-identifying-some-eproms-1001360.md) | [12 💬](https://archive.org/details/ts2068messages) | 2007-09-12 | Luis Alberto D'Ardis |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| ⭐ [TS 2068 Extended Video Display Option: I will only ask ONCE but I think I know t](../threads/t/ts-2068-extended-video-display-option-i-will-only-ask-once-b-8918.md) | [11 💬](https://ts2068.groups.io/g/main/message/8918) | 2026-01-08 | Thomas Hynes |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ ["Machine Code Graphics Loop" by Bernard Bush](../threads/t/machine-code-graphics-loop-by-bernard-bush-1522.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/1522) | 2022-05-31 | Adam Trionfo |
| ⭐ [p2ts150](../threads/t/p2ts150-7470.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7470) | 2024-12-27 | Ryan Gray |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [Tricky Z80 Code](../threads/t/tricky-z80-code-8937.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8937) | 2026-01-12 | T2 |
| ⭐ [ZX-Wespi-Nano project](../threads/t/zx-wespi-nano-project-8677.md) [↳ #8734](https://ts2068.groups.io/g/main/message/8734) | [9 💬](https://ts2068.groups.io/g/main/message/8677) | 2025-11-18 | larry lorenson |
| ⭐ [Help with Packman Cart for T/S 2068?](../threads/t/help-with-packman-cart-for-t-s-2068-629.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/629) | 2022-02-19 | Adam Trionfo |
| ⭐ [ZXzine Issue #11 Timer in Assembly question](../threads/t/zxzine-issue-11-timer-in-assembly-question-7612.md) | [9 💬](https://ts2068.groups.io/g/main/message/7612) | 2025-01-27 | qwertyfan2000 |
| ⭐ [Undocumented Zilog Z80 Opcodes](../threads/t/undocumented-zilog-z80-opcodes-8950.md) | [8 💬](https://ts2068.groups.io/g/main/message/8950) | 2026-01-12 | John Mobley |
| ⭐ [Timex Sinclair PROM Burner](../threads/t/timex-sinclair-prom-burner-6089.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/6089) | 2024-02-21 | andy |
| ⭐ [Z80 Branch Math](../threads/t/z80-branch-math-8511.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/8511) | 2025-09-22 | John Mobley |
| ⭐ [Why Use "Out" for Spectrum Cartridge?](../threads/t/why-use-out-for-spectrum-cartridge-1001794.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-03-29 | Glen Goodwin |
| ⭐ [ZX81 Floating Point Calculator](../threads/t/zx81-floating-point-calculator-1835.md) [↳ #1855](https://ts2068.groups.io/g/main/message/1855) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1835) | 2022-08-11 | Ryan Gray |
| ⭐ [The Box Trilogy by C. Vernon Tidwell ; was: Sprites 2068 - Sprite Development an](../threads/t/the-box-trilogy-by-c-vernon-tidwell-was-sprites-2068-sprite--1511.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1511) | 2022-05-24 | Adam Trionfo |
| ⭐ [2068 Basic compiler / Assembler](../threads/t/2068-basic-compiler-assembler-663.md) | [7 💬](https://ts2068.groups.io/g/main/message/663) | 2022-01-18 | Willie Jones |
| ⭐ [TS Pico Script](../threads/t/ts-pico-script-7588.md) [↳ #7591](https://ts2068.groups.io/g/main/message/7591) | [7 💬](https://ts2068.groups.io/g/main/message/7588) | 2025-01-24 | Jay Carlson |
| ⭐ [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| ⭐ [multicolour mode....](../threads/t/multicolour-mode-1003438.md) | [6 💬](https://archive.org/details/ts2068messages) | 2013-04-19 | Luis Alberto D'Ardis |
| ⭐ [Sinclair ZX81 Assembly Language](../threads/t/sinclair-zx81-assembly-language-8552.md) | [6 💬](https://ts2068.groups.io/g/main/message/8552) | 2025-10-10 | John Mobley |
| ⭐ [Old ROM vs. New ROM on ZX81/Timex 1000?](../threads/t/old-rom-vs-new-rom-on-zx81-timex-1000-3204.md) | [5 💬](https://ts2068.groups.io/g/main/message/3204) | 2023-04-20 | Adam Trionfo |
| ⭐ [interrupt mode 2](../threads/t/interrupt-mode-2-1000820.md) | [5 💬](https://archive.org/details/ts2068messages) | 2005-12-08 | Paolo Ferraris |
| ⭐ [ts 2068 video programming.](../threads/t/ts-2068-video-programming-1003431.md) | [5 💬](https://archive.org/details/ts2068messages) | 2013-03-05 | Luis Alberto D'Ardis |
| ⭐ [zx81 assemblers software ts2068 ie Berch, ZXAS, ZX assembler and disassembler](../threads/t/zx81-assemblers-software-ts2068-ie-berch-zxas-zx-assembler-a-8756.md) | [5 💬](https://ts2068.groups.io/g/main/message/8756) | 2025-11-21 | larry lorenson |
| ⭐ [What is the difference USR and RANDOMIZE USR](../threads/t/what-is-the-difference-usr-and-randomize-usr-3793.md) | [5 💬](https://ts2068.groups.io/g/main/message/3793) | 2023-06-15 | Michael A. Druckenmiller |
| ⭐ [TS2068 ROM Disassembly](../threads/t/ts2068-rom-disassembly-1000329.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-03-23 | rafael mnrq |
| ⭐ [Diagnostic Cartridge for T/S 2068](../threads/t/diagnostic-cartridge-for-t-s-2068-2088.md) | [4 💬](https://ts2068.groups.io/g/main/message/2088) | 2022-10-14 | Adam Trionfo |
| ⭐ [Bresenham Line in Z80, pass 2](../threads/t/bresenham-line-in-z80-pass-2-8225.md) | [4 💬](https://ts2068.groups.io/g/main/message/8225) | 2025-06-27 | andydansby |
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
| ⭐ [The Mystery of the Missing 253 by Wes Brzozowski](../threads/t/the-mystery-of-the-missing-253-by-wes-brzozowski-1000741.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-07-20 | Jarek Adamski |
| ⭐ [Program Your TS2068 in C](../threads/t/program-your-ts2068-in-c-1000266.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-09-18 | aralbrec |
| ⭐ Bresenham in z80, pass 3 | [1 💬](https://ts2068.groups.io/g/main/message/8297) | 2025-07-08 | andydansby |
| ⭐ Screen Address Calculator | [1 💬](https://ts2068.groups.io/g/main/message/8228) | 2025-06-22 | andydansby |
| ⭐ [Saving ML Programs to Tape](../threads/t/saving-ml-programs-to-tape-1256.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1256) | 2022-04-16 | Adam Trionfo |
| ⭐ [ZX Spectrum machine language book available as download](../threads/t/zx-spectrum-machine-language-book-available-as-download-7832.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7832) | 2025-03-14 | David Anderson |
| ⭐ [DEFADD trick](../threads/t/defadd-trick-7821.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7821) | 2025-03-09 | Ryan Gray |
| ⭐ System Software Question STRMS & CHANS | [1 💬](https://ts2068.groups.io/g/main/message/4211) | 2023-08-25 | Michael A. Druckenmiller |
| ⭐ Timex/Sinclair emulators-Z-80 IM 2 | [1 💬](https://ts2068.groups.io/g/main/message/7532) | 2025-01-16 | qwertyfan2000 |
| ⭐ Z88DK Compiler Switches For Display Modes | [1 💬](https://ts2068.groups.io/g/main/message/3729) | 2023-06-05 | JEFFREY L BURRELL |
| [RPGs on T/S 2068?](../threads/t/rpgs-on-t-s-2068-4733.md) | [25 💬](https://ts2068.groups.io/g/main/message/4733) | 2023-11-12 | Adam Trionfo |
| ["2068 Buggy Software" Archived](../threads/t/2068-buggy-software-archived-1573.md) [↳ #1585](https://ts2068.groups.io/g/main/message/1585) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/1573) | 2022-06-10 | Adam Trionfo |
| [Audio sequencer](../threads/t/audio-sequencer-9302.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9302) | 2026-04-29 | *** |
| [TS Online User Group Meeting Sunday July 21](../threads/t/ts-online-user-group-meeting-sunday-july-21-6786.md) [↳ #6794](https://ts2068.groups.io/g/main/message/6794) | [12 💬](https://ts2068.groups.io/g/main/message/6786) | 2024-07-27 | Adam Trionfo |
| [Intel 8080 / Zilog Z80 Assembly Language](../threads/t/intel-8080-zilog-z80-assembly-language-8432.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8432) | 2025-09-07 | Adam Trionfo |
| [IDE for Sinclair software development](../threads/t/ide-for-sinclair-software-development-4843.md) | [9 💬](https://ts2068.groups.io/g/main/message/4843) | 2023-11-16 | David Anderson |
| [2068 with micro drive on ebay](../threads/t/2068-with-micro-drive-on-ebay-1259.md) | [9 💬](https://ts2068.groups.io/g/main/message/1259) | 2022-04-18 | David Anderson |
| [Here's a demo showing off the true potential of the TS2068](../threads/t/here-s-a-demo-showing-off-the-true-potential-of-the-ts2068-1002913.md) | [8 💬](https://archive.org/details/ts2068messages) | 2011-11-24 | cheveron |
| [Hi-Color Frogger?](../threads/t/hi-color-frogger-8789.md) | [7 💬](https://ts2068.groups.io/g/main/message/8789) | 2025-11-30 | Joao Encarnado |
| [compiling makebas in VS2019 Possible?](../threads/t/compiling-makebas-in-vs2019-possible-4121.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4121) | 2023-08-29 | Michael A. Druckenmiller |
| [Timex and States and Capitals](../threads/t/timex-and-states-and-capitals-9180.md) [↳ #9186](https://ts2068.groups.io/g/main/message/9186) | [6 💬](https://ts2068.groups.io/g/main/message/9180) | 2026-04-03 | David Anderson |
| [Feb 5 meeting call for topics](../threads/t/feb-5-meeting-call-for-topics-5725.md) | [6 💬](https://ts2068.groups.io/g/main/message/5725) | 2024-02-02 | Adam Trionfo |
| [Assembler Code](../threads/t/assembler-code-8602.md) | [5 💬](https://ts2068.groups.io/g/main/message/8602) | 2025-10-12 | Peter BetBasoo |
| [1-bit music on TS (also digital)](../threads/t/1-bit-music-on-ts-also-digital-1002565.md) | [4 💬](https://archive.org/details/ts2068messages) | 2010-04-16 | MISTER BEEP |
| [Book "Introducing Timex Sinclair 2000 Machine Code" by Ian Robertson Sinclair, I](../threads/t/book-introducing-timex-sinclair-2000-machine-code-by-ian-rob-4113.md) | [4 💬](https://ts2068.groups.io/g/main/message/4113) | 2023-08-13 | qwertyfan2000 |
| [Z80 ML Book by Australian Woman Named To Toni?](../threads/t/z80-ml-book-by-australian-woman-named-to-toni-2829.md) | [3 💬](https://ts2068.groups.io/g/main/message/2829) | 2023-02-17 | Adam Trionfo |
| [Hi-res program follow-up](../threads/t/hi-res-program-follow-up-9118.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9118) | 2026-03-25 | Gus Lahoski |
| [TIMEX BASIC and the Great LISP Fiasco!](../threads/t/timex-basic-and-the-great-lisp-fiasco-2321.md) | [3 💬](https://ts2068.groups.io/g/main/message/2321) | 2022-11-17 | tbaaron |
| [Vintage Computing Christmas Challenge 2025](../threads/t/vintage-computing-christmas-challenge-2025-8802.md) | [3 💬](https://ts2068.groups.io/g/main/message/8802) | 2025-12-10 | qwertyfan2000 |
| [T/S 2068, 1500, and 1000 ML Programming and Interfacing Book](../threads/t/t-s-2068-1500-and-1000-ml-programming-and-interfacing-book-8719.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8719) | 2025-11-04 | Adam Trionfo |
| [For the PASCAL afflicted](../threads/t/for-the-pascal-afflicted-8628.md) | [3 💬](https://ts2068.groups.io/g/main/message/8628) | 2025-10-21 | David Anderson |
| [8 Bit Workshop](../threads/t/8-bit-workshop-1997.md) | [3 💬](https://ts2068.groups.io/g/main/message/1997) | 2022-09-14 | David Anderson |
| [Exploring the Bresenham Line routine](../threads/t/exploring-the-bresenham-line-routine-8157.md) | [3 💬](https://ts2068.groups.io/g/main/message/8157) | 2025-06-04 | David Anderson |
| [Sinclair ZX80/ZX81 Memory Map for ROM and ROM Checksum Calculator](../threads/t/sinclair-zx80-zx81-memory-map-for-rom-and-rom-checksum-calcu-2935.md) | [2 💬](https://ts2068.groups.io/g/main/message/2935) | 2023-02-27 | John Mobley |
| [Is this routine used on the TS2068?](../threads/t/is-this-routine-used-on-the-ts2068-9003.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9003) | 2026-01-24 | Ricardo Calcagno |
| [2068 Disassembly](../threads/t/2068-disassembly-1000357.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-03-17 | Jeff |
| [System Variables](../threads/t/system-variables-1002807.md) | [2 💬](https://archive.org/details/ts2068messages) | 2011-01-22 | patohd |
| [One-Bit Music - How is it Done?](../threads/t/one-bit-music-how-is-it-done-1002732.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-08-13 | Adam Trionfo |
| [Timex Sinclair Small-C Compiler on ebay](../threads/t/timex-sinclair-small-c-compiler-on-ebay-1887.md) | [2 💬](https://ts2068.groups.io/g/main/message/1887) | 2022-08-22 | Tim H |
| [Z80 Book called "30 Customized Microprocessor Projects"](../threads/t/z80-book-called-30-customized-microprocessor-projects-1002518.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-01-15 | Adam Trionfo |
| [Linux in TS computers.](../threads/t/linux-in-ts-computers-8205.md) | [2 💬](https://ts2068.groups.io/g/main/message/8205) | 2025-06-11 | Christian Mann |
| [Mastering Machine Code on Your ZX81](../threads/t/mastering-machine-code-on-your-zx81-1361.md) | [2 💬](https://ts2068.groups.io/g/main/message/1361) | 2022-05-02 | Adam Trionfo |
| Updates: TS-Tracker, fig-forth | [1 💬](https://ts2068.groups.io/g/main/message/9525) | 2026-06-29 | David Anderson |
| [bugg(er)ed code for 80x24 display driver needs fixing](../threads/t/bugg-er-ed-code-for-80x24-display-driver-needs-fixing-1000931.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-03-16 | Andrew Owen |
| ZX Destroyer | [1 💬](https://ts2068.groups.io/g/main/message/3326) | 2023-04-26 | larry lorenson |
| Manual for Ray Kingsley’s Hot-Z 2068 | [1 💬](https://ts2068.groups.io/g/main/message/3319) | 2023-04-25 | David Anderson |
| Eightyone program | [1 💬](https://ts2068.groups.io/g/main/message/3245) | 2023-04-22 | larry lorenson |
| Sinclair ZX81 Assembly Language Part 2 | [1 💬](https://ts2068.groups.io/g/main/message/8793) | 2025-11-28 | John Mobley |
| ZX81-Screen-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8754) | 2025-11-16 | David Anderson |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| Hot Z Assembler/Disassembler Questions | [1 💬](https://ts2068.groups.io/g/main/message/2087) | 2022-10-04 | Adam Trionfo |
| ZX Spectrum Raytracer | [1 💬](https://ts2068.groups.io/g/main/message/5857) | 2024-02-03 | Charlie Day |
| [24 Bit Addressing Concept Maybe](../threads/t/24-bit-addressing-concept-maybe-5040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/5040) | 2023-11-30 | Michael A. Druckenmiller |
| Bresenham Line article | [1 💬](https://ts2068.groups.io/g/main/message/8200) | 2025-06-07 | andydansby |
| Z80 Assembly Reference Card by Micro Logic Corp. (Micro Chart) | [1 💬](https://ts2068.groups.io/g/main/message/1176) | 2022-04-06 | Adam Trionfo |
| ["Freeway Frog" and ML Monitor (from Spectrum ML for Absolute  Beginner)](../threads/t/freeway-frog-and-ml-monitor-from-spectrum-ml-for-absolute-be-1001399.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-12-03 | Adam Trionfo |
| [Grimm’s iry Trails with TS 1500](../threads/t/grimm-s-iry-trails-with-ts-1500-2767.md) | [3 💬](https://ts2068.groups.io/g/main/message/2767) | 2023-01-30 | David Anderson |
| [Eightyone Debug window](../threads/t/eightyone-debug-window-2127.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2127) | 2022-10-16 | JEFFREY L BURRELL |