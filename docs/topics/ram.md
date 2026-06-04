# RAM expansion & RAMdisk

*RAM expansion, memory packs, and RAMdisk solutions.*

**20 threads · 165 messages · 2022-01-18 → 2026-04-12**

RAM discussion on this list splits along two machine families. For the **ZX81/TS1000/TS1500**, the recurring theme is taming the classic 16K RAM pack and going beyond it. A clear answer emerged for the TS1500's quirk: Timex changed the edge-connector pin RAMCS* to RAMRM, and the TS1500's SCLD (not its ROM) handles relocating internal memory to 8000h-BFFFh so an external TS1016 sits in the normal 4000h-7FFFh space, giving 32K total (a couple of POKEs from the last SYNC issue, V4N2, are needed). The group also notes the TS1500 ROM differs from the TS1000 only for TS1510 cartridge auto-detection, not for RAM. Beyond the stock pack, members point to dkTronics 64K modules, WRX-compatible RAM, modern cheap 128K/512K SRAM bank-switching designs (Lee Hart), and Tim Swenson's effort to document the lesser-known memory areas (WRX16, font RAM, Nachbaur/Harder tricks). RAM-pack wobble is a running gag, and Ryan Gray's thread on repurposing now-redundant ZX81 RAM packs (housing a ZXpand or SD/joystick interface in the case) is a notable open idea.

For the **TS2068**, the practical ceiling for period external RAM was 256K, and crucially that RAM mapped into the DOCK rather than using Timex's own (flawed) planned expansion method. The consensus reference is Wes Brzozowski's multi-part 'mystery of the missing 253' article series, which David Anderson repeatedly cites to explain why Timex's 16MB BEU (Bus Expansion Unit) scheme never materialized. The Larken 256K RamDisk is the best-documented period peripheral discussed (Neil C. shared scans and schematics from Eric Johnson's disks), though its schematic and edge-connector wiring remain partly a 'mystery' and tricky to rework.

Modern projects are where the energy is. Eduardo Fuentes designed a Larken-inspired SRAM expansion board that maps fully into the 0-64K range in 8K chunks (the ULA always uses HOME RAM for display, sidestepping the video-RAM conflict), explicitly as the first step toward **real CP/M** on the 2068, with plans to bank up to ~560K via port 7. Tom Woods' battery-backed NVRAM cartridge (32K/64K SRAM in the cartridge port) is documented and blank PCBs were being reproduced. Carl Miles is designing a 'TS1560 Bus Expansion Unit' with battery-backed 64K and HRG-region RAM for the ZX81 family. On the modern-interface side, the TS-Pico carries 512K SRAM + 512K Flash that the Pico itself cannot read/write directly; instead it exposes one 64K/32K block at a time to the 2068 as ROM/EX-ROM or DOCK cartridge via 'tpi:' BASIC commands, enabling banked DCK images.

