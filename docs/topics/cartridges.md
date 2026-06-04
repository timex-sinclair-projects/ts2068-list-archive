# Cartridges, EPROM & dumping

*Command cartridges, EPROM/EEPROM dumping and programming, LROS/AROS and dock bank-switching.*

**130 threads · 1052 messages · 2020-12-30 → 2026-06-03**

The group's center of gravity on cartridges is the **dock bank-switching format** of the TS2068 and the practical mechanics of getting software onto real or emulated carts. The recurring technical question — "why do some `.dck` files work on a homemade cartridge and others don't?" — got a clear, repeated answer: it comes down to the **AROS vs LROS header bytes** at the start of the image. David Anderson explained the distinction well (an **LROS** cartridge "takes over" the machine, is machine code, maps low at $0, bypasses the OS — OS-64 and Q*Bert are examples; an **AROS** cartridge leverages the built-in OS, can be BASIC or machine code, and maps to $8000). The well-worn how-to for emulation is to add or strip the **9-byte `.dck` header**: FUSE/ZEsarUX want the header, while an EPROM burn wants it removed with a hex editor (HxD or Hex Fiend). Johnny Red's (Joao Encarnado's) tscart page and the k1.spdns.de cartridge archive are the standard references the group points newcomers to.

A second strong thread is **toolchain-building for BASIC-to-cartridge conversion**. Jeff Burrell wrote and iterated a DCK-creation utility (a PowerBASIC version then a cross-platform Python port, e.g. tapToCart), with Ryan Gray contributing bug fixes and adapting his own QuickFont program to detect when it runs as a cartridge — since AROS BASIC can't rely on pre-initialized variables, and PEEKs see RAM rather than the ROM image. The crew worked through the gritty edge cases: non-standard TAP CODE headers, machine code poked into a line-1 REM, and reserving room below high-memory fonts. Adam Trionfo ran a parallel "Cartridge Explorations" effort, disassembling released and prototype carts (Q*Bert, the 32K LROS prototype "Protector") byte-by-byte to learn both the format and the hardware. Kevin Steinhaus and others also mined an Argentine retrocomputacion.com forum for Spectrum-to-2068 cartridge conversions (Frogger, Zaxxon, Pacman-style games) that use the 2068 joystick ports.

On the **TS1000/TS1500 side**, what began as an eBay listing for a rare TS1510 Command Cartridge Player turned into **Carl Miles's TS1510 clone project** — the single most productive hardware effort in this topic. Carl built work-alike interface and cartridge PCBs (later a redesigned, easier-to-assemble version with beveled connectors and a 512K cartridge), Ryan Gray supplied a `p2ts1510` ROM-building utility, and Carl has since sold and donated batches at VCF and shipped them internationally. Users like John Lech and Kevin Steinhaus confirmed they work flawlessly on real TS1500/ZX81 hardware, and Don Crawford's hi-res ZX81 Robotron became a candidate to "ROMafy" onto a clone cart. The group also surfaced genuine Timex history here: Carl's **TS2068 Diagnostic Cartridge** (built with Art Colgate / S-TECH to test machines Timex offloaded), the in-store EPROM Store Demonstrator board, Dan Tandberg's MiniPeeker, and the AERCO Universal Cartridge / dock-extension boards that Mike Druckenmiller Sr. set about reverse-engineering and scanning.

**Open problems and forward-looking ideas:** there is still no good 3D-printed cartridge shell for the TS2068 — the awkward non-cuboid cavity makes it hard, though David ordered Joao's STL files to try fitting a redesigned PCB. The **TS-Pico** increasingly absorbs the cartridge use-case: Ricardo Calcagno detailed how it remaps DOCK/EX-ROM banks on each /MREQ and is adding "virtual DCK" mounting from SD card, plus swappable HOME/EX ROM images, which several see as the natural modern replacement for physical carts. A consensus wish emerged for a "next-gen" 2068 cartridge (wireless/Bluetooth image loading, original tiny form factor), but Jeff Burrell cautioned there simply isn't enough board real-estate in the thin cartridge bay for CPLD-plus-memory designs.

