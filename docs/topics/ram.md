# RAM expansion & RAMdisk

*RAM expansion, memory packs, and RAMdisk solutions.*

**39 threads · 344 messages · 2004-07-06 → 2026-10-23**

The Larken 256K RAMdisk is the main RAM expansion the group has worked on. On the old Yahoo list in 2011-2012, Neil C. (posting as pxx1_2000_32724) built up a bare "1/4 MEG RAM-DISK" board found in Eric Johnson's parts. Rod H covered the practical details: components go on the smooth side, the board takes a 10-pin 1K-4.7K resistor pack, and 32K x 8 static RAM part numbers vary by maker, so it is best to socket them. Jack Boatwright explained the Larken DOS cartridges: L3 for the Larken interface, R3 for Ramex, O3 for Oliger and A3 for Aerco. In 2021-2022 Neil started a new groups.io thread on the RAMdisk. David Anderson posted PCB scans and a product page, and Claudius pointed to Jarek's documentation. ChazzMan began reverse-engineering the board for a reproduction. The schematic's "no order" address lines (A0-A14) were a known oddity, and David suggested wiring them straight through. The open problem was the decode logic, where the pin numbers on the schematic do not match the chip datasheets.

On the 2068 itself, several threads cleared up how much memory the machine really has. In 2006 William McBrine and others explained that it has 64K of address space but 48K of RAM, with ROM taking the rest. In 2023 David noted that real external expansions topped out at 256K mapped into the DOCK bank, not Timex's planned scheme. He pointed to Wes Brzozowski's articles on why that scheme was flawed. Ryan Gray worked out the arithmetic behind the manual's 16MB claim: 256 banks of 64K. Paul Holmgren recalled William Pederson of Wijup running 256K in 1987. Other designs in the record:

- Don Dindang's 128K interface (2014) mapped memory like the Spectrum +2/+3, and Eduardo Fuentes adapted ROMs for it.
- Eduardo's 2023 board for real CP/M maps RAM across the full 0-64K range in 8K chunks, with Larken-style port 7 bank switching planned. The ULA always displays from HOME RAM.
- Gustavo Pane's CP/M 2.2 puts the TPA, CCP, BDOS and CBIOS in the 64K DOCK bank, with Claudius offering to do the hardware.
- Tom Woods' battery-backed 32K/64K NVRAM cartridge, which RichJ asked about in 2024. David collected its manuals, and Paul Holmgren recalled using it heavily with Hot-Z.

David also cautioned that the cartridge system is not a save/load mechanism. The TS-Pico, as Ricardo Calcagno described, already maps 64K Flash/SRAM blocks onto the HOME ROM, EX-ROM and DOCK selects.

The newest thread (October 2026) is David's "RAM expansion for the 2068" proposal. Jon replied with a "Megabank" roadmap covering REU-style DMA transfers, about 58% of bus time free of SCLD display activity, and graphics acceleration. David leaned toward a revised PicoVideo with large RAM that bypasses the on-board video, possibly with a second RP2350 driving the address lines. Jon noted that QMI-interfaced PSRAM could give the needed speed. The scope is still undecided.

Many threads tagged here drifted in from the ZX81/TS1000/TS1500 side. Carl Miles explained that the TS1500 renamed RAMCS* to RAMRM, so a TS1016 pack sits at 4000-7FFF and internal RAM moves to 8000-BFFF. Standard packs are not WRX-compatible without modification. Greg Bennett and Joe VandeZande explained that WRX hi-res (from Wilf Rigter, whose 32K static RAM add-on was shared) needs static RAM and a pack mod, and that ZXpand+ has it built in. Claudius warned that going past 48K on a ZX81 is impractical and that the Memotech 64K pack could damage the machine. Martin "Silo" suggested a failed dkTronics 64K pack probably had a bad RAM chip. Carl's proposed TS1560 "Bus Expansion Unit" includes battery-backed 64K RAM with ROM-in-RAM and HRG regions. Several threads are only loosely on topic, including the Yahoo-archive, VCF and FDD3000 interface discussions.

## Key threads

