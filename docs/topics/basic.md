# BASIC programming

*Sinclair/Timex BASIC programming — POKE/PEEK/USR, type-in listings, renumbering, BASIC techniques.*

**208 threads · 1491 messages · 2002-04-29 → 2026-06-23**

Across both eras, BASIC programming on the list has been first and foremost an **archival activity**: re-typing listings from old magazines and books so they survive in modern formats. That mission shows up explicitly in 2008 when zxbruno asked whether "homemade" (non-commercial) type-ins were worth uploading and was told yes (#1001888), and it powers the sustained recent campaign by Adam Trionfo and David Anderson to enter classics from *Time Designs*, *Sync*, *Sinc-Link*, the Boston Computer Society newsletter, and Jeff Mazur's *Intermediate/Advanced Guide*, then test them on real 2068 hardware and on FUSE/EightyOne/ZEsarUX (#977, #1487, #788, #3061, #2347). The consensus, voiced early by Edward Solly, is simply to grab a book and start typing — there is still no master index of what is already archived, and tapes keep rotting.

The central modern tool is **zmakebas**, a C program that compiles ASCII BASIC into a TAP. Tim Swenson's `tsmake` preprocessor translates TS2068-only tokens (SOUND, ON ERR, RESET, STICK, FREE) into Spectrum equivalents (#736). The group worked out its quirks together: embedding inverse / PAPER / INK escape codes for reverse-video text (Obstacle Run, #788), the backslash-as-block-graphics escape, weak sanity checking (Jeff B, #3783), and Borland TurboC builds corrupting SOUND. Ryan Gray became the de-facto maintainer, fixing ZX81-mode bugs and ON ERR / DELETE handling (#3047, #6038). `zxtext2p` is an occasional substitute, and Ryan's modern projects (QuickFont) now keep a zmakebas-text master under version control with a Makefile. Other dev tooling discussed: PASMO, Z88DK / Boriel (Eduardo Fuentes; #3431, #4733), KliveIDE, and the TimeMachine BASIC compiler (which several couldn't get working, #3782). On the alt-ROM side, the Yahoo era documents Andrew Owen's whole **SE BASIC / OpenSE BASIC** lineage: announced in early 2006 with SOUND-command compatibility for TS2000 programs (#1000874), iterated through 2010 (2.13–2.18, #1002754) with bug fixes to RENUM and ON ERR, and released as a GPL replacement ROM via pledge drive in 2011 (#1002901). Open81 (a GPL TS1000 ROM) came out of the same effort. Recent alt-ROM work (Dohany ROM, OS-64) descends from this thread.

Recurring technique questions got concrete answers in both eras. **Bitwise ops**: Sinclair AND/OR are logical, not bitwise — Ryan Gray and Jeff Burrell supplied INT-based DEF FN formulas (`DEF FN b(n,x)=INT (x/n)<>2*INT (x/(2*n))`) for testing individual bits without machine code, and Kevin Personal's loop using `IF X <> Y*2 THEN LET B$(F)="1"` builds an 8-bit binary string the long way (#3958). **Machine code from BASIC**: store as decimal in DATA statements and POKE into a CLEARed area, not in REM lines (#3301; *30 Music Programs* and the Tech Manual cited). **Renumbering**: Jay Carlson posted a self-contained renumber listing (#4663), and the discussion drifted into Sinclair's dual ASCII+binary number storage with chr$14 as the separator token (Ryan, #4756). **FRAMES** (the 60 Hz frame counter) underlies background clock displays, and `CLEAR 65019` / `RANDOMIZE USR 65020` is the canonical recipe for keeping a USR routine alive across NEW (David, #2877, #2906). **TS1000 vs TS2068 BASIC** compatibility is asked once per decade and gets the same answer each time: it's an evolution, not a superset — keywords and graphics differ, tape encoding is different, and David Ornstein's *Firstloder* / commercial *Upload 2000* are the conversion path (Fred Meunier in 2019, #1004054; thread #2707 in 2023). **Obscure 2068 commands** got their first deep writeup back in 2002 from Edwin Krampitz Jr.'s eight-part series (PRINT #n streams, BEEP precision past 69 semitones, etc., #1000143). The infamous **DELETE bug** in 2068 BASIC — a long-edit-line corruption that Jack Dohany fixed with a 32 KB swap-EPROM in the late 1980s — was first surfaced on the list back in 2006 (#1000908), context that still informs current replacement-ROM work.

A distinct sub-project, almost entirely modern-era, is **putting BASIC programs onto cartridges (AROS/DCK)**, driven by Jeff Burrell and Jeff Kuhlmann (qwertyfan2000). Findings: AROS-compliant BASIC can't rely on pre-initialized variable-area values (PEEKs see RAM, not the ROM image — Ryan's QuickFont surprise, #2281), TAP CODE headers can be non-standard, and the workflow is zmakebas → raw binary → DCK image, debugged as a simulated cartridge in emulator RAM before burning to EEPROM (#2138, #1797). Burrell wrote DCK-creation utilities in PowerBASIC and cross-platform Python (`tapToCart`); the Timex Technical Manual and Bill Jones' "Extra Memory Programming" article are the reference docs. Drift cases worth noting: the **Library Tape archiving** thread (#2347) is mostly tape/WAV mechanics but produces actual BASIC listings as a side effect (Frank's W5GAA HAM pattern program extracted as text); **RPGs on T/S 2068?** (#4733) drifts into a BASIC-vs-MC-vs-Spectrum-port discussion (Tim Swenson: find a Spectrum RPG written in 100% BASIC and it'll run on a 2068); **TS2060 parallel/serial** (#4519) is hardware on its face but really about BASIC channels/streams as the user-facing API; the **Christmas Demos** thread (#5237) drifts into attribute-cell color theory; and Druckenmiller's **6850 ACIA driver** in #3958 is straight `OUT 126/127` / `IN 126` BASIC. Notable people across both eras: Adam Trionfo and David Anderson (archiving/type-ins, modern), Ryan Gray (tooling, QuickFont font editor, recovering his own 1980s listings — #1590), Tim Swenson (compilers, tsmake), Jeff Burrell and Jeff Kuhlmann (cartridges), Andrew Owen (SE BASIC / OpenSE BASIC), Eduardo Fuentes (Z88DK, Core War port, #3900), Philip Kendall and Fred Meunier (FUSE emulator authors, both active on the Yahoo list).

## Key threads

- [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) ([#736 on groups.io](https://ts2068.groups.io/g/main/message/736)) — Origin of the modern workflow: zmakebas + Tim Swenson's tsmake preprocessor for turning ASCII BASIC into runnable TS2068 TAP files.
- [Renumber Programs](../threads/t/renumber-programs-4663.md) ([#4663 on groups.io](https://ts2068.groups.io/g/main/message/4663)) — Jay Carlson's self-contained BASIC renumber listing plus Ryan's deep explanation of Sinclair's dual ASCII+binary number storage with chr$14 — the canonical BASIC-internals thread.
- [How to do Binary Comparison (BIT Test) in Timex Basic](../threads/t/how-to-do-binary-comparison-bit-test-in-timex-basic-3958.md) ([#3958 on groups.io](https://ts2068.groups.io/g/main/message/3958)) — Settles that Sinclair AND/OR are logical not bitwise, with Ryan Gray's INT-based DEF FN b(n,x) one-liner and Kevin Personal's 8-bit binary-string loop as the standard workarounds.
- [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) ([#2138 on groups.io](https://ts2068.groups.io/g/main/message/2138)) — Anchors the AROS/DCK cartridge sub-project: Jeff Burrell's tapToCart utility, Ryan's QuickFont discovery that cartridge BASIC PEEKs see RAM not ROM, and the variable-area / header pitfalls documented byte-by-byte.
- [Clock program](../threads/t/clock-program-2877.md) ([#2877 on groups.io](https://ts2068.groups.io/g/main/message/2877)) — David's BASIC clock using FRAMES at 60Hz, plus the CLEAR 65019 / RANDOMIZE USR pattern for keeping a USR machine-code routine alive across NEW.
- [Jeff Mazur's Four Sound Examples from his T/S 2068 Guide](../threads/t/jeff-mazur-s-four-sound-examples-from-his-t-s-2068-guide-1487.md) ([#1487 on groups.io](https://ts2068.groups.io/g/main/message/1487)) — Adam's careful run of the AY-3-8912 SOUND tutorial programs (tremolo, vibrato) on both real hardware and ZEsarUX — the cleanest pure-BASIC sound-chip demo on the list.
- [Math Subroutines Book by Richard Booth](../threads/t/math-subroutines-book-by-richard-booth-3782.md) ([#3782 on groups.io](https://ts2068.groups.io/g/main/message/3782)) — Jeff Burrell's zmakebas typing of the Applied Sinclair plotting library — a long real-world test of the type-in workflow, zmakebas's limits, and the unreliable TimeMachine compiler.
- [Obstacle Run](../threads/t/obstacle-run-788.md) ([#788 on groups.io](https://ts2068.groups.io/g/main/message/788)) — David's archetypal type-in with embedded inverse characters and PAPER/INK control codes — the case study for handling tricky BASIC escapes in zmakebas.
- [QuickFont](../threads/t/quickfont-1590.md) ([#1590 on groups.io](https://ts2068.groups.io/g/main/message/1590)) — Ryan revives his 1985 BASIC font editor, fixes bugs, and walks all the way to v2.4 with a zmakebas-text master source under version control — model project for modern BASIC maintenance.
- [Silly question (DELETE bug)](../threads/t/silly-question-1000908.md) ([archive.org](https://archive.org/details/ts2068messages)) — Yahoo-era 2006 thread surfacing the famous 2068 BASIC DELETE-key bug on long edit lines and Jack Dohany's late-1980s 32 KB EPROM fix — context behind today's replacement-ROM work.
- [TS2068 / TS 1000 BASIC Compatibly](../threads/t/ts2068-ts-1000-basic-compatibly-1004054.md) ([archive.org](https://archive.org/details/ts2068messages)) — Yahoo-era 2019 thread where Fred Meunier (FUSE author) gives the definitive answer on TS1000-to-TS2068 BASIC compatibility — the same question the modern list keeps re-asking.
- [Sinclair Extended BASIC...](../threads/t/sinclair-extended-basic-1000874.md) ([archive.org](https://archive.org/details/ts2068messages)) — Yahoo-era 2006 announcement of Andrew Owen's SE BASIC replacement ROM with SOUND-command compatibility for TS2000 programs — start of the SE BASIC / Open81 / OpenSE BASIC alt-ROM lineage (#1002754, #1002901).

## All threads (208)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-22 | Adam Trionfo |
| ⭐ [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) 📎 | [55 💬](https://ts2068.groups.io/g/main/message/2138) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ ["64 Column Mode Support" from T/S BASIC; was: New Timex documents uploaded](../threads/t/64-column-mode-support-from-t-s-basic-was-new-timex-document-4481.md) [↳ #5016](https://ts2068.groups.io/g/main/message/5016) 📎 | [49 💬](https://ts2068.groups.io/g/main/message/4481) | 2023-11-30 | Adam Trionfo |
| ⭐ [ABQ User Group "Meeting" - Sat. Feb. 25, 2023](../threads/t/abq-user-group-meeting-sat-feb-25-2023-2936.md) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/2936) | 2023-05-16 | Adam Trionfo |
| ⭐ [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| ⭐ [Renumber Programs](../threads/t/renumber-programs-4663.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| ⭐ [TS2060 parallel and serial interfaces](../threads/t/ts2060-parallel-and-serial-interfaces-4519.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/4519) | 2023-10-24 | David Anderson |
| ⭐ [Archived "Starblasters" by Dan Tandberg](../threads/t/archived-starblasters-by-dan-tandberg-3061.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/3061) | 2023-05-16 | Adam Trionfo |
| ⭐ [Clock program](../threads/t/clock-program-2877.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/2877) | 2023-03-03 | Adam Trionfo |
| ⭐ [I need assistance](../threads/t/i-need-assistance-3080.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/3080) | 2023-04-11 | David Anderson |
| ⭐ [LOAD "" CODE with Zesarux](../threads/t/load-code-with-zesarux-5336.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/5336) | 2024-01-01 | David Anderson |
| ⭐ [Math Subroutines Book by Richard Booth](../threads/t/math-subroutines-book-by-richard-booth-3782.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/3782) | 2023-06-22 | Adam Trionfo |
| ⭐ [How to do Binary Comparison (BIT Test) in Timex Basic](../threads/t/how-to-do-binary-comparison-bit-test-in-timex-basic-3958.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3958) | 2023-07-26 | kevin.personal |
| ⭐ [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/736) | 2022-03-07 | Adam Trionfo |
| ⭐ [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-14 | Adam Trionfo |
| ⭐ [Core War](../threads/t/core-war-3900.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/3900) | 2023-07-29 | David Anderson |
| ⭐ [Obstacle Run](../threads/t/obstacle-run-788.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/788) | 2022-02-18 | Adam Trionfo |
| ⭐ [QuickFont](../threads/t/quickfont-1590.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1590) | 2024-02-12 | Ryan Gray |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-04 | David Anderson |
| ⭐ [Creating a work space for Machine Code in a Basic Line](../threads/t/creating-a-work-space-for-machine-code-in-a-basic-line-3301.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/3301) | 2023-04-25 | Michael A. Druckenmiller |
| ⭐ [Sinclair BASICs: DEF FN, Beginner](../threads/t/sinclair-basics-def-fn-beginner-8093.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/8093) | 2025-05-24 | Luis D'Ardis. |
| ⭐ [T/S 1000 and T/S 2068 - How Compatible?](../threads/t/t-s-1000-and-t-s-2068-how-compatible-2707.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/2707) | 2023-01-29 | Adam Trionfo |
| ⭐ [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-15 | qwertyfan2000 |
| ⭐ [Assembly Language Idea and Build Tools Example](../threads/t/assembly-language-idea-and-build-tools-example-4429.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/4429) | 2023-10-12 | John Mobley |
| ⭐ [Typed in a 1K "Galaxian" game for fun tonight](../threads/t/typed-in-a-1k-galaxian-game-for-fun-tonight-7020.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7020) | 2024-09-16 | andy |
| ⭐ ["Bubbles" T/S 2068 BASIC Program; was: TS Online User Group Meeting Sunday Decem](../threads/t/bubbles-t-s-2068-basic-program-was-ts-online-user-group-meet-8837.md) [↳ #8865](https://ts2068.groups.io/g/main/message/8865) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/8837) | 2025-12-29 | Adam Trionfo |
| ⭐ [zmakebas and BASIC Backslash?](../threads/t/zmakebas-and-basic-backslash-752.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/752) | 2022-02-14 | David Anderson |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ ["Machine Code Graphics Loop" by Bernard Bush](../threads/t/machine-code-graphics-loop-by-bernard-bush-1522.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/1522) | 2022-05-31 | Adam Trionfo |
| ⭐ [1000, 1500, 2068 Font](../threads/t/1000-1500-2068-font-6834.md) | [8 💬](https://ts2068.groups.io/g/main/message/6834) | 2026-06-23 | David Anderson |
| ⭐ [Do T/S 2068-Exclusive Type-In Games Exist? ;was: "Sorting TimexSinclair.com Prog](../threads/t/do-t-s-2068-exclusive-type-in-games-exist-was-sorting-timexs-7072.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7072) | 2024-09-27 | Adam Trionfo |
| ⭐ ["Cavern Quest:" Greg's Ported Astrocade Maze Game?](../threads/t/cavern-quest-greg-s-ported-astrocade-maze-game-952.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/952) | 2022-12-03 | Adam Trionfo |
| ⭐ [Creating Arcade Games on Your TS 2068 Book???](../threads/t/creating-arcade-games-on-your-ts-2068-book-1001558.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-01-09 | M. Emrah Oral |
| ⭐ [Type-In Program Suggestions (Master List?)](../threads/t/type-in-program-suggestions-master-list-185.md) | [8 💬](https://ts2068.groups.io/g/main/message/185) | 2021-07-02 | Adam Trionfo |
| ⭐ [Ottawa-Hull usergroup newsletter indexed](../threads/t/ottawa-hull-usergroup-newsletter-indexed-135.md) [↳ #151](https://ts2068.groups.io/g/main/message/151) | [8 💬](https://ts2068.groups.io/g/main/message/135) | 2021-07-01 | David Anderson |
| ⭐ [Calendar Print](../threads/t/calendar-print-2570.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2570) | 2023-01-04 | Ryan Gray |
| ⭐ [The Box Trilogy by C. Vernon Tidwell ; was: Sprites 2068 - Sprite Development an](../threads/t/the-box-trilogy-by-c-vernon-tidwell-was-sprites-2068-sprite--1511.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1511) | 2022-05-24 | Adam Trionfo |
| ⭐ [Zmakebas fixed ON ERR and added DELETE](../threads/t/zmakebas-fixed-on-err-and-added-delete-8216.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8216) | 2025-06-22 | Ryan Gray |
| ⭐ [2068 Basic compiler / Assembler](../threads/t/2068-basic-compiler-assembler-663.md) | [7 💬](https://ts2068.groups.io/g/main/message/663) | 2022-01-18 | Willie Jones |
| ⭐ [TS Pico Script](../threads/t/ts-pico-script-7588.md) | [7 💬](https://ts2068.groups.io/g/main/message/7588) | 2025-01-24 | Jay Carlson |
| ⭐ [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| ⭐ [1000 and 2068 Character Cheatsheet](../threads/t/1000-and-2068-character-cheatsheet-2771.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/2771) | 2023-02-08 | Ryan Gray |
| ⭐ [DEF FuN](../threads/t/def-fun-8087.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8087) | 2025-05-23 | Ryan Gray |
| ⭐ [ts 2068 video programming.](../threads/t/ts-2068-video-programming-1003431.md) | [5 💬](https://archive.org/details/ts2068messages) | 2013-03-05 | Luis Alberto D'Ardis |
| ⭐ [Sinclair BASIC question](../threads/t/sinclair-basic-question-5805.md) | [5 💬](https://ts2068.groups.io/g/main/message/5805) | 2024-01-29 | Ricardo Calcagno |
| ⭐ [Support for TS2068 Basic in zmakebas](../threads/t/support-for-ts2068-basic-in-zmakebas-1667.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1667) | 2022-06-30 | Adam Trionfo |
| ⭐ [Exploring Truchet Tiles on the ZX81 with BASIC](../threads/t/exploring-truchet-tiles-on-the-zx81-with-basic-8306.md) | [5 💬](https://ts2068.groups.io/g/main/message/8306) | 2025-07-15 | Adam Trionfo |
| ⭐ [Subroutine parameters via DEFADD trick](../threads/t/subroutine-parameters-via-defadd-trick-8196.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8196) | 2025-06-18 | Ryan Gray |
| ⭐ [More 2068 programs](../threads/t/more-2068-programs-896.md) | [5 💬](https://ts2068.groups.io/g/main/message/896) | 2022-03-03 | David Anderson |
| ⭐ [What is the difference USR and RANDOMIZE USR](../threads/t/what-is-the-difference-usr-and-randomize-usr-3793.md) | [5 💬](https://ts2068.groups.io/g/main/message/3793) | 2023-06-15 | Michael A. Druckenmiller |
| ⭐ [For loops of zero executions in AROS](../threads/t/for-loops-of-zero-executions-in-aros-6983.md) | [4 💬](https://ts2068.groups.io/g/main/message/6983) | 2024-08-30 | Ryan Gray |
| ⭐ [Fuse, Zesarux, Eightyone emulators](../threads/t/fuse-zesarux-eightyone-emulators-9204.md) | [4 💬](https://ts2068.groups.io/g/main/message/9204) | 2026-04-09 | larry lorenson |
| ⭐ [TS1000 "gray" block graphic characters for the TS2068](../threads/t/ts1000-gray-block-graphic-characters-for-the-ts2068-2712.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2712) | 2023-01-27 | David Anderson |
| ⭐ [ZMakeBAS bug?](../threads/t/zmakebas-bug-2083.md) | [4 💬](https://ts2068.groups.io/g/main/message/2083) | 2022-10-04 | Ryan Gray |
| ⭐ [Spiders - Video Art from Synchro-Sette (Vol. 3, no. 2, Feb. 1984)](../threads/t/spiders-video-art-from-synchro-sette-vol-3-no-2-feb-1984-1566.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1566) | 2022-06-09 | Adam Trionfo |
| ⭐ [Benchmarks](../threads/t/benchmarks-5077.md) | [4 💬](https://ts2068.groups.io/g/main/message/5077) | 2023-12-04 | Mark Scheck |
| ⭐ [Fuse Utilities: listbasic fixing 2068 keywords](../threads/t/fuse-utilities-listbasic-fixing-2068-keywords-8217.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8217) | 2025-06-22 | Ryan Gray |
| ⭐ [Recursive DEF FN](../threads/t/recursive-def-fn-7917.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7917) | 2025-04-05 | Ryan Gray |
| ⭐ [TS 2068 keyword reference](../threads/t/ts-2068-keyword-reference-277.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/277) | 2021-08-03 | David Anderson |
| ⭐ [ts1000 rem line Machine Code in ts2068?](../threads/t/ts1000-rem-line-machine-code-in-ts2068-211.md) | [4 💬](https://ts2068.groups.io/g/main/message/211) | 2021-07-04 | Luis Alberto D'Ardis |
| ⭐ [ZX81 utilities](../threads/t/zx81-utilities-2800.md) | [3 💬](https://ts2068.groups.io/g/main/message/2800) | 2023-02-06 | Ryan Gray |
| ⭐ [My first computer experience: Hangman (green screen terminal recreation with TS ](../threads/t/my-first-computer-experience-hangman-green-screen-terminal-r-9040.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9040) | 2026-02-24 | Jon |
| ⭐ [Binary in REM statements in text files](../threads/t/binary-in-rem-statements-in-text-files-8985.md) | [3 💬](https://ts2068.groups.io/g/main/message/8985) | 2026-01-18 | Ryan Gray |
| ⭐ [BasinC Developing Environment for Spectrum](../threads/t/basinc-developing-environment-for-spectrum-1382.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1382) | 2022-05-03 | Adam Trionfo |
| ⭐ [Another Claude story](../threads/t/another-claude-story-9162.md) | [2 💬](https://ts2068.groups.io/g/main/message/9162) | 2026-04-02 | David Anderson |
| ⭐ [ZX Spectrum Tilde and vertical bar characters for the TS2068](../threads/t/zx-spectrum-tilde-and-vertical-bar-characters-for-the-ts2068-2713.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2713) | 2023-01-26 | Ryan Gray |
| ⭐ [TS-Pico helper](../threads/t/ts-pico-helper-6512.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6512) | 2024-04-29 | Ryan Gray |
| ⭐ [USCII - Hires zx81 basic](../threads/t/uscii-hires-zx81-basic-2597.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2597) | 2023-01-02 | Greg Bennett |
| ⭐ [Loading a tap on to the TS2068](../threads/t/loading-a-tap-on-to-the-ts2068-8418.md) | [2 💬](https://ts2068.groups.io/g/main/message/8418) | 2025-08-27 | Daniel Santos |
| ⭐ [Obscure commands, part 8](../threads/t/obscure-commands-part-8-1000150.md) | [2 💬](https://archive.org/details/ts2068messages) | 2002-12-10 | ekrampitzjr |
| ⭐ [Producing Sprites on the 2068](../threads/t/producing-sprites-on-the-2068-5079.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5079) | 2023-12-03 | Timothy Swenson |
| ⭐ [40 Keys: Remembering where everything is](../threads/t/40-keys-remembering-where-everything-is-8115.md) | [2 💬](https://ts2068.groups.io/g/main/message/8115) | 2025-05-29 | Ryan Gray |
| ⭐ [Thief game in color](../threads/t/thief-game-in-color-8068.md) | [2 💬](https://ts2068.groups.io/g/main/message/8068) | 2025-05-18 | Ryan Gray |
| ⭐ [Spectrum BASIC "emulators"](../threads/t/spectrum-basic-emulators-4562.md) | [2 💬](https://ts2068.groups.io/g/main/message/4562) | 2023-10-25 | Ryan Gray |
| ⭐ [ZX-Basicus](../threads/t/zx-basicus-7820.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7820) | 2025-03-12 | Ryan Gray |
| ⭐ [Calendar Printer](../threads/t/calendar-printer-7494.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7494) | 2025-01-03 | Ryan Gray |
| ⭐ AZ80 assembler modification to output decimal data instead of hex data in LST fi | [1 💬](https://ts2068.groups.io/g/main/message/6894) | 2024-08-04 | qwertyfan2000 |
| ⭐ [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-25 | Ryan Gray |
| ⭐ New ZX81 ROM - Extended BASIC | [1 💬](https://ts2068.groups.io/g/main/message/9015) | 2026-02-02 | Josef Jelinek |
| ⭐ [Homebrew 64 column printing](../threads/t/homebrew-64-column-printing-2547.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2547) | 2022-12-26 | Ryan Gray |
| ⭐ [ANN:OpenSE BASIC released](../threads/t/ann-opense-basic-released-1002901.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-05-28 | cheveron |
| ⭐ [Obscure commands, part 7](../threads/t/obscure-commands-part-7-1000149.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-12-09 | ekrampitzjr |
| ⭐ [Obscure commands, part 6](../threads/t/obscure-commands-part-6-1000148.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-12-09 | ekrampitzjr |
| ⭐ [Obscure commands, part 5](../threads/t/obscure-commands-part-5-1000147.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-12-09 | ekrampitzjr |
| ⭐ [Obscure commands, part 4](../threads/t/obscure-commands-part-4-1000146.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-12-09 | ekrampitzjr |
| ⭐ [Obscure commands, part 3](../threads/t/obscure-commands-part-3-1000144.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-12-09 | ekrampitzjr |
| ⭐ [Obscure commands, part 2](../threads/t/obscure-commands-part-2-1000145.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-12-09 | ekrampitzjr |
| ⭐ [Obscure commands, part 1](../threads/t/obscure-commands-part-1-1000143.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-12-09 | ekrampitzjr |
| ⭐ [DEFADD trick](../threads/t/defadd-trick-7821.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7821) | 2025-03-09 | Ryan Gray |
| ⭐ Using the divMMC to LOAD/SAVE a BASIC Program | [1 💬](https://ts2068.groups.io/g/main/message/675) | 2022-01-18 | Adam Trionfo |
| ⭐ Sinclair BASIC Variables | [1 💬](https://ts2068.groups.io/g/main/message/3413) | 2023-05-06 | John Mobley |
| [Spectrum and Times Christmas Demos](../threads/t/spectrum-and-times-christmas-demos-5237.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/5237) | 2023-12-24 | Adam Trionfo |
| [RPGs on T/S 2068?](../threads/t/rpgs-on-t-s-2068-4733.md) | [25 💬](https://ts2068.groups.io/g/main/message/4733) | 2023-11-12 | Adam Trionfo |
| [Silly question](../threads/t/silly-question-1000908.md) | [19 💬](https://archive.org/details/ts2068messages) | 2006-03-14 | M. Emrah Oral |
| [Jeff Mazur's Four Sound Examples from his T/S 2068 Guide](../threads/t/jeff-mazur-s-four-sound-examples-from-his-t-s-2068-guide-1487.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1487) | 2022-05-24 | Adam Trionfo |
| [The Timex 1000 isn't a 2068](../threads/t/the-timex-1000-isn-t-a-2068-62.md) [↳ #215](https://ts2068.groups.io/g/main/message/215) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/62) | 2024-02-02 | Adam Trionfo |
| ["2068 Buggy Software" Archived](../threads/t/2068-buggy-software-archived-1573.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/1573) | 2022-06-10 | Adam Trionfo |
| [TS Online User Group Meeting Sunday July 21](../threads/t/ts-online-user-group-meeting-sunday-july-21-6786.md) [↳ #6797](https://ts2068.groups.io/g/main/message/6797) | [12 💬](https://ts2068.groups.io/g/main/message/6786) | 2024-07-27 | Adam Trionfo |
| [Forth Programming Language](../threads/t/forth-programming-language-2482.md) | [12 💬](https://ts2068.groups.io/g/main/message/2482) | 2022-12-13 | David Anderson |
| [On Typing In BASIC Games; was: 64 Column BASIC routines - TAP format - Update 1 ](../threads/t/on-typing-in-basic-games-was-64-column-basic-routines-tap-fo-2416.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2416) | 2022-12-08 | David Anderson |
| [Time Machine 2068](../threads/t/time-machine-2068-3735.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3735) | 2023-06-07 | David Anderson |
| [Homemade TS2068 programs?](../threads/t/homemade-ts2068-programs-1001888.md) | [11 💬](https://archive.org/details/ts2068messages) | 2008-06-24 | zxbruno |
| [Some art drawn on the TS 2068](../threads/t/some-art-drawn-on-the-ts-2068-898.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/898) | 2022-03-03 | David Anderson |
| [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6092) | 2024-02-21 | Ryan Gray |
| [A new game](../threads/t/a-new-game-4303.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4303) | 2023-09-22 | David Anderson |
| [ABQ User Group Meeting - Sat. Feb. 1, 2025](../threads/t/abq-user-group-meeting-sat-feb-1-2025-7673.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7673) | 2025-02-12 | Adam Trionfo |
| [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8334) | 2025-07-23 | Juan Noc |
| [IDE for Sinclair software development](../threads/t/ide-for-sinclair-software-development-4843.md) | [9 💬](https://ts2068.groups.io/g/main/message/4843) | 2023-11-16 | David Anderson |
| [Archiving: "More or Less" by Paul Bingham - Is it Archived?](../threads/t/archiving-more-or-less-by-paul-bingham-is-it-archived-931.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/931) | 2022-03-14 | Adam Trionfo |
| [T/S 2068 Type-In's](../threads/t/t-s-2068-type-in-s-20.md) | [9 💬](https://ts2068.groups.io/g/main/message/20) | 2021-09-01 | JEFFREY L BURRELL |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday May 6](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-may-6520.md) | [8 💬](https://ts2068.groups.io/g/main/message/6520) | 2024-05-29 | David Anderson |
| [Hi-res in ZX81 Basic](../threads/t/hi-res-in-zx81-basic-2596.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2596) | 2023-01-05 | Greg Bennett |
| [The Sinclair QL and HiSoft BASIC for the Atari ST and Amiga](../threads/t/the-sinclair-ql-and-hisoft-basic-for-the-atari-st-and-amiga-8912.md) | [8 💬](https://ts2068.groups.io/g/main/message/8912) | 2026-01-07 | David Anderson |
| [More 'Turtle Graphics' Example Program?](../threads/t/more-turtle-graphics-example-program-156.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/156) | 2021-06-30 | Adam Trionfo |
| [A Novelty: Video Art for the T/S 2068; was: Re: [TS2068] Straight Arc Bug Progra](../threads/t/a-novelty-video-art-for-the-t-s-2068-was-re-ts2068-straight--1966.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1966) | 2022-09-10 | Adam Trionfo |
| [Greetings from a Brit](../threads/t/greetings-from-a-brit-8278.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8278) | 2025-07-06 | paul |
| [Bob Mitcheil Toolkit for the 2068](../threads/t/bob-mitcheil-toolkit-for-the-2068-4446.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4446) | 2023-10-17 | paulholm |
| [compiling makebas in VS2019 Possible?](../threads/t/compiling-makebas-in-vs2019-possible-4121.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4121) | 2023-08-29 | Michael A. Druckenmiller |
| [TS2068 / TS 1000 BASIC Compatibly](../threads/t/ts2068-ts-1000-basic-compatibly-1004054.md) | [7 💬](https://archive.org/details/ts2068messages) | 2019-09-11 | Adam Trionfo |
| [Clobber Castle, and old type-in](../threads/t/clobber-castle-and-old-type-in-3110.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3110) | 2023-04-14 | Ryan Gray |
| [Timex 1000 BASIC Type-In Help](../threads/t/timex-1000-basic-type-in-help-3053.md) | [6 💬](https://ts2068.groups.io/g/main/message/3053) | 2023-04-04 | Adam Trionfo |
| [ts2068 Pico saving basic programs from cassette to micro SD card](../threads/t/ts2068-pico-saving-basic-programs-from-cassette-to-micro-sd--6390.md) | [6 💬](https://ts2068.groups.io/g/main/message/6390) | 2024-03-26 | Ricardo Calcagno |
| [Eightyone Emulator](../threads/t/eightyone-emulator-2129.md) | [6 💬](https://ts2068.groups.io/g/main/message/2129) | 2022-10-17 | JEFFREY L BURRELL |
| [Reminder: Timex Sinclair Online User Group Meeting Sunday, Dec 17](../threads/t/reminder-timex-sinclair-online-user-group-meeting-sunday-dec-5230.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5230) | 2023-12-15 | Ryan Gray |
| [Halley's Comet](../threads/t/halley-s-comet-4155.md) [↳ #4161](https://ts2068.groups.io/g/main/message/4161) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4155) | 2023-08-25 | David Anderson |
| [Inspired by Ryan’s charts](../threads/t/inspired-by-ryan-s-charts-3450.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3450) | 2023-05-09 | David Anderson |
| [Sinclair Extended BASIC...](../threads/t/sinclair-extended-basic-1000874.md) | [5 💬](https://archive.org/details/ts2068messages) | 2006-01-06 | Andrew Owen |
| [Sinclair BASIC goto](../threads/t/sinclair-basic-goto-3118.md) | [5 💬](https://ts2068.groups.io/g/main/message/3118) | 2023-04-14 | Adam Trionfo |
| [ARCTAN VS COS](../threads/t/arctan-vs-cos-9220.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9220) | 2026-04-12 | Jungle Jim |
| ["Dungeons of Ymir" Program Analysis](../threads/t/dungeons-of-ymir-program-analysis-9231.md) | [5 💬](https://ts2068.groups.io/g/main/message/9231) | 2026-04-11 | Adam Trionfo |
| [T/S 1000 Turkey Holiday Program](../threads/t/t-s-1000-turkey-holiday-program-8724.md) | [5 💬](https://ts2068.groups.io/g/main/message/8724) | 2025-11-06 | Adam Trionfo |
| [ANN: SE Basic 2.13 and Open81](../threads/t/ann-se-basic-2-13-and-open81-1002754.md) | [5 💬](https://archive.org/details/ts2068messages) | 2010-10-31 | cheveron |
| [An “art” rogram](../threads/t/an-art-rogram-765.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/765) | 2022-02-15 | Adam Trionfo |
| [ugBASIC](../threads/t/ugbasic-7621.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7621) | 2025-01-27 | David Anderson |
| [TS2068 Keyboard](../threads/t/ts2068-keyboard-7306.md) | [5 💬](https://ts2068.groups.io/g/main/message/7306) | 2024-11-15 | larry lorenson |
| [Captain Midnight Decoder](../threads/t/captain-midnight-decoder-2694.md) | [4 💬](https://ts2068.groups.io/g/main/message/2694) | 2023-01-22 | John Mobley |
| [SAVE and LOAD cheat sheets](../threads/t/save-and-load-cheat-sheets-6445.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6445) | 2024-04-06 | RichJ |
| [ANN: SE Basic 2.21](../threads/t/ann-se-basic-2-21-1002776.md) | [4 💬](https://archive.org/details/ts2068messages) | 2010-12-26 | cheveron |
| [Adam's T/S 2068 Blog #2 (July 7, 2022) - Chapter 1: “Colour Plotting”](../threads/t/adam-s-t-s-2068-blog-2-july-7-2022-chapter-1-colour-plotting-1768.md) | [4 💬](https://ts2068.groups.io/g/main/message/1768) | 2022-07-22 | Adam Trionfo |
| [Timex Sinclair 2068 - Using Variables both Text and Numerical - Guidance 90 93 2](../threads/t/timex-sinclair-2068-using-variables-both-text-and-numerical--7889.md) | [4 💬](https://ts2068.groups.io/g/main/message/7889) | 2025-04-03 | Ryan Gray |
| [Archived Programs for "30 Music Programs" Book?](../threads/t/archived-programs-for-30-music-programs-book-718.md) | [4 💬](https://ts2068.groups.io/g/main/message/718) | 2022-02-07 | Adam Trionfo |
| [zx81 graphics](../threads/t/zx81-graphics-3148.md) | [3 💬](https://ts2068.groups.io/g/main/message/3148) | 2023-04-17 | larry lorenson |
| [Skirmish](../threads/t/skirmish-9036.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9036) | 2026-02-17 | David Anderson |
| [Update on my BASIC Interpreter](../threads/t/update-on-my-basic-interpreter-2581.md) | [3 💬](https://ts2068.groups.io/g/main/message/2581) | 2023-01-02 | tbaaron |
| [Graph-All (Ryan's tape archiving)](../threads/t/graph-all-ryan-s-tape-archiving-2462.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2462) | 2022-12-12 | Ryan Gray |
| ["Pyramid" Q*Bert Clone for Sinclair BASIC](../threads/t/pyramid-q-bert-clone-for-sinclair-basic-2393.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2393) | 2022-12-04 | Adam Trionfo |
| [TIMEX BASIC and the Great LISP Fiasco!](../threads/t/timex-basic-and-the-great-lisp-fiasco-2321.md) | [3 💬](https://ts2068.groups.io/g/main/message/2321) | 2022-11-17 | tbaaron |
| [WOOHOO! A first-class GOTO statement!!](../threads/t/woohoo-a-first-class-goto-statement-2303.md) | [3 💬](https://ts2068.groups.io/g/main/message/2303) | 2022-11-10 | tbaaron |
| [Timex Sinclair BASIC Interpreter](../threads/t/timex-sinclair-basic-interpreter-2295.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2295) | 2022-11-06 | tbaaron |
| [How to delete a line of code on the Timex Sinclair 1000](../threads/t/how-to-delete-a-line-of-code-on-the-timex-sinclair-1000-2250.md) | [3 💬](https://ts2068.groups.io/g/main/message/2250) | 2022-10-28 | tbaaron |
| [Great Plain BASIC Games?](../threads/t/great-plain-basic-games-2187.md) | [3 💬](https://ts2068.groups.io/g/main/message/2187) | 2022-10-20 | Adam Trionfo |
| [Timex Computer Holiday Programs](../threads/t/timex-computer-holiday-programs-8624.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8624) | 2025-10-20 | Adam Trionfo |
| [ZX Spectrum ray tracing](../threads/t/zx-spectrum-ray-tracing-5758.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5758) | 2024-01-25 | David Anderson |
| [Bouncing Ball](../threads/t/bouncing-ball-1943.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1943) | 2022-09-05 | Adam Trionfo |
| [The fireplace program](../threads/t/the-fireplace-program-5317.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5317) | 2023-12-24 | David Anderson |
| [BASIC Keyword Spacing?](../threads/t/basic-keyword-spacing-1647.md) | [3 💬](https://ts2068.groups.io/g/main/message/1647) | 2022-06-21 | Adam Trionfo |
| [Exploring the Bresenham Line routine](../threads/t/exploring-the-bresenham-line-routine-8157.md) | [3 💬](https://ts2068.groups.io/g/main/message/8157) | 2025-06-04 | David Anderson |
| [Shaded Globe Program - How Does it Work?](../threads/t/shaded-globe-program-how-does-it-work-930.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/930) | 2022-03-04 | Adam Trionfo |
| [Tweak font](../threads/t/tweak-font-7886.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/7886) | 2025-03-30 | Ryan Gray |
| [Home Console BASIC in Japan](../threads/t/home-console-basic-in-japan-723.md) | [3 💬](https://ts2068.groups.io/g/main/message/723) | 2022-02-08 | David Anderson |
| [T/S 2068 Color Palette Comparison](../threads/t/t-s-2068-color-palette-comparison-617.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/617) | 2022-01-05 | Adam Trionfo |
| [Keyword reference card v2](../threads/t/keyword-reference-card-v2-3504.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3504) | 2023-05-22 | David Anderson |
| [Choose One of Three BASIC Type-In Programs for Adam to Type into BASIC](../threads/t/choose-one-of-three-basic-type-in-programs-for-adam-to-type--2812.md) | [2 💬](https://ts2068.groups.io/g/main/message/2812) | 2023-04-11 | Adam Trionfo |
| [SCREEN$ to DEFB](../threads/t/screen-to-defb-9131.md) | [2 💬](https://ts2068.groups.io/g/main/message/9131) | 2026-03-26 | Gus Lahoski |
| [Procrustean](../threads/t/procrustean-9058.md) | [2 💬](https://ts2068.groups.io/g/main/message/9058) | 2026-03-03 | Ryan Gray |
| [ChatGPT and AI](../threads/t/chatgpt-and-ai-2612.md) | [2 💬](https://ts2068.groups.io/g/main/message/2612) | 2023-01-05 | Mark Scheck |
| [Updates for the 6 programs I posted to this site.](../threads/t/updates-for-the-6-programs-i-posted-to-this-site-6493.md) | [2 💬](https://ts2068.groups.io/g/main/message/6493) | 2024-04-14 | RichJ |
| [My Games](../threads/t/my-games-6449.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6449) | 2024-04-06 | RichJ |
| [System Variables](../threads/t/system-variables-1002807.md) | [2 💬](https://archive.org/details/ts2068messages) | 2011-01-22 | patohd |
| [Derby (horse race)](../threads/t/derby-horse-race-1949.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1949) | 2022-09-05 | David Anderson |
| [ANN: SE Basic RC1 / AY tables](../threads/t/ann-se-basic-rc1-ay-tables-1002521.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-02-21 | cheveron |
| [Timex GUI](../threads/t/timex-gui-5244.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5244) | 2023-12-17 | Ryan Gray |
| [So hey!  I'm new.  Anybody care to talk about programming the little beasty?](../threads/t/so-hey-i-m-new-anybody-care-to-talk-about-programming-the-li-1000015.md) | [2 💬](https://archive.org/details/ts2068messages) | 2002-09-14 | Scott A. Rossell |
| [So hey! I'm new. Anybody care to talk about programming the little  beasty?](../threads/t/so-hey-i-m-new-anybody-care-to-talk-about-programming-the-li-1000016.md) | [2 💬](https://archive.org/details/ts2068messages) | 2002-04-29 | David Solly |
| [TS2068 Version of 10 PRINT CHR$(205.5+RND(1)); : GOTO 10](../threads/t/ts2068-version-of-10-print-chr-205-5-rnd-1-goto-10-1379.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1379) | 2022-05-03 | Adam Trionfo |
| [Cassette Mic port for programming sound on TS1000](../threads/t/cassette-mic-port-for-programming-sound-on-ts1000-7932.md) | [2 💬](https://ts2068.groups.io/g/main/message/7932) | 2025-04-06 | Michael Hart |
| [Can You Recommend Good BASIC Games for the TS2068?](../threads/t/can-you-recommend-good-basic-games-for-the-ts2068-1001656.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-02-14 | Adam Trionfo |
| [New T/S Programms -- Any Ideas](../threads/t/new-t-s-programms-any-ideas-1000025.md) | [2 💬](https://archive.org/details/ts2068messages) | 2002-05-13 | David Solly |
| [there's Gold in them there archives](../threads/t/there-s-gold-in-them-there-archives-7515.md) | [2 💬](https://ts2068.groups.io/g/main/message/7515) | 2025-01-07 | Paul Holmgren |
| [USR command for TS 1510](../threads/t/usr-command-for-ts-1510-1001300.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-06-22 | george.orr1 |
| ZX Destroyer | [1 💬](https://ts2068.groups.io/g/main/message/3326) | 2023-04-26 | larry lorenson |
| Eightyone program | [1 💬](https://ts2068.groups.io/g/main/message/3245) | 2023-04-22 | larry lorenson |
| MiniMorse for the 1K ZX81 BASIC | [1 💬](https://ts2068.groups.io/g/main/message/2765) | 2023-01-30 | David Anderson |
| [Using Timex Sinclair Basic in an emulator](../threads/t/using-timex-sinclair-basic-in-an-emulator-1003329.md) | [1 💬](https://archive.org/details/ts2068messages) | 2012-07-28 | Mark Scheck |
| [80 Column BASIC for TS2068](../threads/t/80-column-basic-for-ts2068-1003328.md) | [1 💬](https://archive.org/details/ts2068messages) | 2012-07-28 | Fred |
| Sinclair Basic and Chat AI | [1 💬](https://ts2068.groups.io/g/main/message/2481) | 2022-12-13 | Mark Scheck |
| Pi Day | [1 💬](https://ts2068.groups.io/g/main/message/6340) | 2024-03-13 | John Mobley |
| [OpenSE BASIC](../threads/t/opense-basic-1002932.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-07-09 | cheveron |
| ZX Spectrum Raytracer | [1 💬](https://ts2068.groups.io/g/main/message/5857) | 2024-02-03 | Charlie Day |
| 10 print on the ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/8531) | 2025-09-21 | Tim H |
| 2068 / 2040 Banner program | [1 💬](https://ts2068.groups.io/g/main/message/1900) | 2022-08-28 | Willie Jones |
| RGB - Solid Display for Programming! | [1 💬](https://ts2068.groups.io/g/main/message/1486) | 2022-05-19 | Adam Trionfo |
| [YS Maga-BASIC Programs](../threads/t/ys-maga-basic-programs-1000024.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-05-13 | David Solly |
| [Moire Patterns Program](../threads/t/moire-patterns-program-1388.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1388) | 2022-05-03 | Adam Trionfo |
| Arrays and regular variables | [1 💬](https://ts2068.groups.io/g/main/message/8107) | 2025-05-24 | Ryan Gray |
| Invent a new way to calculate Pi. | [1 💬](https://ts2068.groups.io/g/main/message/4305) | 2023-09-18 | John Mobley |
| [Help with "Crater 2068 - 2A" was: Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/help-with-crater-2068-2a-was-archived-2068-crater-2b-by-paul-953.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/953) | 2022-03-08 | Adam Trionfo |
| [Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/archived-2068-crater-2b-by-paul-bingman-939.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/939) | 2022-03-04 | Adam Trionfo |
| [Legal for use in states where gambling not banned on Sunday](../threads/t/legal-for-use-in-states-where-gambling-not-banned-on-sunday-763.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/763) | 2022-02-13 | David Anderson |
| [TS2068 target for ugBASIC?](../threads/t/ts2068-target-for-ugbasic-7627.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7627) | 2025-01-27 | exile_in_paradise |
| 32 Basic Programs for the Timex Sinclair Computer Book | [1 💬](https://ts2068.groups.io/g/main/message/3629) | 2023-05-26 | Adam Trionfo |
| [BASIC Program: The Sound of Breaking Glass](../threads/t/basic-program-the-sound-of-breaking-glass-200.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/200) | 2021-07-02 | Adam Trionfo |
| [STARS - My First BASIC Graphics Test Program](../threads/t/stars-my-first-basic-graphics-test-program-177.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/177) | 2021-07-01 | Adam Trionfo |
| [TS Online User Group Meeting Sunday May 18](../threads/t/ts-online-user-group-meeting-sunday-may-18-8030.md) | [6 💬](https://ts2068.groups.io/g/main/message/8030) | 2025-05-17 | Adam Trionfo |
| [Bally/Timex connection](../threads/t/bally-timex-connection-2097.md) | [5 💬](https://ts2068.groups.io/g/main/message/2097) | 2022-10-07 | David Anderson |
| [A program modified by Willie](../threads/t/a-program-modified-by-willie-1163.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1163) | 2022-03-31 | David Anderson |
| [Old Programmes.........](../threads/t/old-programmes-1001927.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-06-28 | Joe Blogs |
| [Homemade TS2068 programs?‏](../threads/t/homemade-ts2068-programs-1001914.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-06-22 | Adam Trionfo |