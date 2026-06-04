# Spectrum emulation & software

*Emulation — running Spectrum software on TS hardware, running TS software in emulators (FUSE), and file formats.*

**99 threads · 651 messages · 2020-12-30 → 2026-05-24**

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
| ⭐ [ABQ User Group "Meeting" - Sat. Feb. 25, 2023](../threads/t/abq-user-group-meeting-sat-feb-25-2023-2936.md) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/2936) | 2023-05-16 | Adam Trionfo |
| ⭐ [Regarding Improving Stock Video](../threads/t/regarding-improving-stock-video-1953.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/1953) | 2023-01-15 | Frederic Freakazoid |
| ⭐ [T/S 2068 Power Supply Replacement](../threads/t/t-s-2068-power-supply-replacement-773.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/773) | 2022-02-23 | David Anderson |
| ⭐ [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) [↳ #2915](https://ts2068.groups.io/g/main/message/2915) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| ⭐ [The "What If" T/S 2068 Question?](../threads/t/the-what-if-t-s-2068-question-7864.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/7864) | 2025-03-31 | Thomas Hynes |
| ⭐ [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5478) | 2024-01-05 | David Anderson |
| ⭐ [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| ⭐ [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd |
| ⭐ [VCF Southwest](../threads/t/vcf-southwest-9396.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9396) | 2026-05-24 | Don Crawford |
| ⭐ [Mourning the "Death" of Timex Computers - February 22, 1984](../threads/t/mourning-the-death-of-timex-computers-february-22-1984-9016.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9016) | 2026-02-05 | Adam Trionfo |
| ⭐ [Clobber Castle, and old type-in](../threads/t/clobber-castle-and-old-type-in-3110.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3110) | 2023-04-14 | Ryan Gray |
| ⭐ [VCFMW 2025 - My table was approved - The Presentation talk was also approved...](../threads/t/vcfmw-2025-my-table-was-approved-the-presentation-talk-was-a-8388.md) | [6 💬](https://ts2068.groups.io/g/main/message/8388) | 2025-08-12 | Carl Miles |
| ⭐ [Timex set up pic](../threads/t/timex-set-up-pic-8252.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8252) | 2025-06-25 | Paul Anderson |
| ⭐ [Game Title from zoom meeting](../threads/t/game-title-from-zoom-meeting-8233.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8233) | 2025-06-23 | Paul Anderson |
| ⭐ [The Spectrum in the US](../threads/t/the-spectrum-in-the-us-5020.md) | [6 💬](https://ts2068.groups.io/g/main/message/5020) | 2023-11-29 | Ryan Gray |
| ⭐ [Checking on you all.](../threads/t/checking-on-you-all-7663.md) | [6 💬](https://ts2068.groups.io/g/main/message/7663) | 2025-02-02 | Christian Mann |
| ⭐ [A cryptic email](../threads/t/a-cryptic-email-9188.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9188) | 2026-04-10 | David Anderson |
| ⭐ [Literature](../threads/t/literature-3404.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3404) | 2023-05-10 | Paul Anderson |
| ⭐ [Captain Midnight Decoder](../threads/t/captain-midnight-decoder-2694.md) | [4 💬](https://ts2068.groups.io/g/main/message/2694) | 2023-01-22 | John Mobley |
| ⭐ [Living room gaming](../threads/t/living-room-gaming-5407.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5407) | 2024-01-02 | Adam Trionfo |
| ⭐ [Recording of Sunday, May 26 meeting online](../threads/t/recording-of-sunday-may-26-meeting-online-1718.md) | [4 💬](https://ts2068.groups.io/g/main/message/1718) | 2022-07-05 | Adam Trionfo |
| ⭐ [Benchmarks](../threads/t/benchmarks-5077.md) | [4 💬](https://ts2068.groups.io/g/main/message/5077) | 2023-12-04 | Mark Scheck |
| ⭐ [ZebraTalk](../threads/t/zebratalk-4575.md) | [4 💬](https://ts2068.groups.io/g/main/message/4575) | 2023-10-26 | Mark Scheck |
| ⭐ [ts1510 cartridge](../threads/t/ts1510-cartridge-7741.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7741) | 2025-02-18 | larry lorenson |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [zx81 graphics](../threads/t/zx81-graphics-3148.md) | [3 💬](https://ts2068.groups.io/g/main/message/3148) | 2023-04-17 | larry lorenson |
| ⭐ [TS1500 cost reduction version Diagram](../threads/t/ts1500-cost-reduction-version-diagram-9393.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9393) | 2026-05-19 | Joao Diogo Ramos |
| ⭐ [3 screenshots](../threads/t/3-screenshots-9120.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9120) | 2026-03-24 | Gus Lahoski |
| ⭐ [Video for Game of the Year 2023](../threads/t/video-for-game-of-the-year-2023-6209.md) | [3 💬](https://ts2068.groups.io/g/main/message/6209) | 2024-02-27 | Adam Trionfo |
| ⭐ [TS 1500 faceplate](../threads/t/ts-1500-faceplate-1066.md) | [3 💬](https://ts2068.groups.io/g/main/message/1066) | 2022-03-21 | David Anderson |
| ⭐ [Trade](../threads/t/trade-446.md) | [3 💬](https://ts2068.groups.io/g/main/message/446) | 2021-11-09 | Bobby Avi |
| ⭐ [SCREEN$ to DEFB](../threads/t/screen-to-defb-9131.md) | [2 💬](https://ts2068.groups.io/g/main/message/9131) | 2026-03-26 | Gus Lahoski |
| ⭐ [Timex Abandons TS2000 Disk Drive; was: New Timex documents uploaded](../threads/t/timex-abandons-ts2000-disk-drive-was-new-timex-documents-upl-5011.md) | [2 💬](https://ts2068.groups.io/g/main/message/5011) | 2023-11-27 | Adam Trionfo |
| ⭐ [Received 10 New Cassette Tapes and pulled-out Tape Recorder](../threads/t/received-10-new-cassette-tapes-and-pulled-out-tape-recorder-1040.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1040) | 2022-03-18 | Adam Trionfo |
| ⭐ [Manic Miner 64K Cart](../threads/t/manic-miner-64k-cart-630.md) | [2 💬](https://ts2068.groups.io/g/main/message/630) | 2022-01-07 | Adam Trionfo |
| ⭐ [TS Online User Group Meeting Sunday November 17](../threads/t/ts-online-user-group-meeting-sunday-november-17-7301.md) | [2 💬](https://ts2068.groups.io/g/main/message/7301) | 2024-11-18 | David Anderson |
| ⭐ [SyncWare News](../threads/t/syncware-news-3609.md) [↳ #3610](https://ts2068.groups.io/g/main/message/3610) | [2 💬](https://ts2068.groups.io/g/main/message/3609) | 2023-05-22 | Paul Anderson |
| ⭐ [Bifocal Glasses and the T/S 2068 Keyboard](../threads/t/bifocal-glasses-and-the-t-s-2068-keyboard-81.md) | [2 💬](https://ts2068.groups.io/g/main/message/81) | 2021-06-08 | Adam Trionfo |
| ⭐ [Retro Directory](../threads/t/retro-directory-2987.md) | [2 💬](https://ts2068.groups.io/g/main/message/2987) | 2023-05-14 | John Mobley |
| ⭐ Call for meeting topics: Monday, April 3 meeting | [1 💬](https://ts2068.groups.io/g/main/message/3050) | 2023-03-28 | David Anderson |
| ⭐ TS Online User Group Meeting Monday April 6 | [1 💬](https://ts2068.groups.io/g/main/message/9158) | 2026-04-01 | David Anderson |
| ⭐ List of CATS tapes [↳ #2719](https://ts2068.groups.io/g/main/message/2719) | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-02-01 | David Anderson |
| ⭐ Talking to an AI about a Classic Game Console or Computer | [1 💬](https://ts2068.groups.io/g/main/message/2415) | 2022-12-06 | Adam Trionfo |
| ⭐ New User intro and question. | [1 💬](https://ts2068.groups.io/g/main/message/5612) | 2024-01-13 | RichJ |
| ⭐ [Moire Patterns Program](../threads/t/moire-patterns-program-1388.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1388) | 2022-05-04 | Adam Trionfo |
| ⭐ [ZX Spectrum machine language book available as download](../threads/t/zx-spectrum-machine-language-book-available-as-download-7832.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7832) | 2025-03-14 | David Anderson |
| ⭐ [Update ZX81NU systems](../threads/t/update-zx81nu-systems-7538.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7538) | 2025-01-18 | RichJ |
| ⭐ ZIP Files may be a big security issue | [1 💬](https://ts2068.groups.io/g/main/message/3761) | 2023-06-09 | John Mobley |
| ⭐ Z88DK Compiler Switches For Display Modes | [1 💬](https://ts2068.groups.io/g/main/message/3729) | 2023-06-06 | JEFFREY L BURRELL |
| [Renumber Programs](../threads/t/renumber-programs-4663.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3762) | 2023-06-20 | Michael A. Druckenmiller |
| [Zxzine #10 is available](../threads/t/zxzine-10-is-available-5576.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/5576) | 2024-01-18 | Adam Trionfo |
| [Happy New Year!](../threads/t/happy-new-year-2573.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2573) | 2023-01-04 | David Anderson |
| [Multi-Draw 2068 - How to Use it?](../threads/t/multi-draw-2068-how-to-use-it-909.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/909) | 2022-03-04 | Adam Trionfo |
| [Timex Sinclair 2040 Prinert](../threads/t/timex-sinclair-2040-prinert-3236.md) | [12 💬](https://ts2068.groups.io/g/main/message/3236) | 2023-04-22 | John Mobley |
| [Audio sequencer](../threads/t/audio-sequencer-9302.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9302) | 2026-04-29 | *** |
| [TS Online User Group Meeting Sunday July 21](../threads/t/ts-online-user-group-meeting-sunday-july-21-6786.md) | [12 💬](https://ts2068.groups.io/g/main/message/6786) | 2024-07-27 | Adam Trionfo |
| [Timex Sinclair Online User Group Meeting Sunday, May 19](../threads/t/timex-sinclair-online-user-group-meeting-sunday-may-19-6558.md) | [10 💬](https://ts2068.groups.io/g/main/message/6558) | 2024-05-15 | David Anderson |
| [Spectrum emulation cartridge](../threads/t/spectrum-emulation-cartridge-11.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/11) | 2021-12-15 | David Anderson |
| [Power Circuitry Replacement](../threads/t/power-circuitry-replacement-5314.md) | [9 💬](https://ts2068.groups.io/g/main/message/5314) | 2023-12-26 | David Anderson |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [Joining Ryan](../threads/t/joining-ryan-4924.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4924) | 2023-11-22 | Ryan Gray |
| [Inspired by Ryan’s charts](../threads/t/inspired-by-ryan-s-charts-3450.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3450) | 2023-05-09 | David Anderson |
| [Sinclair BASIC goto](../threads/t/sinclair-basic-goto-3118.md) | [5 💬](https://ts2068.groups.io/g/main/message/3118) | 2023-04-14 | Adam Trionfo |
| [ARCTAN VS COS](../threads/t/arctan-vs-cos-9220.md) [↳ #9246](https://ts2068.groups.io/g/main/message/9246) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9220) | 2026-04-12 | Jungle Jim |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday October 2](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-oct-4363.md) | [5 💬](https://ts2068.groups.io/g/main/message/4363) | 2023-10-28 | Adam Trionfo |
| [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) | [5 💬](https://ts2068.groups.io/g/main/message/4345) | 2023-09-23 | Floppy Days Podcast - Ra |
| [How to load .tzx files to Timex 2068](../threads/t/how-to-load-tzx-files-to-timex-2068-561.md) | [5 💬](https://ts2068.groups.io/g/main/message/561) | 2021-12-15 | Willie Jones |
| [Adam's T/S 2068 Blog #2 (July 7, 2022) - Chapter 1: “Colour Plotting”](../threads/t/adam-s-t-s-2068-blog-2-july-7-2022-chapter-1-colour-plotting-1768.md) | [4 💬](https://ts2068.groups.io/g/main/message/1768) | 2022-07-23 | Adam Trionfo |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [update regarding the TS1510 cartridge adapters, to Carl](../threads/t/update-regarding-the-ts1510-cartridge-adapters-to-carl-6759.md) | [3 💬](https://ts2068.groups.io/g/main/message/6759) | 2024-07-12 | RichJ |
| [Ryan, I hope you don’t mind](../threads/t/ryan-i-hope-you-don-t-mind-6111.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6111) | 2024-02-20 | David Anderson |
| [BASIC Keyword Spacing?](../threads/t/basic-keyword-spacing-1647.md) | [3 💬](https://ts2068.groups.io/g/main/message/1647) | 2022-06-21 | Adam Trionfo |
| [Synchro-Sette Tapes?](../threads/t/synchro-sette-tapes-1565.md) | [3 💬](https://ts2068.groups.io/g/main/message/1565) | 2022-06-09 | Adam Trionfo |
| [TAPir program](../threads/t/tapir-program-7309.md) | [3 💬](https://ts2068.groups.io/g/main/message/7309) | 2024-11-15 | Ricardo Calcagno |
| [Hi-Res on T/S 1500](../threads/t/hi-res-on-t-s-1500-3558.md) | [3 💬](https://ts2068.groups.io/g/main/message/3558) | 2023-05-19 | Adam Trionfo |
| [Event: Timex Sinclair User Group Meeting (First Monday) - Monday, February 2, 20](../threads/t/event-timex-sinclair-user-group-meeting-first-monday-monday--9008.md) | [2 💬](https://ts2068.groups.io/g/main/message/9008) | 2026-01-27 | Group Notification |
| [Hackaday on the 1000 keyboard](../threads/t/hackaday-on-the-1000-keyboard-2230.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2230) | 2022-10-25 | David Anderson |
| [8bitnews email](../threads/t/8bitnews-email-2128.md) | [2 💬](https://ts2068.groups.io/g/main/message/2128) | 2022-10-18 | David Anderson |
| [It is finished*](../threads/t/it-is-finished-2103.md) | [2 💬](https://ts2068.groups.io/g/main/message/2103) | 2022-10-09 | David Anderson |
| [Library Disks for LIST User Group?](../threads/t/library-disks-for-list-user-group-1849.md) | [2 💬](https://ts2068.groups.io/g/main/message/1849) | 2022-08-08 | Adam Trionfo |
| [ZX keyboard beeper](../threads/t/zx-keyboard-beeper-1391.md) | [2 💬](https://ts2068.groups.io/g/main/message/1391) | 2022-05-05 | Jeff Mazur |
| [Hello from the UK](../threads/t/hello-from-the-uk-411.md) | [2 💬](https://ts2068.groups.io/g/main/message/411) | 2021-10-28 | Claudius |
| [TS 1000 related video playlist on YouTube](../threads/t/ts-1000-related-video-playlist-on-youtube-3295.md) | [2 💬](https://ts2068.groups.io/g/main/message/3295) | 2023-05-22 | David Anderson |
| [Timex Sinclair Online User Group Meeting Monday, May 1st](../threads/t/timex-sinclair-online-user-group-meeting-monday-may-1st-3310.md) | [2 💬](https://ts2068.groups.io/g/main/message/3310) | 2023-05-01 | David Anderson |
| issues with HDMI | [1 💬](https://ts2068.groups.io/g/main/message/6951) | 2024-08-22 | Floppy Days Podcast - Ra |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |
| Spectrum screen editor | [1 💬](https://ts2068.groups.io/g/main/message/9259) | 2026-04-12 | David Anderson |
| My trip to Dundee, Scotland | [1 💬](https://ts2068.groups.io/g/main/message/9147) | 2026-03-30 | Gus Lahoski |
| MiniMorse for the 1K ZX81 BASIC | [1 💬](https://ts2068.groups.io/g/main/message/2765) | 2023-01-30 | David Anderson |
| Quicksilva ZX80/ZX81 Hardware | [1 💬](https://ts2068.groups.io/g/main/message/6375) | 2024-03-18 | Adam Trionfo |
| magazine Ham Radio and Timex computer content | [1 💬](https://ts2068.groups.io/g/main/message/5856) | 2024-02-04 | Paul Holmgren |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-27 | JEFFREY L BURRELL |
| Reminder: TS Online User Group Meeting Sunday January 19 | [1 💬](https://ts2068.groups.io/g/main/message/7531) | 2025-01-15 | David Anderson |
| YARD IMPROVEMENT PLANNER..... MIA OR.... NEVER RELEASED? | [1 💬](https://ts2068.groups.io/g/main/message/22) | 2020-12-30 | Luis Alberto D'Ardis |
| Sinclair BASIC Variables | [1 💬](https://ts2068.groups.io/g/main/message/3413) | 2023-05-07 | John Mobley |
| [Eightyone Emulator](../threads/t/eightyone-emulator-2129.md) | [6 💬](https://ts2068.groups.io/g/main/message/2129) | 2022-10-17 | JEFFREY L BURRELL |
| [ZX-81 music video](../threads/t/zx-81-music-video-5410.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5410) | 2024-01-02 | Greg Bennett |