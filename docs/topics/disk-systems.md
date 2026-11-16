# Disk & floppy systems (Larken, AERCO, Oliger)

*Floppy/disk systems and interfaces — Larken, AERCO, Oliger, Zebra FDD, disk drives and their DOSes.*

**142 threads · 1038 messages · 2002-11-01 → 2026-09-16**

The TS2068 supported four distinct third-party floppy interfaces: Larken (US), John Oliger/JLO (US), AERCO (US), and the Timex Portugal FDD/FDD3000 sold in the US by Zebra Systems. All four used the WD1770 controller chip. Larken DOS came on a cartridge in separate variants — L3 (Larken), R3 (Ramex), O3 (Oliger), A3 (AERCO), and the later L3F — which made the DOS effectively interchangeable across hardware. The FDD3000 stood apart: it integrated 64K RAM, two RS232 UARTs, and a full TOS (Timex Operating System) that exposed drives, RS232 channels, and CP/M as file streams, all paged in via a small interface cartridge rather than the drive unit itself.

Modern group activity has concentrated on hardware revival and archiving. Willie Jones cloned and improved the JLO boards and continues to sell them to members. Eduardo Fuentes did the foundational JLO reverse-engineering a decade earlier. David Anderson archived Bob Swoger's Larken-formatted 5.25" disks with a Greaseweazle, while the Zebra FDD 3" disk images (imaged by Joe Vandezande with CPCDiskXP and Greaseweazle) became a sustained extraction project, with Gustavo Pane cataloguing titles and multiple members writing tools to unpack files. Neil Cohen and ChazzMan tackled Larken RamDisk hardware reconstruction from incomplete schematics. Tim Horner completed Larken LKDOS support in zmakebas-plus after Don Dindang supplied L3 and L3F ROM binaries, noting a known A8/A9 address-line swap in the published Larken cartridge schematic.

Reverse-engineering disk directory formats has been a recurring technical thread. David Anderson worked through the Oliger DOS cylinder/offset encoding with community help, and there has been ongoing cross-referencing between Larken DOS disassembly published in Sinc-Link newsletters and actual ROM dumps. The group consistently notes there is no disk system emulation for the 2068 in FUSE except partial FDD3000 support, which motivates the ongoing physical hardware revival. Two threads drifted into this topic from elsewhere: thread 230 (Carl Miles building an Interface Zero / ZX Interface 1 clone to get Microdrives working natively on the TS2068) and thread 1136 (a Tetris/assembler thread that ended with ZX Microdrive emulation discussion).

## Key threads

- [Zebra FDD 3" disk images](../threads/t/zebra-fdd-3-sk-images-2274.md) ([#2274 on groups.io](https://ts2068.groups.io/g/main/message/2274)) — Coordinated imaging of Joe Vandezande's Zebra FDD collection with Greaseweazle/CPCDiskXP, with extraction tools, program cataloguing, and community testing on real hardware.
- [Larken 256K RamDisk](../threads/t/larken-256k-ramdisk-576.md) ([#576 on groups.io](https://ts2068.groups.io/g/main/message/576)) — Deep hardware thread: reverse-engineering the RamDisk schematic from incomplete docs, rebuilding boards, and community debugging of the edge-connector decode logic.
- [Using Larken Disks on the T/S 2068](../threads/t/using-larkin-disks-on-the-t-s-2068-3672.md) ([#3672 on groups.io](https://ts2068.groups.io/g/main/message/3672)) — Practical getting-started thread covering Larken DOS cartridge variants, manual sources, and printer-interface commands, grounded in Willie Jones' hands-on demo.
- [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) ([#3676 on groups.io](https://ts2068.groups.io/g/main/message/3676)) — Comparative overview of all TS2068 disk systems; confirms no FUSE emulation except FDD3000 and points to David Anderson's reference pages.
- [My review of the Willie Jones 2068 JLO disk system clone](../threads/t/my-review-of-the-willie-jones-2068-jlo-disk-system-clone-7242.md) ([#7242 on groups.io](https://ts2068.groups.io/g/main/message/7242)) — First-hand user review of Willie's JLO clone boards, confirming real-world usability and sparking ongoing board orders from group members.
- [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) ([#4111 on groups.io](https://ts2068.groups.io/g/main/message/4111)) — Willie Jones announces successful JLO clone with improved layout; community discussion of expansion bus requirements and printer interface options.
- [Does anyone have the ROM for Larken LKDOS?](../threads/t/does-anyone-have-the-rom-for-larken-lkdos-9848.md) ([#9848 on groups.io](https://ts2068.groups.io/g/main/message/9848)) — Tim Horner recovers L3 and L3F ROM binaries to complete zmakebas-plus Larken support; also documents the A8/A9 swap in the published cartridge schematic.
- [Math help (Oliger DOS directory structure)](../threads/t/math-help-please-4222.md) ([#4222 on groups.io](https://ts2068.groups.io/g/main/message/4222)) — David Anderson reverse-engineers the Oliger DOS cylinder/offset encoding with community assistance, a prerequisite for parsing Oliger disk images.

## All threads (142)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Tetris for TS2068; was: Monitor And Dissembler TS2068?](../threads/t/tetris-for-ts2068-was-monitor-and-dissembler-ts2068-1189.md) 📎 | [54 💬](https://ts2068.groups.io/g/main/message/1189) | 2023-02-26 | Adam Trionfo |
| ⭐ [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| ⭐ [Larken 256K RamDisk](../threads/t/larken-256k-ramdisk-576.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/576) | 2022-06-28 | Neil C. |
| ⭐ [Using Larkin Disks on the T/S 2068](../threads/t/using-larkin-disks-on-the-t-s-2068-3672.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/3672) | 2023-06-07 | Adam Trionfo |
| ⭐ [Larken Ramdisk](../threads/t/larken-ramdisk-1002877.md) 📎 | [28 💬](https://archive.org/details/ts2068messages) | 2012-10-10 | pxx1_2000_32724 |
| ⭐ [First steps in getting Microdrives running on a TS2068...](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8607) | 2025-11-09 | Carl Miles |
| ⭐ [Larken System Software](../threads/t/larken-system-software-450.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/450) | 2022-01-16 | David Anderson |
| ⭐ [You must see this](../threads/t/you-must-see-this-4465.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4465) | 2023-10-21 | David Anderson |
| ⭐ [My review of the Willie Jones 2068 JLO disk system clone](../threads/t/my-review-of-the-willie-jones-2068-jlo-disk-system-clone-7242.md) | [19 💬](https://ts2068.groups.io/g/main/message/7242) | 2024-10-27 | RichJ |
| ⭐ [Math help, please :)](../threads/t/math-help-please-4222.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/4222) | 2023-09-05 | David Anderson |
| ⭐ [ZX Spectrum 128K vs TS2068](../threads/t/zx-spectrum-128k-vs-ts2068-1001186.md) | [18 💬](https://archive.org/details/ts2068messages) | 2007-01-24 | M. Emrah Oral |
| ⭐ [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/4111) | 2024-09-13 | Adam Trionfo |
| ⭐ [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| ⭐ [CP/M source available for the T/S2068?!](../threads/t/cp-m-source-available-for-the-t-s2068-3895.md) | [16 💬](https://ts2068.groups.io/g/main/message/3895) | 2023-06-29 | kevin.personal |
| ⭐ [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3676) | 2023-06-08 | Willie Jones |
| ⭐ [JLO Disk System](../threads/t/jlo-disk-system-1003379.md) 📎 | [15 💬](https://archive.org/details/ts2068messages) | 2012-11-22 | fuentesea |
| ⭐ [JLO Disk Interface](../threads/t/jlo-disk-interface-384.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/384) | 2022-01-28 | Willie Jones |
| ⭐ [Does anyone have the ROM for Larken LKDOS?](../threads/t/does-anyone-have-the-rom-for-larken-lkdos-9848.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/9848) | 2026-09-16 | Tim H |
| ⭐ [512kB cartridge](../threads/t/512kb-cartridge-1001060.md) | [10 💬](https://archive.org/details/ts2068messages) | 2006-12-13 | Jarek Adamski |
| ⭐ [FDD Zebra Technical manual](../threads/t/fdd-zebra-technical-manual-1003271.md) | [10 💬](https://archive.org/details/ts2068messages) | 2012-07-15 | pxx1_2000_32724 |
| ⭐ [TS2068 disk drive systems](../threads/t/ts2068-disk-drive-systems-1001489.md) | [10 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Timex |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [Oliger board](../threads/t/oliger-board-1002815.md) | [7 💬](https://archive.org/details/ts2068messages) | 2011-07-28 | sssteve5 |
| ⭐ [Larken Disk Interface Software](../threads/t/larken-disk-interface-software-1000764.md) | [6 💬](https://archive.org/details/ts2068messages) | 2005-11-13 | Paulo Leite |
| ⭐ [Using  a ZX Interface 1 with TS2068](../threads/t/using-a-zx-interface-1-with-ts2068-1002706.md) | [6 💬](https://archive.org/details/ts2068messages) | 2010-06-28 | Rich Mellor |
| ⭐ [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-05 | Ricardo Calcagno |
| ⭐ [A breakthrough!](../threads/t/a-breakthrough-3936.md) | [6 💬](https://ts2068.groups.io/g/main/message/3936) | 2023-06-30 | David Anderson |
| ⭐ [I give you Space War and Star Trek](../threads/t/i-give-you-space-war-and-star-trek-2239.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2239) | 2022-10-27 | David Anderson |
| ⭐ [SMUG Digitizer Programs](../threads/t/smug-digitizer-programs-4017.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4017) | 2023-08-08 | David Anderson |
| ⭐ [JLO DIsk Boards A & B and Printer Interface](../threads/t/jlo-disk-boards-a-b-and-printer-interface-4081.md) | [4 💬](https://ts2068.groups.io/g/main/message/4081) | 2023-08-03 | Willie Jones |
| ⭐ [Pinout of Oliger expansion board](../threads/t/pinout-of-oliger-expansion-board-583.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/583) | 2021-12-28 | David Anderson |
| ⭐ [Larken disk imaging is complete!](../threads/t/larken-disk-imaging-is-complete-3659.md) | [4 💬](https://ts2068.groups.io/g/main/message/3659) | 2023-05-30 | David Anderson |
| ⭐ [FDD/FDD3000 disk geometry](../threads/t/fdd-fdd3000-disk-geometry-1003989.md) 📎 | [3 💬](https://archive.org/details/ts2068messages) | 2018-05-26 | mariochapas |
| ⭐ [Additional info about the Millenia K disk interface for the TS2068](../threads/t/additional-info-about-the-millenia-k-disk-interface-for-the--1003373.md) | [3 💬](https://archive.org/details/ts2068messages) | 2012-09-28 | zxspectrum128 |
| ⭐ [Larken 5 1/4 disk images from Bob Swoger](../threads/t/larken-5-1-4-disk-images-from-bob-swoger-3658.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3658) | 2023-06-01 | David Anderson |
| ⭐ [JLO Disk extensions support added to zmakebas+](../threads/t/jlo-disk-extensions-support-added-to-zmakebas-9700.md) | [2 💬](https://ts2068.groups.io/g/main/message/9700) | 2026-08-20 | Tim H |
| ⭐ [A bit of emulated Microdrive fun](../threads/t/a-bit-of-emulated-microdrive-fun-3041.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3041) | 2023-03-25 | Ryan Gray |
| ⭐ [Oliger Board/RGB Output](../threads/t/oliger-board-rgb-output-1000785.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-09-23 | Paulo Leite |
| ⭐ [Sektor 2068 Disk Editor Program](../threads/t/sektor-2068-disk-editor-program-6788.md) | [2 💬](https://ts2068.groups.io/g/main/message/6788) | 2024-07-18 | Adam Trionfo |
| ⭐ [Using Larken and Oliger together](../threads/t/using-larken-and-oliger-together-1003363.md) | [1 💬](https://archive.org/details/ts2068messages) | 2012-09-25 | pxx1_2000_32724 |
| ⭐ [LARKEN Diskette to TAP  File Port Utility](../threads/t/larken-diskette-to-tap-file-port-utility-1000529.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-09-27 | hatulzabad |
| ⭐ [A&J Micro Drive Manual Model 2000](../threads/t/a-j-micro-drive-manual-model-2000-1645.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1645) | 2022-06-19 | Willie Jones |
| [New file uploaded to ts2068](../threads/t/new-file-uploaded-to-ts2068-1000940.md) [↳](../threads/t/new-file-uploaded-to-ts2068-1000940.md) | [55 💬](https://archive.org/details/ts2068messages) | 2019-08-03 | ts2068 |
| [Average age of group members](../threads/t/average-age-of-group-members-1001578.md) | [26 💬](https://archive.org/details/ts2068messages) | 2008-01-31 | Bill Loguidice |
| [ebay: Timex Sinclair 2068 Larken Disk Drive System w/ disks](../threads/t/ebay-timex-sinclair-2068-larken-disk-drive-system-w-disks-1002657.md) | [16 💬](https://archive.org/details/ts2068messages) | 2010-04-19 | zxbruno |
| [Timex Drives](../threads/t/timex-drives-1002601.md) | [16 💬](https://archive.org/details/ts2068messages) | 2010-03-28 | zniedzwiedz |
| [Oliger Public Domain disks](../threads/t/oliger-public-domain-disks-1002051.md) | [16 💬](https://archive.org/details/ts2068messages) | 2008-12-30 | Paul Anderson |
| [One big mistake timex made...‏](../threads/t/one-big-mistake-timex-made-1001476.md) [↳](../threads/t/one-big-mistake-timex-made-1001476.md) | [16 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| ["The Plotter" Newsletter Available](../threads/t/the-plotter-newsletter-available-1000362.md) [↳](../threads/t/the-plotter-newsletter-available-1000362.md) | [13 💬](https://archive.org/details/ts2068messages) | 2004-06-20 | Jack Boatwright |
| [Brother, can you spare a disk drive?](../threads/t/brother-can-you-spare-a-disk-drive-3396.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3396) | 2023-05-11 | David Anderson |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday Dec 4](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-dec-5082.md) [↳ #5091](https://ts2068.groups.io/g/main/message/5091) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/5082) | 2023-12-06 | Adam Trionfo |
| [VCFSW - Timex/Sinclair documentation and hardware](../threads/t/vcfsw-timex-sinclair-documentation-and-hardware-9441.md) | [10 💬](https://ts2068.groups.io/g/main/message/9441) | 2026-06-02 | David Anderson |
| [Anyone seen my Timex Sinclair 2065 Microdrive?](../threads/t/anyone-seen-my-timex-sinclair-2065-microdrive-5779.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/5779) | 2024-01-28 | Carl Miles |
| [George Orr's Disk Drives](../threads/t/george-orr-s-disk-drives-1001287.md) | [10 💬](https://archive.org/details/ts2068messages) | 2007-06-09 | Timex |
| [ZX / 2040 Printer Paper](../threads/t/zx-2040-printer-paper-1934.md) [↳ #1941](https://ts2068.groups.io/g/main/message/1941) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/1934) | 2022-09-05 | Willie Jones |
| [A&J Micro Drive interface](../threads/t/a-j-micro-drive-interface-1002412.md) 📎 | [9 💬](https://archive.org/details/ts2068messages) | 2009-08-13 | Rod H |
| [Zebra Copy?](../threads/t/zebra-copy-1002375.md) | [9 💬](https://archive.org/details/ts2068messages) | 2009-08-10 | Timex |
| [Interesting EBay auction](../threads/t/interesting-ebay-auction-1308.md) | [9 💬](https://ts2068.groups.io/g/main/message/1308) | 2022-04-26 | Greg Skuza |
| [Archiving: "More or Less" by Paul Bingham - Is it Archived?](../threads/t/archiving-more-or-less-by-paul-bingham-is-it-archived-931.md) [↳ #1010](https://ts2068.groups.io/g/main/message/1010) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/931) | 2022-03-14 | Adam Trionfo |
| [3” disks to borrow?](../threads/t/3-disks-to-borrow-547.md) | [9 💬](https://ts2068.groups.io/g/main/message/547) | 2021-12-18 | Neil C. |
| [Timex FDD with other drives (Re: Digest Number 69)](../threads/t/timex-fdd-with-other-drives-re-digest-number-69-1000161.md) | [8 💬](https://archive.org/details/ts2068messages) | 2003-02-12 | Jarek Adamski |
| [Out of Curiosity - TS 2068 Peripheral](../threads/t/out-of-curiosity-ts-2068-peripheral-7109.md) | [7 💬](https://ts2068.groups.io/g/main/message/7109) | 2024-10-02 | Thomas Hynes |
| [ZX Spectrum emulator for TS2068 and Timex FDD](../threads/t/zx-spectrum-emulator-for-ts2068-and-timex-fdd-1000439.md) | [7 💬](https://archive.org/details/ts2068messages) | 2004-07-21 | Jarek Adamski |
| [To: Daniel Santos.](../threads/t/to-daniel-santos-8372.md) | [7 💬](https://ts2068.groups.io/g/main/message/8372) | 2025-08-03 | RichJ |
| [A&J Microdrive](../threads/t/a-j-microdrive-821.md) | [6 💬](https://ts2068.groups.io/g/main/message/821) | 2022-02-22 | Jimmy Ipock |
| [DivIDE interface‏](../threads/t/divide-interface-1001513.md) | [6 💬](https://archive.org/details/ts2068messages) | 2008-01-09 | Timex |
| [Timex FDD on eBay (U.S. seller)](../threads/t/timex-fdd-on-ebay-u-s-seller-1003247.md) | [5 💬](https://archive.org/details/ts2068messages) | 2012-07-06 | zxspectrum128 |
| [Permissions obtained to share Timex material online](../threads/t/permissions-obtained-to-share-timex-material-online-1002418.md) [↳](../threads/t/permissions-obtained-to-share-timex-material-online-1002418.md) | [5 💬](https://archive.org/details/ts2068messages) | 2009-08-13 | zxbruno |
| [Looking for 3' drive](../threads/t/looking-for-3-drive-1001771.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-03-21 | zxbruno |
| [Interface 1](../threads/t/interface-1-1000844.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-02-10 | Jack Boatwright |
| [Hard Drive Interface](../threads/t/hard-drive-interface-1001508.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| [JLO disk system in auction](../threads/t/jlo-disk-system-in-auction-359.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/359) | 2021-09-09 | David Anderson |
| [Interesting stuff on ftp.nvg.ntnu.no](../threads/t/interesting-stuff-on-ftp-nvg-ntnu-no-3554.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3554) | 2023-05-18 | David Anderson |
| [dsk files](../threads/t/dsk-files-1000771.md) | [4 💬](https://archive.org/details/ts2068messages) | 2005-09-13 | mataron_a_kevin |
| [ZX  mirco drive interface to ts 2060](../threads/t/zx-mirco-drive-interface-to-ts-2060-1000414.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-07-10 | Jack Boatwright |
| [ZEBRA stuff](../threads/t/zebra-stuff-1002910.md) | [4 💬](https://archive.org/details/ts2068messages) | 2011-06-13 | pxx1_2000_32724 |
| [Portuguese Sinclair User](../threads/t/portuguese-sinclair-user-1000335.md) [↳](../threads/t/portuguese-sinclair-user-1000335.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-03-03 | Bruno Florindo |
| [Beta Disk Interface - Need System Disk](../threads/t/beta-disk-interface-need-system-disk-1002822.md) | [4 💬](https://archive.org/details/ts2068messages) | 2011-03-16 | jboatno41 |
| [5.25 floppy drive for a Tandy 1000 HX](../threads/t/5-25-floppy-drive-for-a-tandy-1000-hx-8407.md) | [4 💬](https://ts2068.groups.io/g/main/message/8407) | 2025-08-19 | Christian Mann |
| [Timex 2068 Peripherals](../threads/t/timex-2068-peripherals-1002068.md) [↳](../threads/t/timex-2068-peripherals-1002068.md) | [4 💬](https://archive.org/details/ts2068messages) | 2009-01-08 | Mauricio Impallari |
| [John Oliger information‏](../threads/t/john-oliger-information-1001613.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-03-28 | Adam Trionfo |
| [TS 2068, Larken disks and 1351 mouse](../threads/t/ts-2068-larken-disks-and-1351-mouse-7801.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7801) | 2025-02-22 | David Anderson |
| [***SPAM*** [ts2068] AMDEK Amdisk III](../threads/t/spam-ts2068-amdek-amdisk-iii-1001263.md) | [3 💬](https://archive.org/details/ts2068messages) | 2007-04-15 | Neil |
| [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| [Connector cable for LARKEN drives](../threads/t/connector-cable-for-larken-drives-1000964.md) | [3 💬](https://archive.org/details/ts2068messages) | 2006-06-25 | hatulzabad |
| [A&J Microwaffer Cartridges](../threads/t/a-j-microwaffer-cartridges-7132.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/7132) | 2024-10-04 | Thomas Hynes |
| [interface 1 and](../threads/t/interface-1-and-1000591.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-01-18 | Demetrius |
| [Voltage converter in Timex FDD 3](../threads/t/voltage-converter-in-timex-fdd-3-1000542.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-10-29 | Jarek Adamski |
| [FDD disks successfully imaged](../threads/t/fdd-disks-successfully-imaged-2220.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2220) | 2022-10-25 | David Anderson |
| [Oliger Disk System - Need Docs](../threads/t/oliger-disk-system-need-docs-1002843.md) | [3 💬](https://archive.org/details/ts2068messages) | 2011-04-20 | pxx1_2000_32724 |
| [Timex FDD 3000 emulator](../threads/t/timex-fdd-3000-emulator-1000270.md) | [3 💬](https://archive.org/details/ts2068messages) | 2003-10-28 | Jarek Adamski |
| [Byte-Back former owner - found :)](../threads/t/byte-back-former-owner-found-1002549.md) | [3 💬](https://archive.org/details/ts2068messages) | 2010-04-07 | zxbruno |
| [John Oliger disks](../threads/t/john-oliger-disks-1002183.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-04-06 | zxbruno |
| [Is this worth bidding on? Timex FDD3000, no Timex Interface module included...](../threads/t/is-this-worth-bidding-on-timex-fdd3000-no-timex-interface-mo-832.md) | [3 💬](https://ts2068.groups.io/g/main/message/832) | 2022-02-21 | Scott Hardin |
| [Seeking Quad Density 5 1/4” and 3.5” drives](../threads/t/seeking-quad-density-5-1-4-and-3-5-drives-4020.md) | [3 💬](https://ts2068.groups.io/g/main/message/4020) | 2023-07-17 | joe.vandezande |
| [Memory Upgrade and Disk or mass storage for 2068?](../threads/t/memory-upgrade-and-disk-or-mass-storage-for-2068-1001216.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-01-25 | John Von Draugr |
| [TS1510 cartridges.](../threads/t/ts1510-cartridges-7131.md) | [2 💬](https://ts2068.groups.io/g/main/message/7131) | 2024-10-26 | RichJ |
| [OS64?](../threads/t/os64-1001121.md) | [2 💬](https://archive.org/details/ts2068messages) | 2006-11-27 | William McBrine |
| [Eightone emulator](../threads/t/eightone-emulator-1001043.md) | [2 💬](https://archive.org/details/ts2068messages) | 2006-10-13 | Stephen Wenzler |
| [LarKen FDD](../threads/t/larken-fdd-1001019.md) | [2 💬](https://archive.org/details/ts2068messages) | 2006-08-02 | grey_six |
| [Timex FDD or ZEBRA VA.2 TOS.](../threads/t/timex-fdd-or-zebra-va-2-tos-1003765.md) | [2 💬](https://archive.org/details/ts2068messages) | 2015-10-10 | panegustavo |
| [Larken Disk System](../threads/t/larken-disk-system-1000642.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-05-27 | Eric Johnson |
| [Timex Floppy system](../threads/t/timex-floppy-system-1000641.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-03-21 | Eric Johnson |
| [DISK DRIVES -101](../threads/t/disk-drives-101-1003296.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-08-13 | pxx1_2000_32724 |
| [115200bps in Timex FDD 3000?](../threads/t/115200bps-in-timex-fdd-3000-1000588.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-12-22 | Jarek Adamski |
| [Larken Drive Cable issues (I think)](../threads/t/larken-drive-cable-issues-i-think-1003273.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-07-02 | pxx1_2000_32724 |
| [Timex FDD 3/3000 emulator](../threads/t/timex-fdd-3-3000-emulator-1000540.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-10-25 | Jarek Adamski |
| [Microdrives (was: Re: ts2068 relisted)](../threads/t/microdrives-was-re-ts2068-relisted-1003097.md) | [2 💬](https://archive.org/details/ts2068messages) | 2011-12-02 | Al Hartman |
| [Any progress on AERCO controller?](../threads/t/any-progress-on-aerco-controller-1000324.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-01-27 | Stephen Wenzler |
| [IDE harddisk simulation for Warajevo](../threads/t/ide-harddisk-simulation-for-warajevo-1000223.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-05-26 | Jarek Adamski |
| [Aerco](../threads/t/aerco-1002694.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-05-14 | Al Hartman |
| [LarKen Disk files](../threads/t/larken-disk-files-1000181.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-03-01 | grey_six |
| [Larken Issue](../threads/t/larken-issue-1002477.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-09-27 | pxx1_2000_32724 |
| [Timex Abandons TS2000 Disk Drive; was: New Timex documents uploaded](../threads/t/timex-abandons-ts2000-disk-drive-was-new-timex-documents-upl-5011.md) | [2 💬](https://ts2068.groups.io/g/main/message/5011) | 2023-11-27 | Adam Trionfo |
| [Disk Drive Speed; was: RE: One big mistake timex made...](../threads/t/disk-drive-speed-was-re-one-big-mistake-timex-made-1001518.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| [JLO Hard drive interface (Oliger Disk Interface)](../threads/t/jlo-hard-drive-interface-oliger-disk-interface-308.md) | [2 💬](https://ts2068.groups.io/g/main/message/308) | 2021-08-16 | Willie Jones |
| [OS64?](../threads/t/os64-1001120.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-11-27 | Al Hartman |
| [Timex FDD3 documentation](../threads/t/timex-fdd3-documentation-1001297.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-06-14 | Jarek Adamski |
| JLO disk system review addendum | [1 💬](https://ts2068.groups.io/g/main/message/7243) | 2024-10-24 | RichJ |
| [ZX1541 - new schematics and description, etc...](../threads/t/zx1541-new-schematics-and-description-etc-1000937.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-03-24 | Jarek Adamski |
| [Larken Ram-Disk](../threads/t/larken-ram-disk-1003870.md) | [1 💬](https://archive.org/details/ts2068messages) | 2016-05-21 | rjburt56 |
| [Need a LARKEN interface cable](../threads/t/need-a-larken-interface-cable-1003513.md) | [1 💬](https://archive.org/details/ts2068messages) | 2013-12-30 | Chatul he-Zibad |
| [Auctioning off Oliger disk drive system](../threads/t/auctioning-off-oliger-disk-drive-system-1000688.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-05-22 | doidy34 |
| [Larken Disk Formatting - 3inch disks](../threads/t/larken-disk-formatting-3inch-disks-1003293.md) | [1 💬](https://archive.org/details/ts2068messages) | 2012-07-10 | Marvio Santos |
| [ZX mirco drive interface to ts 2060](../threads/t/zx-mirco-drive-interface-to-ts-2060-1000428.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-08 | David Solly |
| [ROM for Timex Interfaace with ZX+3 compatibility](../threads/t/rom-for-timex-interfaace-with-zx-3-compatibility-1000185.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-03-02 | Jarek Adamski |
| [TIMEX FDD System. or ZEBRA System](../threads/t/timex-fdd-system-or-zebra-system-1000163.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-02-06 | gustavo_pane |
| [Zebra Disk Drive system](../threads/t/zebra-disk-drive-system-1000153.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-01-10 | doidy34 |
| [HDD in Timex FDD 3000](../threads/t/hdd-in-timex-fdd-3000-1000140.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-11-21 | Jarek Adamski |
| A&J Micro Drive 2000 | [1 💬](https://ts2068.groups.io/g/main/message/1353) | 2022-04-30 | Willie Jones |
| [disk interface](../threads/t/disk-interface-1001960.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-09-02 | Paul and Debbie Anderson |
| Larkin 256K RamDisk | [1 💬](https://ts2068.groups.io/g/main/message/668) | 2022-01-18 | Willie Jones |
| [Oliger disk drive i/f‏](../threads/t/oliger-disk-drive-i-f-1001523.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| Disk Drive Settings | [1 💬](https://ts2068.groups.io/g/main/message/492) | 2021-11-30 | Neil C. |
| [Disk Drive](../threads/t/disk-drive-1001281.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-06-04 | George Orr |
| [Oy, anutter strange Old piece](../threads/t/oy-anutter-strange-old-piece-6169.md) | [4 💬](https://ts2068.groups.io/g/main/message/6169) | 2024-02-23 | Paul Holmgren |
| [Larken Disk drive on Ebay](../threads/t/larken-disk-drive-on-ebay-1000121.md) | [3 💬](https://archive.org/details/ts2068messages) | 2002-11-01 | doidy34 |
| [HOLY FRIPX](../threads/t/holy-fripx-7048.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7048) | 2024-09-21 | Paul Holmgren |
| [Special Thanks to Jack Boatwright for the A&J Micro Drive Manual](../threads/t/special-thanks-to-jack-boatwright-for-the-a-j-micro-drive-ma-1633.md) | [2 💬](https://ts2068.groups.io/g/main/message/1633) | 2022-06-16 | Willie Jones |
| LarKen Manual | [1 💬](https://ts2068.groups.io/g/main/message/3605) | 2023-05-22 | Paul Anderson |
| JLO disk system | [1 💬](https://ts2068.groups.io/g/main/message/7046) | 2024-09-19 | RichJ |
| [TS2068 disk drive systems‏](../threads/t/ts2068-disk-drive-systems-1001504.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |