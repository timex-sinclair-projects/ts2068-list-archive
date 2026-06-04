# Pico / modern interfaces (UnoDos, etc.)

*Modern interfaces and storage — UnoDos, Pico/RP2040 devices, divMMC/ZXMMC, SD-card solutions, USB adapters.*

**118 threads · 749 messages · 2021-08-04 → 2026-06-03**

The dominant story in this topic is the **TS-Pico**, the Raspberry Pi Pico/RP2040 SD-card interface that Ricardo Calcagno (Argentina) introduced in late 2022 and grew, with Gustavo Pane, David Anderson, Jeff Burrell and a dozen-strong dev team, into the group's flagship modern storage solution. The Pico is deliberately built around the TS2068's quirks (dual ROMs, DOCK cartridge, /ROSCS and /EX-ROM mapping) rather than just porting a Spectrum device, and it took inspiration from Dr Beep's PC-ZX. Its commands are cleverly embedded inside LOAD/SAVE/VERIFY strings (e.g. `LOAD "tpi:dir"`) so they never collide with the Timex OS — a design Kevin and others praised, while also wishing for shorter syntax (the rejected ideas: overloading keywords/tokens the way Microdrives and Timex Portugal did). A practical takeaway that recurs: directory listing must use LOAD, not SAVE, and the team admitted documentation errors on this. The project is open source on GitHub, ships with a customized TC2048 Spectrum ROM for Spectrum mode, supports virtual DCK cartridge mounting, and roughly 90% of its MicroPython firmware is user-editable (via Thonny/BOOTSEL UF2 drag-and-drop).

Several concrete bugs and limits were diagnosed and answered. A high-resolution (64-column) mode bug that François Lanciault found early was fixed by Gustavo in a revised ROM now shipping on most units, with a further firmware update planned to upgrade the remaining early ROMs; the consensus on `OUT 255,62` garbage is that hi-res needs OS64-aware BASIC (Zebra OS-64 cartridge or Timex Portugal BASIC-64), not just the port command. A reproducible "R Tape loading error" on very small saved BASIC programs was confirmed as a known Pico bug fixed in the unreleased beta (workaround: make the program slightly larger). Hardware questions were settled too: the slot/expansion board is feed-through with a 2068 bus at the rear, but mounting anything substantial inside the cartridge bay is impractical (Jeff: CPLDs alone are half-inch-plus and the bay is too thin), and the cartridge connector exposes the needed control signals but notably lacks /RESET and /NMI. Supporting projects surfaced repeatedly: Jon's resin-printed 2068-style Pico enclosure, Randy Kindig's community Quick Reference sheet, and the PicoVideo VGA board.

The other major modern interface is the **Spectrum divMMC / divIDE family**, which works on the 2068 only through a Twister board carrying a Spectrum ROM. The strongest cautionary lesson in the whole topic: plugging a divMMC Future directly into a bare 2068 (no Twister) can fry it — David Laffineuse's thread documented a dead Z80A, dead RAM and blown traces, ending with the board shipped to Carl Miles for repair. There's also a recurring 2068 power-supply caveat (the original 5V/1A regulator is marginal once modern interfaces draw current). divMMC loads TAP/TZX games instantly and has a Kempston port, but some copy-protected titles (Adam Trionfo's Elite/Lenslock saga) and certain custom loaders don't work, with .Z80/.SNA suggested as fallbacks.

A parallel thread runs through Jeff Burrell's **FPGA work** — a board that mirrors video writes to VGA, boots the 2068 as a Spectrum to run UnoDos or esxDOS, can masquerade as a CP/M-3 machine via LROS/AROS-compliant boot ROMs, and underpins his proposed "TS2060" successor. Andrew Owen's open-source **UnoDos** (unodos-wolf) and the Uno's 2068 machine config came up as esxDOS-family options, and a separate effort (thatoldnerd) is bringing the Atari-world **FujiNet** to Z80 machines via an FPGA parallel interface. Open questions that remained: whether the Pico could stream full-motion video frames fast enough (raw speed says yes, but core-allocation/design limits got in the way of Jon's TSAnim experiments), getting the Pico to act as an EEPROM burner, and adding RST-8 vector / serial / Ethernet-WiFi / Centronics integration in future firmware. Running native Python on the Z80 was firmly ruled out (memory and C-library barriers) — at best the 2068 could be a terminal for Python on the Pico.

## Key threads

- [Question about TS-Pico](https://ts2068.groups.io/g/main/message/5023) ([#5023 on groups.io](https://ts2068.groups.io/g/main/message/5023)) — Ricardo's detailed explanation of how the Pico decodes /ROSCS, /EX-ROM and HOME ROM accesses to remap ROMs — the clearest technical account of how the interface works.
- [tsPico sd card saves](https://ts2068.groups.io/g/main/message/6403) ([#6403 on groups.io](https://ts2068.groups.io/g/main/message/6403)) — Real troubleshooting of Pico save/load syntax, capturing the key gotcha that directory listing needs LOAD not SAVE, plus a corrected step-by-step checklist.
- [Shorter TS Pico Commands](https://ts2068.groups.io/g/main/message/6327) ([#6327 on groups.io](https://ts2068.groups.io/g/main/message/6327)) — Best discussion of the Pico command-syntax design — why commands are embedded in LOAD/SAVE strings to coexist with the Timex OS, plus Gustavo's multifunction-interface roadmap.
- [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) ([#874 on groups.io](https://ts2068.groups.io/g/main/message/874)) — Jeff Burrell's FPGA board booting the 2068 as a Spectrum to run UnoDos/esxDOS with 1MB SRAM — the deepest FPGA + alternate-DOS thread, and seed of the TS2060.
- [Issue with a TS 2068 (divMMC damage)](https://ts2068.groups.io/g/main/message/7973) ([#7973 on groups.io](https://ts2068.groups.io/g/main/message/7973)) — The cautionary case: a divMMC Future plugged in without a Twister killed the Z80/RAM/traces — the topic's strongest warning about Spectrum interfaces on the 2068.
- [Wide video modes](https://ts2068.groups.io/g/main/message/8417) ([#8417 on groups.io](https://ts2068.groups.io/g/main/message/8417)) — Answers the recurring OUT 255,62 garbage question — hi-res 64-column needs OS64-aware BASIC, and touches the Pico's open-source, FDD-style alternatives.
- [TS-Pico Expansion Board](https://ts2068.groups.io/g/main/message/4968) ([#4968 on groups.io](https://ts2068.groups.io/g/main/message/4968)) — Settles the hardware practicalities: the expansion board is feed-through with a rear 2068 bus, but the cartridge bay lacks room and the connector lacks /RESET and /NMI.
- [R Tape loading error after saving a BASIC program](https://ts2068.groups.io/g/main/message/8342) ([#8342 on groups.io](https://ts2068.groups.io/g/main/message/8342)) — Diagnoses the small-file Pico bug (fixed in unreleased beta) with a concrete workaround, and notes ~90% of the firmware is user-modifiable Python.

## All threads (118)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-02-01 | Adam Trionfo |
| ⭐ [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/5242) | 2024-01-07 | Carl Miles |
| ⭐ [T/S 2068 Power Supply Replacement](../threads/t/t-s-2068-power-supply-replacement-773.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/773) | 2022-02-23 | David Anderson |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-05 | David Anderson |
| ⭐ [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5478) | 2024-01-05 | David Anderson |
| ⭐ [That "Dragon Warrier-Looking" Game](../threads/t/that-dragon-warrier-looking-game-6243.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6243) | 2024-03-13 | Adam Trionfo |
| ⭐ [SE Basic on Timex 2068](../threads/t/se-basic-on-timex-2068-9365.md) | [11 💬](https://ts2068.groups.io/g/main/message/9365) | 2026-05-15 | Michael Hart |
| ⭐ [Sadness for Timex Computer Corp.](../threads/t/sadness-for-timex-computer-corp-1472.md) | [11 💬](https://ts2068.groups.io/g/main/message/1472) | 2022-05-23 | Adam Trionfo |
| ⭐ [Intel 8080 / Zilog Z80 Assembly Language](../threads/t/intel-8080-zilog-z80-assembly-language-8432.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8432) | 2025-09-07 | Adam Trionfo |
| ⭐ [A Bluetooth Multicart... for the Astrocade?](../threads/t/a-bluetooth-multicart-for-the-astrocade-8675.md) | [8 💬](https://ts2068.groups.io/g/main/message/8675) | 2025-10-26 | Adam Trionfo |
| ⭐ [A seasonal advert or two](../threads/t/a-seasonal-advert-or-two-5131.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5131) | 2023-12-08 | David Anderson |
| ⭐ [Timex Portugal documentary now with English subtitles](../threads/t/timex-portugal-documentary-now-with-english-subtitles-7702.md) | [8 💬](https://ts2068.groups.io/g/main/message/7702) | 2025-02-11 | David Anderson |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [High resolution scans of SYNC available](../threads/t/high-resolution-scans-of-sync-available-8858.md) | [7 💬](https://ts2068.groups.io/g/main/message/8858) | 2025-12-29 | David Anderson |
| ⭐ [A future project.](../threads/t/a-future-project-7518.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/7518) | 2025-01-08 | Christian Mann |
| ⭐ [Looks like Retro Games is coming out with a new "The Spectrum" computer later th](../threads/t/looks-like-retro-games-is-coming-out-with-a-new-the-spectrum-6977.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6977) | 2024-08-27 | Carl Miles |
| ⭐ [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| ⭐ [The Spectrum in the US](../threads/t/the-spectrum-in-the-us-5020.md) | [6 💬](https://ts2068.groups.io/g/main/message/5020) | 2023-11-29 | Ryan Gray |
| ⭐ [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| ⭐ [Printer Advice](../threads/t/printer-advice-9030.md) | [4 💬](https://ts2068.groups.io/g/main/message/9030) | 2026-02-11 | SuperMikeNJ |
| ⭐ [.WAV files](../threads/t/wav-files-6472.md) | [4 💬](https://ts2068.groups.io/g/main/message/6472) | 2024-04-12 | RichJ |
| ⭐ [Starting the upgrade to Adam's TS2068 - Power Supply and AY Stereo Sound](../threads/t/starting-the-upgrade-to-adam-s-ts2068-power-supply-and-ay-st-8691.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8691) | 2025-10-27 | Carl Miles |
| ⭐ [Timex related mention in article](../threads/t/timex-related-mention-in-article-5641.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5641) | 2024-01-16 | Charlie Day |
| ⭐ [Looks like folks are getting their ZX Spectrum Next (KS2) Kickstarter rewards...](../threads/t/looks-like-folks-are-getting-their-zx-spectrum-next-ks2-kick-5341.md) | [4 💬](https://ts2068.groups.io/g/main/message/5341) | 2023-12-29 | Carl Miles |
| ⭐ [Benchmarks](../threads/t/benchmarks-5077.md) | [4 💬](https://ts2068.groups.io/g/main/message/5077) | 2023-12-04 | Mark Scheck |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [Urgent: VCF Midwest tables](../threads/t/urgent-vcf-midwest-tables-9464.md) | [3 💬](https://ts2068.groups.io/g/main/message/9464) | 2026-06-03 | David Anderson |
| ⭐ [Defective 2068](../threads/t/defective-2068-9431.md) | [3 💬](https://ts2068.groups.io/g/main/message/9431) | 2026-05-27 | David Laffineuse |
| ⭐ [TS1500 cost reduction version Diagram](../threads/t/ts1500-cost-reduction-version-diagram-9393.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9393) | 2026-05-19 | Joao Diogo Ramos |
| ⭐ [TS1000/ZX81 books](../threads/t/ts1000-zx81-books-1881.md) | [3 💬](https://ts2068.groups.io/g/main/message/1881) | 2022-08-26 | Ryan Gray |
| ⭐ [Metagraphics and Timeblasters](../threads/t/metagraphics-and-timeblasters-3142.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3142) | 2023-04-16 | David Anderson |
| ⭐ [Simple Telephone System for the CoCoFEST!](../threads/t/simple-telephone-system-for-the-cocofest-6516.md) | [2 💬](https://ts2068.groups.io/g/main/message/6516) | 2024-05-01 | John Mobley |
| ⭐ [How are things coming with the ability to store data files on the TSPico?](../threads/t/how-are-things-coming-with-the-ability-to-store-data-files-o-9047.md) | [2 💬](https://ts2068.groups.io/g/main/message/9047) | 2026-02-28 | David Ellis |
| ⭐ [Updates for the 6 programs I posted to this site.](../threads/t/updates-for-the-6-programs-i-posted-to-this-site-6493.md) | [2 💬](https://ts2068.groups.io/g/main/message/6493) | 2024-04-15 | RichJ |
| ⭐ [ZX81 Games](../threads/t/zx81-games-6221.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6221) | 2024-03-01 | David Anderson |
| ⭐ [TS Pico and diagnostics ROM/DCK](../threads/t/ts-pico-and-diagnostics-rom-dck-5321.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5321) | 2023-12-27 | Ricardo Calcagno |
| ⭐ [6/6 meeting on YouTube](../threads/t/6-6-meeting-on-youtube-1630.md) | [2 💬](https://ts2068.groups.io/g/main/message/1630) | 2022-06-16 | David Anderson |
| ⭐ [Mastering Machine Code on Your ZX81](../threads/t/mastering-machine-code-on-your-zx81-1361.md) | [2 💬](https://ts2068.groups.io/g/main/message/1361) | 2022-05-02 | Adam Trionfo |
| ⭐ [PAL Software on my T/S 2068](../threads/t/pal-software-on-my-t-s-2068-676.md) | [2 💬](https://ts2068.groups.io/g/main/message/676) | 2022-01-23 | Adam Trionfo |
| ⭐ [A parts inventory program by Rich Jelen](../threads/t/a-parts-inventory-program-by-rich-jelen-7587.md) | [2 💬](https://ts2068.groups.io/g/main/message/7587) | 2025-01-25 | David Anderson |
| ⭐ TS Online User Group Meeting Sunday August 18 | [1 💬](https://ts2068.groups.io/g/main/message/6934) | 2024-08-16 | David Anderson |
| ⭐ TS Online User Group Meeting Monday April 6 | [1 💬](https://ts2068.groups.io/g/main/message/9158) | 2026-04-01 | David Anderson |
| ⭐ New ZX81 ROM - Extended BASIC | [1 💬](https://ts2068.groups.io/g/main/message/9015) | 2026-02-02 | Josef Jelinek |
| ⭐ Latest meetings are now YouTube | [1 💬](https://ts2068.groups.io/g/main/message/2390) | 2022-11-26 | David Anderson |
| ⭐ Some updates to TimexSinclair.com and other fun things | [1 💬](https://ts2068.groups.io/g/main/message/2373) | 2022-11-20 | David Anderson |
| ⭐ TS-Pico Enclosure | [1 💬](https://ts2068.groups.io/g/main/message/5226) | 2023-12-12 | Richard Burt |
| ⭐ ZIP Files may be a big security issue [↳ #3694](https://ts2068.groups.io/g/main/message/3694) | [1 💬](https://ts2068.groups.io/g/main/message/3761) | 2023-06-09 | John Mobley |
| ⭐ TS1510 cartridges | [1 💬](https://ts2068.groups.io/g/main/message/7363) | 2024-11-30 | RichJ |
| ⭐ TS Online User Group Meeting Sunday October 20 | [1 💬](https://ts2068.groups.io/g/main/message/7223) | 2024-10-16 | David Anderson |
| ⭐ ZX Destroyer | [1 💬](https://ts2068.groups.io/g/main/message/3326) | 2023-04-26 | larry lorenson |
| [Local Timex Users; was: I Have Unscanned Timex/Sinclair Books](../threads/t/local-timex-users-was-i-have-unscanned-timex-sinclair-books-87.md) 📎 | [56 💬](https://ts2068.groups.io/g/main/message/87) | 2022-06-08 | Adam Trionfo |
| [Demo Recording of Speech Synthesizer (2068)](../threads/t/demo-recording-of-speech-synthesizer-2068-1321.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/1321) | 2024-04-09 | Adam Trionfo |
| [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| [TS Pico Enclosure](../threads/t/ts-pico-enclosure-5213.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/5213) | 2023-12-23 | Jon |
| [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/6401) | 2024-04-12 | Ricardo Calcagno |
| [CP/M source available for the T/S2068?!](../threads/t/cp-m-source-available-for-the-t-s2068-3895.md) | [16 💬](https://ts2068.groups.io/g/main/message/3895) | 2023-06-29 | kevin.personal |
| [Timex Sinclair key thing](../threads/t/timex-sinclair-key-thing-8542.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/8542) | 2025-10-30 | Joao Diogo Ramos |
| [The Timex/Sinclair 1000 Merchandising Display](../threads/t/the-timex-sinclair-1000-merchandising-display-7942.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7942) | 2025-04-18 | Adam Trionfo |
| [Help with T/S 2068 Repair](../threads/t/help-with-t-s-2068-repair-6608.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6608) | 2024-05-30 | patrick.jl.leclerc |
| [New Member](../threads/t/new-member-267.md) [↳ #286](https://ts2068.groups.io/g/main/message/286) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/267) | 2021-08-04 | willie46151 |
| [Timex Sinclair Online User Group Meeting Sunday, May 19](../threads/t/timex-sinclair-online-user-group-meeting-sunday-may-19-6558.md) | [10 💬](https://ts2068.groups.io/g/main/message/6558) | 2024-05-15 | David Anderson |
| [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8334) | 2025-07-23 | Juan Noc |
| [T/S 2068 Type-In's](../threads/t/t-s-2068-type-in-s-20.md) | [9 💬](https://ts2068.groups.io/g/main/message/20) | 2021-09-01 | JEFFREY L BURRELL |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday Jan 1](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-jan-5378.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5378) | 2024-01-01 | David Anderson |
| [Spectrum demo/Kraftwerk cover](../threads/t/spectrum-demo-kraftwerk-cover-3030.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/3030) | 2023-03-25 | David Anderson |
| [1000, 1500, 2068 Font](../threads/t/1000-1500-2068-font-6834.md) | [7 💬](https://ts2068.groups.io/g/main/message/6834) | 2024-08-01 | David Anderson |
| [A terrible mistake..](../threads/t/a-terrible-mistake-9043.md) | [7 💬](https://ts2068.groups.io/g/main/message/9043) | 2026-02-28 | Christian Mann |
| [Westridge 2050 Modems](../threads/t/westridge-2050-modems-5823.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/5823) | 2024-02-26 | Paulo Leite |
| [Search in Dave's Website](../threads/t/search-in-dave-s-website-1899.md) | [7 💬](https://ts2068.groups.io/g/main/message/1899) | 2022-09-03 | David Anderson |
| [To: Daniel Santos.](../threads/t/to-daniel-santos-8372.md) | [7 💬](https://ts2068.groups.io/g/main/message/8372) | 2025-08-03 | RichJ |
| [Timex Computer Club card!](../threads/t/timex-computer-club-card-5187.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/5187) | 2023-12-11 | David Anderson |
| [Video inverter for TS1000](../threads/t/video-inverter-for-ts1000-6640.md) | [6 💬](https://ts2068.groups.io/g/main/message/6640) | 2024-06-14 | Greg Skuza |
| [Feb 5 meeting call for topics](../threads/t/feb-5-meeting-call-for-topics-5725.md) | [6 💬](https://ts2068.groups.io/g/main/message/5725) | 2024-02-02 | Adam Trionfo |
| [A breakthrough!](../threads/t/a-breakthrough-3936.md) | [6 💬](https://ts2068.groups.io/g/main/message/3936) | 2023-06-30 | David Anderson |
| [Kilozed: ZX81-Inspired Keycaps](../threads/t/kilozed-zx81-inspired-keycaps-9194.md) | [4 💬](https://ts2068.groups.io/g/main/message/9194) | 2026-04-06 | info |
| [Notorious RPG](../threads/t/notorious-rpg-4920.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4920) | 2023-11-21 | David Anderson |
| [Timex 1500](../threads/t/timex-1500-983.md) | [4 💬](https://ts2068.groups.io/g/main/message/983) | 2022-03-11 | Jack Boatwright |
| [Another TS2090 Joystick up on eBay](../threads/t/another-ts2090-joystick-up-on-ebay-7570.md) | [4 💬](https://ts2068.groups.io/g/main/message/7570) | 2025-01-22 | Carl Miles |
| [Timex Computer Holiday Programs](../threads/t/timex-computer-holiday-programs-8624.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8624) | 2025-10-20 | Adam Trionfo |
| [Quick question on a ZX-80](../threads/t/quick-question-on-a-zx-80-8346.md) | [3 💬](https://ts2068.groups.io/g/main/message/8346) | 2025-07-24 | Tim H |
| [The fireplace program](../threads/t/the-fireplace-program-5317.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5317) | 2023-12-24 | David Anderson |
| [TS Online User Group Meeting Monday February 3](../threads/t/ts-online-user-group-meeting-monday-february-3-7669.md) | [3 💬](https://ts2068.groups.io/g/main/message/7669) | 2025-02-03 | David Anderson |
| [ZX81NU ZX81 clone](../threads/t/zx81nu-zx81-clone-7118.md) [↳ #7094](https://ts2068.groups.io/g/main/message/7094) | [3 💬](https://ts2068.groups.io/g/main/message/7118) | 2024-10-02 | RichJ |
| [ZX81 manual cover art](../threads/t/zx81-manual-cover-art-2815.md) | [2 💬](https://ts2068.groups.io/g/main/message/2815) | 2023-02-09 | Ryan Gray |
| [Digital ZX81/TS1000 back porch mod for 2C184 or earlier ULA](../threads/t/digital-zx81-ts1000-back-porch-mod-for-2c184-or-earlier-ula-9061.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9061) | 2026-03-04 | RichJ |
| [For those looking for a challenge](../threads/t/for-those-looking-for-a-challenge-6465.md) | [2 💬](https://ts2068.groups.io/g/main/message/6465) | 2024-04-13 | David Anderson |
| [Event: Timex Sinclair User Group Meeting (First Monday) - Monday, February 2, 20](../threads/t/event-timex-sinclair-user-group-meeting-first-monday-monday--9008.md) | [2 💬](https://ts2068.groups.io/g/main/message/9008) | 2026-01-27 | Group Notification |
| [My Games](../threads/t/my-games-6449.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6449) | 2024-04-06 | RichJ |
| [General Vintage Computer Festival Rules](../threads/t/general-vintage-computer-festival-rules-6434.md) | [2 💬](https://ts2068.groups.io/g/main/message/6434) | 2024-04-04 | John Mobley |
| [Timex Sinclair Online User Group Meeting Sunday, March 17](../threads/t/timex-sinclair-online-user-group-meeting-sunday-march-17-6360.md) | [2 💬](https://ts2068.groups.io/g/main/message/6360) | 2024-03-16 | David Anderson |
| [Timex Sinclair Small-C Compiler on ebay](../threads/t/timex-sinclair-small-c-compiler-on-ebay-1887.md) | [2 💬](https://ts2068.groups.io/g/main/message/1887) | 2022-08-23 | Tim H |
| [Unbelievable facts](../threads/t/unbelievable-facts-8380.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8380) | 2025-08-07 | Ryan Gray |
| [Zoom meeting with Jeri Ellsworth](../threads/t/zoom-meeting-with-jeri-ellsworth-4708.md) | [2 💬](https://ts2068.groups.io/g/main/message/4708) | 2023-11-04 | David Anderson |
| [Instead of the WHAT IF how about WHAT IT DID and the Magic of Timex Sinclair Com](../threads/t/instead-of-the-what-if-how-about-what-it-did-and-the-magic-o-7901.md) | [2 💬](https://ts2068.groups.io/g/main/message/7901) | 2025-03-31 | Thomas Hynes |
| [there's Gold in them there archives](../threads/t/there-s-gold-in-them-there-archives-7515.md) | [2 💬](https://ts2068.groups.io/g/main/message/7515) | 2025-01-07 | Paul Holmgren |
| issues with HDMI | [1 💬](https://ts2068.groups.io/g/main/message/6951) | 2024-08-22 | Floppy Days Podcast - Ra |
| Reminder: User Group Meeting Monday July 1 | [1 💬](https://ts2068.groups.io/g/main/message/6719) | 2024-06-30 | David Anderson |
| [TSPico beta testing and ZX81+38 clone](../threads/t/tspico-beta-testing-and-zx81-38-clone-6639.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6639) | 2024-06-13 | RichJ |
| [Blue Screen of Life](../threads/t/blue-screen-of-life-6502.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6502) | 2024-04-17 | Jay Carlson |
| [All my games--please see explanation email from other day](../threads/t/all-my-games-please-see-explanation-email-from-other-day-6455.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6455) | 2024-04-06 | RichJ |
| Bob Swoger | [1 💬](https://ts2068.groups.io/g/main/message/2192) | 2022-10-21 | John Mobley |
| PCB repair soldering/unsoldering techniques | [1 💬](https://ts2068.groups.io/g/main/message/5998) | 2024-02-11 | RichJ |
| 10 print on the ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/8531) | 2025-09-21 | Tim H |
| Since Buffalo is our unofficial home | [1 💬](https://ts2068.groups.io/g/main/message/5726) | 2024-01-22 | Mark Scheck |
| Bresenham in z80, pass 3 [↳ #8293](https://ts2068.groups.io/g/main/message/8293) | [1 💬](https://ts2068.groups.io/g/main/message/8297) | 2025-07-08 | andydansby |
| Timex 1000 POS/Kiosk? | [1 💬](https://ts2068.groups.io/g/main/message/5093) | 2023-12-05 | Adam Trionfo |
| TS2068 update opinion | [1 💬](https://ts2068.groups.io/g/main/message/8013) | 2025-05-05 | Jay M |
| Reminder: TS Online User Group Meeting Sunday January 19 | [1 💬](https://ts2068.groups.io/g/main/message/7531) | 2025-01-15 | David Anderson |
| tsPico cheat corrections | [1 💬](https://ts2068.groups.io/g/main/message/7498) | 2025-01-04 | RichJ |
| Re sent | [1 💬](https://ts2068.groups.io/g/main/message/7244) | 2024-10-24 | RichJ |
| The PICO unit(s) Have arrived | [1 💬](https://ts2068.groups.io/g/main/message/7180) | 2024-10-09 | Thomas Hynes |
| [TS1000/1500/ZX81 power supply](../threads/t/ts1000-1500-zx81-power-supply-8385.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/8385) | 2025-09-16 | Carl Miles |
| [Reminder: Timex Sinclair Online User Group Meeting Sunday, Dec 17](../threads/t/reminder-timex-sinclair-online-user-group-meeting-sunday-dec-5230.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5230) | 2023-12-15 | Ryan Gray |
| [My experiences with the Bill Miller collection](../threads/t/my-experiences-with-the-bill-miller-collection-4901.md) | [5 💬](https://ts2068.groups.io/g/main/message/4901) | 2023-11-20 | Floppy Days Podcast - Ra |
| [ZX Spectrum Question](../threads/t/zx-spectrum-question-6635.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6635) | 2024-06-15 | Claudius |
| [ZX81 tape conversion walkthrough](../threads/t/zx81-tape-conversion-walkthrough-7294.md) | [4 💬](https://ts2068.groups.io/g/main/message/7294) | 2024-11-13 | Tim H |
| ISTUG TS2068 BBS | [1 💬](https://ts2068.groups.io/g/main/message/7004) | 2024-09-10 | Adam Trionfo |
| [For SALE Sinclair Digital Watch Kit (Hotz dram I'm gonna get rich)](../threads/t/for-sale-sinclair-digital-watch-kit-hotz-dram-i-m-gonna-get--7181.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7181) | 2024-10-10 | Paul Holmgren |