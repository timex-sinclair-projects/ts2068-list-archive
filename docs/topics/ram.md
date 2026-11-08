# RAM expansion & RAMdisk

*RAM expansion, memory packs, and RAMdisk solutions.*

**41 threads · 347 messages · 2004-07-06 → 2026-11-01**

The Larken 256K RAMdisk is the expansion the group has spent the most time on. In 2011-2012 Neil C. (posting as pxx1_2000_32724) was building a bare Larken board found among Eric Johnson's parts. Rod H answered the practical questions: components go on the smooth face, the 10-pin resistor pack has one leg bent out, part numbers for the 32K x 8 static RAMs vary by maker, and sockets are a good idea. Jack Boatwright listed the Larken DOS cartridge versions (L3, R3, O3 and A3 for the Larken, Ramex, Oliger and Aerco interfaces). From 2021 Neil restarted the subject on groups.io with screenshots of RAMdisk files from Eric's disks, and David Anderson posted PCB scans and a product page on timexsinclair.com. The open problem has been the schematic and edge-connector diagram. In 2022 ChazzMan began redrawing the board. David noted that address lines A0-A14 marked "no order" on the schematic are legitimate but advised wiring them straight through, and ChazzMan found the pin numbers in the decode logic did not match the chip datasheets.

The group also cleared up what the 2068 can address. In 2006 William McBrine and Fred M. explained that the machine has 48K of RAM in a 64K address space, not 64K of RAM. When Mark Scheck asked in 2023 about the manual's 16MB claim, David said the largest real external modules were 256K and mapped to the DOCK bank rather than using Timex's bank-switching scheme. He pointed to Wes Brzozowski's "Mystery of the Missing 253" articles on why that scheme was flawed. Ryan Gray worked it out as 256 banks of 64K, and Paul Holmgren recalled William Pederson running 256K in 1987. Other options came up as well. Tom Woods' battery-backed 32K/64K NVRAM board was documented on archive.org, and Paul used it with Hot-Z. Don Dindang designed a 128K interface for Spectrum +2/+3 memory mapping in 2014, and Eduardo Fuentes adapted ROMs for it. In 2023 Eduardo designed a Larken-inspired board that maps RAM over the whole 64K in 8K chunks, so the 2068 could run real CP/M. Gustavo Pane was writing the CP/M 2.2 BIOS, and Claudius agreed to do the PCB. Ricardo Calcagno explained how the TS-Pico maps Flash/SRAM blocks onto the HOME, EX-ROM and DOCK selects. In October 2026 David proposed a new RAM expansion. Jon replied with a "Megabank" roadmap covering DMA transfers and display-memory timing, and the discussion moved toward a revised PicoVideo with its own large RAM.

Many of the threads are about TS1000/ZX81 memory. Carl Miles explained that the TS1500 changed RAMCS* to RAMRM, so an external 16K pack sits at 4000-7FFF and pushes the internal RAM up to 8000-BFFF, with POKEs needed (Sync v4n2). Carl and Joe VandeZande explained that WRX hi-res needs static RAM or a modified RAM pack. Larry Lorenson typed in Wilf Rigter's WRX16 demo. Other threads looked at a dkTronics 64K pack that would not work and the Memotech 64K pack's switch limits. Carl planned a TS1560 expansion unit with battery-backed 64K, and Don Crawford's TS1510 clone with OpenSpand appeared at VCF Southwest. Several threads only touch RAM in passing, including a ZXzine post, the Mystery Interface FDD3000 identification, the TS1000 keyboard repair thread (a TS1016 RAM check) and RichJ's DivIDE questions.

## Key threads

- [Larken 256K RamDisk](https://ts2068.groups.io/g/main/message/1327) ([#1327 on groups.io](https://ts2068.groups.io/g/main/message/1327)) — The main groups.io thread on the Larken RAMdisk, covering documentation from Eric Johnson's disks and ChazzMan's attempt to redraw the schematic.
- [Larken Ramdisk](https://ts2068.groups.io/g/main/message/1681) ([#1681 on groups.io](https://ts2068.groups.io/g/main/message/1681)) — A 2011-2012 build of a bare Larken board, with Rod H's assembly tips and Jack Boatwright's list of Larken DOS versions.
- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/697) ([#697 on groups.io](https://ts2068.groups.io/g/main/message/697)) — Eduardo Fuentes' Larken-inspired board that maps 64K of RAM in 8K chunks so the 2068 can run real CP/M, with Gustavo Pane and Claudius.
- [Good Morning and a strange question](../threads/t/elite-876.md) ([#876 on groups.io](https://ts2068.groups.io/g/main/message/876)) — Explains the manual's 16MB figure, the real 256K ceiling for DOCK-mapped modules, and the flaws in Timex's bank-switching scheme.
- [RAM expansion for the 2068](https://ts2068.groups.io/g/main/message/10) ([#10 on groups.io](https://ts2068.groups.io/g/main/message/10)) — The 2026 proposal for a new RAM expansion, with Jon's Megabank/DMA roadmap and the turn toward a PicoVideo with its own RAM.
- [NVRAM PCB made by Tom Woods](https://ts2068.groups.io/g/main/message/602) ([#602 on groups.io](https://ts2068.groups.io/g/main/message/602)) — Documentation and first-hand use of Tom Woods' battery-backed 32K/64K NVRAM board.
- [TS-2068 128K](../threads/t/yet-another-timex-sinclair-newsletters-1575.md) ([#1575 on groups.io](https://ts2068.groups.io/g/main/message/1575)) — Don Dindang's interface for Spectrum 128K memory mapping, with Eduardo's adapted ROMs.
- [TS1500 and 16k RAM pack](https://ts2068.groups.io/g/main/message/1051) ([#1051 on groups.io](https://ts2068.groups.io/g/main/message/1051)) — How the TS1500's RAMRM line lets an external 16K pack coexist with internal RAM, and why WRX hi-res needs modified RAM.
- [Question about TS-Pico](https://ts2068.groups.io/g/main/message/850) ([#850 on groups.io](https://ts2068.groups.io/g/main/message/850)) — Ricardo Calcagno's explanation of how the TS-Pico maps Flash/SRAM onto the ROM, EX-ROM and DOCK selects.
- [How's your memory?](https://ts2068.groups.io/g/main/message/2111) ([#2111 on groups.io](https://ts2068.groups.io/g/main/message/2111)) — The basic answer that the 2068 has 48K of RAM in a 64K address space.

## All threads (41)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Larken 256K RamDisk](../threads/t/larken-256k-ramdisk-576.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/576) | 2022-06-28 | Neil C. |
| ⭐ [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| ⭐ [Larken Ramdisk](../threads/t/larken-ramdisk-1002877.md) 📎 | [28 💬](https://archive.org/details/ts2068messages) | 2012-10-10 | pxx1_2000_32724 |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [Slightly off topic… TS1000 Help](../threads/t/slightly-off-topic-ts1000-help-6651.md) [↳ #6665](https://ts2068.groups.io/g/main/message/6665) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/6651) | 2024-06-23 | Patrick Leclerc |
| ⭐ [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-11 | RichJ |
| ⭐ [TS-2068 128K](../threads/t/ts-2068-128k-1003565.md) | [9 💬](https://archive.org/details/ts2068messages) | 2019-08-03 | fuentesea |
| ⭐ [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Br](../threads/t/starting-to-design-a-ts1560-bus-expansion-unit-for-the-zx81--7715.md) | [9 💬](https://ts2068.groups.io/g/main/message/7715) | 2025-02-10 | David Anderson |
| ⭐ [VCF Southwest](../threads/t/vcf-southwest-9396.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9396) | 2026-05-24 | Don Crawford |
| ⭐ [TS1500 and 16k RAM pack](../threads/t/ts1500-and-16k-ram-pack-3517.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3517) | 2023-05-16 | Ryan Gray |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [TS2068 simple upgrade: 512kB RAM, 128kB PEROM](../threads/t/ts2068-simple-upgrade-512kb-ram-128kb-perom-1000751.md) | [5 💬](https://archive.org/details/ts2068messages) | 2005-08-14 | Jarek Adamski |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [TS-Pico Memory](../threads/t/ts-pico-memory-6213.md) | [4 💬](https://ts2068.groups.io/g/main/message/6213) | 2024-02-28 | Jeremiah Stoddard |
| ⭐ [ZX81 Expanded Memory](../threads/t/zx81-expanded-memory-7996.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7996) | 2025-05-01 | Timothy Swenson |
| ⭐ [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| ⭐ [follow up on ZX81 clone project](../threads/t/follow-up-on-zx81-clone-project-6770.md) | [2 💬](https://ts2068.groups.io/g/main/message/6770) | 2024-07-11 | RichJ |
| ⭐ 32K WRX compatible RAM for ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/6689) | 2024-06-25 | David Anderson |
| ⭐ Expanded memory usage: 2068 AISkill updates and a look at the Spectrum 128 and C | [1 💬](https://ts2068.groups.io/g/main/message/10079) | 2026-10-29 | Jon |
| ⭐ 32K for the ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/9057) | 2026-03-02 | David Anderson |
| [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) [↳ #1993](https://ts2068.groups.io/g/main/message/1993) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1956) | 2022-09-12 | Kevin Dorff |
| [Good Morning and a strange question](../threads/t/good-morning-and-a-strange-question-4769.md) | [16 💬](https://ts2068.groups.io/g/main/message/4769) | 2023-11-11 | Adam Trionfo |
| [TIMEX SINCLAIR 1000 INTERFACES AT EBAY?](../threads/t/timex-sinclair-1000-interfaces-at-ebay-2107.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2107) | 2022-10-18 | Luis Alberto D'Ardis |
| [RAM expansion for the 2068](../threads/t/ram-expansion-for-the-2068-10021.md) | [7 💬](https://ts2068.groups.io/g/main/message/10021) | 2026-10-23 | David Anderson |
| [How's your memory?](../threads/t/how-s-your-memory-1000892.md) | [7 💬](https://archive.org/details/ts2068messages) | 2006-02-23 | James the Animal Tamer |
| [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| [Mystery zx81/TS1000 memory expansion](../threads/t/mystery-zx81-ts1000-memory-expansion-5380.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5380) | 2023-12-31 | François Lanciault |
| [Memory chips](../threads/t/memory-chips-1000903.md) | [5 💬](https://archive.org/details/ts2068messages) | 2006-02-28 | Senen Racki |
| [Repurposing a ZX81 RAM pack](../threads/t/repurposing-a-zx81-ram-pack-6606.md) | [4 💬](https://ts2068.groups.io/g/main/message/6606) | 2024-06-24 | Ryan Gray |
| [Memory Upgrade and Disk or mass storage for 2068?](../threads/t/memory-upgrade-and-disk-or-mass-storage-for-2068-1001216.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-01-25 | John Von Draugr |
| [512K video playback test on TSPico](../threads/t/512k-video-playback-test-on-tspico-10093.md) | [2 💬](https://ts2068.groups.io/g/main/message/10093) | 2026-11-01 | Jon |
| [256K Memory Expansion](../threads/t/256k-memory-expansion-9564.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9564) | 2026-07-14 | Gus Lahoski |
| [ZX80 RAM pack](../threads/t/zx80-ram-pack-2971.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2971) | 2023-03-06 | Ryan Gray |
| [Memory calculator](../threads/t/memory-calculator-1991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1991) | 2022-09-11 | David Anderson |
| Larkin 256K RamDisk | [1 💬](https://ts2068.groups.io/g/main/message/668) | 2022-01-18 | Willie Jones |
| [My idea for memory upgrade](../threads/t/my-idea-for-memory-upgrade-1000407.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-06 | Jarek Adamski |
| [Timex 16k Ram modules on ShopGoodWill](../threads/t/timex-16k-ram-modules-on-shopgoodwill-1004065.md) | [1 💬](https://archive.org/details/ts2068messages) | 2019-09-24 | bob099 |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |