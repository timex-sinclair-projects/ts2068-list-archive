# Utilities & applications

*Productivity and utility software — word processors, spreadsheets, databases, editors, image/digitizer tools.*

**84 threads · 585 messages · 2020-12-30 → 2026-05-20**

The bulk of the group's "utilities" discussion centers on the productivity and creative software that shipped for the Timex/Sinclair machines and the modern cross-platform tools used to archive, convert, and re-run it. Recurring questions are practical "how do I load/use this?" puzzles: how to run the **Speech Synthesizer (2068)** (you must load the speech library alongside the demo), how to use **Multi-Draw 2068** (joystick-driven, manual scanned by Richard Burt), how to load **Banner Designer** (the first line holds machine code, so `LIST 2` past it and load the autostarting copy), how to break out of **VU-File** to save to an SD card (you can't fully yet, a known TS-Pico limitation Ricardo Calcagno flagged), and how to use **Z-Term 64** (mount the OS-64 cartridge/DCK first). David Anderson's timexsinclair.com site is the consistent landing place for these programs, manuals, and downloads.

A major, productive thread is the toolchain for moving BASIC between modern PCs and real/emulated hardware. **Ryan Gray** is the central figure here, actively maintaining **zmakebas** (fixing the TS2068 `ON ERR`/`ON ERR RESET` handling and adding the missing `DELETE` keyword) and patching the **Fuse-utilities `listbasic`** to correctly emit 2068 keywords with a `--timex`/`-t` flag and auto-detection. Jeff Kuhlmann ("Jeff K" / qwertyfan2000) pairs zmakebas with a custom DOS converter to produce AROS-compliant DCK cartridge files, and the group worked through TAP-format quirks (non-standard CODE headers, variable areas that break AROS conversion). Build/compile help also appears (zmakebas under Visual Studio fails; David's answer is to use Cygwin/gcc, not VC).

Image and graphics conversion is the other heavily covered area. The consensus answer for "display my own pictures on a 2068" is to make a Spectrum SCREEN$ and use a spectrumizer-style converter — img2spec/solhsa's Spectrumizer, and especially **Anders Tornblad's web zx-spectrumizer**, which Ryan hacked to add a monochrome/dither option for printing 2040 calendars and David built into his own (Claude-assisted) WordPress image-converter tool. Extended-color-mode display is trickier: it needs OS-64/Zebra stack relocation and a small OUT/LOAD CODE loader stub. For viewing full-screen images, David's short `LOAD "" SCREEN$ : PAUSE 0` loop is the standard recipe, and tzxtools/RLE converters were used to recover CompuServe-era RLE pictures.

Archiving and cataloging recur throughout: Adam Trionfo drives preservation of Calliope Software titles, Metagraphics, and others (uploading WAVs to archive.org, with TOSEC naming recommended), while David periodically archives batches (Sprites 2068, Tech-Draw, Bob Swoger's QED). David later built a database-generated software catalog of ~1,000 documented 2068 programs with AI-written descriptions. Notable named software includes **Pro/File 2068** (Tom Woods' database, which David still uses), Time Machine (= HiSoft BASIC), Musicola/TS Tracker for music, and Jay Carlson's BASIC renumber routine. Still-open or unresolved items: a true PD-software catalog from the era never existed (Rod Gowen's came closest), VU-File SD saving awaits a Pico update, and some titles (Yard Improvement Planner, Bob Mitchell's toolkit) remain unpreserved or possibly never released.

## Key threads

- [Zmakebas fixed ON ERR and added DELETE](../threads/t/zmakebas-fixed-on-err-and-added-delete-8216.md) ([#8216 on groups.io](https://ts2068.groups.io/g/main/message/8216)) — Ryan Gray actively maintaining zmakebas with TS2068-specific fixes; this is the core tool for turning text BASIC into TAP/DCK files.
- [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) ([#4895 on groups.io](https://ts2068.groups.io/g/main/message/4895)) — Establishes the standard answer for displaying your own images: make a Spectrum SCREEN$ via spectrumizer/img2spec tools, which work on the 2068.
- [Renumber Programs](../threads/t/renumber-programs-4663.md) ([#4663 on groups.io](https://ts2068.groups.io/g/main/message/4663)) — Jay Carlson posts a working BASIC renumbering listing, answering a perennial 'how do I renumber' need with the caveats about GOSUB targets.
- [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) ([#6092 on groups.io](https://ts2068.groups.io/g/main/message/6092)) — Ryan Gray's LIST-past-the-machine-code and autostart-copy explanation is the reusable technique for loading awkward multi-part TAP/TZX programs.
- [RLEs from the Chicago Area Timex Sinclair User Group](../threads/t/rles-from-the-chicago-area-timex-sinclair-user-group-6774.md) ([#6774 on groups.io](https://ts2068.groups.io/g/main/message/6774)) — Shows the archiving-plus-conversion workflow (tzxtools, RLE to PNG) and David's canonical LOAD "" SCREEN$ : PAUSE 0 slideshow loader.
- [Fuse Utilities: listbasic fixing 2068 keywords](../threads/t/fuse-utilities-listbasic-fixing-2068-keywords-8217.md) ([#8217 on groups.io](https://ts2068.groups.io/g/main/message/8217)) — Companion fix to zmakebas for correctly listing 2068 BASIC tokens, with --timex auto-detection — completes the round-trip toolchain.
- [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) ([#9144 on groups.io](https://ts2068.groups.io/g/main/message/9144)) — Ricardo Calcagno's AI-generated ROM/TAP-block patcher illustrates the group's modern utility-building workflow for TS-Pico development.
- [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) ([#9137 on groups.io](https://ts2068.groups.io/g/main/message/9137)) — David's database-driven catalog of ~1,000 documented 2068 programs is the closest thing to the long-wished-for PD software catalog.

## All threads (84)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Demo Recording of Speech Synthesizer (2068)](../threads/t/demo-recording-of-speech-synthesizer-2068-1321.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/1321) | 2024-04-09 | Adam Trionfo |
| ⭐ [Archiving "Metagraphics" by Calliope Software](../threads/t/archiving-metagraphics-by-calliope-software-3128.md) 📎 | [35 💬](https://ts2068.groups.io/g/main/message/3128) | 2023-08-18 | Adam Trionfo |
| ⭐ [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| ⭐ [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| ⭐ [Renumber Programs](../threads/t/renumber-programs-4663.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-09 | Adam Trionfo |
| ⭐ [QuickFont](../threads/t/quickfont-1590.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1590) | 2024-02-12 | Ryan Gray |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-04 | David Anderson |
| ⭐ [Michaud/SMUG video digitizer](../threads/t/michaud-smug-video-digitizer-1773.md) | [13 💬](https://ts2068.groups.io/g/main/message/1773) | 2022-07-17 | David Anderson |
| ⭐ [On Typing In BASIC Games; was: 64 Column BASIC routines - TAP format - Update 1 ](../threads/t/on-typing-in-basic-games-was-64-column-basic-routines-tap-fo-2416.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2416) | 2022-12-08 | David Anderson |
| ⭐ [RLEs from the Chicago Area Timex Sinclair User Group](../threads/t/rles-from-the-chicago-area-timex-sinclair-user-group-6774.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6774) | 2024-07-20 | Adam Trionfo |
| ⭐ [David's image converter and 'The Crown' remastered?](../threads/t/david-s-image-converter-and-the-crown-remastered-9275.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9275) | 2026-04-19 | David Anderson |
| ⭐ [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6092) | 2024-02-21 | Ryan Gray |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [Hi-res in ZX81 Basic](../threads/t/hi-res-in-zx81-basic-2596.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2596) | 2023-01-05 | Greg Bennett |
| ⭐ [Zmakebas fixed ON ERR and added DELETE](../threads/t/zmakebas-fixed-on-err-and-added-delete-8216.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8216) | 2025-06-22 | Ryan Gray |
| ⭐ [compiling makebas in VS2019 Possible?](../threads/t/compiling-makebas-in-vs2019-possible-4121.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4121) | 2023-08-29 | Michael A. Druckenmiller |
| ⭐ [2026 TS Calendar](../threads/t/2026-ts-calendar-8907.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8907) | 2026-01-07 | Ryan Gray |
| ⭐ [Software you can download for the 2068](../threads/t/software-you-can-download-for-the-2068-1081.md) | [5 💬](https://ts2068.groups.io/g/main/message/1081) | 2022-03-31 | Adam Trionfo |
| ⭐ [TASWIDE [from Ryan's old tapes]](../threads/t/taswide-from-ryan-s-old-tapes-2546.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2546) | 2022-12-29 | Ryan Gray |
| ⭐ [MSCRIPT [From Ryan's old tapes]](../threads/t/mscript-from-ryan-s-old-tapes-2544.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2544) | 2022-12-27 | Adam Trionfo |
| ⭐ [Fuse Utilities: listbasic fixing 2068 keywords](../threads/t/fuse-utilities-listbasic-fixing-2068-keywords-8217.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8217) | 2025-06-22 | Ryan Gray |
| ⭐ [SMUG Digitizer Programs](../threads/t/smug-digitizer-programs-4017.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4017) | 2023-08-08 | David Anderson |
| ⭐ [ZX81 utilities](../threads/t/zx81-utilities-2800.md) | [3 💬](https://ts2068.groups.io/g/main/message/2800) | 2023-02-06 | Ryan Gray |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [Binary in REM statements in text files](../threads/t/binary-in-rem-statements-in-text-files-8985.md) | [3 💬](https://ts2068.groups.io/g/main/message/8985) | 2026-01-18 | Ryan Gray |
| ⭐ [BasinC Developing Environment for Spectrum](../threads/t/basinc-developing-environment-for-spectrum-1382.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1382) | 2022-05-03 | Adam Trionfo |
| ⭐ [Sektor 2068 Disk Editor Program](../threads/t/sektor-2068-disk-editor-program-6788.md) | [2 💬](https://ts2068.groups.io/g/main/message/6788) | 2024-07-18 | Adam Trionfo |
| ⭐ [USCII - Hires zx81 basic](../threads/t/uscii-hires-zx81-basic-2597.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2597) | 2023-01-02 | Greg Bennett |
| ⭐ [Calendar Printer](../threads/t/calendar-printer-7494.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7494) | 2025-01-03 | Ryan Gray |
| ⭐ [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-25 | Ryan Gray |
| ⭐ [Homebrew 64 column printing](../threads/t/homebrew-64-column-printing-2547.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2547) | 2022-12-26 | Ryan Gray |
| ⭐ Screen Address Calculator | [1 💬](https://ts2068.groups.io/g/main/message/8228) | 2025-06-22 | andydansby@gmail.com |
| ⭐ Pascal on the TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/1276) | 2022-04-18 | David Anderson |
| ⭐ P file to TS1510 cartridge ROM image converter | [1 💬](https://ts2068.groups.io/g/main/message/8027) | 2025-05-05 | Ryan Gray |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-30 | David Anderson |
| ⭐ [Window by David Ellis](../threads/t/window-by-david-ellis-4015.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4015) | 2023-07-15 | David Anderson |
| [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| [Multi-Draw 2068 - How to Use it?](../threads/t/multi-draw-2068-how-to-use-it-909.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/909) | 2022-03-04 | Adam Trionfo |
| [Audio sequencer](../threads/t/audio-sequencer-9302.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9302) | 2026-04-29 | *** |
| [Time Machine 2068](../threads/t/time-machine-2068-3735.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3735) | 2023-06-07 | David Anderson |
| ["Chroma Soft" for T/S 1000: A Review from 1987](../threads/t/chroma-soft-for-t-s-1000-a-review-from-1987-6242.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6242) | 2024-03-06 | Adam Trionfo |
| [How to break out of VU-File to redirect to SDcard?](../threads/t/how-to-break-out-of-vu-file-to-redirect-to-sdcard-5095.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5095) | 2023-12-06 | Ryan Gray |
| [1000, 1500, 2068 Font](../threads/t/1000-1500-2068-font-6834.md) | [7 💬](https://ts2068.groups.io/g/main/message/6834) | 2024-08-01 | David Anderson |
| [The Box Trilogy by C. Vernon Tidwell ; was: Sprites 2068 - Sprite Development an](../threads/t/the-box-trilogy-by-c-vernon-tidwell-was-sprites-2068-sprite--1511.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1511) | 2022-05-24 | Adam Trionfo |
| [Bob Mitcheil Toolkit for the 2068](../threads/t/bob-mitcheil-toolkit-for-the-2068-4446.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4446) | 2023-10-17 | paulholm@ameritech.net |
| [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [Landscape design software](../threads/t/landscape-design-software-3859.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3859) | 2023-06-20 | Mark Scheck |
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
| [Updates for the 6 programs I posted to this site.](../threads/t/updates-for-the-6-programs-i-posted-to-this-site-6493.md) | [2 💬](https://ts2068.groups.io/g/main/message/6493) | 2024-04-14 | RichJ |
| [Romatic Robot Videoface review](../threads/t/romatic-robot-videoface-review-2059.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2059) | 2022-10-03 | David Anderson |
| ["VU-3D" for the Timex/Sinclair 2068](../threads/t/vu-3d-for-the-timex-sinclair-2068-1846.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1846) | 2022-08-08 | Adam Trionfo |
| [Timex GUI](../threads/t/timex-gui-5244.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5244) | 2023-12-17 | Ryan Gray |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-17 | qwertyfan2000 |
| [Using "Musicola" by Canaan Software](../threads/t/using-musicola-by-canaan-software-1480.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1480) | 2022-05-18 | Adam Trionfo |
| [Latest meeting now on YouTube](../threads/t/latest-meeting-now-on-youtube-662.md) | [2 💬](https://ts2068.groups.io/g/main/message/662) | 2022-01-17 | David Anderson |
| [A parts inventory program by Rich Jelen](../threads/t/a-parts-inventory-program-by-rich-jelen-7587.md) | [2 💬](https://ts2068.groups.io/g/main/message/7587) | 2025-01-24 | David Anderson |
| Spectrum screen editor | [1 💬](https://ts2068.groups.io/g/main/message/9259) | 2026-04-12 | David Anderson |
| [Tape header read utility](../threads/t/tape-header-read-utility-6368.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6368) | 2024-03-17 | Ryan Gray |
| ZX81-Screen-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8754) | 2025-11-16 | David Anderson |
| MTerm II available | [1 💬](https://ts2068.groups.io/g/main/message/6077) | 2024-02-14 | David Anderson |
| Hot Z Assembler/Disassembler Questions | [1 💬](https://ts2068.groups.io/g/main/message/2087) | 2022-10-04 | Adam Trionfo |
| OS-64 Archived Programs? | [1 💬](https://ts2068.groups.io/g/main/message/2043) | 2022-09-29 | Adam Trionfo |
| ZX-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8215) | 2025-06-16 | Ryan Gray |
| [T/S 2068 Word Processors](../threads/t/t-s-2068-word-processors-4012.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4012) | 2023-07-13 | Adam Trionfo |
| [I've asked this before but don't remember the response](../threads/t/i-ve-asked-this-before-but-don-t-remember-the-response-4357.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4357) | 2023-09-27 | Mark Scheck |
| [ZXir QLive](../threads/t/zxir-qlive-3290.md) | [4 💬](https://ts2068.groups.io/g/main/message/3290) | 2023-04-24 | larry lorenson |
| [Zebra talker](../threads/t/zebra-talker-3755.md) | [3 💬](https://ts2068.groups.io/g/main/message/3755) | 2023-06-08 | Mark Scheck |
| [Print Factory for the 2068](../threads/t/print-factory-for-the-2068-4043.md) | [2 💬](https://ts2068.groups.io/g/main/message/4043) | 2023-07-23 | Willie Jones |
| [Moon Unit calling Thin Muffin](../threads/t/moon-unit-calling-thin-muffin-3991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3991) | 2023-07-08 | David Anderson |
| YARD IMPROVEMENT PLANNER..... MIA OR.... NEVER RELEASED? | [1 💬](https://ts2068.groups.io/g/main/message/22) | 2020-12-30 | Luis Alberto D'Ardis |