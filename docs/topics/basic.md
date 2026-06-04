# BASIC programming

*Sinclair/Timex BASIC programming — POKE/PEEK/USR, type-in listings, renumbering, BASIC techniques.*

**177 threads · 1053 messages · 2021-07-01 → 2026-05-24**

BASIC programming on the list is overwhelmingly about **rescuing and re-entering type-in programs** from old newsletters and books, then preserving them in modern formats. Adam Trionfo and David Anderson drove a sustained campaign to type in classic listings (graphics one-liners, video art, sound demos, games) from sources like *Time Designs*, *TS Horizons*, the Boston Computer Society newsletter, and Jeff Mazur's *Intermediate/Advanced Guide*, testing them on real 2068 hardware and emulators (FUSE, ZEsarUX). The community consensus, voiced early by Edward Solly, is simple: grab any book of programs and just start typing, since re-entering and saving in TAP/TZX/P format may be the only way to preserve software rotting on old tapes. Contributors are encouraged to email finished programs to the list so they land in the files section and on David's site. There is no master list of what's already archived (a recurring request), though the T/S magazines on archive.org are the place to hunt for unarchived listings.

The central practical tool is **zmakebas**, a C program that compiles ASCII BASIC text into a TAP file. Tim Swenson's `tsmake` preprocessor wraps it to translate TS2068-specific tokens (SOUND, ON ERR, RESET, STICK, FREE) into Spectrum equivalents. The group worked out zmakebas's quirks together: embedding inverse/PAPER/INK escape codes for reverse-video characters (Obstacle Run), the backslash escaping issue (it's a block-graphics escape, not a literal), and limited sanity-checking. Ryan Gray became the de-facto maintainer, fixing the ON ERR / ON ERR RESET handling and adding the missing DELETE keyword in his fork. For building it on Windows, the advice is to use Cygwin/gcc rather than Visual Studio; an old Borland TurboC DOS build is known to corrupt SOUND statements. Other dev tooling mentioned: PASMO and Boriel/Z88DK for compiling, the KliveIDE environment, and the TimeMachine BASIC compiler (which several couldn't get working).

Recurring technique questions got concrete answers. **Bitwise operations**: Sinclair AND/OR are logical, not bitwise, so Jeff Burrell supplied an INT-based formula (`INT(X/Y) vs 2*INT(X/(2*Y))`) to test individual bits without machine code. **Machine code from BASIC**: the established practice is to store ML as decimal values in DATA statements and POKE them into place, not to stuff them in REM lines (David Anderson; the *30 Music Programs* book and Technical Manual are cited references). **Renumbering**: Jay Carlson posted a self-contained BASIC renumber program. The 2068's FRAMES system variable (a 60Hz frame counter) underlies background clock programs. **TS1000 vs TS2068 BASIC** is largely source-compatible (Tim Swenson), and David Ornstein's "Firstloder" / the commercial Upload 2000 can convert all-BASIC TS1000 programs upward. DEF FN / FN got a thorough beginner-to-advanced writeup from Ryan Gray.

A distinct sub-thread is **putting BASIC programs onto cartridges (AROS/DCK)**, mostly between Jeff Burrell and Jeff Kuhlmann (qwertyfan2000). Key findings: AROS-compliant BASIC can't rely on pre-initialized variable-area values, TAP CODE headers can be non-standard, and the workflow is zmakebas → raw binary → DCK image, debugged as a simulated cartridge in emulator RAM before burning to EEPROM. Burrell wrote DCK-creation utilities (PowerBasic and cross-platform Python); the Timex Technical Manual and Bill Jones' "Extra Memory Programming" article are the reference docs. Notable people throughout: Adam Trionfo and David Anderson (archiving/type-ins), Ryan Gray (tooling, QuickFont font editor, recoveries of his own 1980s programs), Tim Swenson (compilers, tsmake), Jeff Burrell and Jeff Kuhlmann (cartridge conversion), Greg Bennett (Z88DK), and Eduardo Fuentes.

## Key threads

- [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) ([#736 on groups.io](https://ts2068.groups.io/g/main/message/736)) — Origin of the group's core workflow: zmakebas + Tim Swenson's tsmake preprocessor to turn ASCII BASIC into runnable TS2068 TAP files.
- [Renumber Programs](../threads/t/renumber-programs-4663.md) ([#4663 on groups.io](https://ts2068.groups.io/g/main/message/4663)) — Jay Carlson's self-contained BASIC renumbering listing, a tool every programmer eventually wants and there's no built-in for.
- [How to do Binary Comparison (BIT Test) in Timex Basic](../threads/t/how-to-do-binary-comparison-bit-test-in-timex-basic-3958.md) ([#3958 on groups.io](https://ts2068.groups.io/g/main/message/3958)) — Settles that Sinclair AND/OR are logical not bitwise, with Jeff Burrell's INT-based formula for testing individual bits without machine code.
- [Creating a work space for Machine Code in a Basic Line](../threads/t/creating-a-work-space-for-machine-code-in-a-basic-line-3301.md) ([#3301 on groups.io](https://ts2068.groups.io/g/main/message/3301)) — Establishes the standard practice of storing machine code in DATA statements and POKEing it, rather than in REM lines, with reference docs.
- [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) ([#2138 on groups.io](https://ts2068.groups.io/g/main/message/2138)) — Anchors the AROS/DCK cartridge-conversion effort: turning BASIC TAP files into burnable cartridge images and its pitfalls (variable area, headers).
- [Sinclair BASICs: DEF FN, Beginner](../threads/t/sinclair-basics-def-fn-beginner-8093.md) ([#8093 on groups.io](https://ts2068.groups.io/g/main/message/8093)) — Ryan Gray's beginner-to-advanced reference writeup on DEF FN / FN, one of the more polished BASIC tutorials in the archive.
- [Zmakebas fixed ON ERR and added DELETE](../threads/t/zmakebas-fixed-on-err-and-added-delete-8216.md) ([#8216 on groups.io](https://ts2068.groups.io/g/main/message/8216)) — Documents Ryan Gray's maintenance of zmakebas (ON ERR RESET fix, DELETE keyword), the de-facto current tool for the group.
- [Type-In Program Suggestions (Master List?)](../threads/t/type-in-program-suggestions-master-list-185.md) ([#185 on groups.io](https://ts2068.groups.io/g/main/message/185)) — Captures the group's preservation philosophy and the still-open gap: no master list of which type-ins are already archived.

## All threads (177)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3831) | 2023-06-22 | Michael A. Druckenmiller |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-17 | Adam Trionfo |
| ⭐ [Timex/Sinclair 2050 Modem with actual TS2050 Label](../threads/t/timex-sinclair-2050-modem-with-actual-ts2050-label-5054.md) [↳ #5016](https://ts2068.groups.io/g/main/message/5016) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5054) | 2023-12-03 | David Anderson |
| ⭐ ["Machine Code Graphics Loop" by Bernard Bush](../threads/t/machine-code-graphics-loop-by-bernard-bush-1522.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/1522) | 2022-06-01 | Adam Trionfo |
| ⭐ [VCF Southwest](../threads/t/vcf-southwest-9396.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9396) | 2026-05-24 | Don Crawford |
| ⭐ [Help with Packman Cart for T/S 2068?](../threads/t/help-with-packman-cart-for-t-s-2068-629.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/629) | 2022-02-19 | Adam Trionfo |
| ⭐ [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-06 | Scott Baker |
| ⭐ [Zmakebas fixed ON ERR and added DELETE](../threads/t/zmakebas-fixed-on-err-and-added-delete-8216.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8216) | 2025-06-22 | Ryan Gray |
| ⭐ [A problem with the DK'TRONICS keyboard.](../threads/t/a-problem-with-the-dk-tronics-keyboard-8072.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8072) | 2025-05-19 | Christian Mann |
| ⭐ [Not really related to Timex or Sinclair, but this is a documentary about the cre](../threads/t/not-really-related-to-timex-or-sinclair-but-this-is-a-docume-3798.md) | [7 💬](https://ts2068.groups.io/g/main/message/3798) | 2023-06-16 | Adam Trionfo |
| ⭐ [Looks like Retro Games is coming out with a new "The Spectrum" computer later th](../threads/t/looks-like-retro-games-is-coming-out-with-a-new-the-spectrum-6977.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6977) | 2024-08-27 | Carl Miles |
| ⭐ [Clobber Castle, and old type-in](../threads/t/clobber-castle-and-old-type-in-3110.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3110) | 2023-04-14 | Ryan Gray |
| ⭐ [Neat YouTube Video about early computer Emulation including the ZX81 / TS1000 an](../threads/t/neat-youtube-video-about-early-computer-emulation-including--2595.md) | [6 💬](https://ts2068.groups.io/g/main/message/2595) | 2023-01-04 | Carl Miles |
| ⭐ [My ASD is showing again and I am on a DE-HOARDING binge today - but this came to](../threads/t/my-asd-is-showing-again-and-i-am-on-a-de-hoarding-binge-toda-8127.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8127) | 2025-05-29 | Thomas Hynes |
| ⭐ [Recent finds via the Retrocomputing Roundtable Podcast](../threads/t/recent-finds-via-the-retrocomputing-roundtable-podcast-8106.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8106) | 2025-05-26 | Adam Trionfo |
| ⭐ [TS1000 Composite mod](../threads/t/ts1000-composite-mod-279.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/279) | 2021-08-04 | Jonathan Toy |
| ⭐ [A cryptic email](../threads/t/a-cryptic-email-9188.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9188) | 2026-04-10 | David Anderson |
| ⭐ [Flashing the ESP for ZX Wespi](../threads/t/flashing-the-esp-for-zx-wespi-2813.md) | [5 💬](https://ts2068.groups.io/g/main/message/2813) | 2023-02-09 | larry lorenson |
| ⭐ [Played Pitfall II on Sinclair Spectrum Today](../threads/t/played-pitfall-ii-on-sinclair-spectrum-today-2648.md) | [5 💬](https://ts2068.groups.io/g/main/message/2648) | 2023-01-27 | Adam Trionfo |
| ⭐ [ts1000/zx81 mic output](../threads/t/ts1000-zx81-mic-output-8981.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8981) | 2026-01-18 | larry lorenson |
| ⭐ [Bally/Timex connection](../threads/t/bally-timex-connection-2097.md) | [5 💬](https://ts2068.groups.io/g/main/message/2097) | 2022-10-07 | David Anderson |
| ⭐ [Kids making Spectrum games](../threads/t/kids-making-spectrum-games-5050.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5050) | 2023-12-03 | Ryan Gray |
| ⭐ [An “art” rogram](../threads/t/an-art-rogram-765.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/765) | 2022-02-16 | Adam Trionfo |
| ⭐ [TS2068 board - faulty unit needed](../threads/t/ts2068-board-faulty-unit-needed-3924.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3924) | 2023-07-30 | Claudius |
| ⭐ [A new program …](../threads/t/a-new-program-3409.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3409) | 2023-05-08 | David Anderson |
| ⭐ [To David Anderson and Carl Miles.](../threads/t/to-david-anderson-and-carl-miles-6989.md) | [4 💬](https://ts2068.groups.io/g/main/message/6989) | 2024-09-07 | RichJ |
| ⭐ [2068 IC kits from China?](../threads/t/2068-ic-kits-from-china-6895.md) | [4 💬](https://ts2068.groups.io/g/main/message/6895) | 2024-08-06 | Patrick Leclerc |
| ⭐ [Help with ZX81 Keyboard Stickers on USB Keyboard](../threads/t/help-with-zx81-keyboard-stickers-on-usb-keyboard-2758.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2758) | 2023-01-29 | Ryan Gray |
| ⭐ [TS1000 "gray" block graphic characters for the TS2068](../threads/t/ts1000-gray-block-graphic-characters-for-the-ts2068-2712.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2712) | 2023-01-27 | David Anderson |
| ⭐ [Romantic Robot Videoface](../threads/t/romantic-robot-videoface-2014.md) | [4 💬](https://ts2068.groups.io/g/main/message/2014) | 2022-09-22 | David Anderson |
| ⭐ [Living room gaming](../threads/t/living-room-gaming-5407.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5407) | 2024-01-02 | Adam Trionfo |
| ⭐ [Recording of Sunday, May 26 meeting online](../threads/t/recording-of-sunday-may-26-meeting-online-1718.md) | [4 💬](https://ts2068.groups.io/g/main/message/1718) | 2022-07-05 | Adam Trionfo |
| ⭐ [Jupiter Ace emulation cartridge for real T/S 2068](../threads/t/jupiter-ace-emulation-cartridge-for-real-t-s-2068-8236.md) | [4 💬](https://ts2068.groups.io/g/main/message/8236) | 2025-06-23 | qwertyfan2000 |
| ⭐ [ZebraTalk](../threads/t/zebratalk-4575.md) | [4 💬](https://ts2068.groups.io/g/main/message/4575) | 2023-10-26 | Mark Scheck |
| ⭐ [ts1000 rem line Machine Code in ts2068?](../threads/t/ts1000-rem-line-machine-code-in-ts2068-211.md) | [4 💬](https://ts2068.groups.io/g/main/message/211) | 2021-07-04 | Luis Alberto D'Ardis |
| ⭐ [BYTE-BACK MODEM @ EBAY](../threads/t/byte-back-modem-ebay-7080.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7080) | 2024-09-28 | Luis D'Ardis. |
| ⭐ [TS Online User Group Meeting Sunday September 15](../threads/t/ts-online-user-group-meeting-sunday-september-15-7032.md) | [3 💬](https://ts2068.groups.io/g/main/message/7032) | 2024-09-17 | David Anderson |
| ⭐ [Reminder: Timex/Sinclair Online User Group Meeting Mar 6, Special guest George G](../threads/t/reminder-timex-sinclair-online-user-group-meeting-mar-6-spec-2945.md) | [3 💬](https://ts2068.groups.io/g/main/message/2945) | 2023-03-05 | David Anderson |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [T/S 2068 Software for Newbie?](../threads/t/t-s-2068-software-for-newbie-2399.md) | [3 💬](https://ts2068.groups.io/g/main/message/2399) | 2022-12-28 | Adam Trionfo |
| ⭐ [for Carl Miles](../threads/t/for-carl-miles-8411.md) | [3 💬](https://ts2068.groups.io/g/main/message/8411) | 2025-08-27 | RichJ |
| ⭐ [MiPS](../threads/t/mips-4059.md) | [3 💬](https://ts2068.groups.io/g/main/message/4059) | 2023-07-27 | Mark Scheck |
| ⭐ [Timex design patents](../threads/t/timex-design-patents-224.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/224) | 2021-07-07 | David Anderson |
| ⭐ [Timex 1500 for Sale in Portugal?](../threads/t/timex-1500-for-sale-in-portugal-3501.md) | [3 💬](https://ts2068.groups.io/g/main/message/3501) | 2023-05-22 | Adam Trionfo |
| ⭐ [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| ⭐ [Spectrum board testing](../threads/t/spectrum-board-testing-9159.md) | [2 💬](https://ts2068.groups.io/g/main/message/9159) | 2026-04-02 | Gus Lahoski |
| ⭐ [Reminder: Next Timex/Sinclair Online User Group Meeting is Feb 6](../threads/t/reminder-next-timex-sinclair-online-user-group-meeting-is-fe-2761.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2761) | 2023-02-07 | David Anderson |
| ⭐ [SCREEN$ to DEFB](../threads/t/screen-to-defb-9131.md) | [2 💬](https://ts2068.groups.io/g/main/message/9131) | 2026-03-26 | Gus Lahoski |
| ⭐ [Simple Telephone System for the CoCoFEST!](../threads/t/simple-telephone-system-for-the-cocofest-6516.md) | [2 💬](https://ts2068.groups.io/g/main/message/6516) | 2024-05-01 | John Mobley |
| ⭐ [How are things coming with the ability to store data files on the TSPico?](../threads/t/how-are-things-coming-with-the-ability-to-store-data-files-o-9047.md) | [2 💬](https://ts2068.groups.io/g/main/message/9047) | 2026-02-28 | David Ellis |
| ⭐ [Hey Hey 16K](../threads/t/hey-hey-16k-2600.md) | [2 💬](https://ts2068.groups.io/g/main/message/2600) | 2023-01-04 | Ryan Gray |
| ⭐ [ABQ User Group Meeting - Sat. Jan. 20, 2024](../threads/t/abq-user-group-meeting-sat-jan-20-2024-5724.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5724) | 2024-01-30 | Adam Trionfo |
| ⭐ [Yet another Timex Sinclair newsletters](../threads/t/yet-another-timex-sinclair-newsletters-1575.md) | [2 💬](https://ts2068.groups.io/g/main/message/1575) | 2022-06-10 | François Lanciault |
| ⭐ [Digital storage options for the TS-2068](../threads/t/digital-storage-options-for-the-ts-2068-1543.md) | [2 💬](https://ts2068.groups.io/g/main/message/1543) | 2022-06-05 | qwertyfan2000 |
| ⭐ [Ts pico first impression](../threads/t/ts-pico-first-impression-5044.md) | [2 💬](https://ts2068.groups.io/g/main/message/5044) | 2023-12-05 | qwertyfan2000 |
| ⭐ [TS1500 features](../threads/t/ts1500-features-4869.md) | [2 💬](https://ts2068.groups.io/g/main/message/4869) | 2023-11-18 | Ryan Gray |
| ⭐ [Spectrum BASIC "emulators"](../threads/t/spectrum-basic-emulators-4562.md) | [2 💬](https://ts2068.groups.io/g/main/message/4562) | 2023-10-25 | Ryan Gray |
| ⭐ [Cassette Mic port for programming sound on TS1000](../threads/t/cassette-mic-port-for-programming-sound-on-ts1000-7932.md) | [2 💬](https://ts2068.groups.io/g/main/message/7932) | 2025-04-06 | Michael Hart |
| ⭐ [Best TS1000/ZX81 Emulator for MACOS and Windows](../threads/t/best-ts1000-zx81-emulator-for-macos-and-windows-924.md) | [2 💬](https://ts2068.groups.io/g/main/message/924) | 2022-03-04 | Jimmy Ipock |
| ⭐ [PAL Software on my T/S 2068](../threads/t/pal-software-on-my-t-s-2068-676.md) | [2 💬](https://ts2068.groups.io/g/main/message/676) | 2022-01-23 | Adam Trionfo |
| ⭐ [2050 modem to rs232 zebra kit](../threads/t/2050-modem-to-rs232-zebra-kit-673.md) | [2 💬](https://ts2068.groups.io/g/main/message/673) | 2022-01-19 | Willie Jones |
| ⭐ [A parts inventory program by Rich Jelen](../threads/t/a-parts-inventory-program-by-rich-jelen-7587.md) | [2 💬](https://ts2068.groups.io/g/main/message/7587) | 2025-01-25 | David Anderson |
| ⭐ [TS1000 Keyboard Overlay Scan](../threads/t/ts1000-keyboard-overlay-scan-3550.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3550) | 2023-05-16 | Adam Trionfo |
| ⭐ Reminder: Timex/Sinclair Online User Group Monday Meeting Dec 5 | [1 💬](https://ts2068.groups.io/g/main/message/2398) | 2022-12-04 | David Anderson |
| ⭐ Event: Timex Sinclair User Group Meeting (First Monday) - Monday, January 5, 202 [↳ #8865](https://ts2068.groups.io/g/main/message/8865) | [1 💬](https://ts2068.groups.io/g/main/message/8868) | 2025-12-30 | Group Notification |
| ⭐ Fostering the subgroup Fore Sail stuff :-) | [1 💬](https://ts2068.groups.io/g/main/message/8317) | 2025-07-15 | Paul Holmgren |
| ⭐ Screen Address Calculator | [1 💬](https://ts2068.groups.io/g/main/message/8228) | 2025-06-22 | andydansby |
| ⭐ [Moire Patterns Program](../threads/t/moire-patterns-program-1388.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1388) | 2022-05-04 | Adam Trionfo |
| ⭐ Arrays and regular variables | [1 💬](https://ts2068.groups.io/g/main/message/8107) | 2025-05-24 | Ryan Gray |
| ⭐ Floppy Days Podcast with Forrest Mims III | [1 💬](https://ts2068.groups.io/g/main/message/4448) | 2023-10-15 | John Mobley |
| ⭐ "Paperboy," or Tim Delivers Again! | [1 💬](https://ts2068.groups.io/g/main/message/951) | 2022-03-08 | Adam Trionfo |
| ⭐ [ZX Spectrum machine language book available as download](../threads/t/zx-spectrum-machine-language-book-available-as-download-7832.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7832) | 2025-03-14 | David Anderson |
| ⭐ VCF attendee list | [1 💬](https://ts2068.groups.io/g/main/message/7822) | 2025-03-10 | David Anderson |
| ⭐ [TS1510 new system and info on the ZX81NU build PCB I sent to you.](../threads/t/ts1510-new-system-and-info-on-the-zx81nu-build-pcb-i-sent-to-7497.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7497) | 2025-01-04 | RichJ |
| ⭐ [BASIC Program: The Sound of Breaking Glass](../threads/t/basic-program-the-sound-of-breaking-glass-200.md) [↳ #151](https://ts2068.groups.io/g/main/message/151) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/200) | 2021-07-02 | Adam Trionfo |
| ⭐ [Premiering Monday: Timex Connection](../threads/t/premiering-monday-timex-connection-3336.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3336) | 2023-04-28 | David Anderson |
| ⭐ Sucessful replacement of AY-3-8912 with AY-3-8912A | [1 💬](https://ts2068.groups.io/g/main/message/3325) | 2023-04-26 | Ricardo Calcagno |
| [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| [Spectrum and Times Christmas Demos](../threads/t/spectrum-and-times-christmas-demos-5237.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/5237) | 2023-12-25 | Adam Trionfo |
| [Renumber Programs](../threads/t/renumber-programs-4663.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| [First steps in getting Microdrives running on a TS2068...](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8607) | 2025-11-09 | Carl Miles |
| [I need assistance](../threads/t/i-need-assistance-3080.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/3080) | 2023-04-12 | David Anderson |
| [TS2068 Sound Issue](../threads/t/ts2068-sound-issue-5733.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5733) | 2024-01-26 | Carl Miles |
| [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-15 | Adam Trionfo |
| [TSAnim: Full motion video on the T/S 2068 (all 4 frames of it)](../threads/t/tsanim-full-motion-video-on-the-t-s-2068-all-4-frames-of-it-7483.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/7483) | 2025-01-08 | Jon |
| [QL](../threads/t/ql-3357.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/3357) | 2023-05-27 | Mark Scheck |
| [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| [Sinclair BASICs: DEF FN, Beginner](../threads/t/sinclair-basics-def-fn-beginner-8093.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/8093) | 2025-05-24 | Luis D'Ardis. |
| [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) [↳ #6797](https://ts2068.groups.io/g/main/message/6797) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| [Timex Sinclair 2040 Prinert](../threads/t/timex-sinclair-2040-prinert-3236.md) | [12 💬](https://ts2068.groups.io/g/main/message/3236) | 2023-04-22 | John Mobley |
| [Forth Programming Language](../threads/t/forth-programming-language-2482.md) | [12 💬](https://ts2068.groups.io/g/main/message/2482) | 2022-12-14 | David Anderson |
| [Investigating the Spectrum's RS232 Interface (ZX Interface 1), for a potential 2](../threads/t/investigating-the-spectrum-s-rs232-interface-zx-interface-1--6293.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6293) | 2024-03-14 | Jon |
| [zmakebas and BASIC Backslash?](../threads/t/zmakebas-and-basic-backslash-752.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/752) | 2022-02-14 | David Anderson |
| [Help with T/S 2068 Repair](../threads/t/help-with-t-s-2068-repair-6608.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6608) | 2024-05-30 | patrick.jl.leclerc |
| [TS 2068 Extended Video Display Option: I will only ask ONCE but I think I know t](../threads/t/ts-2068-extended-video-display-option-i-will-only-ask-once-b-8918.md) | [11 💬](https://ts2068.groups.io/g/main/message/8918) | 2026-01-08 | Thomas Hynes |
| [ZX81 / TS1000 Bus extender](../threads/t/zx81-ts1000-bus-extender-1857.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/1857) | 2022-08-29 | Willie Jones |
| [Past VCF Timex/Sinclair Presentations](../threads/t/past-vcf-timex-sinclair-presentations-8172.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/8172) | 2025-06-04 | Adam Trionfo |
| [Timex Sinclair Zoom mtg Tues, 8pm EST](../threads/t/timex-sinclair-zoom-mtg-tues-8pm-est-155.md) | [10 💬](https://ts2068.groups.io/g/main/message/155) | 2021-07-01 | Adam Trionfo |
| [A Difficult Way to Load a BASIC Program](../threads/t/a-difficult-way-to-load-a-basic-program-9106.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9106) | 2026-03-26 | Adam Trionfo |
| [Power Circuitry Replacement](../threads/t/power-circuitry-replacement-5314.md) | [9 💬](https://ts2068.groups.io/g/main/message/5314) | 2023-12-26 | David Anderson |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [E-Z Key 60 on ebay](../threads/t/e-z-key-60-on-ebay-7912.md) | [8 💬](https://ts2068.groups.io/g/main/message/7912) | 2025-04-06 | andy |
| [Online User Group Meeting Feb 7 9pm EST](../threads/t/online-user-group-meeting-feb-7-9pm-est-705.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/705) | 2022-02-08 | David Anderson |
| [The Box Trilogy by C. Vernon Tidwell ; was: Sprites 2068 - Sprite Development an](../threads/t/the-box-trilogy-by-c-vernon-tidwell-was-sprites-2068-sprite--1511.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1511) | 2022-05-24 | Adam Trionfo |
| [Spectrum Cart Conversions to T/S 2068?](../threads/t/spectrum-cart-conversions-to-t-s-2068-622.md) | [7 💬](https://ts2068.groups.io/g/main/message/622) | 2022-01-06 | Kevin Steinhaus |
| [Timex/Sinclair 2068 Quick Facts Sheet](../threads/t/timex-sinclair-2068-quick-facts-sheet-9243.md) | [6 💬](https://ts2068.groups.io/g/main/message/9243) | 2026-04-12 | Joao Encarnado |
| [RGB / HDMI for 1000 / 1500](../threads/t/rgb-hdmi-for-1000-1500-1944.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1944) | 2022-09-05 | Carl Miles |
| [genius 1980s inventions that failed massively](../threads/t/genius-1980s-inventions-that-failed-massively-5203.md) | [6 💬](https://ts2068.groups.io/g/main/message/5203) | 2023-12-16 | larry lorenson |
| [TS2068 Internal Power Supply Replacement / Repair](../threads/t/ts2068-internal-power-supply-replacement-repair-295.md) | [6 💬](https://ts2068.groups.io/g/main/message/295) | 2021-09-02 | Carl Miles |
| [TS1500](../threads/t/ts1500-165.md) | [6 💬](https://ts2068.groups.io/g/main/message/165) | 2021-07-01 | toyer1 |
| [Sinclair BASIC goto](../threads/t/sinclair-basic-goto-3118.md) | [5 💬](https://ts2068.groups.io/g/main/message/3118) | 2023-04-14 | Adam Trionfo |
| [Help generate questions for Scott McCourt](../threads/t/help-generate-questions-for-scott-mccourt-2618.md) | [5 💬](https://ts2068.groups.io/g/main/message/2618) | 2023-01-06 | David Anderson |
| [Book Nook Segment on Atari Show](../threads/t/book-nook-segment-on-atari-show-2587.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2587) | 2023-01-02 | Adam Trionfo |
| [Yet another attempt at getting decent video](../threads/t/yet-another-attempt-at-getting-decent-video-2033.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2033) | 2022-11-07 | David Anderson |
| [Lattice of Coincidence](../threads/t/lattice-of-coincidence-5847.md) | [5 💬](https://ts2068.groups.io/g/main/message/5847) | 2024-02-05 | David Anderson |
| [Darker printing on the 2040](../threads/t/darker-printing-on-the-2040-1958.md) | [5 💬](https://ts2068.groups.io/g/main/message/1958) | 2022-09-07 | David Anderson |
| [Tom Woods and the Astrocade?](../threads/t/tom-woods-and-the-astrocade-1594.md) | [5 💬](https://ts2068.groups.io/g/main/message/1594) | 2022-06-14 | Adam Trionfo |
| [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) | [5 💬](https://ts2068.groups.io/g/main/message/4345) | 2023-09-23 | Floppy Days Podcast - Ra |
| [More 2068 programs](../threads/t/more-2068-programs-896.md) | [5 💬](https://ts2068.groups.io/g/main/message/896) | 2022-03-04 | David Anderson |
| [West Los Angeles ZX Computer Users Group Memo, Jan. 18, 1984](../threads/t/west-los-angeles-zx-computer-users-group-memo-jan-18-1984-201.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/201) | 2021-07-02 | Adam Trionfo |
| [Computer Club Meeting in Palatine Illinois on May 6th. 2023 from 11:30 am to 4:3](../threads/t/computer-club-meeting-in-palatine-illinois-on-may-6th-2023-f-3334.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3334) | 2023-05-09 | John Mobley |
| [tzxduino](../threads/t/tzxduino-3126.md) | [4 💬](https://ts2068.groups.io/g/main/message/3126) | 2023-04-15 | larry lorenson |
| [Help come up with questions for Danny Ross](../threads/t/help-come-up-with-questions-for-danny-ross-2625.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2625) | 2023-01-08 | David Anderson |
| [SAVE and LOAD cheat sheets](../threads/t/save-and-load-cheat-sheets-6445.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6445) | 2024-04-06 | RichJ |
| [My TS1000 3D Printed Case](../threads/t/my-ts1000-3d-printed-case-1856.md) | [4 💬](https://ts2068.groups.io/g/main/message/1856) | 2022-09-11 | Kevin Dorff |
| [Zilog Acquired by Littelfuse](../threads/t/zilog-acquired-by-littelfuse-1659.md) | [4 💬](https://ts2068.groups.io/g/main/message/1659) | 2022-06-22 | Adam Trionfo |
| [Missing Pages from T/S 2068 Personal Color Tech. Ref. Manual](../threads/t/missing-pages-from-t-s-2068-personal-color-tech-ref-manual-1457.md) | [4 💬](https://ts2068.groups.io/g/main/message/1457) | 2022-05-22 | Adam Trionfo |
| [Recursive DEF FN](../threads/t/recursive-def-fn-7917.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7917) | 2025-04-05 | Ryan Gray |
| [2068 expansion interface mock up](../threads/t/2068-expansion-interface-mock-up-949.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/949) | 2022-03-09 | Willie Jones |
| [Reminder: Timex/Sinclair Online User Group Meeting: Sunday, Dec 18](../threads/t/reminder-timex-sinclair-online-user-group-meeting-sunday-dec-2508.md) | [3 💬](https://ts2068.groups.io/g/main/message/2508) | 2022-12-15 | David Anderson |
| [Big tape collection on eBay](../threads/t/big-tape-collection-on-ebay-2430.md) | [3 💬](https://ts2068.groups.io/g/main/message/2430) | 2022-12-08 | David Anderson |
| [Keyboard connectors for ZX81/TS1000](../threads/t/keyboard-connectors-for-zx81-ts1000-8626.md) | [3 💬](https://ts2068.groups.io/g/main/message/8626) | 2025-10-21 | T2 |
| [Ryan Thermal paper](../threads/t/ryan-thermal-paper-8530.md) | [3 💬](https://ts2068.groups.io/g/main/message/8530) | 2025-09-22 | SuperMikeNJ |
| [Quick question on a ZX-80](../threads/t/quick-question-on-a-zx-80-8346.md) | [3 💬](https://ts2068.groups.io/g/main/message/8346) | 2025-07-24 | Tim H |
| [BasinC Developing Environment for Spectrum](../threads/t/basinc-developing-environment-for-spectrum-1382.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1382) | 2022-05-04 | Adam Trionfo |
| [Cartridge Board with Zif Socket](../threads/t/cartridge-board-with-zif-socket-769.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/769) | 2022-02-16 | Willie Jones |
| [National Education Corp Tech Literacy Series](../threads/t/national-education-corp-tech-literacy-series-730.md) | [3 💬](https://ts2068.groups.io/g/main/message/730) | 2022-02-09 | David Anderson |
| [TAPir program](../threads/t/tapir-program-7309.md) | [3 💬](https://ts2068.groups.io/g/main/message/7309) | 2024-11-15 | Ricardo Calcagno |
| [Zebra joystick](../threads/t/zebra-joystick-3297.md) | [3 💬](https://ts2068.groups.io/g/main/message/3297) | 2023-04-26 | larry lorenson |
| [Choose One of Three BASIC Type-In Programs for Adam to Type into BASIC](../threads/t/choose-one-of-three-basic-type-in-programs-for-adam-to-type--2812.md) | [2 💬](https://ts2068.groups.io/g/main/message/2812) | 2023-04-11 | Adam Trionfo |
| [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| [ZX Spectrum Tilde and vertical bar characters for the TS2068](../threads/t/zx-spectrum-tilde-and-vertical-bar-characters-for-the-ts2068-2713.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2713) | 2023-01-26 | Ryan Gray |
| ["AI," the T/S 2068 and the TSPico](../threads/t/ai-the-t-s-2068-and-the-tspico-9060.md) | [2 💬](https://ts2068.groups.io/g/main/message/9060) | 2026-03-04 | Adam Trionfo |
| [8bitnews email](../threads/t/8bitnews-email-2128.md) | [2 💬](https://ts2068.groups.io/g/main/message/2128) | 2022-10-18 | David Anderson |
| [Building a Raspberry Pi Pico Powered ZX Spectrum - YouTube Video](../threads/t/building-a-raspberry-pi-pico-powered-zx-spectrum-youtube-vid-5831.md) [↳ #215](https://ts2068.groups.io/g/main/message/215) | [2 💬](https://ts2068.groups.io/g/main/message/5831) | 2024-02-02 | Carl Miles |
| [Retro computing personal collection legacy](../threads/t/retro-computing-personal-collection-legacy-4300.md) | [2 💬](https://ts2068.groups.io/g/main/message/4300) | 2023-09-18 | qwertyfan2000 |
| [TS 1000 related video playlist on YouTube](../threads/t/ts-1000-related-video-playlist-on-youtube-3295.md) | [2 💬](https://ts2068.groups.io/g/main/message/3295) | 2023-05-22 | David Anderson |
| Calliope Software/Dan Tandberg Copyrighted Material | [1 💬](https://ts2068.groups.io/g/main/message/3161) | 2023-04-18 | Adam Trionfo |
| Grimm’s airy Trails with TS 1500 | [1 💬](https://ts2068.groups.io/g/main/message/2766) | 2023-01-30 | David Anderson |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, March 2, 2026  | [1 💬](https://ts2068.groups.io/g/main/message/9039) | 2026-02-24 | Group Notification |
| TS 2068 Personal Color Computer Video Interface | [1 💬](https://ts2068.groups.io/g/main/message/6501) | 2024-04-17 | Jay Carlson |
| [All my games--please see explanation email from other day](../threads/t/all-my-games-please-see-explanation-email-from-other-day-6455.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6455) | 2024-04-06 | RichJ |
| Sinclair Basic and Chat AI | [1 💬](https://ts2068.groups.io/g/main/message/2481) | 2022-12-13 | Mark Scheck |
| Text adventure and virtual escape rooms | [1 💬](https://ts2068.groups.io/g/main/message/2339) | 2022-11-18 | John Mobley |
| Timex/Sinclair Online User Group Meeting: Sunday, Nov 20 | [1 💬](https://ts2068.groups.io/g/main/message/2320) | 2022-11-16 | David Anderson |
| One Year of Timex Zoom Meetings! | [1 💬](https://ts2068.groups.io/g/main/message/2254) | 2022-10-28 | Adam Trionfo |
| old tech | [1 💬](https://ts2068.groups.io/g/main/message/6138) | 2024-02-22 | Paul Holmgren |
| The Adventures of Indiana Jones in Wenceslas Square | [1 💬](https://ts2068.groups.io/g/main/message/1816) | 2022-07-26 | David Anderson |
| TIMEX SINCLAIR 2020 PSU AV Adapter BOXED | [1 💬](https://ts2068.groups.io/g/main/message/5258) | 2023-12-19 | Luis Alberto D'Ardis |
| Bresenham in z80, pass 3 | [1 💬](https://ts2068.groups.io/g/main/message/8297) | 2025-07-08 | andydansby |
| 15 volt PS for TS2068 | [1 💬](https://ts2068.groups.io/g/main/message/1389) | 2022-05-04 | David Anderson |
| Next group Zoom meeting: Sunday, Nov 19 | [1 💬](https://ts2068.groups.io/g/main/message/4812) | 2023-11-13 | David Anderson |
| The right Time for Looking into the Timex 1000 Game Changer Interface to the Ata | [1 💬](https://ts2068.groups.io/g/main/message/4464) | 2023-10-18 | kevin.personal |
| Reminder: TS User Group Zoom mtg 9pm EST tonight! | [1 💬](https://ts2068.groups.io/g/main/message/946) | 2022-03-07 | David Anderson |
| [Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/archived-2068-crater-2b-by-paul-bingman-939.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/939) | 2022-03-05 | Adam Trionfo |
| [K2 Kradle on ebay](../threads/t/k2-kradle-on-ebay-7890.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7890) | 2025-03-30 | David Anderson |
| Vintage Computer Festival Midwest (VCFMW) | [1 💬](https://ts2068.groups.io/g/main/message/4221) | 2023-08-29 | John Mobley |
| Reminder: Timex/Sinclair Online User Group Meeting Monday Sept 4 [↳ #4161](https://ts2068.groups.io/g/main/message/4161) | [1 💬](https://ts2068.groups.io/g/main/message/4219) | 2023-08-27 | David Anderson |
| Meeting link | [1 💬](https://ts2068.groups.io/g/main/message/7774) | 2025-02-16 | David Anderson |
| Timex goodies arrived. | [1 💬](https://ts2068.groups.io/g/main/message/7628) | 2025-01-27 | Christian Mann |
| [TS2068 target for ugBASIC?](../threads/t/ts2068-target-for-ugbasic-7627.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7627) | 2025-01-27 | exile_in_paradise |
| [I am sure that the Cleaning Fluids have really effected me today - But I nailed ](../threads/t/i-am-sure-that-the-cleaning-fluids-have-really-effected-me-t-8052.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8052) | 2025-05-17 | Thomas Hynes |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| Timex Sinclair 2068 + Command Cart for Sale | [1 💬](https://ts2068.groups.io/g/main/message/1169) | 2022-04-02 | Jimmy Ipock |