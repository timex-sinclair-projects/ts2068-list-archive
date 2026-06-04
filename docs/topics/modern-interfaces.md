# Pico / modern interfaces (UnoDos, etc.)

*Modern interfaces and storage — UnoDos, Pico/RP2040 devices, divMMC/ZXMMC, SD-card solutions, USB adapters.*

**118 threads · 876 messages · 2021-08-04 → 2026-06-03**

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
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-26 | JEFFREY L BURRELL |
| ⭐ [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) 📎 | [53 💬](https://ts2068.groups.io/g/main/message/5417) | 2026-02-11 | Adam Trionfo |
| ⭐ [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) 📎 | [36 💬](https://ts2068.groups.io/g/main/message/306) | 2022-05-23 | JEFFREY L BURRELL |
| ⭐ [Tape Programs on the TS Pico](../threads/t/tape-programs-on-the-ts-pico-8807.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/8807) | 2025-12-25 | Paul Anderson |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [TSAnim: Full motion video on the T/S 2068 (all 4 frames of it)](../threads/t/tsanim-full-motion-video-on-the-t-s-2068-all-4-frames-of-it-7483.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/7483) | 2025-01-08 | Jon |
| ⭐ [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/6401) | 2024-04-12 | Ricardo Calcagno |
| ⭐ [TS Pico interface](../threads/t/ts-pico-interface-2304.md) | [16 💬](https://ts2068.groups.io/g/main/message/2304) | 2022-11-25 | Ricardo Calcagno |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-13 | Kevin |
| ⭐ [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) [↳ #3694](https://ts2068.groups.io/g/main/message/3694) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3676) | 2023-06-08 | Willie Jones |
| ⭐ [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| ⭐ [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7969) | 2026-06-03 | David Laffineuse |
| ⭐ [Raspberry Pi 4 Sinclair ZX81 Emulator](../threads/t/raspberry-pi-4-sinclair-zx81-emulator-9082.md) | [12 💬](https://ts2068.groups.io/g/main/message/9082) | 2026-03-31 | John Mobley |
| ⭐ [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| ⭐ [SE Basic on Timex 2068](../threads/t/se-basic-on-timex-2068-9365.md) | [11 💬](https://ts2068.groups.io/g/main/message/9365) | 2026-05-15 | Michael Hart |
| ⭐ [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-12 | RichJ |
| ⭐ [Wide video modes](../threads/t/wide-video-modes-8416.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8416) | 2025-08-28 | David Anderson |
| ⭐ [Quick Reference for TS Pico](../threads/t/quick-reference-for-ts-pico-5181.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/5181) | 2023-12-12 | Floppy Days Podcast - Ra |
| ⭐ [Elite without Lens Lock Tech?](../threads/t/elite-without-lens-lock-tech-798.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/798) | 2022-02-22 | Adam Trionfo |
| ⭐ [How to break out of VU-File to redirect to SDcard?](../threads/t/how-to-break-out-of-vu-file-to-redirect-to-sdcard-5095.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5095) | 2023-12-06 | Ryan Gray |
| ⭐ [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Br](../threads/t/starting-to-design-a-ts1560-bus-expansion-unit-for-the-zx81--7715.md) | [9 💬](https://ts2068.groups.io/g/main/message/7715) | 2025-02-11 | David Anderson |
| ⭐ [FuJinet](../threads/t/fujinet-7204.md) | [9 💬](https://ts2068.groups.io/g/main/message/7204) | 2024-10-15 | Floppy Days Podcast - Ra |
| ⭐ [A Bluetooth Multicart... for the Astrocade?](../threads/t/a-bluetooth-multicart-for-the-astrocade-8675.md) | [8 💬](https://ts2068.groups.io/g/main/message/8675) | 2025-10-26 | Adam Trionfo |
| ⭐ [New: How to use ZX Spectrum mode on your TS-Pico](../threads/t/new-how-to-use-zx-spectrum-mode-on-your-ts-pico-5444.md) | [8 💬](https://ts2068.groups.io/g/main/message/5444) | 2024-01-05 | David Anderson |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [TS2068 FujiNet](../threads/t/ts2068-fujinet-1328.md) | [7 💬](https://ts2068.groups.io/g/main/message/1328) | 2022-04-30 | thatoldnerd |
| ⭐ [TS Pico Script](../threads/t/ts-pico-script-7588.md) | [7 💬](https://ts2068.groups.io/g/main/message/7588) | 2025-01-25 | Jay Carlson |
| ⭐ [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| ⭐ [New FPGA Board](../threads/t/new-fpga-board-2362.md) | [6 💬](https://ts2068.groups.io/g/main/message/2362) | 2022-11-19 | JEFFREY L BURRELL |
| ⭐ [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-06 | Ricardo Calcagno |
| ⭐ [Coming soon-ish: OpenSpand (ZXpand) for the ZX81/TS1000](../threads/t/coming-soon-ish-openspand-zxpand-for-the-zx81-ts1000-9427.md) | [5 💬](https://ts2068.groups.io/g/main/message/9427) | 2026-05-27 | David Anderson |
| ⭐ [2068 and pico info](../threads/t/2068-and-pico-info-5363.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5363) | 2024-01-15 | RichJ |
| ⭐ [tzxduino](../threads/t/tzxduino-3126.md) | [4 💬](https://ts2068.groups.io/g/main/message/3126) | 2023-04-15 | larry lorenson |
| ⭐ [Problems loading .tap on TSPico](../threads/t/problems-loading-tap-on-tspico-9011.md) | [4 💬](https://ts2068.groups.io/g/main/message/9011) | 2026-01-31 | ricardo |
| ⭐ [TS-Pico Memory](../threads/t/ts-pico-memory-6213.md) | [4 💬](https://ts2068.groups.io/g/main/message/6213) | 2024-02-28 | Jeremiah Stoddard |
| ⭐ [TS Pico External Commands](../threads/t/ts-pico-external-commands-5255.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5255) | 2023-12-27 | Ricardo Calcagno |
| ⭐ [My first computer experience: Hangman (green screen terminal recreation with TS ](../threads/t/my-first-computer-experience-hangman-green-screen-terminal-r-9040.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9040) | 2026-02-24 | Jon |
| ⭐ [tsPico SD card follow up.](../threads/t/tspico-sd-card-follow-up-6484.md) | [3 💬](https://ts2068.groups.io/g/main/message/6484) | 2024-04-15 | RichJ |
| ⭐ [ZX-Wespi Nano Project - Replaces the RF Modulator and brings VGA Video and Netwo](../threads/t/zx-wespi-nano-project-replaces-the-rf-modulator-and-brings-v-8672.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8672) | 2025-10-24 | Carl Miles |
| ⭐ [SD Cart for the Timex 1000](../threads/t/sd-cart-for-the-timex-1000-1600.md) | [3 💬](https://ts2068.groups.io/g/main/message/1600) | 2022-06-16 | Adam Trionfo |
| ⭐ [Testing TS2068 Cartridge with PicoROM-28](../threads/t/testing-ts2068-cartridge-with-picorom-28-9198.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9198) | 2026-04-05 | Jon |
| ⭐ [TS-Pico helper](../threads/t/ts-pico-helper-6512.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6512) | 2024-04-29 | Ryan Gray |
| ⭐ [TS Pico and diagnostics ROM/DCK](../threads/t/ts-pico-and-diagnostics-rom-dck-5321.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5321) | 2023-12-27 | Ricardo Calcagno |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ [One more TS1000 Hi Res Game](../threads/t/one-more-ts1000-hi-res-game-9378.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9378) | 2026-05-15 | Don Crawford |
| ⭐ zx-wespi | [1 💬](https://ts2068.groups.io/g/main/message/2774) | 2023-01-31 | larry lorenson |
| ⭐ Using the divMMC to LOAD/SAVE a BASIC Program | [1 💬](https://ts2068.groups.io/g/main/message/675) | 2022-01-19 | Adam Trionfo |
| ⭐ Micropython versions and TS-Pico | [1 💬](https://ts2068.groups.io/g/main/message/7354) | 2024-11-29 | Ricardo Calcagno |
| ⭐ Sucessful replacement of AY-3-8912 with AY-3-8912A | [1 💬](https://ts2068.groups.io/g/main/message/3325) | 2023-04-26 | Ricardo Calcagno |
| [TS Pico Enclosure](../threads/t/ts-pico-enclosure-5213.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/5213) | 2023-12-23 | Jon |
| [Found a Timex Sinclair 2068](../threads/t/found-a-timex-sinclair-2068-7073.md) [↳ #7094](https://ts2068.groups.io/g/main/message/7094) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/7073) | 2024-10-02 | Thomas Hynes |
| [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) | [18 💬](https://ts2068.groups.io/g/main/message/7642) | 2025-02-03 | Adam Trionfo |
| [TS Pico documentation](../threads/t/ts-pico-documentation-4896.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4896) | 2023-11-21 | David Anderson |
| [Events and Organzations](../threads/t/events-and-organzations-5644.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5644) | 2024-02-26 | John Mobley |
| [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8334) | 2025-07-23 | Juan Noc |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday May 6](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-may-6520.md) | [8 💬](https://ts2068.groups.io/g/main/message/6520) | 2024-05-29 | David Anderson |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [TS PICO Mount, Save, Load](../threads/t/ts-pico-mount-save-load-7493.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7493) | 2025-01-22 | *** |
| [ts2068 - divMMC Future - Twister Board - 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) | [8 💬](https://ts2068.groups.io/g/main/message/334) | 2021-08-29 | Willie Jones |
| [ZX81 Joystick Plans?](../threads/t/zx81-joystick-plans-3025.md) | [7 💬](https://ts2068.groups.io/g/main/message/3025) | 2023-03-25 | Adam Trionfo |
| [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-06 | Scott Baker |
| [Testing my new TSPico and VGA video cards](../threads/t/testing-my-new-tspico-and-vga-video-cards-6687.md) | [7 💬](https://ts2068.groups.io/g/main/message/6687) | 2024-06-26 | JEFFREY L BURRELL |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [To: Daniel Santos.](../threads/t/to-daniel-santos-8372.md) | [7 💬](https://ts2068.groups.io/g/main/message/8372) | 2025-08-03 | RichJ |
| [Greetings from a Brit](../threads/t/greetings-from-a-brit-8278.md) [↳ #8293](https://ts2068.groups.io/g/main/message/8293) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8278) | 2025-07-07 | paul |
| [new T/S 2068 owner](../threads/t/new-t-s-2068-owner-3934.md) | [7 💬](https://ts2068.groups.io/g/main/message/3934) | 2023-06-30 | Floppy Days Podcast - Ra |
| [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| [Pico SD card](../threads/t/pico-sd-card-6436.md) | [6 💬](https://ts2068.groups.io/g/main/message/6436) | 2024-04-05 | David Anderson |
| [ts2068 Pico saving basic programs from cassette to micro SD card](../threads/t/ts2068-pico-saving-basic-programs-from-cassette-to-micro-sd--6390.md) | [6 💬](https://ts2068.groups.io/g/main/message/6390) | 2024-03-26 | Ricardo Calcagno |
| [TS1000 Composite mod](../threads/t/ts1000-composite-mod-279.md) [↳ #286](https://ts2068.groups.io/g/main/message/286) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/279) | 2021-08-04 | Jonathan Toy |
| [Flashing the ESP for ZX Wespi](../threads/t/flashing-the-esp-for-zx-wespi-2813.md) | [5 💬](https://ts2068.groups.io/g/main/message/2813) | 2023-02-09 | larry lorenson |
| [tsPico vs. ts2068, and my thoughts](../threads/t/tspico-vs-ts2068-and-my-thoughts-6463.md) | [5 💬](https://ts2068.groups.io/g/main/message/6463) | 2024-04-12 | Ricardo Calcagno |
| [TS-Pico and 2040 printer?](../threads/t/ts-pico-and-2040-printer-6352.md) | [5 💬](https://ts2068.groups.io/g/main/message/6352) | 2024-03-16 | David Anderson |
| [Two-Person Timex User Group Meeting](../threads/t/two-person-timex-user-group-meeting-8689.md) | [5 💬](https://ts2068.groups.io/g/main/message/8689) | 2025-10-30 | Adam Trionfo |
| [.WAV files](../threads/t/wav-files-6472.md) | [4 💬](https://ts2068.groups.io/g/main/message/6472) | 2024-04-12 | RichJ |
| [SAVE and LOAD cheat sheets](../threads/t/save-and-load-cheat-sheets-6445.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6445) | 2024-04-06 | RichJ |
| [My progress using the Pico](../threads/t/my-progress-using-the-pico-6425.md) | [4 💬](https://ts2068.groups.io/g/main/message/6425) | 2024-04-03 | RichJ |
| [ZX Microdrive replicas](../threads/t/zx-microdrive-replicas-8522.md) | [4 💬](https://ts2068.groups.io/g/main/message/8522) | 2025-09-21 | David Anderson |
| [TS-Pico DIY Build Notes](../threads/t/ts-pico-diy-build-notes-5305.md) | [4 💬](https://ts2068.groups.io/g/main/message/5305) | 2023-12-23 | Ricardo Calcagno |
| [HDMI out with TS Pico](../threads/t/hdmi-out-with-ts-pico-5184.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5184) | 2023-12-11 | Floppy Days Podcast - Ra |
| [Pico Video Question, Issue Any thoughts?](../threads/t/pico-video-question-issue-any-thoughts-7897.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7897) | 2025-03-31 | Thomas Hynes |
| [Did something stupid with TS2068 Extender and Twister/ROM/HDMI card](../threads/t/did-something-stupid-with-ts2068-extender-and-twister-rom-hd-5959.md) | [3 💬](https://ts2068.groups.io/g/main/message/5959) | 2024-02-09 | Dennis.g.brown |
| [Post TS Pico Overviews and Reviews Here](../threads/t/post-ts-pico-overviews-and-reviews-here-5371.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5371) | 2023-12-31 | Adam Trionfo |
| [A reference and a question](../threads/t/a-reference-and-a-question-7528.md) | [3 💬](https://ts2068.groups.io/g/main/message/7528) | 2025-01-09 | Ricardo Calcagno |
| [A Few Questions](../threads/t/a-few-questions-7177.md) | [3 💬](https://ts2068.groups.io/g/main/message/7177) | 2024-10-09 | Thomas Hynes |
| [My TS/Pico Arrives and Adam Smiles](../threads/t/my-ts-pico-arrives-and-adam-smiles-6861.md) | [2 💬](https://ts2068.groups.io/g/main/message/6861) | 2024-07-30 | Adam Trionfo |
| ["AI," the T/S 2068 and the TSPico](../threads/t/ai-the-t-s-2068-and-the-tspico-9060.md) | [2 💬](https://ts2068.groups.io/g/main/message/9060) | 2026-03-04 | Adam Trionfo |
| [How are things coming with the ability to store data files on the TSPico?](../threads/t/how-are-things-coming-with-the-ability-to-store-data-files-o-9047.md) | [2 💬](https://ts2068.groups.io/g/main/message/9047) | 2026-02-28 | David Ellis |
| [Building a Raspberry Pi Pico Powered ZX Spectrum - YouTube Video](../threads/t/building-a-raspberry-pi-pico-powered-zx-spectrum-youtube-vid-5831.md) | [2 💬](https://ts2068.groups.io/g/main/message/5831) | 2024-02-02 | Carl Miles |
| [TJ Ferreira video about the TS-Pico](../threads/t/tj-ferreira-video-about-the-ts-pico-5719.md) | [2 💬](https://ts2068.groups.io/g/main/message/5719) | 2024-01-19 | David Anderson |
| [Pico loading error](../threads/t/pico-loading-error-8339.md) | [2 💬](https://ts2068.groups.io/g/main/message/8339) | 2025-07-22 | RichJ |
| [Digital storage options for the TS-2068](../threads/t/digital-storage-options-for-the-ts-2068-1543.md) | [2 💬](https://ts2068.groups.io/g/main/message/1543) | 2022-06-05 | qwertyfan2000 |
| [Ts pico first impression](../threads/t/ts-pico-first-impression-5044.md) | [2 💬](https://ts2068.groups.io/g/main/message/5044) | 2023-12-05 | qwertyfan2000 |
| [Paul DeMelto, TS1000 donations.](../threads/t/paul-demelto-ts1000-donations-4706.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4706) | 2023-11-04 | *** |
| [TS_Pico firmware](../threads/t/ts-pico-firmware-8010.md) | [2 💬](https://ts2068.groups.io/g/main/message/8010) | 2025-05-03 | Kurt Hildebrant |
| [YouTube recording of Monday, March 7 meeting](../threads/t/youtube-recording-of-monday-march-7-meeting-956.md) | [2 💬](https://ts2068.groups.io/g/main/message/956) | 2022-03-11 | David Anderson |
| [ESPectrum](../threads/t/espectrum-6948.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6948) | 2024-08-20 | David Anderson |
| [TSPico beta testing and ZX81+38 clone](../threads/t/tspico-beta-testing-and-zx81-38-clone-6639.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6639) | 2024-06-13 | RichJ |
| Call for TS-Pico Beta testers | [1 💬](https://ts2068.groups.io/g/main/message/6638) | 2024-06-12 | David Anderson |
| TS 2068 Personal Color Computer Video Interface | [1 💬](https://ts2068.groups.io/g/main/message/6501) | 2024-04-17 | Jay Carlson |
| [All my games--please see explanation email from other day](../threads/t/all-my-games-please-see-explanation-email-from-other-day-6455.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6455) | 2024-04-06 | RichJ |
| Raspberry Pi Pico RGB to VGA converter | [1 💬](https://ts2068.groups.io/g/main/message/8623) | 2025-10-20 | David Anderson |
| [BackBit MicroSD Cart on my Atari 8-Bit Computer](../threads/t/backbit-microsd-cart-on-my-atari-8-bit-computer-1932.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1932) | 2022-09-01 | Adam Trionfo |
| I got my BackBit Cart | [1 💬](https://ts2068.groups.io/g/main/message/1877) | 2022-08-21 | Adam Trionfo |
| Addendum-to Danial Santos re; 2068 to monitor | [1 💬](https://ts2068.groups.io/g/main/message/8376) | 2025-08-02 | RichJ |
| Sunday's Meeting April 13, 2025 - Revisit the TS 2060 | [1 💬](https://ts2068.groups.io/g/main/message/7941) | 2025-04-15 | Thomas Hynes |
| USB Keyboard Interface for ZX Spectrum in development! | [1 💬](https://ts2068.groups.io/g/main/message/3923) | 2023-06-28 | Carl Miles |
| tsPico cheat corrections | [1 💬](https://ts2068.groups.io/g/main/message/7498) | 2025-01-04 | RichJ |
| [TS1510 new system and info on the ZX81NU build PCB I sent to you.](../threads/t/ts1510-new-system-and-info-on-the-zx81nu-build-pcb-i-sent-to-7497.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7497) | 2025-01-04 | RichJ |
| JLO disk system review addendum | [1 💬](https://ts2068.groups.io/g/main/message/7243) | 2024-10-24 | RichJ |
| [To David Anderson and Carl Miles.](../threads/t/to-david-anderson-and-carl-miles-6989.md) | [4 💬](https://ts2068.groups.io/g/main/message/6989) | 2024-09-07 | RichJ |
| [Ordered tsPico video card](../threads/t/ordered-tspico-video-card-8472.md) | [3 💬](https://ts2068.groups.io/g/main/message/8472) | 2025-09-16 | RichJ |
| [Late update: Special guests at Zoom meeting today](../threads/t/late-update-special-guests-at-zoom-meeting-today-4888.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/4888) | 2023-11-20 | David Anderson |
| spectrum ROM | [1 💬](https://ts2068.groups.io/g/main/message/6646) | 2024-06-15 | RichJ |
| TS-Pico Enclosure | [1 💬](https://ts2068.groups.io/g/main/message/5226) | 2023-12-12 | Richard Burt |
| Mutual Timex Hobby; was: Re: [TS-Pico] Problem .dck files | [1 💬](https://ts2068.groups.io/g/main/message/7300) | 2024-11-11 | Adam Trionfo |
| The PICO unit(s) Have arrived | [1 💬](https://ts2068.groups.io/g/main/message/7180) | 2024-10-09 | Thomas Hynes |