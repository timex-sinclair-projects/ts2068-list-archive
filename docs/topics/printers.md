# Printers & plotters

*Printers and plotters — Timex 2040, Alphacom, thermal and other printing.*

**42 threads · 350 messages · 2004-06-20 → 2026-04-10**

The TS2040 thermal printer (also sold as the Alphacom 32) is the native printer for the TS2068. Members established that it uses 24V AC from an external step-down transformer — not DC, with rectification happening inside the unit — and that this design is actually safer than the computer's own power supplies, which contain aging capacitors. The 24V requirement traces back to POS/cash-register thermal-head heritage (a 2025 thread links a CRD video that explains the lineage in fifteen seconds). Original thermal paper can be replaced with modern alternatives: Zebra printer paper at the original 4.3" width, or slightly wider Seiko DPU-series paper, both stocked on Amazon; in a pinch, fax-paper rolls can be hacksawed down to width, a trick members noted dates to the 1980s.

Address-decode trouble is the main hardware conflict to know about: the TS2040's I/O port is not fully decoded (selected on A2 low, A7 high, ignoring all other lines), which causes intermittent conflicts with divMMC and some RAM packs. Willie Jones confirmed that ordering matters — placing the printer closer to the Twister board helps but does not fully eliminate the problem. The ZX Printer (Sinclair's spark-on-aluminium model) is a separate story: it draws +9V from the expansion bus, a supply the TS2068 omits, so it is incompatible without an external power feed.

For full-size Centronics printing the group inventoried several interfaces: the JLO printer board (Willie Jones built and improved a clone, adding built-in drivers for Gemini, Epson, Okidata, Olivetti and others), the AERCO CP-68, Memotech, and Tasman interfaces. A 2026 thread confirmed that newly-manufactured Epson LX-350 impact printers still support the ESC/P (MX-80/FX-80) command set expected by these interfaces and that ribbons remain available. A thread that began as a Larken disk discussion drifted into printer territory when Willie Jones noted that Larken DOS printer commands follow the pattern `LET /P=O` (Okidata) or `LET /P=O/G` for graphics, confirming the DOS has its own driver layer.

Modern storage devices create a complication with the native TS2040: the TS-Pico by default intercepts LPRINT/LLIST output but does not yet route it to a file. Users must issue `SAVE "tpi:tape"` to put the Pico into tape pass-through mode before printing to a physical printer, then `SAVE "tpi:sdcard"` to restore SD-card behavior; future firmware is planned to capture printer output to the SD card and allow both simultaneously. Separately, Tim H drove a repaired ZX Printer from an Arduino Mega (using a 3D-printed replacement belt), demonstrating that the tight bit-bang timing required makes a Raspberry Pi running a multitasking OS impractical without bare-metal code or external circuitry.

## Key threads