- [Larken 256K RamDisk](https://ts2068.groups.io/g/main/message/1319) ([#1319 on groups.io](https://ts2068.groups.io/g/main/message/1319)) — The groups.io effort to document and reverse-engineer the Larken RAMdisk for a reproduction PCB, including the open questions about the address mapping and decode logic.
- [Larken Ramdisk](https://ts2068.groups.io/g/main/message/1673) ([#1673 on groups.io](https://ts2068.groups.io/g/main/message/1673)) — A 2011-2012 hands-on build of a bare Larken board, with assembly tips and the list of Larken DOS cartridge versions (L3/R3/O3/A3).
- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/689) ([#689 on groups.io](https://ts2068.groups.io/g/main/message/689)) — Eduardo Fuentes' Larken-inspired board that maps RAM across the full 64K for real CP/M, plus Gustavo Pane's CP/M 2.2 memory layout.
- [RAM expansion for the 2068](https://ts2068.groups.io/g/main/message/2) ([#2 on groups.io](https://ts2068.groups.io/g/main/message/2)) — The current proposal for a large RAM expansion, comparing a Megabank DMA roadmap with a PicoVideo-based approach.
- [Good Morning and a strange question](https://ts2068.groups.io/g/main/message/868) ([#868 on groups.io](https://ts2068.groups.io/g/main/message/868)) — Explains the manual's 16MB claim, the real 256K DOCK-mapped limit, and Timex's flawed expansion scheme.
- [NVRAM PCB made by Tom Woods](https://ts2068.groups.io/g/main/message/594) ([#594 on groups.io](https://ts2068.groups.io/g/main/message/594)) — Collects the documentation and first-hand recollections for Tom Woods' battery-backed 32K/64K NVRAM cartridge.
- [TS-2068 128K](https://ts2068.groups.io/g/main/message/1567) ([#1567 on groups.io](https://ts2068.groups.io/g/main/message/1567)) — Don Dindang's 128K interface with Spectrum +2/+3 style memory mapping, and Eduardo's matching ROM work.
- [How's your memory?](../threads/t/it-is-finished-2103.md) ([#2103 on groups.io](https://ts2068.groups.io/g/main/message/2103)) — Clarifies that the 2068 has 64K of address space but only 48K of RAM.
- [TS1500 and 16k RAM pack](https://ts2068.groups.io/g/main/message/1043) ([#1043 on groups.io](https://ts2068.groups.io/g/main/message/1043)) — Explains the TS1500 RAMRM change, the resulting memory map, and why standard packs do not work with WRX.
- [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Brainstorming Ideas](https://ts2068.groups.io/g/main/message/433) ([#433 on groups.io](https://ts2068.groups.io/g/main/message/433)) — Carl Miles' plan for a battery-backed 64K RAM expansion with ROM-in-RAM and HRG regions for the ZX81 family.

## All threads (39)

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
| ⭐ [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| ⭐ [follow up on ZX81 clone project](../threads/t/follow-up-on-zx81-clone-project-6770.md) | [2 💬](https://ts2068.groups.io/g/main/message/6770) | 2024-07-11 | RichJ |
| ⭐ [ZX81 Expanded Memory](../threads/t/zx81-expanded-memory-7996.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7996) | 2025-05-01 | Timothy Swenson |
| ⭐ 32K for the ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/9057) | 2026-03-02 | David Anderson |
| ⭐ 32K WRX compatible RAM for ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/6689) | 2024-06-25 | David Anderson |
| [Good Morning and a strange question](../threads/t/good-morning-and-a-strange-question-4769.md) | [16 💬](https://ts2068.groups.io/g/main/message/4769) | 2023-11-11 | Adam Trionfo |
| [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) [↳ #1993](https://ts2068.groups.io/g/main/message/1993) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1956) | 2022-09-12 | Kevin Dorff |
| [TIMEX SINCLAIR 1000 INTERFACES AT EBAY?](../threads/t/timex-sinclair-1000-interfaces-at-ebay-2107.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2107) | 2022-10-18 | Luis Alberto D'Ardis |
| [RAM expansion for the 2068](../threads/t/ram-expansion-for-the-2068-10021.md) | [7 💬](https://ts2068.groups.io/g/main/message/10021) | 2026-10-23 | David Anderson |
| [How's your memory?](../threads/t/how-s-your-memory-1000892.md) | [7 💬](https://archive.org/details/ts2068messages) | 2006-02-23 | James the Animal Tamer |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [Mystery zx81/TS1000 memory expansion](../threads/t/mystery-zx81-ts1000-memory-expansion-5380.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5380) | 2023-12-31 | François Lanciault |
| [Memory chips](../threads/t/memory-chips-1000903.md) | [5 💬](https://archive.org/details/ts2068messages) | 2006-02-28 | Senen Racki |
| [Repurposing a ZX81 RAM pack](../threads/t/repurposing-a-zx81-ram-pack-6606.md) | [4 💬](https://ts2068.groups.io/g/main/message/6606) | 2024-06-24 | Ryan Gray |
| [256K Memory Expansion](../threads/t/256k-memory-expansion-9564.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9564) | 2026-07-14 | Gus Lahoski |
| [ZX80 RAM pack](../threads/t/zx80-ram-pack-2971.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2971) | 2023-03-06 | Ryan Gray |
| [Memory Upgrade and Disk or mass storage for 2068?](../threads/t/memory-upgrade-and-disk-or-mass-storage-for-2068-1001216.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-01-25 | John Von Draugr |
| [Memory calculator](../threads/t/memory-calculator-1991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1991) | 2022-09-11 | David Anderson |
| Larkin 256K RamDisk | [1 💬](https://ts2068.groups.io/g/main/message/668) | 2022-01-18 | Willie Jones |
| [My idea for memory upgrade](../threads/t/my-idea-for-memory-upgrade-1000407.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-06 | Jarek Adamski |
| [Timex 16k Ram modules on ShopGoodWill](../threads/t/timex-16k-ram-modules-on-shopgoodwill-1004065.md) | [1 💬](https://archive.org/details/ts2068messages) | 2019-09-24 | bob099 |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |