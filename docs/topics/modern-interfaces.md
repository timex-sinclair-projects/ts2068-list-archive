# Pico / modern interfaces (UnoDos, etc.)

*Modern interfaces and storage — UnoDos, Pico/RP2040 devices, divMMC/ZXMMC, SD-card solutions, USB adapters.*

**142 threads · 1060 messages · 2002-08-04 → 2026-06-13**

In the Yahoo era (2001–2019) the group's discussion of modern interfaces was mostly aspirational. Members repeatedly asked for SD-card storage, an Atari/Kempston joystick port, IDE/CF mass storage, and FPGA-based clones — but Timex-specific hardware was thin, with Larken's FDD essentially the only known disk system and most ZX Spectrum add-ons (divIDE, etc.) needing adaptation. Bruno's 2008 'Who knows how to build their own hardware' thread crystallized the wishlist, and side discussion clarified that the 2068's joystick is routed through the AY-3-8912 on port 31, not Kempston port 31 — so off-the-shelf Spectrum joystick hardware doesn't drop in without rewiring.

The groups.io era (2020→) is where almost all those wishes shipped. Jeff Burrell's FPGA work — the 2021 Video Upgrade Board that mirrors VRAM writes for VGA output, then the 2022 FPGA that boots a Spectrum ROM plus either UnoDos or esxDos in the right place — showed that a single FPGA cartridge could carry a modern DOS plus video, and the thread drew suggestions about Pi-Zero RGB2HDMI, ULAplus, and François Lanciault's plea to reuse Interface 1 / microdrive syntax for any new device. The defining project of the era is Ricardo Calcagno's TS-Pico, built around a Raspberry Pi Pico that snoops /ROSCS, /EX-ROM and home-ROM accesses to swap in a Pico-aware Spectrum ROM, virtual DCK cartridges, and SD-card LOAD/SAVE via the 'tpi:' prefix in BASIC strings. Around it grew a dev team (Ricardo, Gustavo Pane, Jeff Burrell, David Anderson, François Lanciault and others), an expansion board, Jon's resin-printed enclosure that pays homage to the 2068's industrial design, the PicoVideo companion board, ROM revisions that fixed an early high-resolution bug, and BASIC-side niceties: LOAD 'tpi:dir' for the directory, /TAP folder convention, and a beta firmware that can bitstream arbitrary blocks — the basis for Jon's TSAnim four-frame video player that runs on real 2068 hardware via the PicoVideo board.

The Spectrum-ecosystem bridge also matured. The Twister Board + Spectrum-ROM cartridge plus a divMMC 'just worked' once Adam had the right adapter (he plugged in his Edladdin All-Play stick and tested it the same afternoon), and a Greg/Andrew Owen sidebar in the Video Upgrade thread documented that the Uno's native core implements Spectrum SE — with DerbyPro / esxDOS / Chloe firmware and a 2068 machine config — closing a loop the Yahoo-era SE discussion had opened years earlier. The painful counterpoint surfaced in Adam's divMMC arc: erratic boot after multiple restarts, which Neil C. tracked back to a 1989 UPDATE article warning that the TS2068's 5V 1A regulator was speced for the original peripherals (2040 printer, dock carts) and that ~150,000 'former TS2068 users left the family' to regulator failures — exactly the kind of impedance-and-power mismatch the modern peripherals stress-test.

The other modern-interface arc is reusing legacy peripherals. The TS2050 modem thread (2024–2026) walks through converting Westridge 2050 modems into 8251-based serial ports — clipping the analog/pulse-dial UART and wiring a small RS232/TTL adapter (RX/TX/VCC/GND) to pins 3 and 19 of the 8251 — turning a dead-format modem into a usable serial interface that pairs with the modern Pico/divMMC stack and the BBS/VoIP experiments people are now doing. New-user threads ('Found a Timex Sinclair 2068', tsPico SD-card-saves, the long Hi-Z breakpoint debugging) show the support pattern: David and Ricardo walk newcomers through Spectrum-ROM mode, the SD-card /TAP folder, the TS-Pico LED blink rhythm as a diagnostic, and the small-but-real BASIC-side syntax differences from microdrive. The throughline across both eras is the same: the community kept asking for SD storage, a sane joystick port, a clean RGB/HDMI path and Spectrum compatibility, and in the 2020s a small group (Calcagno, Burrell, Pane, Anderson, Lanciault, Miles, Jon) actually delivered them in cartridge form.

