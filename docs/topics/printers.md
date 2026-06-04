# Printers & plotters

*Printers and plotters — Timex 2040, Alphacom, thermal and other printing.*

**28 threads · 228 messages · 2021-08-29 → 2026-04-10**

The printer most discussed in this group is the **Timex/Sinclair 2040** (a rebadged Alphacom 32), with the related Sinclair **ZX Printer** and questions about parallel/serial interfaces for full-size printers rounding things out. A few facts get repeated often enough to count as settled: the 2040 is a **thermal printer**, not an impact printer — it takes no ink/ribbon, only special thermal paper that turns black when heated (a recurring point of confusion, e.g. Christian Mann asking "where can I find ink"). Print darkness depends on paper quality and supply voltage. The power supply is **24V AC at ~1.2A** and contains no rectifier — rectification and smoothing happen inside the printer — so, unlike the DC computer adapters, it is considered safe to keep using the 40-year-old original (Eduardo Fuentes, Carl Miles). If print comes out too light, low line voltage is the usual culprit; RichJ boosts his line to ~125V with a variac for darker output. The printer has a self-test (hold ON, press OFF together to print rows of 1's and 8's) and does not need to be attached to a computer to run it.

Practical supply questions come up repeatedly. **Thermal paper** is roughly 1 7/16" / ~37mm wide; members point to Stewart Newfeld (Zebra Systems) selling original rolls on eBay, and to modern POS/receipt thermal rolls that have been tested to work (Peter BetBasoo confirmed an Amazon source). The drive **belt perishes** and a **3D-printed replacement belt** is the community fix (Tim Horner, Carl Miles). For schematics, the answer is that the Alphacom 32 / 2040 diagram was published in user-group newsletters and is also on sinclairzxworld.com; Eduardo Fuentes and Tim Horner have posted copies.

