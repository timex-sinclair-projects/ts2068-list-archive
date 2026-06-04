# RAM expansion & RAMdisk

*RAM expansion, memory packs, and RAMdisk solutions.*

**29 threads · 160 messages · 2022-01-18 → 2026-05-25**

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
| ⭐ [A new book](../threads/t/a-new-book-9217.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/9217) | 2026-04-12 | David Anderson |
| ⭐ [CoCoFEST!](../threads/t/cocofest-3091.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3091) | 2023-05-16 | John Mobley |
| ⭐ [Timex Portugal documentary now with English subtitles](../threads/t/timex-portugal-documentary-now-with-english-subtitles-7702.md) | [8 💬](https://ts2068.groups.io/g/main/message/7702) | 2025-02-11 | David Anderson |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| ⭐ [VCF MW](../threads/t/vcf-mw-9418.md) | [6 💬](https://ts2068.groups.io/g/main/message/9418) | 2026-05-25 | David Anderson |
| ⭐ [The Spectrum in the US](../threads/t/the-spectrum-in-the-us-5020.md) | [6 💬](https://ts2068.groups.io/g/main/message/5020) | 2023-11-29 | Ryan Gray |
| ⭐ [Flyer/brochure for VCF Midwest](../threads/t/flyer-brochure-for-vcf-midwest-7983.md) | [5 💬](https://ts2068.groups.io/g/main/message/7983) | 2025-05-02 | David Anderson |
| ⭐ [Repurposing a ZX81 RAM pack](../threads/t/repurposing-a-zx81-ram-pack-6606.md) [↳ #6665](https://ts2068.groups.io/g/main/message/6665) | [4 💬](https://ts2068.groups.io/g/main/message/6606) | 2024-06-24 | Ryan Gray |
| ⭐ [50 Years of Text Games](../threads/t/50-years-of-text-games-1698.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1698) | 2022-06-30 | David Anderson |
| ⭐ [Timex Sinclair BASIC Interpreter](../threads/t/timex-sinclair-basic-interpreter-2295.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2295) | 2022-11-06 | tbaaron |
| ⭐ [Timex 1500 for Sale in Portugal?](../threads/t/timex-1500-for-sale-in-portugal-3501.md) | [3 💬](https://ts2068.groups.io/g/main/message/3501) | 2023-05-22 | Adam Trionfo |
| ⭐ [ZX81 Games](../threads/t/zx81-games-6221.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6221) | 2024-03-01 | David Anderson |
| ⭐ [Procrustean](../threads/t/procrustean-9058.md) | [2 💬](https://ts2068.groups.io/g/main/message/9058) | 2026-03-03 | Ryan Gray |
| ⭐ TS Online User Group Meeting Sunday August 18 | [1 💬](https://ts2068.groups.io/g/main/message/6934) | 2024-08-16 | David Anderson |
| ⭐ Timex hardware and books mentioned on | [1 💬](https://ts2068.groups.io/g/main/message/6773) | 2024-07-12 | qwertyfan2000 |
| ⭐ ZXIO V2 Experimenters Kit | [1 💬](https://ts2068.groups.io/g/main/message/6692) | 2024-06-25 | David Anderson |
| ⭐ Pico | [1 💬](https://ts2068.groups.io/g/main/message/6402) | 2024-03-27 | RichJ |
| [RPGs on T/S 2068?](../threads/t/rpgs-on-t-s-2068-4733.md) | [25 💬](https://ts2068.groups.io/g/main/message/4733) | 2023-11-13 | Adam Trionfo |
| [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1956) | 2022-09-12 | Kevin Dorff |
| [2068 Basic compiler / Assembler](../threads/t/2068-basic-compiler-assembler-663.md) | [7 💬](https://ts2068.groups.io/g/main/message/663) | 2022-01-18 | Willie Jones |
| [Chicago Classic Computing](../threads/t/chicago-classic-computing-2135.md) | [4 💬](https://ts2068.groups.io/g/main/message/2135) | 2022-10-20 | John Mobley |
| [Post TS Pico Overviews and Reviews Here](../threads/t/post-ts-pico-overviews-and-reviews-here-5371.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5371) | 2023-12-31 | Adam Trionfo |
| [Giant Cassette Tape Recorder](../threads/t/giant-cassette-tape-recorder-1124.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1124) | 2022-03-29 | Adam Trionfo |
| [2068 home brew cartridges](../threads/t/2068-home-brew-cartridges-6679.md) | [2 💬](https://ts2068.groups.io/g/main/message/6679) | 2024-06-24 | Jay M |
| My apologies! | [1 💬](https://ts2068.groups.io/g/main/message/2977) | 2023-03-07 | David Anderson |
| 32K WRX compatible RAM for ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/6689) | 2024-06-25 | David Anderson |
| Good news/schedulign conflict for Sunday 18th [↳ #1993](https://ts2068.groups.io/g/main/message/1993) | [1 💬](https://ts2068.groups.io/g/main/message/1999) | 2022-09-13 | David Anderson |
| [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-12 | RichJ |