Still-open or fuzzy areas: the exact Larken schematic/edge-connector details, getting some ZX81 clone PCBs reliably working (RichJ's trouble with HM62256 SRAM grades and address-limiting resistor values), and whether old RAM packs are worth repurposing. People most active here: David Anderson (the go-to for documentation links to timexsinclair.com and archive.org), Carl Miles (hardware/SCLD expertise), Ricardo Calcagno (TS-Pico), Eduardo Fuentes (CP/M RAM board), Ryan Gray, Tim Swenson, and Neil C.

## Key threads

- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/635) ([#635 on groups.io](https://ts2068.groups.io/g/main/message/635)) — Eduardo Fuentes' Larken-inspired SRAM board mapping into 0-64K in 8K chunks, the foundation for real CP/M and ~560K banked RAM on the 2068.
- [Larken 256K RamDisk](https://ts2068.groups.io/g/main/message/1265) ([#1265 on groups.io](https://ts2068.groups.io/g/main/message/1265)) — The most detailed thread on the key period 2068 RAM-disk peripheral, with shared scans, schematics, and the unresolved edge-connector mysteries.
- [Good Morning and a strange question](https://ts2068.groups.io/g/main/message/814) ([#814 on groups.io](https://ts2068.groups.io/g/main/message/814)) — Establishes the practical 256K ceiling for 2068 external RAM (mapped to DOCK) and points to Wes Brzozowski's authoritative articles on Timex's flawed 16MB expansion plan.
- [TS1500 and 16k RAM pack](https://ts2068.groups.io/g/main/message/989) ([#989 on groups.io](https://ts2068.groups.io/g/main/message/989)) — Answers exactly how the TS1500 (via RAMRM and its SCLD) lets a TS1016 add up to 32K without conflict, with the POKEs and source citations.
- [NVRAM PCB made by Tom Woods](https://ts2068.groups.io/g/main/message/538) ([#538 on groups.io](https://ts2068.groups.io/g/main/message/538)) — Documents the battery-backed 32K/64K SRAM cartridge with archive links, plus Ricardo's TS-Pico workflow for an equivalent result.
- [TS-Pico Memory](../threads/t/latest-meeting-now-on-youtube-662.md) ([#662 on groups.io](https://ts2068.groups.io/g/main/message/662)) — Clear explanation that the TS-Pico's 512K SRAM is banked into the 2068 (not the Pico) as ROM/EX-ROM or DOCK via tpi: commands.
- [ZX81 Expanded Memory](https://ts2068.groups.io/g/main/message/321) ([#321 on groups.io](https://ts2068.groups.io/g/main/message/321)) — Tim Swenson's effort to document under-documented ZX81 memory uses (WRX16, fonts) plus Lee Hart on cheap modern bank-switching.
- [TS1560 Bus Expansion Unit (brainstorming)](https://ts2068.groups.io/g/main/message/377) ([#377 on groups.io](https://ts2068.groups.io/g/main/message/377)) — Carl Miles' modern interface design with battery-backed 64K system RAM and HRG-region RAM for the ZX81/TS1000/TS1500.

## All threads (20)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Larken 256K RamDisk](../threads/t/larken-256k-ramdisk-576.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/576) | 2022-06-28 | Neil C. |
| ⭐ [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| ⭐ [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Br](../threads/t/starting-to-design-a-ts1560-bus-expansion-unit-for-the-zx81--7715.md) | [9 💬](https://ts2068.groups.io/g/main/message/7715) | 2025-02-10 | David Anderson |
| ⭐ [TS1500 and 16k RAM pack](../threads/t/ts1500-and-16k-ram-pack-3517.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3517) | 2023-05-16 | Ryan Gray |
| ⭐ [TS-Pico Memory](../threads/t/ts-pico-memory-6213.md) | [4 💬](https://ts2068.groups.io/g/main/message/6213) | 2024-02-28 | Jeremiah Stoddard |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| ⭐ [follow up on ZX81 clone project](../threads/t/follow-up-on-zx81-clone-project-6770.md) | [2 💬](https://ts2068.groups.io/g/main/message/6770) | 2024-07-11 | RichJ |
| ⭐ [ZX81 Expanded Memory](../threads/t/zx81-expanded-memory-7996.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7996) | 2025-05-01 | Timothy Swenson |
| ⭐ 32K WRX compatible RAM for ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/6689) | 2024-06-25 | David Anderson |
| ⭐ 32K for the ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/9057) | 2026-03-02 | David Anderson |
| [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| [Good Morning and a strange question](../threads/t/good-morning-and-a-strange-question-4769.md) | [16 💬](https://ts2068.groups.io/g/main/message/4769) | 2023-11-11 | Adam Trionfo |
| [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-11 | RichJ |
| [Mystery zx81/TS1000 memory expansion](../threads/t/mystery-zx81-ts1000-memory-expansion-5380.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5380) | 2023-12-31 | François Lanciault |
| [Repurposing a ZX81 RAM pack](../threads/t/repurposing-a-zx81-ram-pack-6606.md) | [4 💬](https://ts2068.groups.io/g/main/message/6606) | 2024-06-24 | Ryan Gray |
| [ZX80 RAM pack](../threads/t/zx80-ram-pack-2971.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2971) | 2023-03-06 | Ryan Gray |
| Larkin 256K RamDisk | [1 💬](https://ts2068.groups.io/g/main/message/668) | 2022-01-18 | Willie Jones |
| [Memory calculator](../threads/t/memory-calculator-1991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1991) | 2022-09-11 | David Anderson |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |