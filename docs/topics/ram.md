# RAM expansion & RAMdisk

*RAM expansion, memory packs, and RAMdisk solutions.*

**38 threads · 337 messages · 2004-07-06 → 2026-07-14**

On the TS2068 the RAM-expansion story is really about the DOCK bank. As David Anderson explained in 2023, Timex's advertised 16 MB ceiling (256 banks of 64K under the bank-switching scheme, per Ryan Gray) never existed in practice, and Wes Brzozowski's articles explain why the planned scheme was flawed. Real-world expansions topped out around 256K and mapped into the DOCK, the Larken 256K RAMdisk above all. Back in 2006 the Yahoo-era list had to settle the basics: the 2068 has 64K of address space, not 64K of RAM, and 48K of it is RAM. In 2005 Jarek Adamski proposed a cheap internal 512K SRAM plus 128K PEROM upgrade using 74-series logic, with Larken-compatible top-32K DOCK paging and EXROM paging for ZXVGS, while Jeff Burrell argued for an Altera CPLD mapper with 8K-granular DOCK mapping that he had already prototyped. The 2014–2019 Yahoo thread on Don Dindang's TS-2068 128K interface, which implements Spectrum +2/+3 memory paging, came with Eduardo Fuentes's AY-enabled ROM adaptations.

The Larken RAMdisk ties the two eras together. In 2011–2012 Neil C. (pxx1) was building a bare Larken board from Eric Johnson's parts drawer with no documentation; Rod H supplied build tips (sockets for the SRAMs, a 10-pin resistor pack), and Jack Boatwright listed the Larken DOS cartridge variants (L3, R3, O3 and A3 for the Larken, Ramex, Oliger and Aerco interfaces). In 2021–2022 Neil restarted the effort on groups.io. David posted scans of the RAMdisk PCB, and ChazzMan began reverse-engineering it for a new double-sided PCB. David advised wiring the "no order" address lines straight through, and the team ran into pin mismatches in the decode logic. In 2023 Eduardo Fuentes built on the Larken design with a board that maps RAM across the whole 0–64K space in 8K chunks (the SCLD always displays from HOME RAM), with port-7 banking planned for up to 560K. The goal is real CP/M, which Gustavo Pane is implementing (CP/M 2.2 with the TPA in the 64K DOCK bank and the HOME bank as a CBIOS extension); Claudius joined in 2024 to design the hardware.

The groups.io era also turned up battery-backed and non-volatile memory. RichJ's search for Tom Woods's 32K/64K NVRAM board led David to point at archived manuals (including in Nite-Times News docs). Paul Holmgren recalled running Hot-Z from it and using it to move tape libraries onto JLO disks. David explained that DOCK cartridges are run-only, not a save target. A large share of this topic is the ZX81/TS1000/TS1500 side: Carl Miles on the TS1500's RAMRM line and the POKEs needed for the TS1016 pack, WRX hi-res needing static RAM (Larry Lorenson's WRX16 type-in from SyncWare News, SPONZY on a 16K-ROM zeddy), a dkTronics 64K pack that would not work, Memotech pack warnings, and Carl's planned TS1560 expansion with battery-backed 64K.

Several threads only drifted in: the TS-Pico bank-mapping discussion, a mystery FDD3000 "Timex Interface" find that also turned up a Larken unit, the TS1000 keyboard and repair threads (because of a 16K upgrade check), the Yahoo-archive reminiscence prompted by the Larken scans, a VCF Southwest show-and-tell with OpenSpand and memory upgrades, a 2006 giveaway of 41256 DRAM chips that suited the QL better than the 2068, and RichJ's TCC cartridge and DivIDE/esxDOS questions.

## Key threads

- [Larken 256K RamDisk](https://ts2068.groups.io/g/main/message/1312) ([#1312 on groups.io](https://ts2068.groups.io/g/main/message/1312)) — groups.io-era effort by Neil C. and ChazzMan to document and reverse-engineer the Larken RAMdisk for a new PCB.
- [Larken Ramdisk](https://ts2068.groups.io/g/main/message/1666) ([#1666 on groups.io](https://ts2068.groups.io/g/main/message/1666)) — Yahoo-era (2011–12) attempt to assemble a bare Larken board from Eric Johnson's parts, with build tips and the L3/R3/O3/A3 Larken DOS variants.
- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/682) ([#682 on groups.io](https://ts2068.groups.io/g/main/message/682)) — Eduardo Fuentes's Larken-inspired board mapping RAM over the full 64K in 8K chunks, alongside Gustavo Pane's CP/M 2.2 implementation.
- [TS2068 simple upgrade: 512kB RAM, 128kB PEROM](https://ts2068.groups.io/g/main/message/2142) ([#2142 on groups.io](https://ts2068.groups.io/g/main/message/2142)) — Jarek Adamski's 2005 internal 512K SRAM/PEROM design and Jeff Burrell's CPLD-mapper counter-proposal.
- [TS-2068 128K](../threads/t/another-2-demos-for-ts2068-from-busysoft-1560.md) ([#1560 on groups.io](https://ts2068.groups.io/g/main/message/1560)) — Don Dindang's interface adding Spectrum +2/+3-style 128K memory paging to the 2068, with Eduardo's AY-enabled ROMs.
- [Good Morning and a strange question](https://ts2068.groups.io/g/main/message/861) ([#861 on groups.io](https://ts2068.groups.io/g/main/message/861)) — Explains the 16 MB marketing ceiling against the real 256K DOCK-mapped expansions, citing Wes Brzozowski's analysis.
- [NVRAM PCB made by Tom Woods](https://ts2068.groups.io/g/main/message/586) ([#586 on groups.io](https://ts2068.groups.io/g/main/message/586)) — Gathers the archived documentation and users' memories of Tom Woods's battery-backed 32K/64K NVRAM board.
- [How's your memory?](../threads/t/t-s-2068-cartridge-explorations-2096.md) ([#2096 on groups.io](https://ts2068.groups.io/g/main/message/2096)) — 2006 Yahoo-era clarification that the 2068 has 64K of address space but 48K of RAM.
- [TS1500 and 16k RAM pack](../threads/t/timex-computer-collection-video-was-re-timex-1510-cart-adapt-1036.md) ([#1036 on groups.io](https://ts2068.groups.io/g/main/message/1036)) — How the TS1500's RAMRM line and POKEs let a TS1016 pack coexist with internal RAM, plus WRX incompatibility of stock packs.
- [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Brainstorming Ideas](https://ts2068.groups.io/g/main/message/425) ([#425 on groups.io](https://ts2068.groups.io/g/main/message/425)) — Carl Miles's modern expansion design with battery-backed 64K RAM, ROM-in-RAM and HRG space for the ZX81 family.

## All threads (38)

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
| [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) [↳ #1993](https://ts2068.groups.io/g/main/message/1993) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1956) | 2022-09-12 | Kevin Dorff |
| [Good Morning and a strange question](../threads/t/good-morning-and-a-strange-question-4769.md) | [16 💬](https://ts2068.groups.io/g/main/message/4769) | 2023-11-11 | Adam Trionfo |
| [TIMEX SINCLAIR 1000 INTERFACES AT EBAY?](../threads/t/timex-sinclair-1000-interfaces-at-ebay-2107.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2107) | 2022-10-18 | Luis Alberto D'Ardis |
| [How's your memory?](../threads/t/how-s-your-memory-1000892.md) | [7 💬](https://archive.org/details/ts2068messages) | 2006-02-23 | James the Animal Tamer |
| [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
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