There's an active maker streak. Tim Horner drove a ZX Printer from an **Arduino Mega** with a custom ZX edge-connector shield (after 3D-printing the belt). Louis Florit, David Anderson and Stewart Newfeld floated using a **Raspberry Pi / modern host** with the 2040, noting the printer is just a Z80 I/O port (OUT to port FB; D7 powers the head, D2 controls the motor) producing a 256×192 bitmap, with level-shifter ICs handling the mixed voltages. Willie Jones cloned the **JLO (Oliger) parallel printer board** (and disk system) and sells them. Michael Druckenmiller designed his own TS2068 serial card (output-only, driver living in BASIC lines 1–2). Ryan Gray produces annual TS calendars printed to the 2040, and along the way solved getting images to render in true monochrome by hacking Anders Törnblad's zx-spectrumizer converter to add a monochrome+dither option (the common pitfall: converters render dark colors with PAPER instead of INK, so they don't come out dark on the printer). Darker-font tricks (doubling each horizontal pixel) trace back to a LISTing newsletter article.

A recurring compatibility gotcha: the **TS-Pico intercepts printer output**, so a real printer and the Pico can't both be active. The fix is `SAVE "TPI:TAPE"` to make the Pico stop listening, then `SAVE "TPI:SDCARD"` to re-enable it (François Lanciault, David Ellis, David Anderson); eventually Pico printer output is meant to be redirected to an SD-card file. Similarly the 2040's pass-through is too narrow for a Twister/expansion board, so the printer must sit directly on the edge connector with other boards behind it. For full-size printers, members point to AERCO CP-68 / Memotech-style **Centronics parallel** interfaces and note modern Epson dot-matrix units (LX-350 9-pin, LQ-350 24-pin) still sold new that support the FX-80/MX-80 command set and have ribbons available. On the emulator side, EightyOne and ZEsarUX emulate the 2040; printing to a real text file (rather than a BMP/PBM image) was an open want raised by Adam Trionfo.

## Key threads

- [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) ([#7642 on groups.io](https://ts2068.groups.io/g/main/message/7642)) — The clearest explanation that the 2040 is thermal (no ink), and that light print means low supply voltage — fixable with a variac.
- [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) ([#4345 on groups.io](https://ts2068.groups.io/g/main/message/4345)) — Settles that the 24V AC supply has no rectifier and is safe to keep using, unlike the DC computer adapters.
- [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) ([#1912 on groups.io](https://ts2068.groups.io/g/main/message/1912)) — Showcase project: 3D-printed replacement belt plus an Arduino Mega with a custom ZX edge-connector shield driving the printer.
- [Thought experiment - Interfacing a TS2040 Printer to something more modern?](../threads/t/thought-experiment-interfacing-a-ts2040-printer-to-something-1599.md) ([#1599 on groups.io](https://ts2068.groups.io/g/main/message/1599)) — Documents the 2040's I/O interface (port FB, D7 head power, D2 motor, 256×192 bitmap) and level-shifting ICs for a Pi front-end.
- [TS-Pico and 2040 printer?](../threads/t/ts-pico-and-2040-printer-6352.md) ([#6352 on groups.io](https://ts2068.groups.io/g/main/message/6352)) — Gives the workaround for the Pico hijacking printer output: SAVE "TPI:TAPE" to free the printer, SAVE "TPI:SDCARD" to re-enable the Pico.
- [2026 TS Calendar](../threads/t/2026-ts-calendar-8907.md) ([#8907 on groups.io](https://ts2068.groups.io/g/main/message/8907)) — Ryan Gray's fix for monochrome 2040 printing — hacking the zx-spectrumizer converter so dark colors map to INK with dithering.
- [Printer Advice](../threads/t/printer-advice-9030.md) ([#9030 on groups.io](https://ts2068.groups.io/g/main/message/9030)) — Guidance on using full-size parallel printers (AERCO CP-68, modern Epson LX-350/LQ-350) with FX-80/MX-80 compatibility and available ribbons.
- [Timex 2040 printer - schematic wanted](../threads/t/timex-2040-printer-schematic-wanted-1884.md) ([#1884 on groups.io](https://ts2068.groups.io/g/main/message/1884)) — Where to find the Alphacom 32 / 2040 schematic — user-group newsletters, sinclairzxworld.com, and copies posted by members.

## All threads (28)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [TS2060 parallel and serial interfaces](../threads/t/ts2060-parallel-and-serial-interfaces-4519.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/4519) | 2023-10-24 | David Anderson |
| ⭐ [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/1912) | 2022-10-09 | Tim H |
| ⭐ [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) | [18 💬](https://ts2068.groups.io/g/main/message/7642) | 2025-02-02 | Adam Trionfo |
| ⭐ [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/4111) | 2024-09-13 | Adam Trionfo |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-16 | Adam Trionfo |
| ⭐ [TS2040 Thermal Printer Schematic](../threads/t/ts2040-thermal-printer-schematic-4004.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4004) | 2023-07-12 | Michael A. Druckenmiller |
| ⭐ [Calendar Print](../threads/t/calendar-print-2570.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2570) | 2023-01-04 | Ryan Gray |
| ⭐ [2026 TS Calendar](../threads/t/2026-ts-calendar-8907.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8907) | 2026-01-07 | Ryan Gray |
| ⭐ [Thought experiment - Interfacing a TS2040 Printer to something more modern?](../threads/t/thought-experiment-interfacing-a-ts2040-printer-to-something-1599.md) | [6 💬](https://ts2068.groups.io/g/main/message/1599) | 2022-06-16 | David Anderson |
| [Timex Sinclair 2040 Prinert](../threads/t/timex-sinclair-2040-prinert-3236.md) | [12 💬](https://ts2068.groups.io/g/main/message/3236) | 2023-04-22 | John Mobley |
| [Timex 2040 Printer Paper?](../threads/t/timex-2040-printer-paper-6046.md) | [9 💬](https://ts2068.groups.io/g/main/message/6046) | 2024-02-13 | Adam Trionfo |
| [Why does the TS2040 use 24v?](../threads/t/why-does-the-ts2040-use-24v-8558.md) | [9 💬](https://ts2068.groups.io/g/main/message/8558) | 2025-09-30 | Josef Jelinek |
| [Where can I find ink for the 2040, and magazine has arrived.](../threads/t/where-can-i-find-ink-for-the-2040-and-magazine-has-arrived-7637.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7637) | 2025-01-29 | Christian Mann |
| [ts2068 - divMMC Future - Twister Board - 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) | [8 💬](https://ts2068.groups.io/g/main/message/334) | 2021-08-29 | Willie Jones |
| [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-05 | Ricardo Calcagno |
| [TS-Pico and 2040 printer?](../threads/t/ts-pico-and-2040-printer-6352.md) | [5 💬](https://ts2068.groups.io/g/main/message/6352) | 2024-03-15 | David Anderson |
| [Darker printing on the 2040](../threads/t/darker-printing-on-the-2040-1958.md) | [5 💬](https://ts2068.groups.io/g/main/message/1958) | 2022-09-07 | David Anderson |
| [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) | [5 💬](https://ts2068.groups.io/g/main/message/4345) | 2023-09-23 | Floppy Days Podcast - Ra |
| [Timex 2040 printer - schematic wanted](../threads/t/timex-2040-printer-schematic-wanted-1884.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1884) | 2022-08-23 | Claudius |
| [Printer Advice](../threads/t/printer-advice-9030.md) | [4 💬](https://ts2068.groups.io/g/main/message/9030) | 2026-02-11 | SuperMikeNJ |
| [Ryan Thermal paper](../threads/t/ryan-thermal-paper-8530.md) | [3 💬](https://ts2068.groups.io/g/main/message/8530) | 2025-09-22 | SuperMikeNJ |
| [Thermal paper - is this any good?](../threads/t/thermal-paper-is-this-any-good-4273.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4273) | 2023-09-13 | Senen Rački |
| [Printer](../threads/t/printer-8300.md) | [2 💬](https://ts2068.groups.io/g/main/message/8300) | 2025-07-12 | Paul Anderson |
| 2068 / 2040 Banner program | [1 💬](https://ts2068.groups.io/g/main/message/1900) | 2022-08-28 | Willie Jones |
| [ZX / 2040 Printer Paper](../threads/t/zx-2040-printer-paper-1934.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/1934) | 2022-09-05 | Willie Jones |
| [Anybody interested in Personal Printer Operating Manual?](../threads/t/anybody-interested-in-personal-printer-operating-manual-9224.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9224) | 2026-04-10 | Jungle Jim |
| [Fore Sail](../threads/t/fore-sail-7421.md) | [2 💬](https://ts2068.groups.io/g/main/message/7421) | 2024-12-08 | Paul Holmgren |
| Timex goodies arrived. | [1 💬](https://ts2068.groups.io/g/main/message/7628) | 2025-01-27 | Christian Mann |