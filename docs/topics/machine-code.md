# Machine code, Z80 & assemblers

*Z80 machine code, assemblers, disassemblers, and low-level programming.*

**118 threads · 729 messages · 2021-06-08 → 2026-04-29**

Machine-code discussion in the group splits between **tooling** and **reverse-engineering**, with a lot of practical knowledge worked out in the open. On tooling, the consensus cross-assembler recommendations are zmac (Jeff Burrell's favorite, chosen because it produces a listing file and emits .tap, http://48k.ca/zmac.html), Pasmo (a pleasant surprise to Ryan Gray for ZX81/Z80 work), rmac, the z88dk assembler/C compiler (good for staying inside the z88dk toolset, and even floated for porting C programs like nethack), plus the period-correct Zeus assembler and Ray Kingsley's Hot Z 2068 monitor/disassembler. A recurring caveat: most of these don't produce relocatable code, which bites when machine code has to coexist with a BASIC program. The group also resurfaced original-era tools and articles — Syd Wyncoop's Z80 series (aimed at both the 1000 and 2068, with a 'Hex Loader 2068' BASIC loader), Time Machine (a HiSoft BASIC compiler that gave Tim Swenson '0 bytes' of output until the REM-line syntax was fixed), and Dan Tandberg's lost 'Rampager' Z80 ML monitor/editor.

A central practical thread is **getting machine code to live alongside BASIC** — where to poke it and how to keep it from being stomped. The worked-out answer: lower RAMTOP with CLEAR to protect a region (David Anderson's clock program uses CLEAR 65019; bytes loaded above RAMTOP, just below the UDGs, survive NEW and a RANDOMIZE USR turns the ML clock on or off), or load into a large pre-allocated string and find its address (the QuickFont trick). Ryan Gray spelled out that loading CODE into the unknown below STKEND gets clobbered by new variable allocation. This dovetailed with the BASIC-to-cartridge work (Jeff Burrell's Python tapToCart, plus a parallel .NET tool), where Ryan discovered that a DCK cartridge program PEEKs RAM rather than ROM, so QuickFont had to detect it was running as a cartridge and re-poke its machine code into high memory.

**Reverse-engineering and ROM disassembly** is the other major strand, driven mostly by Adam Trionfo and David Anderson. David completed and published the most complete TS2068 ROM disassembly ever produced (short of Timex's own source), motivated — like Adam's game disassemblies — by using the exercise to learn the hardware. Adam documented his full workflow disassembling Calliope Software's 'Timeblasters' (Larry Lorenson and Adam finding ~4K of Z80, far more ML than expected in a game thought to be mostly BASIC) and François Lanciault's Q*Bert, using dz80 2.0 with LUA scripts and EightyOne's debugger. Canonical ROM-call references that surfaced: the SyncWare News article on calling 2068 ROM routines, the timexsinclair.com 'function dispatcher' page, and Tim Swenson's Floating Point Calculator document (which shows RST $10 prints a character on both the 1000 and 2068).

A few smaller but useful takeaways recur. Since Sinclair BASIC has no bitwise operators, the group converged on `DEF FN b(n,x)=INT(x/n)<>2*INT(x/(2*n))` for bit-testing (and on decomposing a byte into individual bit-variables A0..A7 that can be summed back to reconstruct the value) as the BASIC-only alternative to dropping into machine code. Tim Swenson contributed compact example routines for passing values both directions between BASIC and assembly (with org $4082 mattering on the ZX81). And the general advice for newcomers — Willie Jones asking for '2068 MC for dummies' — is that any Spectrum assembly book works on the 2068 until you hit ROM calls (which are easily converted), with Toni Baker's ZX81 and Spectrum books the recommended starting point.

## Key threads

- [Monitor And Dissembler TS2068? (Tetris/disassembler thread)](https://ts2068.groups.io/g/main/message/1208) ([#1208 on groups.io](https://ts2068.groups.io/g/main/message/1208)) — Period assemblers (Zeus, Hot Z 2068) plus Syd Wyncoop's Z80 article series and the Hex Loader 2068 BASIC loader.
- [Disassembling Q*Bert: Progress, Updates and Z80 Source-Code](https://ts2068.groups.io/g/main/message/2161) ([#2161 on groups.io](https://ts2068.groups.io/g/main/message/2161)) — Adam Trionfo's hands-on Q*Bert disassembly, including UDG/graphics layout and why he disassembles to learn the hardware.
- [Archiving 'Timeblasters' by Calliope Software](https://ts2068.groups.io/g/main/message/3192) ([#3192 on groups.io](https://ts2068.groups.io/g/main/message/3192)) — Real disassembly workflow with dz80 2.0 + LUA, uncovering ~4K of Z80 in a game thought to be mostly BASIC.
- [LOAD "" CODE with Zesarux](https://ts2068.groups.io/g/main/message/5408) ([#5408 on groups.io](https://ts2068.groups.io/g/main/message/5408)) — Ryan Gray's clear explanation of where you can safely load CODE relative to RAMTOP/STKEND and the large-string trick.
- [Z80 Cross-Compiler for Spectrum/TS 2068?](https://ts2068.groups.io/g/main/message/1056) ([#1056 on groups.io](https://ts2068.groups.io/g/main/message/1056)) — The group's consensus on cross-assemblers (zmac, rmac, z88dk, Zeus) and the relocatable-code caveat, plus newcomer advice.
- [Timex Programming Tools (Timeblasters drift)](https://ts2068.groups.io/g/main/message/3190) ([#3190 on groups.io](https://ts2068.groups.io/g/main/message/3190)) — The two main ways to embed ML in BASIC, plus Dan Tandberg's lost 'Rampager' Z80 monitor/editor.
- [BASIC to cartidge (tapToCart)](https://ts2068.groups.io/g/main/message/2281) ([#2281 on groups.io](https://ts2068.groups.io/g/main/message/2281)) — Burrell's tapToCart and Ryan's fix for DCK cartridge programs PEEKing RAM, re-poking machine code into high memory.
- [How to do Binary Comparison (BIT Test) in Timex Basic](https://ts2068.groups.io/g/main/message/3959) ([#3959 on groups.io](https://ts2068.groups.io/g/main/message/3959)) — Worked-out DEF FN bit-test and bit-decomposition as the BASIC-only alternative to machine code for bitwise ops.

## All threads (118)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [Timex Digitizer was: Even more newsletters, featuring Willie Jones!](../threads/t/timex-digitizer-was-even-more-newsletters-featuring-willie-j-1654.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/1654) | 2022-07-20 | David Anderson |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [cartridge cases for the TS2068](../threads/t/cartridge-cases-for-the-ts2068-4144.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/4144) | 2023-08-25 | David Anderson |
| ⭐ [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| ⭐ [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3831) | 2023-06-22 | Michael A. Druckenmiller |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [Timex/Sinclair 2050 Modem with actual TS2050 Label](../threads/t/timex-sinclair-2050-modem-with-actual-ts2050-label-5054.md) [↳ #5033](https://ts2068.groups.io/g/main/message/5033) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5054) | 2023-12-03 | David Anderson |
| ⭐ [TS 2068 ROM Disassembly book](../threads/t/ts-2068-rom-disassembly-book-1422.md) | [13 💬](https://ts2068.groups.io/g/main/message/1422) | 2022-07-18 | David Anderson |
| ⭐ [Robotron for ZX81/TS1000](../threads/t/robotron-for-zx81-ts1000-9171.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9171) | 2026-04-03 | Don Crawford |
| ⭐ [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ [Brother, can you spare a disk drive?](../threads/t/brother-can-you-spare-a-disk-drive-3396.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3396) | 2023-05-11 | David Anderson |
| ⭐ ["Machine Code Graphics Loop" by Bernard Bush](../threads/t/machine-code-graphics-loop-by-bernard-bush-1522.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/1522) | 2022-06-01 | Adam Trionfo |
| ⭐ [Undocumented Zilog Z80 Opcodes](../threads/t/undocumented-zilog-z80-opcodes-8950.md) | [8 💬](https://ts2068.groups.io/g/main/message/8950) | 2026-01-12 | John Mobley |
| ⭐ [High resolution scans of SYNC available](../threads/t/high-resolution-scans-of-sync-available-8858.md) [↳ #8852](https://ts2068.groups.io/g/main/message/8852) | [7 💬](https://ts2068.groups.io/g/main/message/8858) | 2025-12-29 | David Anderson |
| ⭐ [VCF MW Table requests.](../threads/t/vcf-mw-table-requests-8264.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8264) | 2025-06-28 | Christian Mann |
| ⭐ [I got the Book "Everything Timex/Sinclair" by David Anderson](../threads/t/i-got-the-book-everything-timex-sinclair-by-david-anderson-808.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/808) | 2022-02-20 | Adam Trionfo |
| ⭐ [A future project.](../threads/t/a-future-project-7518.md) [↳ #7512](https://ts2068.groups.io/g/main/message/7512) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/7518) | 2025-01-08 | Christian Mann |
| ⭐ [Not really related to Timex or Sinclair, but this is a documentary about the cre](../threads/t/not-really-related-to-timex-or-sinclair-but-this-is-a-docume-3798.md) | [7 💬](https://ts2068.groups.io/g/main/message/3798) | 2023-06-16 | Adam Trionfo |
| ⭐ [Looks like Retro Games is coming out with a new "The Spectrum" computer later th](../threads/t/looks-like-retro-games-is-coming-out-with-a-new-the-spectrum-6977.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6977) | 2024-08-27 | Carl Miles |
| ⭐ [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| ⭐ [Timex and States and Capitals](../threads/t/timex-and-states-and-capitals-9180.md) | [6 💬](https://ts2068.groups.io/g/main/message/9180) | 2026-04-03 | David Anderson |
| ⭐ [Checking on you all.](../threads/t/checking-on-you-all-7663.md) | [6 💬](https://ts2068.groups.io/g/main/message/7663) | 2025-02-02 | Christian Mann |
| ⭐ [zx81 assemblers software ts2068 ie Berch, ZXAS, ZX assembler and disassembler](../threads/t/zx81-assemblers-software-ts2068-ie-berch-zxas-zx-assembler-a-8756.md) [↳ #8734](https://ts2068.groups.io/g/main/message/8734) | [5 💬](https://ts2068.groups.io/g/main/message/8756) | 2025-11-21 | larry lorenson |
| ⭐ [Assembler Code](../threads/t/assembler-code-8602.md) | [5 💬](https://ts2068.groups.io/g/main/message/8602) | 2025-10-12 | Peter BetBasoo |
| ⭐ [Flyer/brochure for VCF Midwest](../threads/t/flyer-brochure-for-vcf-midwest-7983.md) | [5 💬](https://ts2068.groups.io/g/main/message/7983) | 2025-05-02 | David Anderson |
| ⭐ [TS2068 board - faulty unit needed](../threads/t/ts2068-board-faulty-unit-needed-3924.md) [↳ #4045](https://ts2068.groups.io/g/main/message/4045) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3924) | 2023-07-30 | Claudius |
| ⭐ [ugBASIC](../threads/t/ugbasic-7621.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7621) | 2025-01-27 | David Anderson |
| ⭐ [Composite Video with and without reverse video on a ZX81](../threads/t/composite-video-with-and-without-reverse-video-on-a-zx81-3209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3209) | 2023-04-20 | John Mobley |
| ⭐ [2068 IC kits from China?](../threads/t/2068-ic-kits-from-china-6895.md) | [4 💬](https://ts2068.groups.io/g/main/message/6895) | 2024-08-06 | Patrick Leclerc |
| ⭐ [Romantic Robot Videoface](../threads/t/romantic-robot-videoface-2014.md) | [4 💬](https://ts2068.groups.io/g/main/message/2014) | 2022-09-22 | David Anderson |
| ⭐ [Living room gaming](../threads/t/living-room-gaming-5407.md) [↳ #5386](https://ts2068.groups.io/g/main/message/5386) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5407) | 2024-01-02 | Adam Trionfo |
| ⭐ [Reminder: Monday meeting moved to July 11](../threads/t/reminder-monday-meeting-moved-to-july-11-1752.md) [↳ #1708](https://ts2068.groups.io/g/main/message/1708) | [4 💬](https://ts2068.groups.io/g/main/message/1752) | 2022-07-08 | David Anderson |
| ⭐ [Fuse Utilities: listbasic fixing 2068 keywords](../threads/t/fuse-utilities-listbasic-fixing-2068-keywords-8217.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8217) | 2025-06-22 | Ryan Gray |
| ⭐ [ts1510 cartridge](../threads/t/ts1510-cartridge-7741.md) [↳ #7776](https://ts2068.groups.io/g/main/message/7776) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7741) | 2025-02-18 | larry lorenson |
| ⭐ [Adventures in AI-assisted assembly programming for the T/S 2068](../threads/t/adventures-in-ai-assisted-assembly-programming-for-the-t-s-2-7473.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7473) | 2024-12-29 | Jon |
| ⭐ [Reminder: Timex/Sinclair Online User Group Meeting Mar 6, Special guest George G](../threads/t/reminder-timex-sinclair-online-user-group-meeting-mar-6-spec-2945.md) [↳ #2884](https://ts2068.groups.io/g/main/message/2884) | [3 💬](https://ts2068.groups.io/g/main/message/2945) | 2023-03-05 | David Anderson |
| ⭐ [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-29 | RichJ |
| ⭐ [TS1000/ZX81 books](../threads/t/ts1000-zx81-books-1881.md) | [3 💬](https://ts2068.groups.io/g/main/message/1881) | 2022-08-26 | Ryan Gray |
| ⭐ [Timex Timeline](../threads/t/timex-timeline-4868.md) | [3 💬](https://ts2068.groups.io/g/main/message/4868) | 2023-11-19 | Ryan Gray |
| ⭐ [Next Timex Zoom Meeting?](../threads/t/next-timex-zoom-meeting-1254.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1254) | 2022-04-16 | Adam Trionfo |
| ⭐ [MiPS](../threads/t/mips-4059.md) | [3 💬](https://ts2068.groups.io/g/main/message/4059) | 2023-07-27 | Mark Scheck |
| ⭐ [Timex design patents](../threads/t/timex-design-patents-224.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/224) | 2021-07-07 | David Anderson |
| ⭐ [Timex 1500 for Sale in Portugal?](../threads/t/timex-1500-for-sale-in-portugal-3501.md) | [3 💬](https://ts2068.groups.io/g/main/message/3501) | 2023-05-22 | Adam Trionfo |
| ⭐ [Testing TS2068 Cartridge with PicoROM-28](../threads/t/testing-ts2068-cartridge-with-picorom-28-9198.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9198) | 2026-04-05 | Jon |
| ⭐ [Timex Data-Link Watch](../threads/t/timex-data-link-watch-8939.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8939) | 2026-01-09 | Adam Trionfo |
| ⭐ [I need your help with a blog post for the TS site about VCFMW](../threads/t/i-need-your-help-with-a-blog-post-for-the-ts-site-about-vcfm-8538.md) | [2 💬](https://ts2068.groups.io/g/main/message/8538) | 2025-09-23 | David Anderson |
| ⭐ [118 Timex Programs on a 60-Minutes Tape?](../threads/t/118-timex-programs-on-a-60-minutes-tape-1864.md) [↳ #1855](https://ts2068.groups.io/g/main/message/1855) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1864) | 2022-08-17 | Adam Trionfo |
| ⭐ [Digital storage options for the TS-2068](../threads/t/digital-storage-options-for-the-ts-2068-1543.md) | [2 💬](https://ts2068.groups.io/g/main/message/1543) | 2022-06-05 | qwertyfan2000 |
| ⭐ [New Timex-native AY demo - now with the TS2068 unique MULTICOLOR videomode](../threads/t/new-timex-native-ay-demo-now-with-the-ts2068-unique-multicol-1211.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1211) | 2022-04-14 | Stano Hrda |
| ⭐ [2050 modem to rs232 zebra kit](../threads/t/2050-modem-to-rs232-zebra-kit-673.md) | [2 💬](https://ts2068.groups.io/g/main/message/673) | 2022-01-19 | Willie Jones |
| ⭐ [gleanings from messing with newsletter archives](../threads/t/gleanings-from-messing-with-newsletter-archives-7682.md) | [2 💬](https://ts2068.groups.io/g/main/message/7682) | 2025-02-04 | Paul Holmgren |
| ⭐ [A parts inventory program by Rich Jelen](../threads/t/a-parts-inventory-program-by-rich-jelen-7587.md) [↳ #7591](https://ts2068.groups.io/g/main/message/7591) | [2 💬](https://ts2068.groups.io/g/main/message/7587) | 2025-01-25 | David Anderson |
| ⭐ [Bifocal Glasses and the T/S 2068 Keyboard](../threads/t/bifocal-glasses-and-the-t-s-2068-keyboard-81.md) | [2 💬](https://ts2068.groups.io/g/main/message/81) | 2021-06-08 | Adam Trionfo |
| ⭐ [Retro Directory](../threads/t/retro-directory-2987.md) | [2 💬](https://ts2068.groups.io/g/main/message/2987) | 2023-05-14 | John Mobley |
| ⭐ List of CATS tapes | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-02-01 | David Anderson |
| ⭐ TS Online User Group Meeting Sunday January 18 | [1 💬](https://ts2068.groups.io/g/main/message/8977) | 2026-01-13 | David Anderson |
| ⭐ Pi Day | [1 💬](https://ts2068.groups.io/g/main/message/6340) | 2024-03-14 | John Mobley |
| ⭐ VCF Midwest 2025 YouTube Video | [1 💬](https://ts2068.groups.io/g/main/message/8761) | 2025-11-23 | Code Surfer |
| ⭐ Timex/Sinclair Online User Group 1st Monday Meeting Nov 7 [↳ #2044](https://ts2068.groups.io/g/main/message/2044) | [1 💬](https://ts2068.groups.io/g/main/message/2243) | 2022-10-27 | David Anderson |
| ⭐ [Eightyone Debug window](../threads/t/eightyone-debug-window-2127.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2127) | 2022-10-16 | JEFFREY L BURRELL |
| ⭐ New User intro and question. | [1 💬](https://ts2068.groups.io/g/main/message/5612) | 2024-01-13 | RichJ |
| ⭐ Software Offer | [1 💬](https://ts2068.groups.io/g/main/message/8299) | 2025-07-11 | Paul Holmgren |
| ⭐ 5/2 meeting on YouTube | [1 💬](https://ts2068.groups.io/g/main/message/1427) | 2022-05-09 | David Anderson |
| ⭐ Floppy Days Podcast with Forrest Mims III | [1 💬](https://ts2068.groups.io/g/main/message/4448) | 2023-10-15 | John Mobley |
| ⭐ "Paperboy," or Tim Delivers Again! | [1 💬](https://ts2068.groups.io/g/main/message/951) | 2022-03-08 | Adam Trionfo |
| ⭐ [TS 1500 in Boston](../threads/t/ts-1500-in-boston-4249.md) [↳ #4239](https://ts2068.groups.io/g/main/message/4239) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4249) | 2023-09-05 | David Anderson |
| ⭐ Now: Timex Sinclair User Group Meeting (Sunday afternoon) - Sunday, March 16, 20 | [1 💬](https://ts2068.groups.io/g/main/message/7836) | 2025-03-16 | Group Notification |
| ⭐ VCF attendee list | [1 💬](https://ts2068.groups.io/g/main/message/7822) | 2025-03-10 | David Anderson |
| ⭐ Recording of Jan 3 meeting | [1 💬](https://ts2068.groups.io/g/main/message/618) | 2022-01-05 | David Anderson |
| ⭐ [Update ZX81NU systems](../threads/t/update-zx81nu-systems-7538.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7538) | 2025-01-18 | RichJ |
| ⭐ [TS1000 ZEBRA JOYSTICK / TIMEX SINCLAIR 1510 CARTRIDGE PLAYER](../threads/t/ts1000-zebra-joystick-timex-sinclair-1510-cartridge-player-7490.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7490) | 2025-01-01 | Luis D'Ardis. |
| ⭐ Andertone email list | [1 💬](https://ts2068.groups.io/g/main/message/3730) | 2023-06-06 | David Anderson |
| ⭐ yet anutter 'Fore Sail' | [1 💬](https://ts2068.groups.io/g/main/message/7216) | 2024-10-14 | Paul Holmgren |
| ⭐ eightyone loading issue [↳ #3400](https://ts2068.groups.io/g/main/message/3400) | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| ⭐ [Premiering Monday: Timex Connection](../threads/t/premiering-monday-timex-connection-3336.md) [↳ #3185](https://ts2068.groups.io/g/main/message/3185) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3336) | 2023-04-28 | David Anderson |
| ⭐ Sucessful replacement of AY-3-8912 with AY-3-8912A | [1 💬](https://ts2068.groups.io/g/main/message/3325) | 2023-04-26 | Ricardo Calcagno |
| ["64 Column Mode Support" from T/S BASIC; was: New Timex documents uploaded](../threads/t/64-column-mode-support-from-t-s-basic-was-new-timex-document-4481.md) 📎 | [49 💬](https://ts2068.groups.io/g/main/message/4481) | 2023-12-01 | Adam Trionfo |
| [Renumber Programs](../threads/t/renumber-programs-4663.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| [Creating a work space for Machine Code in a Basic Line](../threads/t/creating-a-work-space-for-machine-code-in-a-basic-line-3301.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/3301) | 2023-04-25 | Michael A. Druckenmiller |
| [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) [↳ #6794](https://ts2068.groups.io/g/main/message/6794) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-16 | qwertyfan2000 |
| [Timex Sinclair 2040 Prinert](../threads/t/timex-sinclair-2040-prinert-3236.md) | [12 💬](https://ts2068.groups.io/g/main/message/3236) | 2023-04-22 | John Mobley |
| [Past VCF Timex/Sinclair Presentations](../threads/t/past-vcf-timex-sinclair-presentations-8172.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/8172) | 2025-06-04 | Adam Trionfo |
| [ZX-Wespi-Nano project](../threads/t/zx-wespi-nano-project-8677.md) | [9 💬](https://ts2068.groups.io/g/main/message/8677) | 2025-11-19 | larry lorenson |
| [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| [Lattice of Coincidence](../threads/t/lattice-of-coincidence-5847.md) | [5 💬](https://ts2068.groups.io/g/main/message/5847) | 2024-02-05 | David Anderson |
| [Timex 2040 printer - schematic wanted](../threads/t/timex-2040-printer-schematic-wanted-1884.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1884) | 2022-08-23 | Claudius |
| [Tom Woods and the Astrocade?](../threads/t/tom-woods-and-the-astrocade-1594.md) [↳ #1585](https://ts2068.groups.io/g/main/message/1585) | [5 💬](https://ts2068.groups.io/g/main/message/1594) | 2022-06-14 | Adam Trionfo |
| [COMPUTE!’s Gazette](../threads/t/compute-s-gazette-8208.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8208) | 2025-06-13 | David Anderson |
| [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| [2026 Vintage Computer Fest attendance and coordination](../threads/t/2026-vintage-computer-fest-attendance-and-coordination-8798.md) | [4 💬](https://ts2068.groups.io/g/main/message/8798) | 2025-12-01 | David Anderson |
| [ZMakeBAS bug?](../threads/t/zmakebas-bug-2083.md) | [4 💬](https://ts2068.groups.io/g/main/message/2083) | 2022-10-05 | Ryan Gray |
| [Tear-Jerker 2000 Cartridge; or Adam's Away-Image](../threads/t/tear-jerker-2000-cartridge-or-adam-s-away-image-1173.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1173) | 2022-04-06 | Adam Trionfo |
| [UK TS2068 meeting](../threads/t/uk-ts2068-meeting-8430.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8430) | 2025-09-08 | John Southern |
| [Dan's Roy's ZX81 Motherboard Upgrade](../threads/t/dan-s-roy-s-zx81-motherboard-upgrade-1369.md) | [3 💬](https://ts2068.groups.io/g/main/message/1369) | 2022-05-03 | Adam Trionfo |
| [Zebra joystick](../threads/t/zebra-joystick-3297.md) | [3 💬](https://ts2068.groups.io/g/main/message/3297) | 2023-04-26 | larry lorenson |
| [Retro computing month for Timex](../threads/t/retro-computing-month-for-timex-2944.md) | [2 💬](https://ts2068.groups.io/g/main/message/2944) | 2023-03-01 | Ryan Gray |
| [More about States & Caps](../threads/t/more-about-states-caps-9191.md) [↳ #9186](https://ts2068.groups.io/g/main/message/9186) | [2 💬](https://ts2068.groups.io/g/main/message/9191) | 2026-04-04 | Gus Lahoski |
| [Next Zoom meeting](../threads/t/next-zoom-meeting-8805.md) | [2 💬](https://ts2068.groups.io/g/main/message/8805) | 2025-12-11 | SuperMikeNJ |
| [Another off-topic?](../threads/t/another-off-topic-8723.md) | [2 💬](https://ts2068.groups.io/g/main/message/8723) | 2025-11-06 | Ricardo Calcagno |
| [It is finished*](../threads/t/it-is-finished-2103.md) | [2 💬](https://ts2068.groups.io/g/main/message/2103) | 2022-10-09 | David Anderson |
| [Linux in TS computers.](../threads/t/linux-in-ts-computers-8205.md) | [2 💬](https://ts2068.groups.io/g/main/message/8205) | 2025-06-11 | Christian Mann |
| [ABQ Timex Meetup - August 3, 2024](../threads/t/abq-timex-meetup-august-3-2024-6892.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6892) | 2024-08-04 | Adam Trionfo |
| [Last Minute Danny Ross Questions](../threads/t/last-minute-danny-ross-questions-2843.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2843) | 2023-02-19 | Adam Trionfo |
| [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-26 | Ryan Gray |
| Text adventure and virtual escape rooms | [1 💬](https://ts2068.groups.io/g/main/message/2339) | 2022-11-18 | John Mobley |
| A "behind the scenes" view of TS 2068 development | [1 💬](https://ts2068.groups.io/g/main/message/8796) | 2025-11-30 | David Anderson |
| For the ZX81/TS1000 fans | [1 💬](https://ts2068.groups.io/g/main/message/8663) | 2025-10-22 | David Anderson |
| TS Online User Group Meeting Sunday October 19 | [1 💬](https://ts2068.groups.io/g/main/message/8609) | 2025-10-14 | David Anderson |
| Reminder: Timex/Sinclair Online User Group Meeting Monday Feb 5 | [1 💬](https://ts2068.groups.io/g/main/message/5850) | 2024-02-03 | David Anderson |
| Pascal on the TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/1276) | 2022-04-18 | David Anderson |
| Next group Zoom meeting: Sunday, Nov 19 | [1 💬](https://ts2068.groups.io/g/main/message/4812) | 2023-11-13 | David Anderson |
| Vintage Computer Festival Midwest (VCFMW) | [1 💬](https://ts2068.groups.io/g/main/message/4221) | 2023-08-29 | John Mobley |
| 3D printed cases | [1 💬](https://ts2068.groups.io/g/main/message/4119) | 2023-08-14 | Floppy Days Podcast - Ra |
| [Eightyone Emulator](../threads/t/eightyone-emulator-2129.md) | [6 💬](https://ts2068.groups.io/g/main/message/2129) | 2022-10-17 | JEFFREY L BURRELL |
| zx-wespi | [1 💬](https://ts2068.groups.io/g/main/message/2774) | 2023-01-31 | larry lorenson |