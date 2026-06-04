# Utilities & applications

*Productivity and utility software — word processors, spreadsheets, databases, editors, image/digitizer tools.*

**107 threads · 782 messages · 2021-05-11 → 2026-05-20**

Much of the group's utility work centered on **text/font/graphics tools and the cross-platform helpers needed to move programs between modern PCs and real Timex hardware**. Ryan Gray's QuickFont font editor became a recurring touchstone: typed in from a 1985 listing, it grew through versions 2.1-2.4 as he migrated the master source to a ZmakeBAS text file (for diffing and version control), worked around ZmakeBAS bugs he had to fix upstream, and solved the tricky problem of making a self-modifying-machine-code BASIC program run from a DOCK cartridge (it must detect cartridge mode and POKE its code into RAM, since PEEKs hit RAM not ROM). That cartridge-conversion problem was a whole thread of its own: Jeff Burrell ("Jeff B") and Jeff K (qwertyfan2000) traded analyses of AROS headers and TAP file structure, and Jeff B released `tapToCart`/DCK-creation utilities in PowerBASIC, then Python, with GUI and command-line versions. The community settled on a practical toolchain — ZmakeBAS to compile ASCII BASIC to TAP (using Tim Swenson's `tsmake` preprocessor to swap TS2068-only tokens like SOUND/STICK/FREE for Spectrum equivalents), plus tzxtools and alternatives like tape2wav and the ZX81 Tape Converter to move between WAV/TZX/TAP for archiving.

**Image conversion** was an open, evolving problem. For getting pictures onto a 2068 screen, the consensus was that any Spectrum SCREEN$ converter works — tools like img2spec/Spectrumizer and the online ZX Spectrum Image Composer were recommended, and Adam Trionfo did a lot of hands-on testing photographing his TV output. Years later this matured into a homegrown solution: David Anderson used Claude to build a web-based "Retro Pixel Converter"/PixelPaste with explicit 2068 modes, and Josef Jelinek contributed detailed bug reports (a swapped weighting in the colorDist function, square-vs-2:1 pixels in 64-column mode, Spectrum-black vs TS-dark-gray when the bright bit is set). David also generated a retro-styled WordPress software catalog of the ~1,000 documented 2068 programs with AI-written descriptions, prompting requests for color screenshots and Spectrum-vs-2068-unique tagging.

**Smaller BASIC utilities and type-ins** recurred. Jay Carlson posted a BASIC renumber routine, with discussion of why you don't want to blindly renumber GOSUB targets and Ryan explaining Sinclair's CHR$14 dual text/binary number storage. David typed in a FRAMES-variable digital clock and AdamPhone (touch-tone dialer + phone directory + clock), where the practical takeaway was using CLEAR to lower RAMTOP so the machine-code clock survives NEW. Several threads drifted into utilities from other efforts: a newsletter-scanning thread became the **Timex Digitizer** hardware/PCB project (Willie Jones routing the board, Tim H cleaning up the schematic); a Zebra FDD disk-imaging thread surfaced TOMATO and other DSK-extraction tools; and the Calliope Software archiving threads (Metagraphics, Timeblasters) led to Dan Tandberg's unreleased "Rampager" Z80 monitor/editor and Ryan rebuilding p2txt/hex2rem under Turbo C++.

Notable named applications surfaced as living history from the people who wrote them: Chris Nystrom described his **Text Editor 2000** and its full-page newsletter printing trick (print the left half, print the right half, tape them together); Bob Swoger's QED editor and Sprites 2068 turned up in David's archiving runs; and older tools like Tech-Draw (needs the Zebra graphics tablet), Pixel Print Plus, OS-64's 64-column driver (which Ryan traced into the unused attribute display-file space), and the Tad Painter Speech Synthesizer (load the speech library alongside the demo) were exercised on real hardware and emulators. Tim Swenson, Adam Trionfo, Ryan Gray, and David Anderson were the most active testers and documenters. Open problems that remained include fully automated DCK conversion for arbitrary BASIC-plus-ML programs and a clean WAV-to-TZX path for ZX81/TS1000 tapes that emulators actually accept (Zesarux, for instance, wouldn't read the TZX files).

