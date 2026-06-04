# Hardware projects & new boards

*DIY hardware projects and newly-made boards — PCB/KiCad/Gerber, CPLD/FPGA/GAL, expansion and interface boards.*

**128 threads · 1086 messages · 2021-05-15 → 2026-05-28**

This topic is the heart of the group's maker activity: people designing and fabricating brand-new boards for 40-year-old Timex/Sinclair machines, sharing schematics, KiCad/EasyEDA/Gerber files, and JLCPCB/PCBWay orders. The community has effectively rebuilt much of the lost peripheral ecosystem from scratch. Carl Miles is the most prolific board-maker, producing redesigned TS1510 cartridge-player clones and cartridges for the ZX81/TS1000/TS1500 (he fixed a long-standing bug where the original Superflo/Claudius design swapped A14/A15 so 16K carts like Flight Simulator failed), plus a TS1560 bus-expansion unit, a TS2068 ZX Interface 1 / Microdrive clone board, and TS1000-to-TS1500 conversions. Willie Jones cloned the JLO/Oliger disk and printer boards (and sells them on eBay), built bus extenders and relay/control boards, and Eduardo Fuentes corrected the E-Z Key keyboard interface and designed CP/M-capable RAM expansion. The consensus practical answer to "can I still get peripheral X?" is increasingly "yes, someone here makes a modern PCB for it."

Jeff Burrell is the group's FPGA specialist. He has working TS2068 cores and has steadily advanced an FPGA-based video upgrade board (snooping the SCLD's video writes and mirroring them to FPGA memory for VGA output, with 80x25 text, enhanced TS modes, ULAplus and HiRes), plus a storage card adding SD, battery-backed RTC, and EEPROM. After surveying cheap dev boards (Waveshare/Terasic Cyclone, later switching to the Efinix Trion T20 at ~$14 with chips actually in stock at Digikey), the recurring conclusion is that a from-scratch FPGA "new 2068" is feasible but that Spectrum Next / MiSTer already cover Speccy emulation at higher cost and without real cartridge/expansion buses. A parallel multi-meeting brainstorm (Ryan Gray, Carl, Adam) explored a "2060-like" expansion unit reviving the unreleased TS2060 bus-expansion concept, and debated whether a future machine should keep the cartridge port (Jeff: the expansion bus carries all cartridge signals, and TS-Pico makes instant loading moot anyway).

Video and serial were the most-revisited problem areas. The community settled on YUV-to-RGB conversion (LM1881 sync detection, 74HC4066 switching, Pera Putnik / TMS-RGB style circuits) as the way to get clean RGB/HDMI while preserving the SCLD's BRIGHT signal that plain RGB-to-HDMI adapters lose; David Anderson prototyped and distributed test PCBs for this. For serial, Michael Druckenmiller designed TS2068 serial/parallel cards but hit physical-fit problems (connectors too tall to clear the case lid, DB9 footprint) requiring respins, and only got output (LIST/PRINT to a PC via a custom C# terminal) working reliably; channels/streams (inherited from Spectrum/Interface 1) were identified as the clean BASIC-level way to drive such interfaces. Jon investigated emulating the Interface 1 RS-232 so a 2068 in Spectrum mode could use it.

