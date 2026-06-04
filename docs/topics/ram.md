# RAM expansion & RAMdisk

*RAM expansion, memory packs, and RAMdisk solutions.*

**29 threads · 277 messages · 2022-01-18 → 2026-05-24**

RAM expansion on the Sinclair/Timex line comes with hard architectural limits, and the group spent a lot of energy mapping them. On the TS2068 the much-hyped "16MB" figure (256 banks of 64K) was real on paper but, as Ryan Gray and others concluded, marketing fluff — Timex's bank-switching scheme was flawed (Wes Brzozowski's "Mystery of the Missing 253" articles are the cited reference), no period buyer could afford it, and in practice the largest real-world expansions were the 256K Larken RamDisk and Claudius's externally-mapped 128K module, both of which map to the DOCK rather than using Timex's intended method. On the ZX81/TS1000 side the consensus is that the M1/A15 constraints, the odd memory map, and the D-file location make going past ~48K impractical (Claudius: expanding beyond 56K requires switching off the internal ROM), and the old Memotech 64K "ZX81 killer" pack could fry the machine.

The Larken 256K RamDisk is the single richest hardware thread: Neil C. shared collected magazine articles and (moiré-laden) screenshots, and a newcomer ("ChazzMan") undertook to reverse-engineer it onto a clean double-sided PCB, with David Anderson pointing out the schematic's confusing "no order" A0–A14 labeling and recommending straight-through (A0→A0) mapping for easier troubleshooting. That Larken design also seeded Eduardo Fuentes's "Real CP/M on TS-2068" board, which maps RAM in 8K chunks across the full 0–64K range (the ULA always reads HOME RAM for video, sidestepping the video-RAM conflict), with planned port-7 bank switching for up to 560KB; Gustavo Pane is writing the matching CP/M 2.2 implementation that fits the OS in ~16K of ROM/cartridge. Eduardo openly asked for a hardware partner (Claudius) to take it from protoboard to a finished PCB.

Several practical RAM-pack questions got firm answers. On the TS1500 + TS1016 16K pack, Carl Miles explained that Timex renamed the edge-connector signal RAMCS* to RAMRM: pulling RAMRM high relocates the internal RAM so the external pack and internal RAM coexist as 32K (with system variables landing in the external RAM), citing Syntax, the Boston Computer Society, and the final SYNC issue (V4N2). For WRX hi-res (Wilf Rigter's mod — "WR" + "X-16"), the group established you need static RAM mapped at the right place: stock dynamic RAM packs aren't WRX-compatible without modification, and Joe VandeZande and Greg Bennett noted the ZXpand+ builds the WRX mod in as standard. Tom Woods's battery-backed NVRAM board (32K/64K SRAM, bank-switchable via the TCC) resurfaced when RichJ sought to recover that old workflow; David and Ricardo clarified the Timex cartridge system is a run-from-cartridge mechanism, not a simple save/load store, so you can't just SAVE to it.

On modern hardware, the TS-Pico carries 512K each of SRAM and Flash, but Ricardo Calcagno repeatedly clarified the RP2040 itself can't touch that memory — the Pico only exposes one 64K (or 32K) block at a time to the 2068 as a ROM/EX-ROM pair or DOCK cartridge, so any banking is done by the Z80 side. Carl Miles's proposed "TS1560 Bus Expansion Unit" would add battery-backed 64K system RAM plus HRG-region RAM for bone-stock ZX81/TS1000/TS1500 machines without opening the case. Recurring lighter threads cover repurposing now-redundant ZX81 RAM packs (obsolete after internal 16K upgrades — ideas ranged from housing a ZXpand to shrinking the Pico/PicoVideo to SMD to fit inside one) and identifying mystery 64K packs (e.g. a dead dkTronics dK64 module). Open problems remain: a finished Larken clone PCB, a shipped Real-CP/M board, and a clean way to use the high 16K on Sinclair machines without M1 tricks.

## Key threads

- [Larken 256K RamDisk](https://ts2068.groups.io/g/main/message/1685) ([#1685 on groups.io](https://ts2068.groups.io/g/main/message/1685)) — Long-running effort to document and reverse-engineer the 256K Larken RamDisk onto a clean PCB; David's note on the schematic's A0-A14 mapping is the technical crux.
- [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) ([#4074 on groups.io](https://ts2068.groups.io/g/main/message/4074)) — Eduardo Fuentes's Larken-inspired RAM board mapping 8K chunks across 0-64K (up to 560KB) plus Gustavo Pane's matching CP/M 2.2 — the most ambitious RAM-expansion project.
- [TS1500 and 16k RAM pack](https://ts2068.groups.io/g/main/message/3521) ([#3521 on groups.io](https://ts2068.groups.io/g/main/message/3521)) — Carl Miles's clear RAMRM-vs-RAMCS* explanation of how the TS1500 lets internal RAM and the TS1016 pack coexist as 32K.
- [Good Morning and a strange question](https://ts2068.groups.io/g/main/message/4770) ([#4770 on groups.io](https://ts2068.groups.io/g/main/message/4770)) — Group consensus that the TS2068's '16MB' was real-but-impractical marketing, with the Brzozowski 'Missing 253' reference and the real 256K external limit.
- [TS-Pico Memory](https://ts2068.groups.io/g/main/message/6214) ([#6214 on groups.io](https://ts2068.groups.io/g/main/message/6214)) — Ricardo Calcagno explains the TS-Pico's 512K SRAM/Flash is banked into the 2068 (not the RP2040) — the definitive answer on modern RAM access.
- [16k ROM on a Zeddy](https://ts2068.groups.io/g/main/message/6685) ([#6685 on groups.io](https://ts2068.groups.io/g/main/message/6685)) — Settles what WRX hi-res RAM is — Wilf Rigter's static-RAM mod, why stock dynamic packs don't work, and that ZXpand+ builds it in.
- [NVRAM PCB made by Tom Woods](https://ts2068.groups.io/g/main/message/6913) ([#6913 on groups.io](https://ts2068.groups.io/g/main/message/6913)) — Battery-backed bank-switchable SRAM cartridge board, with docs links and the clarification that Timex cartridges run code rather than store saves.
- [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) ([#700 on groups.io](https://ts2068.groups.io/g/main/message/700)) — Claudius's working 128K external expansion derived from Superfo's Harlequin-clone board, demoed on video.

## All threads (29)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Larken 256K RamDisk](../threads/t/larken-256k-ramdisk-576.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/576) | 2022-06-29 | Neil C. |
| ⭐ [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [Slightly off topic… TS1000 Help](../threads/t/slightly-off-topic-ts1000-help-6651.md) [↳ #6665](https://ts2068.groups.io/g/main/message/6665) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/6651) | 2024-06-23 | Patrick Leclerc |
| ⭐ [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| ⭐ [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-12 | RichJ |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ [VCF Southwest](../threads/t/vcf-southwest-9396.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9396) | 2026-05-24 | Don Crawford |
| ⭐ [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Br](../threads/t/starting-to-design-a-ts1560-bus-expansion-unit-for-the-zx81--7715.md) | [9 💬](https://ts2068.groups.io/g/main/message/7715) | 2025-02-11 | David Anderson |
| ⭐ [TS1500 and 16k RAM pack](../threads/t/ts1500-and-16k-ram-pack-3517.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3517) | 2023-05-16 | Ryan Gray |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [TS-Pico Memory](../threads/t/ts-pico-memory-6213.md) | [4 💬](https://ts2068.groups.io/g/main/message/6213) | 2024-02-28 | Jeremiah Stoddard |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| ⭐ [follow up on ZX81 clone project](../threads/t/follow-up-on-zx81-clone-project-6770.md) | [2 💬](https://ts2068.groups.io/g/main/message/6770) | 2024-07-12 | RichJ |
| ⭐ [ZX81 Expanded Memory](../threads/t/zx81-expanded-memory-7996.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7996) | 2025-05-01 | Timothy Swenson |
| ⭐ 32K WRX compatible RAM for ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/6689) | 2024-06-25 | David Anderson |
| ⭐ 32K for the ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/9057) | 2026-03-03 | David Anderson |
| [Good Morning and a strange question](../threads/t/good-morning-and-a-strange-question-4769.md) | [16 💬](https://ts2068.groups.io/g/main/message/4769) | 2023-11-11 | Adam Trionfo |
| [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) [↳ #1993](https://ts2068.groups.io/g/main/message/1993) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1956) | 2022-09-12 | Kevin Dorff |
| [TIMEX SINCLAIR 1000 INTERFACES AT EBAY?](../threads/t/timex-sinclair-1000-interfaces-at-ebay-2107.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2107) | 2022-10-18 | Luis Alberto D'Ardis |
| [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| [Mystery zx81/TS1000 memory expansion](../threads/t/mystery-zx81-ts1000-memory-expansion-5380.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5380) | 2023-12-31 | François Lanciault |
| [Repurposing a ZX81 RAM pack](../threads/t/repurposing-a-zx81-ram-pack-6606.md) | [4 💬](https://ts2068.groups.io/g/main/message/6606) | 2024-06-24 | Ryan Gray |
| [ZX80 RAM pack](../threads/t/zx80-ram-pack-2971.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2971) | 2023-03-06 | Ryan Gray |
| Larkin 256K RamDisk | [1 💬](https://ts2068.groups.io/g/main/message/668) | 2022-01-18 | Willie Jones |
| [Memory calculator](../threads/t/memory-calculator-1991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1991) | 2022-09-11 | David Anderson |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |