# Printers & plotters

*Printers and plotters — Timex 2040, Alphacom, thermal and other printing.*

**42 threads · 350 messages · 2004-06-20 → 2026-04-10**

The center of gravity for the group's printer talk has always been the **Timex 2040 thermal printer** and its Sinclair ancestors. The physics get revisited in every era: the 2040 wants 24V AC at ~1.2A, print darkness scales with line voltage (variac up to 125V for a crisp print), the paper is 4.3 inches wide, and ink is a category error — it's thermal. Modern-era threads tracked down the schematic and ID'd the parts (IC1 is an 8041 marked ALPHA 2020, ULN2004 and UCN4401 ≈ UCN5800 drivers), and members have settled on Seiko DPU-414, Phomemo, and ultrasound rolls as drop-in paper now that the long "compatible-paper drought" is over — superseding the old Yahoo-era trick of hacksaw-cutting fax paper. The older **ZX/spark printer** keeps coming back too: the Yahoo-era #1002115 thread is still the canonical answer that it won't run on a TS2068 because the 2068 doesn't pass the ZX81's +9V on the bus, but works fine on TS1000/1500/2048 with a beefier power pack.

Getting **non-Timex printers** onto a 2068 is the second running thread. Larken DOS's `LET /P=O` (Olivetti) / `LET /P=O/G` (Gemini/Epson graphics) syntax was rediscovered by Willie Jones; Willie also re-cloned the JLO Centronics printer board and rolled the stack-and-jumper hack into a clean PCB. On the serial side, Mike Druckenmiller got `PRINT #4` working over the TS2060 RS-232 with Flash Disassembler's built-in driver, which immediately suggested using a Raspberry Pi as a universal print server (parallel to RWAP's RetroPrinter project). Tim H's Arduino Mega + ZX-edge-connector shield printing to a real ZX Printer (with a 3D-printed replacement drive belt) is the most striking modern-revival hack of the topic.

The **software** side is mostly community-built: Stewart Newfeld's Banner Designer (Zebra Systems) was reverse-engineered loader-by-loader to figure out why option 2 was broken and why two near-identical copies of the program existed (different printer drivers in the MC). Ryan Gray's annual Calendar Print program built on TechDraw Jr. graphics has become a tradition — the 2026 edition required hacking Anders Tornblad's `zx-spectrumizer` to add a monochrome/dither mode so colored hardware photos would print well on the 2040. Older threads point at Chris Nystrom's TE2000 (which printed left-half / right-half pages and taped them for full-page newsletters), the Cardex DTP three-pass dot-matrix package, and Tad Painter's ImageScan-style scanner that clipped onto a dot-matrix print head — the same trick as Mac ThunderScan.

**Cross-era continuity** shows up in the small compatibility quirks: David noted the 2040 isn't fully address-decoded, which explains why it fights the divMMC Future and certain 32K RAM packs, and why it has to sit closest to the 2068 edge connector ahead of any Twister board. The preservation thread (#1000362) where Jack Boatwright offered a full 12-year run of CCATS's *The Plotter* newsletter (Portland, OR — Rod Gowen's group) is the link back to where this knowledge was originally written down in print.

## Key threads

- [Sinclair spark printer, Ok with TS1000?](../threads/t/sinclair-spark-printer-ok-with-ts1000-1002115.md) ([archive.org](https://archive.org/details/ts2068messages)) — Yahoo-era thread that nailed down the canonical compatibility answer: the ZX/spark printer needs +9V on the edge connector, which TS1000/1500/2048 supply but the TS2068 does not — still the reference used today.
- ["The Plotter" Newsletter Available](../threads/t/the-plotter-newsletter-available-1000362.md) ([archive.org](https://archive.org/details/ts2068messages)) — Yahoo-era preservation moment: Jack Boatwright offered a complete 12-year run of CCATS's printer/Sinclair user-group newsletter (Portland, Rod Gowen's group), a primary written source behind much of what the modern group rediscovers.
- [TS2040 Thermal Printer Schematic](../threads/t/ts2040-thermal-printer-schematic-4004.md) ([#4004 on groups.io](https://ts2068.groups.io/g/main/message/4004)) — Definitive repair reference: links the archive.org schematic plus Eduardo Fuentes's IC identifications (IC1 = 8041 marked ALPHA 2020, IC2 ULN2004, IC3–IC6 UCN4401 ≈ UCN5800) so dead 2040s can actually be revived.
- [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) ([#1912 on groups.io](https://ts2068.groups.io/g/main/message/1912)) — Modern revival showcase — Tim H's custom ZX edge-connector shield drives a real ZX Printer from an Arduino Mega, with a 3D-printed replacement drive belt that solved the most common failure mode.
- [Serial Port Works](../threads/t/serial-port-works-4023.md) ([#4023 on groups.io](https://ts2068.groups.io/g/main/message/4023)) — Mike Druckenmiller proved `PRINT #4` / `LIST #4` over TS2060 RS-232 using the Flash Disassembler driver, opening the now-favored path of using a Raspberry Pi (or RWAP's RetroPrinter) as a universal print bridge.
- [Timex 2040 Printer Paper?](../threads/t/timex-2040-printer-paper-6046.md) ([#6046 on groups.io](https://ts2068.groups.io/g/main/message/6046)) — The consolidated modern paper-sourcing answer: Seiko DPU-414 rolls, Phomemo, and ultrasound thermal paper at 4.3"/110mm — the post-drought replacement list everyone references.
- [ts2068 — divMMC Future — Twister Board — 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) ([#334 on groups.io](https://ts2068.groups.io/g/main/message/334)) — Captures the deduction that the 2040 isn't fully address-decoded, which is why it clashes with the divMMC and 32K RAM packs and why it must sit at the edge connector before any Twister board.
- [Calendar Print](../threads/t/calendar-print-2570.md) ([#2570 on groups.io](https://ts2068.groups.io/g/main/message/2570)) — Origin of Ryan Gray's annual ZX Printer / 2040 calendar program built on TechDraw Jr. graphics — directly extended in #8907 (2026 calendar) by hacking zx-spectrumizer for monochrome/dither output.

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
| [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) | [5 💬](https://ts2068.groups.io/g/main/message/4345) | 2023-09-23 | Floppy Days Podcast - Ra |
| [alphacom 32 Vs PC, Spanish message](../threads/t/alphacom-32-vs-pc-spanish-message-1000625.md) | [5 💬](https://archive.org/details/ts2068messages) | 2005-03-18 | Louis Florit |
| [Timex 2040 printer - schematic wanted](../threads/t/timex-2040-printer-schematic-wanted-1884.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1884) | 2022-08-23 | Claudius |
| [TS-Pico and 2040 printer?](../threads/t/ts-pico-and-2040-printer-6352.md) | [5 💬](https://ts2068.groups.io/g/main/message/6352) | 2024-03-15 | David Anderson |
| [Darker printing on the 2040](../threads/t/darker-printing-on-the-2040-1958.md) | [5 💬](https://ts2068.groups.io/g/main/message/1958) | 2022-09-07 | David Anderson |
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