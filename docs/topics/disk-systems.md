# Disk & floppy systems (Larken, AERCO, Oliger)

*Floppy/disk systems and interfaces — Larken, AERCO, Oliger, Zebra FDD, disk drives and their DOSes.*

**52 threads · 450 messages · 2021-08-16 → 2025-11-09**

The TS2068 never had a single official floppy system, so the group's disk discussions revolve around a handful of competing 1980s homebrew/kit interfaces: **John Oliger's JLO** (with MAXDOS), **Larken** (LKDOS, plus the Larken 256K RAMdisk), **AERCO**, the **Timex/Zebra FDD3000** (running TOS, the Timex Operating System, on 3" Hitachi disks), and the older A&J Microdrive (wafer/stringy-floppy) tapes. A recurring newcomer question — "which disk system should I use and what's emulated?" — has a settled answer: there is **no disk-system emulator for the 2068 except FDD3000 under FUSE**, JLO DOS was supplied on a cartridge, and Larken DOS could uniquely drive Larken, Oliger, or AERCO hardware. David Anderson's timexsinclair.com "Disk Drive Systems and Mass Storage" pages and his Larken document scans on archive.org (archive.org/details/larken) are the standard starting references.

The biggest practical thread is **preservation**: David Anderson has been imaging large donated collections (Bob Swoger's ~200 Larken 5.25" disks via John Mobley; Paul Anderson's "Flip 'n' File" of Larken disks; Joe VandeZande's Zebra 3" disks) using a **Greaseweazle** flux reader. The group figured out the workflow over time: early on it produced huge 20MB SCP flux images that then needed multi-step conversion, but a Greaseweazle CLI upgrade let David image straight to compact ~380–400K raw .img byte streams, dramatically speeding things up. He then learned Python to write parsers that decode the JLO and Larken directory structures directly from disk images (e.g. working out Oliger's cylinder/offset directory math in the "Math help" thread), and extracted programs are uploaded to archive.org (zebra-fdd-disk-images, ts2068-software). For Zebra/TOS disks, the **TOMATO** command-line utility (from the FDD emulator site) can convert a TOS disk to a TAP file, though it can choke on hidden files or bad directory sectors.

On the **hardware** side, the consensus is that all these interfaces are rare, often kit-built (interface board + user-supplied drive, cables, enclosure, and power supply). **Willie Jones** has reverse-engineered and now sells **JLO clone boards** (A & B boards, plus a modified JLO printer board) on eBay, with help from Ralph McCrum — the practical answer for anyone who wants working Oliger hardware today. Common repair pitfalls surfaced: corroded Western Digital floppy-controller chips on Larken boards (symptom: drive spins continuously on power-up as if the cable were reversed), and the perennial unmarked-cable problem (which end is the red-stripe/Line 1 on JLO and Larken interfaces). Carl Miles has begun a project cloning the ZX Interface 1 (plus Wes Brzozowski's Interface Zero circuitry and David's Spectrum-ROM switcher) to get Sinclair Microdrives running on a 2068.

Still-open or limited items: there is no native 2068 disk emulation beyond FDD3000/FUSE; the **TS-Pico does not work with cartridges** (likely unsolvable due to missing control lines on the 2068 edge connector) and its printer support was a work-in-progress, though the Pico can coexist with a JLO system and you can quiet it with SAVE "tpi:tape". A&J Microdrive wafers are essentially unobtainable and the surviving media usually flakes apart. Sourcing 5.25"/3" drives and loaner 3" TOS disks for imaging remains an ongoing community ask.

## Key threads

- [Timex Disk Systems Overview?](https://ts2068.groups.io/g/main/message/942) ([#942 on groups.io](https://ts2068.groups.io/g/main/message/942)) — The best newcomer primer: lays out the competing JLO/Larken/AERCO/FDD3000 systems, confirms only FDD3000 is emulated (FUSE), and points to the timexsinclair.com mass-storage reference pages.
- [Zebra FDD 3" disk images](https://ts2068.groups.io/g/main/message/1153) ([#1153 on groups.io](https://ts2068.groups.io/g/main/message/1153)) — Documents the Greaseweazle/CPCDiskXP imaging of Zebra TOS disks and the TOMATO utility for converting TOS disks to TAP — the practical preservation workflow for 3" media.
- [A breakthrough!](https://ts2068.groups.io/g/main/message/916) ([#916 on groups.io](https://ts2068.groups.io/g/main/message/916)) — Marks the turning point where a Greaseweazle CLI upgrade enabled direct ~400K .img captures instead of 20MB flux files, making disk preservation fast and repeatable.
- [JLO Disk Boards & Printer Board](https://ts2068.groups.io/g/main/message/517) ([#517 on groups.io](https://ts2068.groups.io/g/main/message/517)) — Willie Jones's cloned JLO floppy and printer boards (sold on eBay) — the main way to obtain working Oliger disk hardware today.
- [Larken 256K RamDisk](https://ts2068.groups.io/g/main/message/1265) ([#1265 on groups.io](https://ts2068.groups.io/g/main/message/1265)) — Central reference thread for the Larken RAMdisk, its confusing schematic/edge-connector, and shared user experience and scans.
- [Math help, please :)](https://ts2068.groups.io/g/main/message/864) ([#864 on groups.io](https://ts2068.groups.io/g/main/message/864)) — Shows the group reverse-engineering John Oliger DOS's directory-entry structure (cylinder base + offset math) to parse files directly out of disk images.
- [Larken System Software](https://ts2068.groups.io/g/main/message/1412) ([#1412 on groups.io](https://ts2068.groups.io/g/main/message/1412)) — Captures the recurring hunt for Larken DOS/utility software and a key repair clue: corroded Western Digital controller chips causing the drive-spin-on-power-up fault.
- [TS-Pico](https://ts2068.groups.io/g/main/message/735) ([#735 on groups.io](https://ts2068.groups.io/g/main/message/735)) — Clarifies TS-Pico limits with disk/cartridge/printer setups — cartridge support likely unsolvable, but the Pico can coexist with a JLO system and be silenced via SAVE "tpi:tape".

## All threads (52)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| ⭐ [Larken 256K RamDisk](../threads/t/larken-256k-ramdisk-576.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/576) | 2022-06-28 | Neil C. |
| ⭐ [Using Larkin Disks on the T/S 2068](../threads/t/using-larkin-disks-on-the-t-s-2068-3672.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/3672) | 2023-06-07 | Adam Trionfo |
| ⭐ [Larken System Software](../threads/t/larken-system-software-450.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/450) | 2022-01-16 | David Anderson |
| ⭐ [First steps in getting Microdrives running on a TS2068...](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8607) | 2025-11-09 | Carl Miles |
| ⭐ [TS 2068 GAMES](../threads/t/ts-2068-games-5990.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5990) | 2024-02-19 | Greg Skuza |
| ⭐ [My review of the Willie Jones 2068 JLO disk system clone](../threads/t/my-review-of-the-willie-jones-2068-jlo-disk-system-clone-7242.md) | [19 💬](https://ts2068.groups.io/g/main/message/7242) | 2024-10-27 | RichJ |
| ⭐ [Math help, please :)](../threads/t/math-help-please-4222.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/4222) | 2023-09-05 | David Anderson |
| ⭐ [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/4111) | 2024-09-13 | Adam Trionfo |
| ⭐ [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3676) | 2023-06-08 | Willie Jones |
| ⭐ [A breakthrough!](../threads/t/a-breakthrough-3936.md) | [6 💬](https://ts2068.groups.io/g/main/message/3936) | 2023-06-30 | David Anderson |
| ⭐ [I give you Space War and Star Trek](../threads/t/i-give-you-space-war-and-star-trek-2239.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2239) | 2022-10-27 | David Anderson |
| ⭐ [Pinout of Oliger expansion board](../threads/t/pinout-of-oliger-expansion-board-583.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/583) | 2021-12-28 | David Anderson |
| ⭐ [Larken disk imaging is complete!](../threads/t/larken-disk-imaging-is-complete-3659.md) | [4 💬](https://ts2068.groups.io/g/main/message/3659) | 2023-05-30 | David Anderson |
| ⭐ [SMUG Digitizer Programs](../threads/t/smug-digitizer-programs-4017.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4017) | 2023-08-08 | David Anderson |
| ⭐ [JLO DIsk Boards A & B and Printer Interface](../threads/t/jlo-disk-boards-a-b-and-printer-interface-4081.md) | [4 💬](https://ts2068.groups.io/g/main/message/4081) | 2023-08-03 | Willie Jones |
| ⭐ [Larken 5 1/4 disk images from Bob Swoger](../threads/t/larken-5-1-4-disk-images-from-bob-swoger-3658.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3658) | 2023-06-01 | David Anderson |
| ⭐ [A bit of emulated Microdrive fun](../threads/t/a-bit-of-emulated-microdrive-fun-3041.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3041) | 2023-03-25 | Ryan Gray |
| ⭐ [Sektor 2068 Disk Editor Program](../threads/t/sektor-2068-disk-editor-program-6788.md) | [2 💬](https://ts2068.groups.io/g/main/message/6788) | 2024-07-18 | Adam Trionfo |
| ⭐ [A&J Micro Drive Manual Model 2000](../threads/t/a-j-micro-drive-manual-model-2000-1645.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1645) | 2022-06-19 | Willie Jones |
| [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| [JLO Disk Interface](../threads/t/jlo-disk-interface-384.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/384) | 2022-01-28 | Willie Jones |
| [Brother, can you spare a disk drive?](../threads/t/brother-can-you-spare-a-disk-drive-3396.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3396) | 2023-05-11 | David Anderson |
| [3” disks to borrow?](../threads/t/3-disks-to-borrow-547.md) | [9 💬](https://ts2068.groups.io/g/main/message/547) | 2021-12-18 | Neil C. |
| [Interesting EBay auction](../threads/t/interesting-ebay-auction-1308.md) | [9 💬](https://ts2068.groups.io/g/main/message/1308) | 2022-04-26 | Greg Skuza |
| [2068 with micro drive on ebay](../threads/t/2068-with-micro-drive-on-ebay-1259.md) | [9 💬](https://ts2068.groups.io/g/main/message/1259) | 2022-04-18 | David Anderson |
| [Out of Curiosity - TS 2068 Peripheral](../threads/t/out-of-curiosity-ts-2068-peripheral-7109.md) | [7 💬](https://ts2068.groups.io/g/main/message/7109) | 2024-10-02 | Thomas Hynes |
| [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-05 | Ricardo Calcagno |
| [A&J Microdrive](../threads/t/a-j-microdrive-821.md) | [6 💬](https://ts2068.groups.io/g/main/message/821) | 2022-02-22 | Jimmy Ipock |
| [Midwest TS Computer Fest Pictures?](../threads/t/midwest-ts-computer-fest-pictures-725.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/725) | 2022-02-08 | David Anderson |
| [JLO disk system in auction](../threads/t/jlo-disk-system-in-auction-359.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/359) | 2021-09-09 | David Anderson |
| [Interesting stuff on ftp.nvg.ntnu.no](../threads/t/interesting-stuff-on-ftp-nvg-ntnu-no-3554.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3554) | 2023-05-18 | David Anderson |
| [5.25 floppy drive for a Tandy 1000 HX](../threads/t/5-25-floppy-drive-for-a-tandy-1000-hx-8407.md) | [4 💬](https://ts2068.groups.io/g/main/message/8407) | 2025-08-19 | Christian Mann |
| [TS 2068, Larken disks and 1351 mouse](../threads/t/ts-2068-larken-disks-and-1351-mouse-7801.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7801) | 2025-02-22 | David Anderson |
| [Seeking Quad Density 5 1/4” and 3.5” drives](../threads/t/seeking-quad-density-5-1-4-and-3-5-drives-4020.md) | [3 💬](https://ts2068.groups.io/g/main/message/4020) | 2023-07-17 | joe.vandezande@gmail.com |
| [FDD disks successfully imaged](../threads/t/fdd-disks-successfully-imaged-2220.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2220) | 2022-10-25 | David Anderson |
| [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| [Is this worth bidding on? Timex FDD3000, no Timex Interface module included...](../threads/t/is-this-worth-bidding-on-timex-fdd3000-no-timex-interface-mo-832.md) | [3 💬](https://ts2068.groups.io/g/main/message/832) | 2022-02-21 | Scott Hardin |
| [A&J Microwaffer Cartridges](../threads/t/a-j-microwaffer-cartridges-7132.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/7132) | 2024-10-04 | Thomas Hynes |
| [Timex Abandons TS2000 Disk Drive; was: New Timex documents uploaded](../threads/t/timex-abandons-ts2000-disk-drive-was-new-timex-documents-upl-5011.md) | [2 💬](https://ts2068.groups.io/g/main/message/5011) | 2023-11-27 | Adam Trionfo |
| [JLO Hard drive interface (Oliger Disk Interface)](../threads/t/jlo-hard-drive-interface-oliger-disk-interface-308.md) | [2 💬](https://ts2068.groups.io/g/main/message/308) | 2021-08-16 | Willie Jones |
| [TS1510 cartridges.](../threads/t/ts1510-cartridges-7131.md) | [2 💬](https://ts2068.groups.io/g/main/message/7131) | 2024-10-26 | RichJ |
| Larkin 256K RamDisk | [1 💬](https://ts2068.groups.io/g/main/message/668) | 2022-01-18 | Willie Jones |
| Disk Drive Settings | [1 💬](https://ts2068.groups.io/g/main/message/492) | 2021-11-30 | Neil C. |
| A&J Micro Drive 2000 | [1 💬](https://ts2068.groups.io/g/main/message/1353) | 2022-04-30 | Willie Jones |
| JLO disk system review addendum | [1 💬](https://ts2068.groups.io/g/main/message/7243) | 2024-10-24 | RichJ |
| [Oy, anutter strange Old piece](../threads/t/oy-anutter-strange-old-piece-6169.md) | [4 💬](https://ts2068.groups.io/g/main/message/6169) | 2024-02-23 | Paul Holmgren |
| [Special Thanks to Jack Boatwright for the A&J Micro Drive Manual](../threads/t/special-thanks-to-jack-boatwright-for-the-a-j-micro-drive-ma-1633.md) | [2 💬](https://ts2068.groups.io/g/main/message/1633) | 2022-06-16 | Willie Jones |
| [HOLY FRIPX](../threads/t/holy-fripx-7048.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7048) | 2024-09-21 | Paul Holmgren |
| JLO disk system | [1 💬](https://ts2068.groups.io/g/main/message/7046) | 2024-09-19 | RichJ |
| LarKen Manual | [1 💬](https://ts2068.groups.io/g/main/message/3605) | 2023-05-22 | Paul Anderson |