## Key threads

- [TS2068 working / not working Cartridge dck files](https://ts2068.groups.io/g/main/message/944) ([#944 on groups.io](https://ts2068.groups.io/g/main/message/944)) — The clearest explanation in the archive of why DIY .dck cartridges fail — David Anderson's AROS vs LROS header breakdown.
- [TS1510 on ebay (becomes Carl Miles's TS1510 clone)](https://ts2068.groups.io/g/main/message/5950) ([#5950 on groups.io](https://ts2068.groups.io/g/main/message/5950)) — eBay listing that drifted into Carl Miles building a working TS1510 cartridge-player clone for the TS1000/1500.
- [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges](https://ts2068.groups.io/g/main/message/7631) ([#7631 on groups.io](https://ts2068.groups.io/g/main/message/7631)) — The redesigned, easy-to-assemble TS1510 clone carts and 512K cartridge reaching real users — the project's payoff.
- [BASIC to cartridge](../threads/t/basic-to-cartidge-2138.md) ([#2138 on groups.io](https://ts2068.groups.io/g/main/message/2138)) — Jeff Burrell's BASIC-to-DCK conversion utility and the group's deep dive into AROS BASIC quirks and machine-code helpers.
- [T/S 2068 Cartridge Explorations](https://ts2068.groups.io/g/main/message/2101) ([#2101 on groups.io](https://ts2068.groups.io/g/main/message/2101)) — Adam Trionfo decoding real cartridge headers byte-by-byte (e.g. the 32K LROS 'Protector' prototype) to map the format.
- [Convert Dock File to BIN File? (Androids EPROM cart)](https://ts2068.groups.io/g/main/message/598) ([#598 on groups.io](https://ts2068.groups.io/g/main/message/598)) — The practical 9-byte-header strip needed to burn a .dck image to a 2764 EPROM for a real command cartridge.
- [Question about TS-Pico](https://ts2068.groups.io/g/main/message/5023) ([#5023 on groups.io](https://ts2068.groups.io/g/main/message/5023)) — Ricardo Calcagno explains how the TS-Pico remaps DOCK/EX-ROM banks, positioning it as the modern cartridge replacement.
- [cartridge cases for the TS2068](https://ts2068.groups.io/g/main/message/4160) ([#4160 on groups.io](https://ts2068.groups.io/g/main/message/4160)) — The unsolved problem of a 3D-printed TS2068 cartridge shell and the effort to fit a redesigned PCB to printed cases.

## All threads (130)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-23 | Adam Trionfo |
| ⭐ [ABQ User Group "Meeting" - Sat. Feb. 25, 2023](../threads/t/abq-user-group-meeting-sat-feb-25-2023-2936.md) [↳ #3507](https://ts2068.groups.io/g/main/message/3507) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/2936) | 2023-05-16 | Adam Trionfo |
| ⭐ [Timex Digitizer was: Even more newsletters, featuring Willie Jones!](../threads/t/timex-digitizer-was-even-more-newsletters-featuring-willie-j-1654.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/1654) | 2022-07-20 | David Anderson |
| ⭐ [The Spectrum from Retro Games is now available...just not in North America - But](../threads/t/the-spectrum-from-retro-games-is-now-available-just-not-in-n-7340.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/7340) | 2024-12-23 | Adam Trionfo |
| ⭐ [ABQ User Group Meeting - Sat. Feb. 3, 2024](../threads/t/abq-user-group-meeting-sat-feb-3-2024-5879.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/5879) | 2024-02-09 | Adam Trionfo |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/5242) | 2024-01-07 | Carl Miles |
| ⭐ [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/1912) | 2022-10-09 | Tim H |
| ⭐ [The "What If" T/S 2068 Question?](../threads/t/the-what-if-t-s-2068-question-7864.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/7864) | 2025-03-31 | Thomas Hynes |
| ⭐ [A new book](../threads/t/a-new-book-9217.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/9217) | 2026-04-12 | David Anderson |
| ⭐ [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-05 | David Anderson |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) [↳ #3499](https://ts2068.groups.io/g/main/message/3499) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [That "Dragon Warrier-Looking" Game](../threads/t/that-dragon-warrier-looking-game-6243.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6243) | 2024-03-13 | Adam Trionfo |
| ⭐ [Robotron for ZX81/TS1000](../threads/t/robotron-for-zx81-ts1000-9171.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9171) | 2026-04-03 | Don Crawford |
| ⭐ [Time Machine 2068](../threads/t/time-machine-2068-3735.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3735) | 2023-06-07 | David Anderson |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) [↳ #3581](https://ts2068.groups.io/g/main/message/3581) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ [A new game](../threads/t/a-new-game-4303.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4303) | 2023-09-22 | David Anderson |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [Mourning the "Death" of Timex Computers - February 22, 1984](../threads/t/mourning-the-death-of-timex-computers-february-22-1984-9016.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9016) | 2026-02-05 | Adam Trionfo |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [I got the Book "Everything Timex/Sinclair" by David Anderson](../threads/t/i-got-the-book-everything-timex-sinclair-by-david-anderson-808.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/808) | 2022-02-20 | Adam Trionfo |
| ⭐ [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| ⭐ [Timex and States and Capitals](../threads/t/timex-and-states-and-capitals-9180.md) [↳ #9175](https://ts2068.groups.io/g/main/message/9175) | [6 💬](https://ts2068.groups.io/g/main/message/9180) | 2026-04-03 | David Anderson |
| ⭐ [Game Title from zoom meeting](../threads/t/game-title-from-zoom-meeting-8233.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8233) | 2025-06-23 | Paul Anderson |
| ⭐ [The Spectrum in the US](../threads/t/the-spectrum-in-the-us-5020.md) | [6 💬](https://ts2068.groups.io/g/main/message/5020) | 2023-11-29 | Ryan Gray |
| ⭐ [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| ⭐ [TS 1500 Computer Padded Case](../threads/t/ts-1500-computer-padded-case-7955.md) [↳ #7952](https://ts2068.groups.io/g/main/message/7952) | [6 💬](https://ts2068.groups.io/g/main/message/7955) | 2025-04-19 | SuperMikeNJ |
| ⭐ [Checking on you all.](../threads/t/checking-on-you-all-7663.md) | [6 💬](https://ts2068.groups.io/g/main/message/7663) | 2025-02-02 | Christian Mann |
| ⭐ [Just found the group](../threads/t/just-found-the-group-234.md) | [6 💬](https://ts2068.groups.io/g/main/message/234) | 2021-07-08 | Bobby Avi |
| ⭐ [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| ⭐ [To David Anderson and Carl Miles.](../threads/t/to-david-anderson-and-carl-miles-6989.md) | [4 💬](https://ts2068.groups.io/g/main/message/6989) | 2024-09-07 | RichJ |
| ⭐ [Fuse, Zesarux, Eightyone emulators](../threads/t/fuse-zesarux-eightyone-emulators-9204.md) | [4 💬](https://ts2068.groups.io/g/main/message/9204) | 2026-04-09 | larry lorenson |
| ⭐ [.WAV files](../threads/t/wav-files-6472.md) | [4 💬](https://ts2068.groups.io/g/main/message/6472) | 2024-04-12 | RichJ |
| ⭐ [My progress using the Pico](../threads/t/my-progress-using-the-pico-6425.md) | [4 💬](https://ts2068.groups.io/g/main/message/6425) | 2024-04-03 | RichJ |
| ⭐ ["ABQ Timex Group Meeting," Nov. 17, 2022](../threads/t/abq-timex-group-meeting-nov-17-2022-2337.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2337) | 2022-11-19 | Adam Trionfo |
| ⭐ [Starting the upgrade to Adam's TS2068 - Power Supply and AY Stereo Sound](../threads/t/starting-the-upgrade-to-adam-s-ts2068-power-supply-and-ay-st-8691.md) [↳ #8676](https://ts2068.groups.io/g/main/message/8676) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8691) | 2025-10-27 | Carl Miles |
| ⭐ [Romantic Robot Videoface](../threads/t/romantic-robot-videoface-2014.md) | [4 💬](https://ts2068.groups.io/g/main/message/2014) | 2022-09-22 | David Anderson |
| ⭐ [Reminder: Monday meeting moved to July 11](../threads/t/reminder-monday-meeting-moved-to-july-11-1752.md) | [4 💬](https://ts2068.groups.io/g/main/message/1752) | 2022-07-08 | David Anderson |
| ⭐ [User group newsletters Info sought](../threads/t/user-group-newsletters-info-sought-7711.md) | [4 💬](https://ts2068.groups.io/g/main/message/7711) | 2025-02-18 | Paul Holmgren |
| ⭐ [Adventures in AI-assisted assembly programming for the T/S 2068](../threads/t/adventures-in-ai-assisted-assembly-programming-for-the-t-s-2-7473.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7473) | 2024-12-29 | Jon |
| ⭐ [For collectors - Timex Sinclair Command Stick - quantity 2](../threads/t/for-collectors-timex-sinclair-command-stick-quantity-2-7075.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7075) | 2024-09-27 | Thomas Hynes |
| ⭐ [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-29 | RichJ |
| ⭐ [Timex Sinclair BASIC Interpreter](../threads/t/timex-sinclair-basic-interpreter-2295.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2295) | 2022-11-06 | tbaaron |
| ⭐ [TS1000/ZX81 books](../threads/t/ts1000-zx81-books-1881.md) | [3 💬](https://ts2068.groups.io/g/main/message/1881) | 2022-08-26 | Ryan Gray |
| ⭐ [Is this worth bidding on? Timex FDD3000, no Timex Interface module included...](../threads/t/is-this-worth-bidding-on-timex-fdd3000-no-timex-interface-mo-832.md) | [3 💬](https://ts2068.groups.io/g/main/message/832) | 2022-02-21 | Scott Hardin |
| ⭐ [Zebra talker](../threads/t/zebra-talker-3755.md) | [3 💬](https://ts2068.groups.io/g/main/message/3755) | 2023-06-08 | Mark Scheck |
| ⭐ [Testing TS2068 Cartridge with PicoROM-28](../threads/t/testing-ts2068-cartridge-with-picorom-28-9198.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9198) | 2026-04-05 | Jon |
| ⭐ [Timex Data-Link Watch](../threads/t/timex-data-link-watch-8939.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8939) | 2026-01-09 | Adam Trionfo |
| ⭐ [a bit of modem history](../threads/t/a-bit-of-modem-history-6371.md) | [2 💬](https://ts2068.groups.io/g/main/message/6371) | 2024-03-18 | Paul Holmgren |
| ⭐ [Latest meeting now on YouTube](../threads/t/latest-meeting-now-on-youtube-662.md) | [2 💬](https://ts2068.groups.io/g/main/message/662) | 2022-01-18 | David Anderson |
| ⭐ [Manic Miner 64K Cart](../threads/t/manic-miner-64k-cart-630.md) | [2 💬](https://ts2068.groups.io/g/main/message/630) | 2022-01-07 | Adam Trionfo |
| ⭐ [SyncWare News](../threads/t/syncware-news-3609.md) | [2 💬](https://ts2068.groups.io/g/main/message/3609) | 2023-05-22 | Paul Anderson |
| ⭐ [Retro Directory](../threads/t/retro-directory-2987.md) [↳ #3500](https://ts2068.groups.io/g/main/message/3500) | [2 💬](https://ts2068.groups.io/g/main/message/2987) | 2023-05-14 | John Mobley |
| ⭐ TS Online User Group Meeting Sunday August 18 | [1 💬](https://ts2068.groups.io/g/main/message/6934) | 2024-08-16 | David Anderson |
| ⭐ TS Online User Group Meeting Sunday March 15 | [1 💬](https://ts2068.groups.io/g/main/message/9076) | 2026-03-14 | David Anderson |
| ⭐ [Looking for Conquest by Lloyd Dreger](../threads/t/looking-for-conquest-by-lloyd-dreger-9073.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9073) | 2026-03-12 | David Anderson |
| ⭐ Timex/Sinclair Online User Group 1st Monday Meeting Nov 7 | [1 💬](https://ts2068.groups.io/g/main/message/2243) | 2022-10-27 | David Anderson |
| ⭐ [Eightyone Debug window](../threads/t/eightyone-debug-window-2127.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2127) | 2022-10-16 | JEFFREY L BURRELL |
| ⭐ What Year is it? | [1 💬](https://ts2068.groups.io/g/main/message/1101) | 2022-03-25 | Adam Trionfo |
| ⭐ REMINDER: Timex Sinclair Online User Group Meeting, Monday March 7th 9-11pm EST | [1 💬](https://ts2068.groups.io/g/main/message/873) | 2022-02-27 | David Anderson |
| ⭐ [Looking for: TS 1000 - User Manual Clarification and Corrections PDF](../threads/t/looking-for-ts-1000-user-manual-clarification-and-correction-781.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/781) | 2022-02-17 | David Anderson |
| ⭐ Recording of Jan 3 meeting | [1 💬](https://ts2068.groups.io/g/main/message/618) | 2022-01-05 | David Anderson |
| ⭐ TS1500 cartridge systems | [1 💬](https://ts2068.groups.io/g/main/message/7463) | 2024-12-20 | RichJ |
| ⭐ Mutual Timex Hobby; was: Re: [TS-Pico] Problem .dck files | [1 💬](https://ts2068.groups.io/g/main/message/7300) | 2024-11-11 | Adam Trionfo |
| [Local Timex Users; was: I Have Unscanned Timex/Sinclair Books](../threads/t/local-timex-users-was-i-have-unscanned-timex-sinclair-books-87.md) 📎 | [56 💬](https://ts2068.groups.io/g/main/message/87) | 2022-06-08 | Adam Trionfo |
| [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| [My review of the Willie Jones 2068 JLO disk system clone](../threads/t/my-review-of-the-willie-jones-2068-jlo-disk-system-clone-7242.md) | [19 💬](https://ts2068.groups.io/g/main/message/7242) | 2024-10-27 | RichJ |
| [Creating a work space for Machine Code in a Basic Line](../threads/t/creating-a-work-space-for-machine-code-in-a-basic-line-3301.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/3301) | 2023-04-25 | Michael A. Druckenmiller |
| [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) [↳ #6820](https://ts2068.groups.io/g/main/message/6820) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| [TS Online User Group Meeting Sunday July 21](../threads/t/ts-online-user-group-meeting-sunday-july-21-6786.md) | [12 💬](https://ts2068.groups.io/g/main/message/6786) | 2024-07-27 | Adam Trionfo |
| [COM210: Telephone Modem](../threads/t/com210-telephone-modem-4126.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4126) | 2023-08-14 | Senen Rački |
| [Repairs](../threads/t/repairs-643.md) | [11 💬](https://ts2068.groups.io/g/main/message/643) | 2022-01-13 | Richard Burt |
| [Timex Sinclair Online User Group Meeting Sunday, May 19](../threads/t/timex-sinclair-online-user-group-meeting-sunday-may-19-6558.md) | [10 💬](https://ts2068.groups.io/g/main/message/6558) | 2024-05-15 | David Anderson |
| [Wide video modes](../threads/t/wide-video-modes-8416.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8416) | 2025-08-28 | David Anderson |
| [Events and Organzations](../threads/t/events-and-organzations-5644.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5644) | 2024-02-26 | John Mobley |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday May 6](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-may-6520.md) | [8 💬](https://ts2068.groups.io/g/main/message/6520) | 2024-05-29 | David Anderson |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [TS1500 and 16k RAM pack](../threads/t/ts1500-and-16k-ram-pack-3517.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3517) | 2023-05-16 | Ryan Gray |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [Greetings from a Brit](../threads/t/greetings-from-a-brit-8278.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8278) | 2025-07-07 | paul |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| [From a parallel universe](../threads/t/from-a-parallel-universe-2054.md) | [6 💬](https://ts2068.groups.io/g/main/message/2054) | 2022-10-02 | David Anderson |
| [VCFSW reflections](../threads/t/vcfsw-reflections-9451.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9451) | 2026-06-03 | Floppy Days Podcast - Ra |
| [to David](../threads/t/to-david-6627.md) | [5 💬](https://ts2068.groups.io/g/main/message/6627) | 2024-07-07 | RichJ |
| [Subroutine parameters via DEFADD trick](../threads/t/subroutine-parameters-via-defadd-trick-8196.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8196) | 2025-06-18 | Ryan Gray |
| [Software you can download for the 2068](../threads/t/software-you-can-download-for-the-2068-1081.md) | [5 💬](https://ts2068.groups.io/g/main/message/1081) | 2022-03-31 | Adam Trionfo |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday October 2](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-oct-4363.md) | [5 💬](https://ts2068.groups.io/g/main/message/4363) | 2023-10-28 | Adam Trionfo |
| [TS2068 FPGA implementation](../threads/t/ts2068-fpga-implementation-4166.md) | [5 💬](https://ts2068.groups.io/g/main/message/4166) | 2023-08-25 | Phoebus R. Dokos |
| [How to load .tzx files to Timex 2068](../threads/t/how-to-load-tzx-files-to-timex-2068-561.md) | [5 💬](https://ts2068.groups.io/g/main/message/561) | 2021-12-15 | Willie Jones |
| [Unknown cartridge](../threads/t/unknown-cartridge-475.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/475) | 2021-11-18 | Paulo Leite |
| [ZX81/TS1000/TS1500 System ROM Replacement Cartridge and Interface PCB running SP](../threads/t/zx81-ts1000-ts1500-system-rom-replacement-cartridge-and-inte-7465.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7465) | 2024-12-22 | Carl Miles |
| [Ryan, I hope you don’t mind](../threads/t/ryan-i-hope-you-don-t-mind-6111.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6111) | 2024-02-20 | David Anderson |
| [TS1000 On The Way](../threads/t/ts1000-on-the-way-4458.md) | [3 💬](https://ts2068.groups.io/g/main/message/4458) | 2023-10-20 | JEFFREY L BURRELL |
| [Guest Editorial from Dave Franson](../threads/t/guest-editorial-from-dave-franson-7736.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/7736) | 2025-02-10 | David Anderson |
| [Corrected Zoom link](../threads/t/corrected-zoom-link-613.md) | [3 💬](https://ts2068.groups.io/g/main/message/613) | 2022-01-05 | David Anderson |
| [follow up on ZX81 clone project](../threads/t/follow-up-on-zx81-clone-project-6770.md) | [2 💬](https://ts2068.groups.io/g/main/message/6770) | 2024-07-12 | RichJ |
| [It is finished*](../threads/t/it-is-finished-2103.md) | [2 💬](https://ts2068.groups.io/g/main/message/2103) | 2022-10-09 | David Anderson |
| [Some TS1510 resources](../threads/t/some-ts1510-resources-5895.md) | [2 💬](https://ts2068.groups.io/g/main/message/5895) | 2024-02-07 | David Anderson |
| [Timex Sinclair Small-C Compiler on ebay](../threads/t/timex-sinclair-small-c-compiler-on-ebay-1887.md) | [2 💬](https://ts2068.groups.io/g/main/message/1887) | 2022-08-23 | Tim H |
| [Thermal paper - is this any good?](../threads/t/thermal-paper-is-this-any-good-4273.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4273) | 2023-09-13 | Senen Rački |
| [Bell/TS2000 system](../threads/t/bell-ts2000-system-482.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/482) | 2021-11-23 | Claudius |
| [Narrating cassette tape contents](../threads/t/narrating-cassette-tape-contents-3484.md) [↳ #3287](https://ts2068.groups.io/g/main/message/3287) | [2 💬](https://ts2068.groups.io/g/main/message/3484) | 2023-05-10 | qwertyfan2000 |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |
| Timex 2000 Prototype Reproduction Video: Part 1 | [1 💬](https://ts2068.groups.io/g/main/message/6893) | 2024-08-05 | Adam Trionfo |
| Spectrum screen editor | [1 💬](https://ts2068.groups.io/g/main/message/9259) | 2026-04-12 | David Anderson |
| A Monumental Breakthrough | [1 💬](https://ts2068.groups.io/g/main/message/9193) | 2026-04-04 | Gus Lahoski |
| 32K WRX compatible RAM for ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/6689) | 2024-06-25 | David Anderson |
| musing on tape problems | [1 💬](https://ts2068.groups.io/g/main/message/6392) | 2024-03-25 | Paul Holmgren |
| Bob Swoger | [1 💬](https://ts2068.groups.io/g/main/message/2192) | 2022-10-21 | John Mobley |
| OS-64 Archived Programs? | [1 💬](https://ts2068.groups.io/g/main/message/2043) | 2022-09-30 | Adam Trionfo |
| Not the Q*Bert Mini-Arcade, but the Dragon's Lair One | [1 💬](https://ts2068.groups.io/g/main/message/2036) | 2022-09-25 | Adam Trionfo |
| Zoom link reminder tonight! 9 PM Easter, 8pm Central, 7pm Mountain, 6 PM Pacific | [1 💬](https://ts2068.groups.io/g/main/message/1172) | 2022-04-05 | David Anderson |
| Permanent TS2068 Discord Link | [1 💬](https://ts2068.groups.io/g/main/message/4700) | 2023-11-03 | Louis Florit |
| YARD IMPROVEMENT PLANNER..... MIA OR.... NEVER RELEASED? | [1 💬](https://ts2068.groups.io/g/main/message/22) | 2020-12-30 | Luis Alberto D'Ardis |
| [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-12 | RichJ |
| [FuJinet](../threads/t/fujinet-7204.md) | [9 💬](https://ts2068.groups.io/g/main/message/7204) | 2024-10-15 | Floppy Days Podcast - Ra |
| [Redesigned TS1510 Clone Cartridge & Interface PCBs have arrived...](../threads/t/redesigned-ts1510-clone-cartridge-interface-pcbs-have-arrive-7278.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7278) | 2024-11-11 | Carl Miles |
| [it works](../threads/t/it-works-7182.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7182) | 2024-10-10 | Thomas Hynes |
| [My Timex Sinclair collection](../threads/t/my-timex-sinclair-collection-9361.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/9361) | 2026-05-14 | Gus Lahoski |
| [New Menber - Florida](../threads/t/new-menber-florida-375.md) | [4 💬](https://ts2068.groups.io/g/main/message/375) | 2021-09-20 | neil |
| [TS Online User Group Meeting Monday December 2](../threads/t/ts-online-user-group-meeting-monday-december-2-7362.md) | [4 💬](https://ts2068.groups.io/g/main/message/7362) | 2024-12-02 | David Anderson |
| [ZX81 tape conversion walkthrough](../threads/t/zx81-tape-conversion-walkthrough-7294.md) | [4 💬](https://ts2068.groups.io/g/main/message/7294) | 2024-11-13 | Tim H |
| [Trade](../threads/t/trade-457.md) | [3 💬](https://ts2068.groups.io/g/main/message/457) | 2021-11-11 | Bobby Avi |
| [HOLY FRIPX](../threads/t/holy-fripx-7048.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7048) | 2024-09-21 | Paul Holmgren |
| [Romatic Robot Videoface review](../threads/t/romatic-robot-videoface-review-2059.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2059) | 2022-10-03 | David Anderson |
| [Calling Tim Swenson](../threads/t/calling-tim-swenson-4710.md) | [2 💬](https://ts2068.groups.io/g/main/message/4710) | 2023-11-04 | Kevin |
| [Survey about the online user group meetings](../threads/t/survey-about-the-online-user-group-meetings-465.md) | [2 💬](https://ts2068.groups.io/g/main/message/465) | 2021-11-11 | David Anderson |