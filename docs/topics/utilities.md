# Utilities & applications

*Productivity and utility software — word processors, spreadsheets, databases, editors, image/digitizer tools.*

**107 threads · 1080 messages · 2020-12-30 → 2026-05-20**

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
| ⭐ [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) 📎 | [55 💬](https://ts2068.groups.io/g/main/message/2138) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ ["64 Column Mode Support" from T/S BASIC; was: New Timex documents uploaded](../threads/t/64-column-mode-support-from-t-s-basic-was-new-timex-document-4481.md) 📎 | [49 💬](https://ts2068.groups.io/g/main/message/4481) | 2023-12-01 | Adam Trionfo |
| ⭐ [Timex Digitizer was: Even more newsletters, featuring Willie Jones!](../threads/t/timex-digitizer-was-even-more-newsletters-featuring-willie-j-1654.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/1654) | 2022-07-20 | David Anderson |
| ⭐ [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| ⭐ [Demo Recording of Speech Synthesizer (2068)](../threads/t/demo-recording-of-speech-synthesizer-2068-1321.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/1321) | 2024-04-09 | Adam Trionfo |
| ⭐ [Archiving "Metagraphics" by Calliope Software](../threads/t/archiving-metagraphics-by-calliope-software-3128.md) 📎 | [35 💬](https://ts2068.groups.io/g/main/message/3128) | 2023-08-18 | Adam Trionfo |
| ⭐ [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase...](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) [↳ #7480](https://ts2068.groups.io/g/main/message/7480) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/7339) | 2026-03-09 | Carl Miles |
| ⭐ [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| ⭐ [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) [↳ #3194](https://ts2068.groups.io/g/main/message/3194) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| ⭐ [Renumber Programs](../threads/t/renumber-programs-4663.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-10 | Adam Trionfo |
| ⭐ [Clock program](../threads/t/clock-program-2877.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/2877) | 2023-03-03 | Adam Trionfo |
| ⭐ [That Guide to Games book and a new fun toy](../threads/t/that-guide-to-games-book-and-a-new-fun-toy-9261.md) [↳ #9262](https://ts2068.groups.io/g/main/message/9262) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/9261) | 2026-04-29 | David Anderson |
| ⭐ [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/736) | 2022-03-07 | Adam Trionfo |
| ⭐ [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-15 | Adam Trionfo |
| ⭐ [QuickFont](../threads/t/quickfont-1590.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1590) | 2024-02-13 | Ryan Gray |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-05 | David Anderson |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-17 | Adam Trionfo |
| ⭐ [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-16 | qwertyfan2000 |
| ⭐ [Michaud/SMUG video digitizer](../threads/t/michaud-smug-video-digitizer-1773.md) | [13 💬](https://ts2068.groups.io/g/main/message/1773) | 2022-07-17 | David Anderson |
| ⭐ [BATCODE](../threads/t/batcode-7771.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7771) | 2025-02-17 | Timothy Swenson |
| ⭐ [zmakebas and BASIC Backslash?](../threads/t/zmakebas-and-basic-backslash-752.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/752) | 2022-02-14 | David Anderson |
| ⭐ [Those New Mexico Timex Fans](../threads/t/those-new-mexico-timex-fans-3585.md) [↳ #3595](https://ts2068.groups.io/g/main/message/3595) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3585) | 2023-05-22 | Carl Miles |
| ⭐ [David's image converter and 'The Crown' remastered?](../threads/t/david-s-image-converter-and-the-crown-remastered-9275.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9275) | 2026-04-19 | David Anderson |
| ⭐ [Wide video modes](../threads/t/wide-video-modes-8416.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8416) | 2025-08-28 | David Anderson |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [How to break out of VU-File to redirect to SDcard?](../threads/t/how-to-break-out-of-vu-file-to-redirect-to-sdcard-5095.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5095) | 2023-12-06 | Ryan Gray |
| ⭐ [Calendar Print](../threads/t/calendar-print-2570.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2570) | 2023-01-04 | Ryan Gray |
| ⭐ [The Box Trilogy by C. Vernon Tidwell ; was: Sprites 2068 - Sprite Development an](../threads/t/the-box-trilogy-by-c-vernon-tidwell-was-sprites-2068-sprite--1511.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1511) | 2022-05-24 | Adam Trionfo |
| ⭐ [Zmakebas fixed ON ERR and added DELETE](../threads/t/zmakebas-fixed-on-err-and-added-delete-8216.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8216) | 2025-06-22 | Ryan Gray |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [Software you can download for the 2068](../threads/t/software-you-can-download-for-the-2068-1081.md) | [5 💬](https://ts2068.groups.io/g/main/message/1081) | 2022-03-31 | Adam Trionfo |
| ⭐ [TASWIDE [from Ryan's old tapes]](../threads/t/taswide-from-ryan-s-old-tapes-2546.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2546) | 2022-12-29 | Ryan Gray |
| ⭐ [MSCRIPT [From Ryan's old tapes]](../threads/t/mscript-from-ryan-s-old-tapes-2544.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2544) | 2022-12-28 | Adam Trionfo |
| ⭐ [Fuse Utilities: listbasic fixing 2068 keywords](../threads/t/fuse-utilities-listbasic-fixing-2068-keywords-8217.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8217) | 2025-06-22 | Ryan Gray |
| ⭐ [SMUG Digitizer Programs](../threads/t/smug-digitizer-programs-4017.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4017) | 2023-08-08 | David Anderson |
| ⭐ [ZX81 utilities](../threads/t/zx81-utilities-2800.md) | [3 💬](https://ts2068.groups.io/g/main/message/2800) | 2023-02-07 | Ryan Gray |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [Binary in REM statements in text files](../threads/t/binary-in-rem-statements-in-text-files-8985.md) | [3 💬](https://ts2068.groups.io/g/main/message/8985) | 2026-01-18 | Ryan Gray |
| ⭐ [BasinC Developing Environment for Spectrum](../threads/t/basinc-developing-environment-for-spectrum-1382.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1382) | 2022-05-04 | Adam Trionfo |
| ⭐ [Sektor 2068 Disk Editor Program](../threads/t/sektor-2068-disk-editor-program-6788.md) | [2 💬](https://ts2068.groups.io/g/main/message/6788) | 2024-07-19 | Adam Trionfo |
| ⭐ [USCII - Hires zx81 basic](../threads/t/uscii-hires-zx81-basic-2597.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2597) | 2023-01-02 | Greg Bennett |
| ⭐ [Calendar Printer](../threads/t/calendar-printer-7494.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7494) | 2025-01-03 | Ryan Gray |
| ⭐ [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-26 | Ryan Gray |
| ⭐ [Homebrew 64 column printing](../threads/t/homebrew-64-column-printing-2547.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2547) | 2022-12-26 | Ryan Gray |
| ⭐ Screen Address Calculator | [1 💬](https://ts2068.groups.io/g/main/message/8228) | 2025-06-22 | andydansby |
| ⭐ Pascal on the TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/1276) | 2022-04-18 | David Anderson |
| ⭐ P file to TS1510 cartridge ROM image converter | [1 💬](https://ts2068.groups.io/g/main/message/8027) | 2025-05-06 | Ryan Gray |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-31 | David Anderson |
| ⭐ [Window by David Ellis](../threads/t/window-by-david-ellis-4015.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4015) | 2023-07-15 | David Anderson |
| [Next meeting Monday, 8/8](../threads/t/next-meeting-monday-8-8-1825.md) [↳ #1831](https://ts2068.groups.io/g/main/message/1831) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/1825) | 2022-08-08 | David Anderson |
| [Timex One-Shot "Newsletter" Page?](../threads/t/timex-one-shot-newsletter-page-3508.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/3508) | 2023-05-16 | Adam Trionfo |
| [Zxzine #10 is available](../threads/t/zxzine-10-is-available-5576.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/5576) | 2024-01-18 | Adam Trionfo |
| [Multi-Draw 2068 - How to Use it?](../threads/t/multi-draw-2068-how-to-use-it-909.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/909) | 2022-03-04 | Adam Trionfo |
| [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) [↳ #6828](https://ts2068.groups.io/g/main/message/6828) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| [Audio sequencer](../threads/t/audio-sequencer-9302.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9302) | 2026-04-29 | *** |
| [On Typing In BASIC Games; was: 64 Column BASIC routines - TAP format - Update 1 ](../threads/t/on-typing-in-basic-games-was-64-column-basic-routines-tap-fo-2416.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2416) | 2022-12-08 | David Anderson |
| [Time Machine 2068](../threads/t/time-machine-2068-3735.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3735) | 2023-06-07 | David Anderson |
| [RLEs from the Chicago Area Timex Sinclair User Group](../threads/t/rles-from-the-chicago-area-timex-sinclair-user-group-6774.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6774) | 2024-07-21 | Adam Trionfo |
| [Timex/Sinclair Online User Group meeting 4/24/22 Comments](../threads/t/timex-sinclair-online-user-group-meeting-4-24-22-comments-1339.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/1339) | 2022-05-06 | David Anderson |
| [Some art drawn on the TS 2068](../threads/t/some-art-drawn-on-the-ts-2068-898.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/898) | 2022-03-03 | David Anderson |
| [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6092) | 2024-02-22 | Ryan Gray |
| ["Chroma Soft" for T/S 1000: A Review from 1987](../threads/t/chroma-soft-for-t-s-1000-a-review-from-1987-6242.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6242) | 2024-03-07 | Adam Trionfo |
| [IDE for Sinclair software development](../threads/t/ide-for-sinclair-software-development-4843.md) | [9 💬](https://ts2068.groups.io/g/main/message/4843) | 2023-11-17 | David Anderson |
| [Ham radio](../threads/t/ham-radio-2549.md) | [8 💬](https://ts2068.groups.io/g/main/message/2549) | 2022-12-29 | Adam Trionfo |
| [Spectrum Terminal](../threads/t/spectrum-terminal-5647.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5647) | 2024-01-17 | Adam Trionfo |
| [AY-3 Sound Chip Article](../threads/t/ay-3-sound-chip-article-7325.md) | [8 💬](https://ts2068.groups.io/g/main/message/7325) | 2024-11-21 | josef.jelinek |
| [More 'Turtle Graphics' Example Program?](../threads/t/more-turtle-graphics-example-program-156.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/156) | 2021-07-01 | Adam Trionfo |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday Mar 4](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-mar-6175.md) [↳ #6278](https://ts2068.groups.io/g/main/message/6278) | [7 💬](https://ts2068.groups.io/g/main/message/6175) | 2024-03-08 | David Anderson |
| [Bob Mitcheil Toolkit for the 2068](../threads/t/bob-mitcheil-toolkit-for-the-2068-4446.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4446) | 2023-10-18 | paulholm |
| [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [Landscape design software](../threads/t/landscape-design-software-3859.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3859) | 2023-06-21 | Mark Scheck |
| [TS Tracker demo](../threads/t/ts-tracker-demo-9382.md) | [5 💬](https://ts2068.groups.io/g/main/message/9382) | 2026-05-20 | David Anderson |
| [RPNZL Forth-like environment for 16K TS 1000/ZX-81 user manual - group purchase?](../threads/t/rpnzl-forth-like-environment-for-16k-ts-1000-zx-81-user-manu-2357.md) | [5 💬](https://ts2068.groups.io/g/main/message/2357) | 2022-11-19 | David Anderson |
| [Pro/File 2068 Database Online?](../threads/t/pro-file-2068-database-online-1557.md) | [5 💬](https://ts2068.groups.io/g/main/message/1557) | 2022-06-16 | Adam Trionfo |
| [Tom Woods and the Astrocade?](../threads/t/tom-woods-and-the-astrocade-1594.md) | [5 💬](https://ts2068.groups.io/g/main/message/1594) | 2022-06-14 | Adam Trionfo |
| ["Extended Paint" T/S 2068 Program by Dave Franson](../threads/t/extended-paint-t-s-2068-program-by-dave-franson-7488.md) | [5 💬](https://ts2068.groups.io/g/main/message/7488) | 2025-01-29 | David Anderson |
| [ZX Spectrum Question](../threads/t/zx-spectrum-question-6635.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6635) | 2024-06-15 | Claudius |
| [Keyboard Tutorial T/S 2068 Video Idea](../threads/t/keyboard-tutorial-t-s-2068-video-idea-6937.md) | [3 💬](https://ts2068.groups.io/g/main/message/6937) | 2024-08-19 | Adam Trionfo |
| [Textwriter 2000](../threads/t/textwriter-2000-6521.md) | [3 💬](https://ts2068.groups.io/g/main/message/6521) | 2024-05-01 | Kurt Hildebrant |
| [Capital Area Timex Sinclair (CATS) User Group membership file ca 1988](../threads/t/capital-area-timex-sinclair-cats-user-group-membership-file--8284.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8284) | 2025-07-13 | David Anderson |
| [A Few Questions](../threads/t/a-few-questions-7177.md) | [3 💬](https://ts2068.groups.io/g/main/message/7177) | 2024-10-09 | Thomas Hynes |
| [Another ZX Spectrum image tool](../threads/t/another-zx-spectrum-image-tool-9306.md) | [2 💬](https://ts2068.groups.io/g/main/message/9306) | 2026-04-24 | David Anderson |
| [How are things coming with the ability to store data files on the TSPico?](../threads/t/how-are-things-coming-with-the-ability-to-store-data-files-o-9047.md) | [2 💬](https://ts2068.groups.io/g/main/message/9047) | 2026-02-28 | David Ellis |
| [Updates for the 6 programs I posted to this site.](../threads/t/updates-for-the-6-programs-i-posted-to-this-site-6493.md) | [2 💬](https://ts2068.groups.io/g/main/message/6493) | 2024-04-15 | RichJ |
| [Romatic Robot Videoface review](../threads/t/romatic-robot-videoface-review-2059.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2059) | 2022-10-03 | David Anderson |
| ["VU-3D" for the Timex/Sinclair 2068](../threads/t/vu-3d-for-the-timex-sinclair-2068-1846.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1846) | 2022-08-09 | Adam Trionfo |
| [Timex GUI](../threads/t/timex-gui-5244.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5244) | 2023-12-18 | Ryan Gray |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-18 | qwertyfan2000 |
| [Using "Musicola" by Canaan Software](../threads/t/using-musicola-by-canaan-software-1480.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1480) | 2022-05-19 | Adam Trionfo |
| [Latest meeting now on YouTube](../threads/t/latest-meeting-now-on-youtube-662.md) | [2 💬](https://ts2068.groups.io/g/main/message/662) | 2022-01-18 | David Anderson |
| [A parts inventory program by Rich Jelen](../threads/t/a-parts-inventory-program-by-rich-jelen-7587.md) | [2 💬](https://ts2068.groups.io/g/main/message/7587) | 2025-01-25 | David Anderson |
| Spectrum screen editor | [1 💬](https://ts2068.groups.io/g/main/message/9259) | 2026-04-12 | David Anderson |
| [Tape header read utility](../threads/t/tape-header-read-utility-6368.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6368) | 2024-03-17 | Ryan Gray |
| ZX81-Screen-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8754) | 2025-11-17 | David Anderson |
| MTerm II available | [1 💬](https://ts2068.groups.io/g/main/message/6077) | 2024-02-14 | David Anderson |
| Hot Z Assembler/Disassembler Questions | [1 💬](https://ts2068.groups.io/g/main/message/2087) | 2022-10-04 | Adam Trionfo |
| OS-64 Archived Programs? | [1 💬](https://ts2068.groups.io/g/main/message/2043) | 2022-09-30 | Adam Trionfo |
| ZX-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8215) | 2025-06-16 | Ryan Gray |
| [T/S 2068 Word Processors](../threads/t/t-s-2068-word-processors-4012.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4012) | 2023-07-14 | Adam Trionfo |
| [ZXir QLive](../threads/t/zxir-qlive-3290.md) | [4 💬](https://ts2068.groups.io/g/main/message/3290) | 2023-04-24 | larry lorenson |
| [Zebra talker](../threads/t/zebra-talker-3755.md) | [3 💬](https://ts2068.groups.io/g/main/message/3755) | 2023-06-08 | Mark Scheck |
| [Print Factory for the 2068](../threads/t/print-factory-for-the-2068-4043.md) | [2 💬](https://ts2068.groups.io/g/main/message/4043) | 2023-07-24 | Willie Jones |
| [Moon Unit calling Thin Muffin](../threads/t/moon-unit-calling-thin-muffin-3991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3991) | 2023-07-08 | David Anderson |
| YARD IMPROVEMENT PLANNER..... MIA OR.... NEVER RELEASED? | [1 💬](https://ts2068.groups.io/g/main/message/22) | 2020-12-30 | Luis Alberto D'Ardis |