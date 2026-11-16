# RAM expansion & RAMdisk

*RAM expansion, memory packs, and RAMdisk solutions.*

**41 threads · 347 messages · 2004-07-06 → 2026-11-01**

The Larken 256K RamDisk dominated RAM expansion discussion for the TS2068. Because Eric Johnson — the original Larken designer — left little documentation behind, the community spent years reconstructing assembly details: which side of the board carries the components, what resistor pack values and footprints to use, and which 32Kx8 SRAM chips are pin-compatible substitutes. By 2022 active reverse-engineering was under way, with members comparing the schematic's un-ordered address lines against chip datasheets and designing a double-sided PCB replica. DOS cartridge variant selection was also pinned down: L-3 for Larken, R-3 for Ramex, O3 for Oliger, and A3 for AERCO interfaces.

Battery-backed NVRAM boards from Tom Woods offered an alternative to volatile RAM expansion: a 32K or 64K SRAM module plugging into the TS2068's TCC connector, kept alive by a CMOS coin cell. Members who used these in period use (running Hot-Z, automating disk-library duplication) explained that BASIC programs require special preprocessing before residing in cartridge space — the cartridge system is not a save/load mechanism but a means to run pre-staged code, a distinction that tripped up returning users.

Several members designed more ambitious expansions. Jarek Adamski's 512K SRAM upgrade (2005) defined four bank configurations, one explicitly Larken-compatible, while Jeff Burrell proposed a CPLD alternative offering flexible 8K-granularity mapping. Eduardo Fuentes later built a bank-switched board that maps its RAM into every 8K chunk of the full 64K space to displace ROM and video RAM, enabling real CP/M — a thread that drifted in from the CP/M topic but whose technical heart is the RAM board design. Claudius demonstrated Don Dindang's 128K board running ZX Spectrum 128 demos on a TC2068. The group clarified that Timex's theoretical 16MB ceiling (256 banks × 64K) was a marketing artefact; practical expansions peaked at 256K–512K.

The TS-Pico brought 512K SRAM accessible to the TS2068's Z80 via bank switching (the RP2040 itself cannot address it directly), which Jon exploited to preload and play back full-screen video at up to 15 fps. Future work involves a reimagined Bus Expansion Unit — Jeff Burrell on hardware, Joe VandeZande on the 3D-printed enclosure — with Jon's Megabank proposal adding DMA transfer support and a path to external graphics acceleration via a revised PicoVideo board.

## Key threads

- [Larken 256K RamDisk](https://ts2068.groups.io/g/main/message/1697) ([#1697 on groups.io](https://ts2068.groups.io/g/main/message/1697)) — Reverse-engineering the Larken schematic, PCB replica design, edge-connector orientation, and address-line ordering across 40 messages.
- [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) ([#4074 on groups.io](https://ts2068.groups.io/g/main/message/4074)) — Eduardo Fuentes' bank-switched 8K-chunk RAM board that maps fully over ROM and video RAM to provide a flat 64K — drifted in from the CP/M topic.
- [Larken Ramdisk (Yahoo archive, early discussion)](https://archive.org/details/ts2068messages) ([archive.org](https://archive.org/details/ts2068messages)) — Build-time Q&A on component orientation, resistor packs, SRAM substitutes, and Larken/Ramex/Oliger/AERCO DOS cartridge variant selection.
- [NVRAM PCB made by Tom Woods](https://ts2068.groups.io/g/main/message/6915) ([#6915 on groups.io](https://ts2068.groups.io/g/main/message/6915)) — Battery-backed 32K/64K SRAM board for the TCC connector; clarified that BASIC programs need preprocessing before cartridge storage.
- [TS2068 simple upgrade: 512kB RAM, 128kB PEROM](https://archive.org/details/ts2068messages) ([archive.org](https://archive.org/details/ts2068messages)) — Jarek Adamski's 512K SRAM design with four bank configurations including Larken-compatible mode; Jeff Burrell's CPLD alternative discussed.
- [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) ([#700 on groups.io](https://ts2068.groups.io/g/main/message/700)) — Claudius demonstrated Don Dindang's 128K board running ZX Spectrum 128 demos on a TC2068.
- [TS-Pico Memory](https://ts2068.groups.io/g/main/message/6214) ([#6214 on groups.io](https://ts2068.groups.io/g/main/message/6214)) — Ricardo Calcagno explained that the TS-Pico's 512K SRAM is accessible to the TS2068 Z80 via bank switching, not to the RP2040 directly.
- [RAM expansion for the 2068](https://ts2068.groups.io/g/main/message/10026) ([#10026 on groups.io](https://ts2068.groups.io/g/main/message/10026)) — Jon's Megabank proposal for DMA-capable expanded RAM with graphics acceleration, connecting to the PicoVideo roadmap.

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