## Key threads

- [BASIC to cartridge / tapToCart](https://ts2068.groups.io/g/main/message/2281) ([#2281 on groups.io](https://ts2068.groups.io/g/main/message/2281)) — Jeff Burrell's DCK/AROS conversion utilities plus Ryan Gray solving how a self-modifying BASIC program detects and runs from a DOCK cartridge.
- [QuickFont](https://ts2068.groups.io/g/main/message/6038) ([#6038 on groups.io](https://ts2068.groups.io/g/main/message/6038)) — Ryan Gray's font editor through v2.4 — ZmakeBAS master source, version control, and the machine-code-in-BASIC workflow that recurs across utility threads.
- [Image conversion app (drifted from Guide to Games book)](https://ts2068.groups.io/g/main/message/9269) ([#9269 on groups.io](https://ts2068.groups.io/g/main/message/9269)) — Where the group's image-converter interest matured into David's Claude-built Retro Pixel Converter, with Josef Jelinek's concrete colorDist and 64-column bug reports.
- [T/S 2068 Image Converter Utility?](https://ts2068.groups.io/g/main/message/4897) ([#4897 on groups.io](https://ts2068.groups.io/g/main/message/4897)) — The practical answer that any Spectrum SCREEN$ converter (img2spec, Spectrumizer, ZX Image Composer) works for the 2068, with tool links and hands-on testing.
- [Renumber Programs](https://ts2068.groups.io/g/main/message/4756) ([#4756 on groups.io](https://ts2068.groups.io/g/main/message/4756)) — Jay Carlson's BASIC renumber routine plus Ryan Gray's explanation of Sinclair's CHR$14 dual text/binary number storage and the GOSUB-target caveat.
- [Clock program](https://ts2068.groups.io/g/main/message/2906) ([#2906 on groups.io](https://ts2068.groups.io/g/main/message/2906)) — Type-in FRAMES-variable digital clock and AdamPhone, with the CLEAR/RAMTOP trick to keep the machine-code clock alive through NEW.
- [TAP2BAS recommendations](https://ts2068.groups.io/g/main/message/2261) ([#2261 on groups.io](https://ts2068.groups.io/g/main/message/2261)) — Shared utility toolchain discussion — zxtaputils, TAP structure analysis, and isolating where DCK conversion of BASIC programs breaks.
- [Timex One-Shot Newsletter Page](https://ts2068.groups.io/g/main/message/3524) ([#3524 on groups.io](https://ts2068.groups.io/g/main/message/3524)) — Chris Nystrom on his Text Editor 2000 and the print-left-half/print-right-half/tape-together technique for full-page newsletters on the skinny Timex printer.

## All threads (107)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/2784) | 2024-07-19 | larry lorenson |
| ⭐ [The "What If" T/S 2068 Question?](../threads/t/the-what-if-t-s-2068-question-7864.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/7864) | 2025-03-31 | Thomas Hynes |
| ⭐ [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [A glorious day!](../threads/t/a-glorious-day-66.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/66) | 2022-04-01 | Adam Trionfo |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-17 | Adam Trionfo |
| ⭐ [Timex 1500 LOAD"" issue](../threads/t/timex-1500-load-issue-4167.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/4167) | 2023-08-18 | chapas |
| ⭐ [Timex/Sinclair 2050 Modem with actual TS2050 Label](../threads/t/timex-sinclair-2050-modem-with-actual-ts2050-label-5054.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5054) | 2023-12-03 | David Anderson |
| ⭐ [Robotron for ZX81/TS1000](../threads/t/robotron-for-zx81-ts1000-9171.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9171) | 2026-04-03 | Don Crawford |
| ⭐ [Intel 8080 / Zilog Z80 Assembly Language](../threads/t/intel-8080-zilog-z80-assembly-language-8432.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8432) | 2025-09-07 | Adam Trionfo |
| ⭐ ["Machine Code Graphics Loop" by Bernard Bush](../threads/t/machine-code-graphics-loop-by-bernard-bush-1522.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/1522) | 2022-06-01 | Adam Trionfo |
| ⭐ [Mourning the "Death" of Timex Computers - February 22, 1984](../threads/t/mourning-the-death-of-timex-computers-february-22-1984-9016.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9016) | 2026-02-05 | Adam Trionfo |
| ⭐ [old hardware](../threads/t/old-hardware-5654.md) | [9 💬](https://ts2068.groups.io/g/main/message/5654) | 2024-04-11 | Paul Holmgren |
| ⭐ [Ham radio](../threads/t/ham-radio-2549.md) | [8 💬](https://ts2068.groups.io/g/main/message/2549) | 2022-12-29 | Adam Trionfo |
| ⭐ [A seasonal advert or two](../threads/t/a-seasonal-advert-or-two-5131.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5131) | 2023-12-08 | David Anderson |
| ⭐ [VCF East](../threads/t/vcf-east-9286.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9286) | 2026-04-22 | SuperMikeNJ |
| ⭐ [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-06 | Scott Baker |
| ⭐ [Zmakebas fixed ON ERR and added DELETE](../threads/t/zmakebas-fixed-on-err-and-added-delete-8216.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8216) | 2025-06-22 | Ryan Gray |
| ⭐ [Neat YouTube Video about early computer Emulation including the ZX81 / TS1000 an](../threads/t/neat-youtube-video-about-early-computer-emulation-including--2595.md) | [6 💬](https://ts2068.groups.io/g/main/message/2595) | 2023-01-04 | Carl Miles |
| ⭐ [ts1000/zx81 mic output](../threads/t/ts1000-zx81-mic-output-8981.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8981) | 2026-01-18 | larry lorenson |
| ⭐ [An “art” rogram](../threads/t/an-art-rogram-765.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/765) | 2022-02-16 | Adam Trionfo |
| ⭐ [Literature](../threads/t/literature-3404.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3404) | 2023-05-10 | Paul Anderson |
| ⭐ [Romantic Robot Videoface](../threads/t/romantic-robot-videoface-2014.md) | [4 💬](https://ts2068.groups.io/g/main/message/2014) | 2022-09-22 | David Anderson |
| ⭐ [Jupiter Ace emulation cartridge for real T/S 2068](../threads/t/jupiter-ace-emulation-cartridge-for-real-t-s-2068-8236.md) | [4 💬](https://ts2068.groups.io/g/main/message/8236) | 2025-06-23 | qwertyfan2000 |
| ⭐ [Fuse Utilities: listbasic fixing 2068 keywords](../threads/t/fuse-utilities-listbasic-fixing-2068-keywords-8217.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8217) | 2025-06-22 | Ryan Gray |
| ⭐ [ts1510 cartridge](../threads/t/ts1510-cartridge-7741.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7741) | 2025-02-18 | larry lorenson |
| ⭐ [Book "Introducing Timex Sinclair 2000 Machine Code" by Ian Robertson Sinclair, I](../threads/t/book-introducing-timex-sinclair-2000-machine-code-by-ian-rob-4113.md) | [4 💬](https://ts2068.groups.io/g/main/message/4113) | 2023-08-13 | qwertyfan2000 |
| ⭐ [Reminder: Timex/Sinclair Online User Group Meeting Mar 6, Special guest George G](../threads/t/reminder-timex-sinclair-online-user-group-meeting-mar-6-spec-2945.md) | [3 💬](https://ts2068.groups.io/g/main/message/2945) | 2023-03-05 | David Anderson |
| ⭐ [T/S 2068 Software for Newbie?](../threads/t/t-s-2068-software-for-newbie-2399.md) | [3 💬](https://ts2068.groups.io/g/main/message/2399) | 2022-12-28 | Adam Trionfo |
| ⭐ [Reminder: next meeting is Sunday, July 24](../threads/t/reminder-next-meeting-is-sunday-july-24-1795.md) | [3 💬](https://ts2068.groups.io/g/main/message/1795) | 2022-07-20 | David Anderson |
| ⭐ [Assemble-able ROM Files](../threads/t/assemble-able-rom-files-1785.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1785) | 2022-07-17 | JEFFREY L BURRELL |
| ⭐ [Seeking Quad Density 5 1/4” and 3.5” drives](../threads/t/seeking-quad-density-5-1-4-and-3-5-drives-4020.md) | [3 💬](https://ts2068.groups.io/g/main/message/4020) | 2023-07-17 | joe.vandezande |
| ⭐ [Reminder: Next Timex/Sinclair Online User Group Meeting is Feb 6](../threads/t/reminder-next-timex-sinclair-online-user-group-meeting-is-fe-2761.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2761) | 2023-02-07 | David Anderson |
| ⭐ [SCREEN$ to DEFB](../threads/t/screen-to-defb-9131.md) | [2 💬](https://ts2068.groups.io/g/main/message/9131) | 2026-03-26 | Gus Lahoski |
| ⭐ [Hey Hey 16K](../threads/t/hey-hey-16k-2600.md) | [2 💬](https://ts2068.groups.io/g/main/message/2600) | 2023-01-04 | Ryan Gray |
| ⭐ [Timex Abandons TS2000 Disk Drive; was: New Timex documents uploaded](../threads/t/timex-abandons-ts2000-disk-drive-was-new-timex-documents-upl-5011.md) | [2 💬](https://ts2068.groups.io/g/main/message/5011) | 2023-11-27 | Adam Trionfo |
| ⭐ [TS1500 features](../threads/t/ts1500-features-4869.md) | [2 💬](https://ts2068.groups.io/g/main/message/4869) | 2023-11-18 | Ryan Gray |
| ⭐ [CP/M on the Timex or Atari?](../threads/t/cp-m-on-the-timex-or-atari-1277.md) | [2 💬](https://ts2068.groups.io/g/main/message/1277) | 2022-04-18 | Adam Trionfo |
| ⭐ [Received 10 New Cassette Tapes and pulled-out Tape Recorder](../threads/t/received-10-new-cassette-tapes-and-pulled-out-tape-recorder-1040.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1040) | 2022-03-18 | Adam Trionfo |
| ⭐ [SyncWare News](../threads/t/syncware-news-3609.md) [↳ #3595](https://ts2068.groups.io/g/main/message/3595) | [2 💬](https://ts2068.groups.io/g/main/message/3609) | 2023-05-22 | Paul Anderson |
| ⭐ Spectrum Handheld by hypermegatech [↳ #9262](https://ts2068.groups.io/g/main/message/9262) | [1 💬](https://ts2068.groups.io/g/main/message/9336) | 2026-04-30 | Adam Trionfo |
| ⭐ [Looking for Conquest by Lloyd Dreger](../threads/t/looking-for-conquest-by-lloyd-dreger-9073.md) [↳ #7480](https://ts2068.groups.io/g/main/message/7480) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9073) | 2026-03-12 | David Anderson |
| ⭐ Reminder: Timex/Sinclair Online User Group Meeting Jan 2 | [1 💬](https://ts2068.groups.io/g/main/message/2565) | 2022-12-30 | David Anderson |
| ⭐ Talking to an AI about a Classic Game Console or Computer | [1 💬](https://ts2068.groups.io/g/main/message/2415) | 2022-12-06 | Adam Trionfo |
| ⭐ [Moire Patterns Program](../threads/t/moire-patterns-program-1388.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1388) | 2022-05-04 | Adam Trionfo |
| ⭐ Just wanting to say thanks. | [1 💬](https://ts2068.groups.io/g/main/message/8028) | 2025-05-10 | Christian Mann |
| ⭐ "Paperboy," or Tim Delivers Again! | [1 💬](https://ts2068.groups.io/g/main/message/951) | 2022-03-08 | Adam Trionfo |
| ⭐ [TS1510 new system and info on the ZX81NU build PCB I sent to you.](../threads/t/ts1510-new-system-and-info-on-the-zx81nu-build-pcb-i-sent-to-7497.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7497) | 2025-01-04 | RichJ |
| ⭐ Z88DK Compiler Switches For Display Modes | [1 💬](https://ts2068.groups.io/g/main/message/3729) | 2023-06-06 | JEFFREY L BURRELL |
| ⭐ [Premiering Monday: Timex Connection](../threads/t/premiering-monday-timex-connection-3336.md) [↳ #3194](https://ts2068.groups.io/g/main/message/3194) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3336) | 2023-04-28 | David Anderson |
| [TS1510 on ebay](../threads/t/ts1510-on-ebay-5854.md) 📎 | [81 💬](https://ts2068.groups.io/g/main/message/5854) | 2024-03-18 | Carl Miles |
| [Renumber Programs](../threads/t/renumber-programs-4663.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| [Archived "Starblasters" by Dan Tandberg](../threads/t/archived-starblasters-by-dan-tandberg-3061.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/3061) | 2023-05-16 | Adam Trionfo |
| [Timex/Sinclair 2020 Cassette Recorder clones](../threads/t/timex-sinclair-2020-cassette-recorder-clones-6247.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6247) | 2024-03-08 | Adam Trionfo |
| [Zxzine #10 is available](../threads/t/zxzine-10-is-available-5576.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/5576) | 2024-01-18 | Adam Trionfo |
| [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| [TS Online User Group Meeting Sunday July 21](../threads/t/ts-online-user-group-meeting-sunday-july-21-6786.md) [↳ #6828](https://ts2068.groups.io/g/main/message/6828) | [12 💬](https://ts2068.groups.io/g/main/message/6786) | 2024-07-27 | Adam Trionfo |
| [Timex Sinclair Zoom mtg Tues, 8pm EST](../threads/t/timex-sinclair-zoom-mtg-tues-8pm-est-155.md) | [10 💬](https://ts2068.groups.io/g/main/message/155) | 2021-07-01 | Adam Trionfo |
| [TS2068 ROMS](../threads/t/ts2068-roms-9381.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9381) | 2026-05-20 | Joe VandeZande |
| [ZX-Wespi-Nano project](../threads/t/zx-wespi-nano-project-8677.md) | [9 💬](https://ts2068.groups.io/g/main/message/8677) | 2025-11-19 | larry lorenson |
| [Where can I find ink for the 2040, and magazine has arrived.](../threads/t/where-can-i-find-ink-for-the-2040-and-magazine-has-arrived-7637.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7637) | 2025-01-30 | Christian Mann |
| [Compatible low profille keyboard for TS1000 keycaps?](../threads/t/compatible-low-profille-keyboard-for-ts1000-keycaps-9308.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9308) | 2026-04-25 | Michael Hart |
| [A terrible mistake..](../threads/t/a-terrible-mistake-9043.md) | [7 💬](https://ts2068.groups.io/g/main/message/9043) | 2026-02-28 | Christian Mann |
| [Interview with Chris Smith, Author of ZX Spectrum ULA Book](../threads/t/interview-with-chris-smith-author-of-zx-spectrum-ula-book-2286.md) | [7 💬](https://ts2068.groups.io/g/main/message/2286) | 2022-11-19 | Adam Trionfo |
| [ZX81 Floating Point Calculator](../threads/t/zx81-floating-point-calculator-1835.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1835) | 2022-08-11 | Ryan Gray |
| [any T/S 2068's for sale?](../threads/t/any-t-s-2068-s-for-sale-3777.md) | [7 💬](https://ts2068.groups.io/g/main/message/3777) | 2023-06-21 | Floppy Days Podcast - Ra |
| [From a parallel universe](../threads/t/from-a-parallel-universe-2054.md) | [6 💬](https://ts2068.groups.io/g/main/message/2054) | 2022-10-02 | David Anderson |
| [Thought experiment - Interfacing a TS2040 Printer to something more modern?](../threads/t/thought-experiment-interfacing-a-ts2040-printer-to-something-1599.md) | [6 💬](https://ts2068.groups.io/g/main/message/1599) | 2022-06-16 | David Anderson |
| [Subroutine parameters via DEFADD trick](../threads/t/subroutine-parameters-via-defadd-trick-8196.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8196) | 2025-06-18 | Ryan Gray |
| [More 2068 programs](../threads/t/more-2068-programs-896.md) | [5 💬](https://ts2068.groups.io/g/main/message/896) | 2022-03-04 | David Anderson |
| [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| [TASWIDE [from Ryan's old tapes]](../threads/t/taswide-from-ryan-s-old-tapes-2546.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2546) | 2022-12-29 | Ryan Gray |
| [Infoworld 2068 Review](../threads/t/infoworld-2068-review-6075.md) | [4 💬](https://ts2068.groups.io/g/main/message/6075) | 2024-02-14 | Adam Trionfo |
| [ZMakeBAS bug?](../threads/t/zmakebas-bug-2083.md) | [4 💬](https://ts2068.groups.io/g/main/message/2083) | 2022-10-05 | Ryan Gray |
| [Comparison of UK vs USA ZX80](../threads/t/comparison-of-uk-vs-usa-zx80-2062.md) | [4 💬](https://ts2068.groups.io/g/main/message/2062) | 2022-10-03 | David Anderson |
| [TS2068 Memory Map and ROM Disassembly by Bob Orrfelt](../threads/t/ts2068-memory-map-and-rom-disassembly-by-bob-orrfelt-1414.md) | [4 💬](https://ts2068.groups.io/g/main/message/1414) | 2022-05-07 | Adam Trionfo |
| [Archived Programs for "30 Music Programs" Book?](../threads/t/archived-programs-for-30-music-programs-book-718.md) | [4 💬](https://ts2068.groups.io/g/main/message/718) | 2022-02-07 | Adam Trionfo |
| [Timex Sinclair 2020 replacement belts](../threads/t/timex-sinclair-2020-replacement-belts-6813.md) | [3 💬](https://ts2068.groups.io/g/main/message/6813) | 2024-07-22 | Patrick Leclerc |
| [Big tape collection on eBay](../threads/t/big-tape-collection-on-ebay-2430.md) | [3 💬](https://ts2068.groups.io/g/main/message/2430) | 2022-12-08 | David Anderson |
| [SD Cart for the Timex 1000](../threads/t/sd-cart-for-the-timex-1000-1600.md) | [3 💬](https://ts2068.groups.io/g/main/message/1600) | 2022-06-16 | Adam Trionfo |
| [Shaded Globe Program - How Does it Work?](../threads/t/shaded-globe-program-how-does-it-work-930.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/930) | 2022-03-05 | Adam Trionfo |
| [Next meeting is Sunday, April 26](../threads/t/next-meeting-is-sunday-april-26-9260.md) | [2 💬](https://ts2068.groups.io/g/main/message/9260) | 2026-04-16 | David Anderson |
| [The 32nd Annual "Last" Chicago CoCoFEST! 2024 (May 4th & 5th 2024)](../threads/t/the-32nd-annual-last-chicago-cocofest-2024-may-4th-5th-2024-6509.md) | [2 💬](https://ts2068.groups.io/g/main/message/6509) | 2024-05-05 | John Mobley |
| [Some TS1510 resources](../threads/t/some-ts1510-resources-5895.md) | [2 💬](https://ts2068.groups.io/g/main/message/5895) | 2024-02-07 | David Anderson |
| [TJ Ferreira video about the TS-Pico](../threads/t/tj-ferreira-video-about-the-ts-pico-5719.md) | [2 💬](https://ts2068.groups.io/g/main/message/5719) | 2024-01-19 | David Anderson |
| ["VU-3D" for the Timex/Sinclair 2068](../threads/t/vu-3d-for-the-timex-sinclair-2068-1846.md) [↳ #1831](https://ts2068.groups.io/g/main/message/1831) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1846) | 2022-08-09 | Adam Trionfo |
| [Intro to Timex/Sinclair](../threads/t/intro-to-timex-sinclair-8235.md) | [2 💬](https://ts2068.groups.io/g/main/message/8235) | 2025-07-14 | qwertyfan2000 |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-18 | qwertyfan2000 |
| [Sunday May 15 meeting available](../threads/t/sunday-may-15-meeting-available-1484.md) | [2 💬](https://ts2068.groups.io/g/main/message/1484) | 2022-05-19 | David Anderson |
| OFF topic! | [1 💬](https://ts2068.groups.io/g/main/message/6944) | 2024-08-19 | Paul Holmgren |
| [Bug in Lunar Lander](../threads/t/bug-in-lunar-lander-6648.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6648) | 2024-06-15 | David Anderson |
| TS 2068 Personal Color Computer Video Interface | [1 💬](https://ts2068.groups.io/g/main/message/6501) | 2024-04-17 | Jay Carlson |
| Art Colgate [↳ #6278](https://ts2068.groups.io/g/main/message/6278) | [1 💬](https://ts2068.groups.io/g/main/message/6282) | 2024-03-08 | David Anderson |
| old tech | [1 💬](https://ts2068.groups.io/g/main/message/6138) | 2024-02-22 | Paul Holmgren |
| TIMEX SINCLAIR 2020 PSU AV Adapter BOXED | [1 💬](https://ts2068.groups.io/g/main/message/5258) | 2023-12-19 | Luis Alberto D'Ardis |
| The right Time for Looking into the Timex 1000 Game Changer Interface to the Ata | [1 💬](https://ts2068.groups.io/g/main/message/4464) | 2023-10-18 | kevin.personal |
| Larkin 256K RamDisk | [1 💬](https://ts2068.groups.io/g/main/message/668) | 2022-01-18 | Willie Jones |
| [Window by David Ellis](../threads/t/window-by-david-ellis-4015.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4015) | 2023-07-15 | David Anderson |
| Suntronics keyboard on ebay | [1 💬](https://ts2068.groups.io/g/main/message/7611) | 2025-01-26 | David Anderson |
| ZX Spectrum single-board computer with a built-in keyboard and display | [1 💬](https://ts2068.groups.io/g/main/message/7336) | 2024-11-21 | peyton.bratton |
| The PICO unit(s) Have arrived | [1 💬](https://ts2068.groups.io/g/main/message/7180) | 2024-10-09 | Thomas Hynes |
| [New Text Adventure Game Book?](../threads/t/new-text-adventure-game-book-3966.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/3966) | 2023-07-12 | Adam Trionfo |
| [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3676) | 2023-06-08 | Willie Jones |
| [Looking for 2068 Escape (game)](../threads/t/looking-for-2068-escape-game-28.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/28) | 2021-05-11 | mr.ratwell |
| [Taylor and Amy get a 2068](../threads/t/taylor-and-amy-get-a-2068-4055.md) | [4 💬](https://ts2068.groups.io/g/main/message/4055) | 2023-07-27 | Ryan Gray |
| Manual for Ray Kingsley’s Hot-Z 2068 | [1 💬](https://ts2068.groups.io/g/main/message/3319) | 2023-04-25 | David Anderson |