Beyond boards, recurring threads cover keyboards (mechanical-keyboard builds with Wraith/AliExpress Spectrum keycaps, dk'tronics kits, WASDKeyboards caps), 3D-printed enclosures and cartridge shells (Jon's TS-Pico case, Joe's enclosures), robotics/control (relay and BB-1 control modules, the RX-81 robotics interface, Bruce Taylor's H.E.N.R.Y. robot book on archive.org), portable builds (Greg Skuza's "Terminator 1000" battery-powered TS1000 with LCD), ZX81 clone-kit builds (Mahjongg/vLA81), WiFi modems via the joystick port, FujiNet, and the ZX-Wespi audio/video tape solutions. The Powerful Projects with Your Timex/Sinclair book (Jim Stephens) is the standard reference for relay/control projects, with the caveat that it contains errors. Many designs are open-sourced on GitHub (e.g., the timex-sinclair-projects org, including a corrected TS2068 typeface that fixed the 1-pixel-wide m/w difference from Spectrum fonts), and the group actively coordinates exhibiting these projects at VCF East.

## Key threads

- [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) ([#7339 on groups.io](https://ts2068.groups.io/g/main/message/7339)) — Carl Miles's flagship reproduction product line for ZX81/TS1000/TS1500 cartridge support; assembled/tested PCBs for sale, with a 512K/32-program cartridge in development.
- [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) ([#306 on groups.io](https://ts2068.groups.io/g/main/message/306)) — Jeff Burrell's FPGA video-upgrade concept (snoop SCLD video writes, output VGA/HiRes/ULAplus) plus SD/RTC/EEPROM storage card - the longest-running new-board effort.
- [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) ([#874 on groups.io](https://ts2068.groups.io/g/main/message/874)) — Deep dive into FPGA dev boards (Waveshare, Trion) and getting modern DOSes/SD storage booting via a Spectrum-ROM-switched 2068.
- [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) ([#4074 on groups.io](https://ts2068.groups.io/g/main/message/4074)) — Eduardo Fuentes's Larken-inspired RAM expansion board mapping full 0-64K plus port-7 bank switching - the hardware prerequisite for running real CP/M.
- [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) ([#4111 on groups.io](https://ts2068.groups.io/g/main/message/4111)) — Willie Jones successfully cloned the rare JLO/Oliger floppy and printer interfaces (improved, no chip-stacking) and sells them - reviving an otherwise unobtainable peripheral.
- [2060-like expansion unit ideas](../threads/t/2060-like-expansion-unit-ideas-4719.md) ([#4719 on groups.io](https://ts2068.groups.io/g/main/message/4719)) — Ryan Gray, Carl and Adam's structured brainstorm reviving the unreleased TS2060 bus-expansion unit, framing the three classes of 'new hardware' the group debates.
- [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) ([#3762 on groups.io](https://ts2068.groups.io/g/main/message/3762)) — Michael Druckenmiller's serial-card project and the follow-up 'Busted' thread document the real pitfalls (connector height/case fit, JLCPCB vs Advanced Circuits costs) of a first PCB run.
- [YUV to RGB conversion PCB from David](../threads/t/yuv-to-rgb-conversion-pcb-from-david-5594.md) ([#5594 on groups.io](https://ts2068.groups.io/g/main/message/5594)) — Explains the group's preferred video path: YUV-to-RGB (LM1881) preserves the SCLD BRIGHT signal that plain RGB-to-HDMI adapters drop, feeding a SEGA HDMI adapter.

## All threads (128)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-25 | JEFFREY L BURRELL |
| ⭐ [Timex Digitizer was: Even more newsletters, featuring Willie Jones!](../threads/t/timex-digitizer-was-even-more-newsletters-featuring-willie-j-1654.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/1654) | 2022-07-20 | David Anderson |
| ⭐ [2068 relay board](../threads/t/2068-relay-board-1589.md) 📎 | [43 💬](https://ts2068.groups.io/g/main/message/1589) | 2022-07-06 | Tim H |
| ⭐ [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) 📎 | [36 💬](https://ts2068.groups.io/g/main/message/306) | 2022-05-23 | JEFFREY L BURRELL |
| ⭐ [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase...](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/7339) | 2026-03-09 | Carl Miles |
| ⭐ [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [TS2060 parallel and serial interfaces](../threads/t/ts2060-parallel-and-serial-interfaces-4519.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/4519) | 2023-10-24 | David Anderson |
| ⭐ [First steps in getting Microdrives running on a TS2068...](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8607) | 2025-11-09 | Carl Miles |
| ⭐ [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6932) | 2024-08-25 | josef.jelinek@gmail.com |
| ⭐ [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/1912) | 2022-10-09 | Tim H |
| ⭐ [ZX81 / TS1000 Motherboard](../threads/t/zx81-ts1000-motherboard-6907.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6907) | 2025-04-01 | Ryan Gray |
| ⭐ [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3762) | 2023-06-20 | Michael A. Druckenmiller |
| ⭐ [Interesting announcements from last night’s Load ZX Museum livestream](../threads/t/interesting-announcements-from-last-night-s-load-zx-museum-l-4623.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4623) | 2023-11-03 | David Anderson |
| ⭐ [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/4111) | 2024-09-13 | Adam Trionfo |
| ⭐ [YUV to RGB conversion PCB from David...](../threads/t/yuv-to-rgb-conversion-pcb-from-david-5594.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/5594) | 2024-01-14 | Carl Miles |
| ⭐ [Potential full color video solution](../threads/t/potential-full-color-video-solution-386.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/386) | 2021-10-27 | David Anderson |
| ⭐ [Video Board Update](../threads/t/video-board-update-3253.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3253) | 2023-05-16 | JEFFREY L BURRELL |
| ⭐ [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| ⭐ [Michaud/SMUG video digitizer](../threads/t/michaud-smug-video-digitizer-1773.md) | [13 💬](https://ts2068.groups.io/g/main/message/1773) | 2022-07-17 | David Anderson |
| ⭐ [Terminator 1000 - batery powered Timex 1000](../threads/t/terminator-1000-batery-powered-timex-1000-6703.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6703) | 2024-07-01 | Greg Skuza |
| ⭐ [Investigating the Spectrum's RS232 Interface (ZX Interface 1), for a potential 2](../threads/t/investigating-the-spectrum-s-rs232-interface-zx-interface-1--6293.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6293) | 2024-03-14 | Jon |
| ⭐ [Robotics and the Sinclair and Timex computers](../threads/t/robotics-and-the-sinclair-and-timex-computers-8584.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/8584) | 2025-10-09 | Richard Rowland |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ [Hardware help?](../threads/t/hardware-help-2852.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/2852) | 2023-02-25 | David Anderson |
| ⭐ [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7205) | 2024-10-23 | Ricardo Calcagno |
| ⭐ [ZX-Wespi-Nano project](../threads/t/zx-wespi-nano-project-8677.md) | [9 💬](https://ts2068.groups.io/g/main/message/8677) | 2025-11-18 | larry lorenson |
| ⭐ [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Br](../threads/t/starting-to-design-a-ts1560-bus-expansion-unit-for-the-zx81--7715.md) | [9 💬](https://ts2068.groups.io/g/main/message/7715) | 2025-02-10 | David Anderson |
| ⭐ [FuJinet](../threads/t/fujinet-7204.md) | [9 💬](https://ts2068.groups.io/g/main/message/7204) | 2024-10-15 | Floppy Days Podcast - Ra |
| ⭐ [redesigned ts1510 clone](../threads/t/redesigned-ts1510-clone-7353.md) | [7 💬](https://ts2068.groups.io/g/main/message/7353) | 2024-12-15 | larry lorenson |
| ⭐ [Proposal for FPGA based advanced 2068](../threads/t/proposal-for-fpga-based-advanced-2068-51.md) | [7 💬](https://ts2068.groups.io/g/main/message/51) | 2021-05-15 | jburrell7@comcast.net |
| ⭐ [Video inverter for TS1000](../threads/t/video-inverter-for-ts1000-6640.md) | [6 💬](https://ts2068.groups.io/g/main/message/6640) | 2024-06-14 | Greg Skuza |
| ⭐ [New FPGA Board](../threads/t/new-fpga-board-2362.md) | [6 💬](https://ts2068.groups.io/g/main/message/2362) | 2022-11-19 | JEFFREY L BURRELL |
| ⭐ [Thought experiment - Interfacing a TS2040 Printer to something more modern?](../threads/t/thought-experiment-interfacing-a-ts2040-printer-to-something-1599.md) | [6 💬](https://ts2068.groups.io/g/main/message/1599) | 2022-06-16 | David Anderson |
| ⭐ [Redesigned TS1510 Clone Cartridge & Interface PCBs have arrived...](../threads/t/redesigned-ts1510-clone-cartridge-interface-pcbs-have-arrive-7278.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7278) | 2024-11-11 | Carl Miles |
| ⭐ [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| ⭐ [Ariel Ranieri’s EPROM cartridges](../threads/t/ariel-ranieri-s-eprom-cartridges-2355.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2355) | 2022-11-19 | David Anderson |
| ⭐ [Starting the upgrade to Adam's TS2068 - Power Supply and AY Stereo Sound](../threads/t/starting-the-upgrade-to-adam-s-ts2068-power-supply-and-ay-st-8691.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8691) | 2025-10-27 | Carl Miles |
| ⭐ [2068 expansion interface mock up](../threads/t/2068-expansion-interface-mock-up-949.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/949) | 2022-03-09 | Willie Jones |
| ⭐ [RAS/CAS timing from SCLD to lower RAM](../threads/t/ras-cas-timing-from-scld-to-lower-ram-4290.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4290) | 2023-09-15 | David Anderson |
| ⭐ [Hi-Res Upgrade](../threads/t/hi-res-upgrade-7815.md) | [4 💬](https://ts2068.groups.io/g/main/message/7815) | 2025-03-09 | larry lorenson |
| ⭐ [JLO DIsk Boards A & B and Printer Interface](../threads/t/jlo-disk-boards-a-b-and-printer-interface-4081.md) | [4 💬](https://ts2068.groups.io/g/main/message/4081) | 2023-08-03 | Willie Jones |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [Pinout of Oliger expansion board](../threads/t/pinout-of-oliger-expansion-board-583.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/583) | 2021-12-28 | David Anderson |
| ⭐ [ZX81/TS1000/TS1500 System ROM Replacement Cartridge and Interface PCB running SP](../threads/t/zx81-ts1000-ts1500-system-rom-replacement-cartridge-and-inte-7465.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7465) | 2024-12-21 | Carl Miles |
| ⭐ [TS1500 cost reduction version Diagram](../threads/t/ts1500-cost-reduction-version-diagram-9393.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9393) | 2026-05-19 | Joao Diogo Ramos |
| ⭐ [ZX81+38 clones](../threads/t/zx81-38-clones-6757.md) | [3 💬](https://ts2068.groups.io/g/main/message/6757) | 2024-07-10 | RichJ |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [TS1000 expansion connector](../threads/t/ts1000-expansion-connector-8349.md) | [3 💬](https://ts2068.groups.io/g/main/message/8349) | 2025-07-25 | Jim Lawson |
| ⭐ [Dan's Roy's ZX81 Motherboard Upgrade](../threads/t/dan-s-roy-s-zx81-motherboard-upgrade-1369.md) | [3 💬](https://ts2068.groups.io/g/main/message/1369) | 2022-05-03 | Adam Trionfo |
| ⭐ [Cartridge door (3D model)](../threads/t/cartridge-door-3d-model-829.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/829) | 2022-02-21 | Claudius |
| ⭐ [Cartridge Board with Zif Socket](../threads/t/cartridge-board-with-zif-socket-769.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/769) | 2022-02-15 | Willie Jones |
| ⭐ [FPGA Board Update](../threads/t/fpga-board-update-442.md) | [3 💬](https://ts2068.groups.io/g/main/message/442) | 2021-11-08 | JEFFREY L BURRELL |
| ⭐ [follow up on ZX81 clone project](../threads/t/follow-up-on-zx81-clone-project-6770.md) | [2 💬](https://ts2068.groups.io/g/main/message/6770) | 2024-07-11 | RichJ |
| ⭐ [Digital ZX81/TS1000 back porch mod for 2C184 or earlier ULA](../threads/t/digital-zx81-ts1000-back-porch-mod-for-2c184-or-earlier-ula-9061.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9061) | 2026-03-04 | RichJ |
| ⭐ [EPROM copier](../threads/t/eprom-copier-6429.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6429) | 2024-04-02 | RichJ |
| ⭐ [Getting the BRIGHT signal](../threads/t/getting-the-bright-signal-331.md) | [2 💬](https://ts2068.groups.io/g/main/message/331) | 2021-08-24 | David Anderson |
| ⭐ [Mahjongg ZX81+38 clone "NO DELETE" fix!](../threads/t/mahjongg-zx81-38-clone-no-delete-fix-7135.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7135) | 2024-10-04 | RichJ |
| ⭐ Timex 2000 Prototype Reproduction Video: Part 1 | [1 💬](https://ts2068.groups.io/g/main/message/6893) | 2024-08-04 | Adam Trionfo |
| ⭐ ZXIO V2 Experimenters Kit | [1 💬](https://ts2068.groups.io/g/main/message/6692) | 2024-06-25 | David Anderson |
| ⭐ New batch of RESDESIGNED TS1510 CLONE External Eprom | [1 💬](https://ts2068.groups.io/g/main/message/9074) | 2026-03-12 | larry lorenson |
| ⭐ ZX81 replica PCBs | [1 💬](https://ts2068.groups.io/g/main/message/7837) | 2025-03-17 | Tim H |
| ⭐ ZX81/TIMEX-SINCLAIR 1000 Custom Mechanical Keyboard Prototype - Part 3 | [1 💬](https://ts2068.groups.io/g/main/message/3956) | 2023-07-03 | Adam Trionfo |
| ⭐ [Update ZX81NU systems](../threads/t/update-zx81nu-systems-7538.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7538) | 2025-01-18 | RichJ |
| ⭐ update regarding ZX81+38 problems | [1 💬](https://ts2068.groups.io/g/main/message/7175) | 2024-10-09 | RichJ |
| [cartridge cases for the TS2068](../threads/t/cartridge-cases-for-the-ts2068-4144.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/4144) | 2023-08-25 | David Anderson |
| [TS Pico Enclosure](../threads/t/ts-pico-enclosure-5213.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/5213) | 2023-12-23 | Jon |
| [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3831) | 2023-06-22 | Michael A. Druckenmiller |
| [JLO Disk Interface](../threads/t/jlo-disk-interface-384.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/384) | 2022-01-28 | Willie Jones |
| [E-Z Keyboard Interface](../threads/t/e-z-keyboard-interface-5556.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5556) | 2024-01-14 | Richard Burt |
| [ZX81 / TS1000 Bus extender](../threads/t/zx81-ts1000-bus-extender-1857.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/1857) | 2022-08-29 | Willie Jones |
| [TS Online User Group Meeting Monday October 6](../threads/t/ts-online-user-group-meeting-monday-october-6-8568.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8568) | 2025-10-05 | Adam Trionfo |
| [2068 Upgrades](../threads/t/2068-upgrades-4449.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/4449) | 2023-10-17 | Willie Jones |
| [3” disks to borrow?](../threads/t/3-disks-to-borrow-547.md) | [9 💬](https://ts2068.groups.io/g/main/message/547) | 2021-12-18 | Neil C. |
| [Timex 2068 Relay board](../threads/t/timex-2068-relay-board-298.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/298) | 2021-08-13 | Willie Jones |
| [AY-3 Sound Chip Article](../threads/t/ay-3-sound-chip-article-7325.md) | [8 💬](https://ts2068.groups.io/g/main/message/7325) | 2024-11-20 | josef.jelinek@gmail.com |
| [ZX81 Joystick Plans?](../threads/t/zx81-joystick-plans-3025.md) | [7 💬](https://ts2068.groups.io/g/main/message/3025) | 2023-03-25 | Adam Trionfo |
| [ZX81 clone](../threads/t/zx81-clone-6618.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6618) | 2024-06-01 | David Anderson |
| [A future project.](../threads/t/a-future-project-7518.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/7518) | 2025-01-08 | Christian Mann |
| [Romswitch - nice surprise](../threads/t/romswitch-nice-surprise-6752.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6752) | 2024-07-10 | John Lech |
| [BB-1 Control Module](../threads/t/bb-1-control-module-6143.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6143) | 2024-02-22 | andy@gilabroadband.com |
| [ZX spectrum keycaps](../threads/t/zx-spectrum-keycaps-8141.md) | [6 💬](https://ts2068.groups.io/g/main/message/8141) | 2025-06-03 | Tim H |
| [2060-like expansion unit ideas](../threads/t/2060-like-expansion-unit-ideas-4719.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4719) | 2023-11-06 | David Anderson |
| [Lack of cartridge port on updated 2068](../threads/t/lack-of-cartridge-port-on-updated-2068-4337.md) | [6 💬](https://ts2068.groups.io/g/main/message/4337) | 2023-09-21 | David Anderson |
| [ZX81 clone saga continues](../threads/t/zx81-clone-saga-continues-6778.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/6778) | 2024-07-18 | RichJ |
| [to David](../threads/t/to-david-6627.md) | [5 💬](https://ts2068.groups.io/g/main/message/6627) | 2024-07-07 | RichJ |
| [VCF exhibiting](../threads/t/vcf-exhibiting-8988.md) | [5 💬](https://ts2068.groups.io/g/main/message/8988) | 2026-01-20 | David Anderson |
| [rx-81 zodex (or Budget robitics) expansion board](../threads/t/rx-81-zodex-or-budget-robitics-expansion-board-7829.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7829) | 2025-10-08 | Richard Rowland |
| [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| [TS2068 FPGA implementation](../threads/t/ts2068-fpga-implementation-4166.md) | [5 💬](https://ts2068.groups.io/g/main/message/4166) | 2023-08-25 | Phoebus R. Dokos |
| [Call for topics and questions: Sunday, Mar 19 meeting](../threads/t/call-for-topics-and-questions-sunday-mar-19-meeting-2989.md) | [4 💬](https://ts2068.groups.io/g/main/message/2989) | 2023-03-16 | David Anderson |
| [Repurposing a ZX81 RAM pack](../threads/t/repurposing-a-zx81-ram-pack-6606.md) | [4 💬](https://ts2068.groups.io/g/main/message/6606) | 2024-06-24 | Ryan Gray |
| [Emulator keyboard](../threads/t/emulator-keyboard-2209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2209) | 2022-10-25 | Ryan Gray |
| [Zebra OS-64](../threads/t/zebra-os-64-455.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/455) | 2022-09-24 | Adam Trionfo |
| [programmable joystick](../threads/t/programmable-joystick-8166.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8166) | 2025-06-03 | larry lorenson |
| [RS232/wifi](../threads/t/rs232-wifi-573.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/573) | 2021-12-21 | David Anderson |
| [ZX80 badge for VCF](../threads/t/zx80-badge-for-vcf-7235.md) | [4 💬](https://ts2068.groups.io/g/main/message/7235) | 2024-10-20 | Lee Hart |
| [Twister boards](../threads/t/twister-boards-9437.md) | [3 💬](https://ts2068.groups.io/g/main/message/9437) | 2026-05-28 | David Laffineuse |
| [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-28 | RichJ |
| [zx wespi board](../threads/t/zx-wespi-board-7791.md) | [3 💬](https://ts2068.groups.io/g/main/message/7791) | 2025-03-11 | larry lorenson |
| [Good Morning - Where's my head at](../threads/t/good-morning-where-s-my-head-at-4193.md) | [3 💬](https://ts2068.groups.io/g/main/message/4193) | 2023-08-22 | David Anderson |
| [ZX81NU ZX81 clone](../threads/t/zx81nu-zx81-clone-7118.md) | [3 💬](https://ts2068.groups.io/g/main/message/7118) | 2024-10-02 | RichJ |
| [Zebra joystick](../threads/t/zebra-joystick-3297.md) | [3 💬](https://ts2068.groups.io/g/main/message/3297) | 2023-04-26 | larry lorenson |
| [Hackaday on the 1000 keyboard](../threads/t/hackaday-on-the-1000-keyboard-2230.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2230) | 2022-10-25 | David Anderson |
| [Spectrenstein Mk I](../threads/t/spectrenstein-mk-i-8332.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8332) | 2025-07-21 | Christian Mann |
| [ZX keyboard beeper](../threads/t/zx-keyboard-beeper-1391.md) | [2 💬](https://ts2068.groups.io/g/main/message/1391) | 2022-05-05 | Jeff Mazur |
| [RC2014 Pro - Homebrew Z80 Computer Kit](../threads/t/rc2014-pro-homebrew-z80-computer-kit-4384.md) | [2 💬](https://ts2068.groups.io/g/main/message/4384) | 2023-09-27 | John Mobley |
| [FPGA Board Blurb](../threads/t/fpga-board-blurb-3829.md) | [2 💬](https://ts2068.groups.io/g/main/message/3829) | 2023-06-19 | JEFFREY L BURRELL |
| [TSPico beta testing and ZX81+38 clone](../threads/t/tspico-beta-testing-and-zx81-38-clone-6639.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6639) | 2024-06-12 | RichJ |
| Quicksilva ZX80/ZX81 Hardware | [1 💬](https://ts2068.groups.io/g/main/message/6375) | 2024-03-18 | Adam Trionfo |
| potential topic for hardware folks to explore | [1 💬](https://ts2068.groups.io/g/main/message/6292) | 2024-03-10 | Paul Holmgren |
| [24 Bit Addressing Concept Maybe](../threads/t/24-bit-addressing-concept-maybe-5040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/5040) | 2023-11-30 | Michael A. Druckenmiller |
| TS2068 update opinion | [1 💬](https://ts2068.groups.io/g/main/message/8013) | 2025-05-05 | Jay M |
| 3D printed cases | [1 💬](https://ts2068.groups.io/g/main/message/4119) | 2023-08-13 | Floppy Days Podcast - Ra |
| Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 | [1 💬](https://ts2068.groups.io/g/main/message/7740) | 2025-02-10 | larry lorenson |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-26 | JEFFREY L BURRELL |
| 2023-06-27 Serial Port Update | [1 💬](https://ts2068.groups.io/g/main/message/3909) | 2023-06-27 | Michael A. Druckenmiller |
| [TS1510 new system and info on the ZX81NU build PCB I sent to you.](../threads/t/ts1510-new-system-and-info-on-the-zx81nu-build-pcb-i-sent-to-7497.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7497) | 2025-01-03 | RichJ |
| TS1500 cartridge systems | [1 💬](https://ts2068.groups.io/g/main/message/7463) | 2024-12-19 | RichJ |
| ZX Spectrum single-board computer with a built-in keyboard and display | [1 💬](https://ts2068.groups.io/g/main/message/7336) | 2024-11-21 | peyton.bratton@gmail.com |
| Amplifying the AY-3-8912 through jack | [1 💬](https://ts2068.groups.io/g/main/message/7239) | 2024-10-22 | Fabrizio |
| Zx81Nu info | [1 💬](https://ts2068.groups.io/g/main/message/7130) | 2024-10-03 | RichJ |
| [Timex Sinclair Online User Group Meeting Sunday, Oct 15](../threads/t/timex-sinclair-online-user-group-meeting-sunday-oct-15-4442.md) | [5 💬](https://ts2068.groups.io/g/main/message/4442) | 2023-10-24 | David Anderson |
| [zx81NU PCB](../threads/t/zx81nu-pcb-7270.md) | [2 💬](https://ts2068.groups.io/g/main/message/7270) | 2024-10-29 | RichJ |
| To Carl | [1 💬](https://ts2068.groups.io/g/main/message/6629) | 2024-05-31 | RichJ |
| Next group Zoom meeting: Sunday, Nov 19 | [1 💬](https://ts2068.groups.io/g/main/message/4812) | 2023-11-13 | David Anderson |
| Reminder: Zoom meeting on Monday, Nov 6th | [1 💬](https://ts2068.groups.io/g/main/message/4645) | 2023-10-31 | David Anderson |
| This evening’s meeting: Clark Calkins, Ingo’s big ZX adventures | [1 💬](https://ts2068.groups.io/g/main/message/3948) | 2023-07-03 | David Anderson |