## Key threads

- [Who knows how to build their own hardware...](../threads/t/who-knows-how-to-build-their-own-hardware-1001889.md) ([archive.org](https://archive.org/details/ts2068messages)) — 2008 Yahoo-era community wishlist — SD cards, Atari/Kempston joystick port, IDE/CF, FPGA clones. Frames everything that the groups.io era eventually shipped, and surfaces the 2068's AY/port-31 joystick quirk.
- [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) ([#874 on groups.io](https://ts2068.groups.io/g/main/message/874)) — Jeff Burrell's FPGA-on-2068 that boots a Spectrum ROM plus UnoDos or esxDos in the correct place — proof of concept that a modern DOS could ride into the 2068 on an FPGA cartridge. Also seeds the SD-card-system-for-1000/1500 request that Carl Miles's 1510 clone later answers.
- [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) ([#4981 on groups.io](https://ts2068.groups.io/g/main/message/4981)) — Ricardo Calcagno's full /MREQ/ROSCS/EX-ROM bank-mapping walkthrough — the definitive explanation of how the TS-Pico actually works, and the foundation for the OS-64-from-SD feature David explicitly requested.
- [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) ([#306 on groups.io](https://ts2068.groups.io/g/main/message/306)) — Jeff Burrell's FPGA-snoops-VRAM-writes-and-outputs-VGA project. Where Andrew Owen documents that the Uno's native core implements Spectrum SE — DerbyPro / esxDOS / Chloe firmware and a 2068 machine config — closing the Yahoo-era SE loop.
- [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) ([#639 on groups.io](https://ts2068.groups.io/g/main/message/639)) — Adam plugs a divMMC into a Twister Board with Spectrum ROM and S-video out, and it 'just works' — the first time a mainstream Spectrum SD-card interface ran natively on a 2068, plus Neil C.'s 1989 UPDATE article warning about the 5V 1A regulator that explains the boot flakiness.
- [TS Pico Enclosure](../threads/t/ts-pico-enclosure-5213.md) ([#5213 on groups.io](https://ts2068.groups.io/g/main/message/5213)) — Jon's resin-printed enclosure that mirrors the 2068's industrial design — David offers to bulk-order a batch. The TS-Pico ceases to be a bare PCB project.
- [TSAnim: Full motion video on the T/S 2068 (all 4 frames of it)](../threads/t/tsanim-full-motion-video-on-the-t-s-2068-all-4-frames-of-it-7483.md) ([#7483 on groups.io](https://ts2068.groups.io/g/main/message/7483)) — Jon's double-buffered video player running on real hardware via the TS-Pico + PicoVideo, and Ricardo's response that the latest TS-Pico beta firmware can bitstream arbitrary blocks — the strongest evidence that the modern-interface stack now does things native 2068 hardware couldn't.
- [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) ([#5417 on groups.io](https://ts2068.groups.io/g/main/message/5417)) — Two-year arc converting Westridge 2050 modems into 8251-based serial ports — clipping the analog/pulse-dial UART, wiring a 4-pin RS232/TTL adapter to pins 3 and 19. Reuses a dead-format peripheral as a clean modern serial port that pairs with the Pico/divMMC stack.
- [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) ([#6401 on groups.io](https://ts2068.groups.io/g/main/message/6401)) — RichJ's frustration debugging TS-Pico SD-card syntax — Ricardo corrects LOAD vs SAVE 'tpi:dir', walks the LED-blink-rhythm diagnostic. The clearest record of the support pattern the TS-Pico community runs day-to-day.
- [Found a Timex Sinclair 2068](../threads/t/found-a-timex-sinclair-2068-7073.md) ([#7073 on groups.io](https://ts2068.groups.io/g/main/message/7073)) — Thomas Hynes inherits a 2068 and is immediately pulled into the TS-Pico DevTeam orbit — Ricardo announces the team is ~12 people of developers/programmers/beta-testers. Best snapshot of how new owners get onboarded to the modern stack.

## All threads (142)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-25 | JEFFREY L BURRELL |
| ⭐ [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) 📎 | [53 💬](https://ts2068.groups.io/g/main/message/5417) | 2026-02-10 | Adam Trionfo |
| ⭐ [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) 📎 | [36 💬](https://ts2068.groups.io/g/main/message/306) | 2022-05-23 | JEFFREY L BURRELL |
| ⭐ [Tape Programs on the TS Pico](../threads/t/tape-programs-on-the-ts-pico-8807.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/8807) | 2025-12-25 | Paul Anderson |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [TSAnim: Full motion video on the T/S 2068 (all 4 frames of it)](../threads/t/tsanim-full-motion-video-on-the-t-s-2068-all-4-frames-of-it-7483.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/7483) | 2025-01-08 | Jon |
| ⭐ [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/6401) | 2024-04-11 | Ricardo Calcagno |
| ⭐ [ZX Spectrum 128K vs TS2068](../threads/t/zx-spectrum-128k-vs-ts2068-1001186.md) | [18 💬](https://archive.org/details/ts2068messages) | 2007-01-24 | M. Emrah Oral |
| ⭐ [TS Pico interface](../threads/t/ts-pico-interface-2304.md) | [16 💬](https://ts2068.groups.io/g/main/message/2304) | 2022-11-25 | Ricardo Calcagno |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-12 | Kevin |
| ⭐ [Timex Disk Systems Overview?](../threads/t/timex-disk-systems-overview-3676.md) [↳ #3694](https://ts2068.groups.io/g/main/message/3694) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3676) | 2023-06-08 | Willie Jones |
| ⭐ [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| ⭐ [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7969) | 2026-06-03 | David Laffineuse |
| ⭐ [Raspberry Pi 4 Sinclair ZX81 Emulator](../threads/t/raspberry-pi-4-sinclair-zx81-emulator-9082.md) | [12 💬](https://ts2068.groups.io/g/main/message/9082) | 2026-03-31 | John Mobley |
| ⭐ [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| ⭐ [SE Basic on Timex 2068](../threads/t/se-basic-on-timex-2068-9365.md) | [11 💬](https://ts2068.groups.io/g/main/message/9365) | 2026-05-15 | Michael Hart |
| ⭐ [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-11 | RichJ |
| ⭐ [Wide video modes](../threads/t/wide-video-modes-8416.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8416) | 2025-08-28 | David Anderson |
| ⭐ [Quick Reference for TS Pico](../threads/t/quick-reference-for-ts-pico-5181.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/5181) | 2023-12-11 | Floppy Days Podcast - Ra |
| ⭐ [Elite without Lens Lock Tech?](../threads/t/elite-without-lens-lock-tech-798.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/798) | 2022-02-22 | Adam Trionfo |
| ⭐ [512kB cartridge](../threads/t/512kb-cartridge-1001060.md) | [10 💬](https://archive.org/details/ts2068messages) | 2006-12-13 | Jarek Adamski |
| ⭐ [CDs as a storage device -- my successes and failures thus far](../threads/t/cds-as-a-storage-device-my-successes-and-failures-thus-far-1000519.md) | [9 💬](https://archive.org/details/ts2068messages) | 2004-10-24 | Bruno Florindo |
| ⭐ [How to break out of VU-File to redirect to SDcard?](../threads/t/how-to-break-out-of-vu-file-to-redirect-to-sdcard-5095.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5095) | 2023-12-06 | Ryan Gray |
| ⭐ [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Br](../threads/t/starting-to-design-a-ts1560-bus-expansion-unit-for-the-zx81--7715.md) | [9 💬](https://ts2068.groups.io/g/main/message/7715) | 2025-02-10 | David Anderson |
| ⭐ [ROM replacement services](../threads/t/rom-replacement-services-1001266.md) | [9 💬](https://archive.org/details/ts2068messages) | 2007-05-09 | Jarek Adamski |
| ⭐ [FuJinet](../threads/t/fujinet-7204.md) | [9 💬](https://ts2068.groups.io/g/main/message/7204) | 2024-10-15 | Floppy Days Podcast - Ra |
| ⭐ [A Bluetooth Multicart... for the Astrocade?](../threads/t/a-bluetooth-multicart-for-the-astrocade-8675.md) | [8 💬](https://ts2068.groups.io/g/main/message/8675) | 2025-10-26 | Adam Trionfo |
| ⭐ [New: How to use ZX Spectrum mode on your TS-Pico](../threads/t/new-how-to-use-zx-spectrum-mode-on-your-ts-pico-5444.md) | [8 💬](https://ts2068.groups.io/g/main/message/5444) | 2024-01-05 | David Anderson |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [TS2068 FujiNet](../threads/t/ts2068-fujinet-1328.md) | [7 💬](https://ts2068.groups.io/g/main/message/1328) | 2022-04-30 | thatoldnerd |
| ⭐ [TS Pico Script](../threads/t/ts-pico-script-7588.md) | [7 💬](https://ts2068.groups.io/g/main/message/7588) | 2025-01-24 | Jay Carlson |
| ⭐ [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| ⭐ [T/S 2068 version of a ZXSpand](../threads/t/t-s-2068-version-of-a-zxspand-1003185.md) | [6 💬](https://archive.org/details/ts2068messages) | 2012-06-20 | John |
| ⭐ [New FPGA Board](../threads/t/new-fpga-board-2362.md) | [6 💬](https://ts2068.groups.io/g/main/message/2362) | 2022-11-19 | JEFFREY L BURRELL |
| ⭐ [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-05 | Ricardo Calcagno |
| ⭐ [Coming soon-ish: OpenSpand (ZXpand) for the ZX81/TS1000](../threads/t/coming-soon-ish-openspand-zxpand-for-the-zx81-ts1000-9427.md) | [5 💬](https://ts2068.groups.io/g/main/message/9427) | 2026-05-27 | David Anderson |
| ⭐ [2068 and pico info](../threads/t/2068-and-pico-info-5363.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5363) | 2024-01-15 | RichJ |
| ⭐ [tzxduino](../threads/t/tzxduino-3126.md) | [4 💬](https://ts2068.groups.io/g/main/message/3126) | 2023-04-15 | larry lorenson |
| ⭐ [Problems loading .tap on TSPico](../threads/t/problems-loading-tap-on-tspico-9011.md) | [4 💬](https://ts2068.groups.io/g/main/message/9011) | 2026-01-31 | ricardo |
| ⭐ [TS-Pico Memory](../threads/t/ts-pico-memory-6213.md) | [4 💬](https://ts2068.groups.io/g/main/message/6213) | 2024-02-28 | Jeremiah Stoddard |
| ⭐ [TS Pico External Commands](../threads/t/ts-pico-external-commands-5255.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5255) | 2023-12-26 | Ricardo Calcagno |
| ⭐ [My first computer experience: Hangman (green screen terminal recreation with TS ](../threads/t/my-first-computer-experience-hangman-green-screen-terminal-r-9040.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9040) | 2026-02-24 | Jon |
| ⭐ [tsPico SD card follow up.](../threads/t/tspico-sd-card-follow-up-6484.md) | [3 💬](https://ts2068.groups.io/g/main/message/6484) | 2024-04-14 | RichJ |
| ⭐ [ZX-Wespi Nano Project - Replaces the RF Modulator and brings VGA Video and Netwo](../threads/t/zx-wespi-nano-project-replaces-the-rf-modulator-and-brings-v-8672.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8672) | 2025-10-24 | Carl Miles |
| ⭐ [SD Cart for the Timex 1000](../threads/t/sd-cart-for-the-timex-1000-1600.md) | [3 💬](https://ts2068.groups.io/g/main/message/1600) | 2022-06-16 | Adam Trionfo |
| ⭐ [Spectrum 1-chip IDE interface <--> 2068?](../threads/t/spectrum-1-chip-ide-interface-2068-1000775.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-09-12 | bryankvines |
| ⭐ [DivMMC on TS2068](../threads/t/divmmc-on-ts2068-1003602.md) | [2 💬](https://archive.org/details/ts2068messages) | 2015-01-28 | retrocanada76 |
| ⭐ [Testing TS2068 Cartridge with PicoROM-28](../threads/t/testing-ts2068-cartridge-with-picorom-28-9198.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9198) | 2026-04-04 | Jon |
| ⭐ [TS-Pico helper](../threads/t/ts-pico-helper-6512.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6512) | 2024-04-29 | Ryan Gray |
| ⭐ [TS Pico and diagnostics ROM/DCK](../threads/t/ts-pico-and-diagnostics-rom-dck-5321.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5321) | 2023-12-26 | Ricardo Calcagno |
| ⭐ A new(er) TAP to Cart conversion tool | [1 💬](https://ts2068.groups.io/g/main/message/9494) | 2026-06-13 | David Anderson |
| ⭐ Sucessful replacement of AY-3-8912 with AY-3-8912A | [1 💬](https://ts2068.groups.io/g/main/message/3325) | 2023-04-26 | Ricardo Calcagno |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ [One more TS1000 Hi Res Game](../threads/t/one-more-ts1000-hi-res-game-9378.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9378) | 2026-05-15 | Don Crawford |
| ⭐ zx-wespi | [1 💬](https://ts2068.groups.io/g/main/message/2774) | 2023-01-31 | larry lorenson |
| ⭐ Using the divMMC to LOAD/SAVE a BASIC Program | [1 💬](https://ts2068.groups.io/g/main/message/675) | 2022-01-18 | Adam Trionfo |
| ⭐ Micropython versions and TS-Pico | [1 💬](https://ts2068.groups.io/g/main/message/7354) | 2024-11-29 | Ricardo Calcagno |
| [TS Pico Enclosure](../threads/t/ts-pico-enclosure-5213.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/5213) | 2023-12-23 | Jon |
| [Silly question](../threads/t/silly-question-1000908.md) [↳](../threads/t/silly-question-1000908.md) | [19 💬](https://archive.org/details/ts2068messages) | 2006-03-14 | M. Emrah Oral |
| [Found a Timex Sinclair 2068](../threads/t/found-a-timex-sinclair-2068-7073.md) [↳ #7094](https://ts2068.groups.io/g/main/message/7094) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/7073) | 2024-10-02 | Thomas Hynes |
| [Who knows how to build their own hardware...](../threads/t/who-knows-how-to-build-their-own-hardware-1001889.md) [↳](../threads/t/who-knows-how-to-build-their-own-hardware-1001889.md) | [18 💬](https://archive.org/details/ts2068messages) | 2008-06-23 | M. Emrah Oral |
| [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) | [18 💬](https://ts2068.groups.io/g/main/message/7642) | 2025-02-02 | Adam Trionfo |
| [One big mistake timex made...‏](../threads/t/one-big-mistake-timex-made-1001476.md) [↳](../threads/t/one-big-mistake-timex-made-1001476.md) | [16 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| [USB](../threads/t/usb-1000456.md) | [10 💬](https://archive.org/details/ts2068messages) | 2004-08-04 | aralbrec |
| [TS Pico documentation](../threads/t/ts-pico-documentation-4896.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4896) | 2023-11-20 | David Anderson |
| [TS 2068 --> CGA monitor. No BRIGHT ?](../threads/t/ts-2068-cga-monitor-no-bright-1001809.md) [↳](../threads/t/ts-2068-cga-monitor-no-bright-1001809.md) | [10 💬](https://archive.org/details/ts2068messages) | 2008-04-18 | M. Emrah Oral |
| [Events and Organzations](../threads/t/events-and-organzations-5644.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5644) | 2024-02-26 | John Mobley |
| [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8334) | 2025-07-23 | Juan Noc |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday May 6](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-may-6520.md) | [8 💬](https://ts2068.groups.io/g/main/message/6520) | 2024-05-29 | David Anderson |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [Wireless ZX Spectrum :)](../threads/t/wireless-zx-spectrum-1001560.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-01-09 | Adam Trionfo |
| [TS PICO Mount, Save, Load](../threads/t/ts-pico-mount-save-load-7493.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7493) | 2025-01-22 | *** |
| [ts2068 - divMMC Future - Twister Board - 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) | [8 💬](https://ts2068.groups.io/g/main/message/334) | 2021-08-29 | Willie Jones |
| [TS 2068 Inventory](../threads/t/ts-2068-inventory-1000885.md) [↳](../threads/t/ts-2068-inventory-1000885.md) | [8 💬](https://archive.org/details/ts2068messages) | 2006-05-06 | Louis Florit |
| [ZX81 Joystick Plans?](../threads/t/zx81-joystick-plans-3025.md) | [7 💬](https://ts2068.groups.io/g/main/message/3025) | 2023-03-25 | Adam Trionfo |
| [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-05 | Scott Baker |
| [Testing my new TSPico and VGA video cards](../threads/t/testing-my-new-tspico-and-vga-video-cards-6687.md) | [7 💬](https://ts2068.groups.io/g/main/message/6687) | 2024-06-26 | JEFFREY L BURRELL |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [To: Daniel Santos.](../threads/t/to-daniel-santos-8372.md) | [7 💬](https://ts2068.groups.io/g/main/message/8372) | 2025-08-03 | RichJ |
| [Greetings from a Brit](../threads/t/greetings-from-a-brit-8278.md) [↳ #8293](https://ts2068.groups.io/g/main/message/8293) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8278) | 2025-07-06 | paul |
| [CD ROMS As T/S 2068 Program Mass Storage Device](../threads/t/cd-roms-as-t-s-2068-program-mass-storage-device-1000065.md) | [7 💬](https://archive.org/details/ts2068messages) | 2002-08-04 | William McBrine |
| [new T/S 2068 owner](../threads/t/new-t-s-2068-owner-3934.md) | [7 💬](https://ts2068.groups.io/g/main/message/3934) | 2023-06-30 | Floppy Days Podcast - Ra |
| [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| [Pico SD card](../threads/t/pico-sd-card-6436.md) | [6 💬](https://ts2068.groups.io/g/main/message/6436) | 2024-04-05 | David Anderson |
| [ts2068 Pico saving basic programs from cassette to micro SD card](../threads/t/ts2068-pico-saving-basic-programs-from-cassette-to-micro-sd--6390.md) | [6 💬](https://ts2068.groups.io/g/main/message/6390) | 2024-03-26 | Ricardo Calcagno |
| [DivIDE interface‏](../threads/t/divide-interface-1001513.md) | [6 💬](https://archive.org/details/ts2068messages) | 2008-01-09 | Timex |
| [TS1000 Composite mod](../threads/t/ts1000-composite-mod-279.md) [↳ #286](https://ts2068.groups.io/g/main/message/286) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/279) | 2021-08-04 | Jonathan Toy |
| [Flashing the ESP for ZX Wespi](../threads/t/flashing-the-esp-for-zx-wespi-2813.md) | [5 💬](https://ts2068.groups.io/g/main/message/2813) | 2023-02-09 | larry lorenson |
| [tsPico vs. ts2068, and my thoughts](../threads/t/tspico-vs-ts2068-and-my-thoughts-6463.md) | [5 💬](https://ts2068.groups.io/g/main/message/6463) | 2024-04-11 | Ricardo Calcagno |
| [TS-Pico and 2040 printer?](../threads/t/ts-pico-and-2040-printer-6352.md) | [5 💬](https://ts2068.groups.io/g/main/message/6352) | 2024-03-15 | David Anderson |
| [Two-Person Timex User Group Meeting](../threads/t/two-person-timex-user-group-meeting-8689.md) | [5 💬](https://ts2068.groups.io/g/main/message/8689) | 2025-10-30 | Adam Trionfo |
| [ZX divIDE+ interface with 2068 / ebay, bitrom ,RWAP, delays etc..](../threads/t/zx-divide-interface-with-2068-ebay-bitrom-rwap-delays-etc-1001916.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-07-06 | M. Emrah Oral |
| [Hard Drive Interface](../threads/t/hard-drive-interface-1001508.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| [.WAV files](../threads/t/wav-files-6472.md) | [4 💬](https://ts2068.groups.io/g/main/message/6472) | 2024-04-11 | RichJ |
| [SAVE and LOAD cheat sheets](../threads/t/save-and-load-cheat-sheets-6445.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6445) | 2024-04-06 | RichJ |
| [My progress using the Pico](../threads/t/my-progress-using-the-pico-6425.md) | [4 💬](https://ts2068.groups.io/g/main/message/6425) | 2024-04-03 | RichJ |
| [ZXpand](../threads/t/zxpand-1002821.md) | [4 💬](https://archive.org/details/ts2068messages) | 2011-04-04 | John |
| [ZX Microdrive replicas](../threads/t/zx-microdrive-replicas-8522.md) | [4 💬](https://ts2068.groups.io/g/main/message/8522) | 2025-09-21 | David Anderson |
| [TS-Pico DIY Build Notes](../threads/t/ts-pico-diy-build-notes-5305.md) | [4 💬](https://ts2068.groups.io/g/main/message/5305) | 2023-12-22 | Ricardo Calcagno |
| [HDMI out with TS Pico](../threads/t/hdmi-out-with-ts-pico-5184.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5184) | 2023-12-10 | Floppy Days Podcast - Ra |
| [ZX divIDE+ interface / Polish postal service, ZX-Matrix, Sinclair USB](../threads/t/zx-divide-interface-polish-postal-service-zx-matrix-sinclair-1001941.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-07-15 | M. Emrah Oral |
| [Pico Video Question, Issue Any thoughts?](../threads/t/pico-video-question-issue-any-thoughts-7897.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7897) | 2025-03-31 | Thomas Hynes |
| [YAMOD.ATBUS - fast IDE multiplexer](../threads/t/yamod-atbus-fast-ide-multiplexer-1000403.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-07-06 | Jarek Adamski |
| [CD-ROM for TS computers](../threads/t/cd-rom-for-ts-computers-1000326.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-01-21 | stevenreardon |
| [Did something stupid with TS2068 Extender and Twister/ROM/HDMI card](../threads/t/did-something-stupid-with-ts2068-extender-and-twister-rom-hd-5959.md) | [3 💬](https://ts2068.groups.io/g/main/message/5959) | 2024-02-09 | Dennis.g.brown |
| [Post TS Pico Overviews and Reviews Here](../threads/t/post-ts-pico-overviews-and-reviews-here-5371.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5371) | 2023-12-31 | Adam Trionfo |
| [A reference and a question](../threads/t/a-reference-and-a-question-7528.md) | [3 💬](https://ts2068.groups.io/g/main/message/7528) | 2025-01-09 | Ricardo Calcagno |
| [A Few Questions](../threads/t/a-few-questions-7177.md) | [3 💬](https://ts2068.groups.io/g/main/message/7177) | 2024-10-09 | Thomas Hynes |
| [My TS/Pico Arrives and Adam Smiles](../threads/t/my-ts-pico-arrives-and-adam-smiles-6861.md) | [2 💬](https://ts2068.groups.io/g/main/message/6861) | 2024-07-30 | Adam Trionfo |
| ["AI," the T/S 2068 and the TSPico](../threads/t/ai-the-t-s-2068-and-the-tspico-9060.md) | [2 💬](https://ts2068.groups.io/g/main/message/9060) | 2026-03-04 | Adam Trionfo |
| [How are things coming with the ability to store data files on the TSPico?](../threads/t/how-are-things-coming-with-the-ability-to-store-data-files-o-9047.md) | [2 💬](https://ts2068.groups.io/g/main/message/9047) | 2026-02-28 | David Ellis |
| [Building a Raspberry Pi Pico Powered ZX Spectrum - YouTube Video](../threads/t/building-a-raspberry-pi-pico-powered-zx-spectrum-youtube-vid-5831.md) | [2 💬](https://ts2068.groups.io/g/main/message/5831) | 2024-02-02 | Carl Miles |
| [TJ Ferreira video about the TS-Pico](../threads/t/tj-ferreira-video-about-the-ts-pico-5719.md) | [2 💬](https://ts2068.groups.io/g/main/message/5719) | 2024-01-19 | David Anderson |
| [Pico loading error](../threads/t/pico-loading-error-8339.md) | [2 💬](https://ts2068.groups.io/g/main/message/8339) | 2025-07-21 | RichJ |
| [Digital storage options for the TS-2068](../threads/t/digital-storage-options-for-the-ts-2068-1543.md) | [2 💬](https://ts2068.groups.io/g/main/message/1543) | 2022-06-05 | qwertyfan2000 |
| [Ts pico first impression](../threads/t/ts-pico-first-impression-5044.md) | [2 💬](https://ts2068.groups.io/g/main/message/5044) | 2023-12-05 | qwertyfan2000 |
| [Paul DeMelto, TS1000 donations.](../threads/t/paul-demelto-ts1000-donations-4706.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4706) | 2023-11-03 | *** |
| [TS_Pico firmware](../threads/t/ts-pico-firmware-8010.md) | [2 💬](https://ts2068.groups.io/g/main/message/8010) | 2025-05-03 | Kurt Hildebrant |
| [YouTube recording of Monday, March 7 meeting](../threads/t/youtube-recording-of-monday-march-7-meeting-956.md) | [2 💬](https://ts2068.groups.io/g/main/message/956) | 2022-03-11 | David Anderson |
| [ESPectrum](../threads/t/espectrum-6948.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6948) | 2024-08-20 | David Anderson |
| [TSPico beta testing and ZX81+38 clone](../threads/t/tspico-beta-testing-and-zx81-38-clone-6639.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6639) | 2024-06-12 | RichJ |
| Call for TS-Pico Beta testers | [1 💬](https://ts2068.groups.io/g/main/message/6638) | 2024-06-12 | David Anderson |
| TS 2068 Personal Color Computer Video Interface | [1 💬](https://ts2068.groups.io/g/main/message/6501) | 2024-04-16 | Jay Carlson |
| [All my games--please see explanation email from other day](../threads/t/all-my-games-please-see-explanation-email-from-other-day-6455.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6455) | 2024-04-06 | RichJ |
| [CD as a mass storage device -- Success and failure so far.](../threads/t/cd-as-a-mass-storage-device-success-and-failure-so-far-1000524.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-09-17 | hatulzabad |
| Raspberry Pi Pico RGB to VGA converter | [1 💬](https://ts2068.groups.io/g/main/message/8623) | 2025-10-20 | David Anderson |
| [BackBit MicroSD Cart on my Atari 8-Bit Computer](../threads/t/backbit-microsd-cart-on-my-atari-8-bit-computer-1932.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1932) | 2022-09-01 | Adam Trionfo |
| I got my BackBit Cart | [1 💬](https://ts2068.groups.io/g/main/message/1877) | 2022-08-20 | Adam Trionfo |
| Addendum-to Danial Santos re; 2068 to monitor | [1 💬](https://ts2068.groups.io/g/main/message/8376) | 2025-08-02 | RichJ |
| Sunday's Meeting April 13, 2025 - Revisit the TS 2060 | [1 💬](https://ts2068.groups.io/g/main/message/7941) | 2025-04-15 | Thomas Hynes |
| USB Keyboard Interface for ZX Spectrum in development! | [1 💬](https://ts2068.groups.io/g/main/message/3923) | 2023-06-28 | Carl Miles |
| tsPico cheat corrections | [1 💬](https://ts2068.groups.io/g/main/message/7498) | 2025-01-04 | RichJ |
| [TS1510 new system and info on the ZX81NU build PCB I sent to you.](../threads/t/ts1510-new-system-and-info-on-the-zx81nu-build-pcb-i-sent-to-7497.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7497) | 2025-01-03 | RichJ |
| JLO disk system review addendum | [1 💬](https://ts2068.groups.io/g/main/message/7243) | 2024-10-24 | RichJ |
| [To David Anderson and Carl Miles.](../threads/t/to-david-anderson-and-carl-miles-6989.md) | [4 💬](https://ts2068.groups.io/g/main/message/6989) | 2024-09-06 | RichJ |
| [Ordered tsPico video card](../threads/t/ordered-tspico-video-card-8472.md) | [3 💬](https://ts2068.groups.io/g/main/message/8472) | 2025-09-16 | RichJ |
| [Late update: Special guests at Zoom meeting today](../threads/t/late-update-special-guests-at-zoom-meeting-today-4888.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/4888) | 2023-11-20 | David Anderson |
| spectrum ROM | [1 💬](https://ts2068.groups.io/g/main/message/6646) | 2024-06-14 | RichJ |
| TS-Pico Enclosure | [1 💬](https://ts2068.groups.io/g/main/message/5226) | 2023-12-12 | Richard Burt |
| Mutual Timex Hobby; was: Re: [TS-Pico] Problem .dck files | [1 💬](https://ts2068.groups.io/g/main/message/7300) | 2024-11-11 | Adam Trionfo |
| The PICO unit(s) Have arrived | [1 💬](https://ts2068.groups.io/g/main/message/7180) | 2024-10-09 | Thomas Hynes |