- [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) ([#1912 on groups.io](https://ts2068.groups.io/g/main/message/1912)) — Tim H repairs a ZX Printer with a 3D-printed belt and drives it from an Arduino Mega, sparking analysis of the tight timing requirements that rule out a Pi running a standard OS.
- [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) ([#4111 on groups.io](https://ts2068.groups.io/g/main/message/4111)) — Willie Jones presents his improved JLO printer board clone (supports Gemini, Epson, Okidata, Olivetti drivers); reveals real-world use with a Star NX-10 — drifted into printer detail from a disk-system thread.
- [TS2040 Thermal Printer Schematic](../threads/t/ts2040-thermal-printer-schematic-4004.md) ([#4004 on groups.io](https://ts2068.groups.io/g/main/message/4004)) — Schematic located; internal ICs identified (8041 MCU, UCN4401 column drivers); ROM-read paths for dead-printer revival discussed alongside NOS unit photos.
- [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) ([#7642 on groups.io](https://ts2068.groups.io/g/main/message/7642)) — Establishes that the TS2040 uses thermal paper not ink, diagnoses faded output as a 24V AC power-supply mismatch (Christian had a 15V DC supply), and explains how line voltage affects print darkness.
- [Why does the TS2040 use 24v?](../threads/t/why-does-the-ts2040-use-24v-8558.md) ([#8558 on groups.io](https://ts2068.groups.io/g/main/message/8558)) — Links CRD video tracing the 24V thermal-head design to POS/cash-register heritage; thread continues into USB-C power-supply options for the whole machine.
- [ts2068 - divMMC Future - Twister Board - 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) ([#334 on groups.io](https://ts2068.groups.io/g/main/message/334)) — Documents the TS2040 incomplete-decode port conflict with divMMC: garbage output when both active, ordering-dependent partial workaround.
- [Printer Advice](../threads/t/printer-advice-9030.md) ([#9030 on groups.io](https://ts2068.groups.io/g/main/message/9030)) — 2026 thread confirming that the newly-manufactured Epson LX-350 supports ESC/P and works via the AERCO CP-68 Centronics interface, with ribbons available on Amazon.
- [TS-Pico](../threads/t/ts-pico-5476.md) ([#5476 on groups.io](https://ts2068.groups.io/g/main/message/5476)) — Establishes the SAVE "tpi:tape" workaround for using a physical printer alongside the TS-Pico, and notes that simultaneous physical-printer + TPI support requires a future ROM update.

## All threads (42)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Using Larkin Disks on the T/S 2068](../threads/t/using-larkin-disks-on-the-t-s-2068-3672.md) [↳ #3721](https://ts2068.groups.io/g/main/message/3721) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/3672) | 2023-06-07 | Adam Trionfo |
| ⭐ [TS2060 parallel and serial interfaces](../threads/t/ts2060-parallel-and-serial-interfaces-4519.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/4519) | 2023-10-24 | David Anderson |
| ⭐ [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/1912) | 2022-10-09 | Tim H |
| ⭐ [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/4111) | 2024-09-13 | Adam Trionfo |
| ⭐ [Why does the TS2040 use 24v?](../threads/t/why-does-the-ts2040-use-24v-8558.md) | [9 💬](https://ts2068.groups.io/g/main/message/8558) | 2025-09-30 | Josef Jelinek |
| ⭐ [Calendar Print](../threads/t/calendar-print-2570.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2570) | 2023-01-04 | Ryan Gray |
| ⭐ [Serial Port Works](../threads/t/serial-port-works-4023.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4023) | 2023-07-18 | kevin.personal |
| ⭐ [TS2040 Thermal Printer Schematic](../threads/t/ts2040-thermal-printer-schematic-4004.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4004) | 2023-07-12 | Michael A. Druckenmiller |
| ⭐ [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-05 | Ricardo Calcagno |
| [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) | [18 💬](https://ts2068.groups.io/g/main/message/7642) | 2025-02-02 | Adam Trionfo |
| [Timex One-Shot "Newsletter" Page?](../threads/t/timex-one-shot-newsletter-page-3508.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/3508) | 2023-05-16 | Adam Trionfo |
| [New proud TS2068 owner (and unable to load a program)](../threads/t/new-proud-ts2068-owner-and-unable-to-load-a-program-6328.md) | [15 💬](https://ts2068.groups.io/g/main/message/6328) | 2024-03-14 | Xundart |
| ["The Plotter" Newsletter Available](../threads/t/the-plotter-newsletter-available-1000362.md) [↳](../threads/t/the-plotter-newsletter-available-1000362.md) | [13 💬](https://archive.org/details/ts2068messages) | 2004-06-20 | Jack Boatwright |
| [Timex Sinclair 2040 Prinert](../threads/t/timex-sinclair-2040-prinert-3236.md) | [12 💬](https://ts2068.groups.io/g/main/message/3236) | 2023-04-22 | John Mobley |
| [Some art drawn on the TS 2068](../threads/t/some-art-drawn-on-the-ts-2068-898.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/898) | 2022-03-03 | David Anderson |
| [Timex/Sinclair Online User Group meeting 4/24/22 Comments](../threads/t/timex-sinclair-online-user-group-meeting-4-24-22-comments-1339.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/1339) | 2022-05-06 | David Anderson |
| [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6092) | 2024-02-21 | Ryan Gray |
| [ZX / 2040 Printer Paper](../threads/t/zx-2040-printer-paper-1934.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/1934) | 2022-09-05 | Willie Jones |
| [Timex 2040 Printer Paper?](../threads/t/timex-2040-printer-paper-6046.md) | [9 💬](https://ts2068.groups.io/g/main/message/6046) | 2024-02-13 | Adam Trionfo |
| [Where can I find ink for the 2040, and magazine has arrived.](../threads/t/where-can-i-find-ink-for-the-2040-and-magazine-has-arrived-7637.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7637) | 2025-01-29 | Christian Mann |
| [ts2068 - divMMC Future - Twister Board - 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) | [8 💬](https://ts2068.groups.io/g/main/message/334) | 2021-08-29 | Willie Jones |
| [Thought experiment - Interfacing a TS2040 Printer to something more modern?](../threads/t/thought-experiment-interfacing-a-ts2040-printer-to-something-1599.md) | [6 💬](https://ts2068.groups.io/g/main/message/1599) | 2022-06-16 | David Anderson |
| [2026 TS Calendar](../threads/t/2026-ts-calendar-8907.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8907) | 2026-01-07 | Ryan Gray |
| [Sinclair spark printer, Ok with TS1000 ?](../threads/t/sinclair-spark-printer-ok-with-ts1000-1002115.md) | [6 💬](https://archive.org/details/ts2068messages) | 2009-03-24 | Francois Lanciault |
| [Darker printing on the 2040](../threads/t/darker-printing-on-the-2040-1958.md) | [5 💬](https://ts2068.groups.io/g/main/message/1958) | 2022-09-07 | David Anderson |
| [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) | [5 💬](https://ts2068.groups.io/g/main/message/4345) | 2023-09-23 | Floppy Days Podcast - Ra |
| [alphacom 32 Vs PC, Spanish message](../threads/t/alphacom-32-vs-pc-spanish-message-1000625.md) | [5 💬](https://archive.org/details/ts2068messages) | 2005-03-18 | Louis Florit |
| [Timex 2040 printer - schematic wanted](../threads/t/timex-2040-printer-schematic-wanted-1884.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1884) | 2022-08-23 | Claudius |
| [TS-Pico and 2040 printer?](../threads/t/ts-pico-and-2040-printer-6352.md) | [5 💬](https://ts2068.groups.io/g/main/message/6352) | 2024-03-15 | David Anderson |
| [Printer Advice](../threads/t/printer-advice-9030.md) | [4 💬](https://ts2068.groups.io/g/main/message/9030) | 2026-02-11 | SuperMikeNJ |
| [TS2040 paper?](../threads/t/ts2040-paper-1003511.md) | [4 💬](https://archive.org/details/ts2068messages) | 2014-01-11 | Rod H |
| [Ryan Thermal paper](../threads/t/ryan-thermal-paper-8530.md) | [3 💬](https://ts2068.groups.io/g/main/message/8530) | 2025-09-22 | SuperMikeNJ |
| [Thermal paper - is this any good?](../threads/t/thermal-paper-is-this-any-good-4273.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4273) | 2023-09-13 | Senen Rački |
| [Printer](../threads/t/printer-8300.md) | [2 💬](https://ts2068.groups.io/g/main/message/8300) | 2025-07-12 | Paul Anderson |
| 2068 / 2040 Banner program | [1 💬](https://ts2068.groups.io/g/main/message/1900) | 2022-08-28 | Willie Jones |
| [Conexion PC contra ALPHACOM 32, PC Vs. ALPHACOM 32](../threads/t/conexion-pc-contra-alphacom-32-pc-vs-alphacom-32-1000762.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-09-08 | rafael_mnrq |
| [Spectrum ZX-LPrint III printer interface listed on eBay](../threads/t/spectrum-zx-lprint-iii-printer-interface-listed-on-ebay-1002415.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-08-12 | Rod H |
| [Anybody interested in Personal Printer Operating Manual?](../threads/t/anybody-interested-in-personal-printer-operating-manual-9224.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9224) | 2026-04-10 | Jungle Jim |
| [Fore Sail](../threads/t/fore-sail-7421.md) | [2 💬](https://ts2068.groups.io/g/main/message/7421) | 2024-12-08 | Paul Holmgren |
| Timex goodies arrived. | [1 💬](https://ts2068.groups.io/g/main/message/7628) | 2025-01-27 | Christian Mann |
| [TS-2040 Printer for sale](../threads/t/ts-2040-printer-for-sale-1002126.md) | [1 💬](https://archive.org/details/ts2068messages) | 2009-03-24 | Al Hartman |
| [FS: Timex 2040 Printer](../threads/t/fs-timex-2040-printer-1002829.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-03-20 | Mage |