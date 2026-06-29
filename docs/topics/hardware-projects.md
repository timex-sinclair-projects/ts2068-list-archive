# Hardware projects & new boards

*DIY hardware projects and newly-made boards — PCB/KiCad/Gerber, CPLD/FPGA/GAL, expansion and interface boards.*

**263 threads · 2229 messages · 2002-06-17 → 2026-06-29**

Hardware projects is one of the most generative corners of the list, with clear continuity across both eras. The **Yahoo years (2001-2019)** were dominated by single-builder hacks and one-off EPROM swaps; the **groups.io era (2020 onward)** turned that same DIY energy into cheap small-batch PCB fabrication (JLCPCB / PCBWay, roughly $4-7 for five boards) and shared **KiCad / EasyEDA / Gerber** projects. The clearest cross-era thread is the **switchable HOME ROM mod**: Richard Garrod-Atkinson documented it on his blog in 2013 (burn Spectrum and TS2068 ROM images to EPROMs, drop them into the HOME and EX ROM sockets, repurpose the channel 2/3 switch as a ROM-select) and offered the mod as a paid service to the list (#1003508) — that exact mechanism is what David Anderson's modern **Spectrum-ROM switcher** generalizes, and what Carl Miles is now integrating into his TS2068 Interface 1 / Microdrive clone (#8607). A 2014 Yahoo-era query about getting a **Spectranet** adapter for the 2068 ("the project page isn't under proper maintenance") sat unresolved and reappears in the recent era as part of the broader push to make the TS2068 a first-class peer of the ZX Spectrum hardware ecosystem.

Recurring tradecraft circulates freely: order oversized 80/100-pin edge connectors and cut them down, 3D-print keyways and glue them in, clone and re-route EasyEDA/KiCad projects collaboratively, and design around the fact that **27C256 EPROMs are now "unobtanium"** (David had to redesign his Twister board around a different ROM for exactly this reason, #640). David Anderson is the de-facto batching/distribution hub, ordering runs of boards and 3D-printed parts on behalf of the group. A persistent background concern — and one that already had a 1989 *UPDATE* magazine warning behind it — is the TS2068's marginal **5V 1-amp regulator**, which struggles once Twister boards, divMMCs, and other modern peripherals are hung off the expansion bus (#699).

The flagship success story is **Carl Miles's TS1510 Command Cartridge Player clone**, which began as David's eBay listing of an original and turned into a fully built, documented, redesigned, and sold product (#5854). The community reverse-engineered the obscure 1510, Carl spun fresh PCBs and programmed a 256K flash with the four original cart ROMs, **Ryan Gray wrote the `p2ts1510` utility** to generate cartridge ROM files, and the v2 redesign added beveled cartridge connectors and a **512K cartridge** (#7339, #7631); boards now ship at cost ($40 interface, $25 cart) to buyers internationally and have appeared at VCF. That momentum carried into Carl's **TS1000 to TS1500 conversion project** (using genuine TS1500 ROMs Alan supplied, so 1510 carts auto-run as a real TS1500 would, #5664), and his 2025 **TS2068 Interface Zero board** that combines a clone of the ZX Interface 1 ULA+ROM with **Wes Brzozowski's SINCUS v3n5 Interface Zero** network/RS-232 circuitry plus David's Spectrum-ROM switcher — though Jeff Burrell flagged that the IF1 ROM places system variables where they collide with TS2068 ones, likely requiring a reworked IF1 ROM (#8608). **FPGA / CPLD work** is the other major axis: **Jeff Burrell's TS2068 FPGA emulator** underpins both a proposed video-upgrade board (mirroring VRAM writes out to VGA, with room for **ULAplus**, #306) and his **UnoDos / esxDOS** SD-storage experiments (#874), where the consensus design suggestion was to reuse the Interface 1 / Microdrive command syntax (François Lanciault's public-domain **Interface1bis** precedent). Several people independently tackled CP/M-capable memory boards: **Eduardo Fuentes** designed a Larken-RamDisk-inspired expansion that maps RAM across the full 0-64K in 8K chunks (the ULA always reads display from HOME RAM, sidestepping the video-RAM problem) with port-7 bank switching for up to ~560K, paired with **Gustavo Pane's CP/M 2.2** implementation matching the original Timex floppy format (40T SS DD / 80T DS DD, 16x256-byte sectors, #4074, #4100). Reproduction main boards were debated too — **Don Dindang's Timex-Harlequin-2048** clone supports home+ext ROM but not yet DOCK banking, and **Claudius** raised the sharp open question of whether a "perfect" Timex clone should replicate the real TC2048/2068 /INT timing (shifted 15 T-states from the Spectrum's 14336, which crashes top-border demos) or just match Spectrum timing (#6932, #6971).

Smaller projects round it out and show the group's range. **Tim H** restored a ZX Printer (3D-printed drive belt) and drove it from an Arduino Mega via a custom ZX edge-connector shield (#1912). A newsletter-scanning thread drifted into collaboratively routing a KiCad PCB for the **Timex video digitizer** described in SMUG, with Willie Jones learning board layout under Tim H's mentorship and the design shrunk to fit a 100x100 mm budget panel (#1654, #1799). Willie's request for a **2068 relay board** produced two routed EasyEDA designs from David — original prototype and a simpler 74x688/HCT redesign — with Jim Stephens's *Powerful Projects with Your Timex/Sinclair* (an early-1980s book the Yahoo era treated as gospel) cited as the standard if error-prone reference (#1589, #1637). **Jon** designed a resin-3D-printed **TS Pico enclosure** styled after the TS2068 case, sized to slot 1 of the expansion board, with David proposing a sprayed-and-painted batch (#5213); **Joao**'s OpenSCAD/STL printable 2068 cartridge shells (kicked off by a Randy Kindig / Adam Trionfo "why isn't there one?" question) closed a long-standing gap (#4144). The **TS2068 typeface** repo on GitHub fixes a 1-pixel m/w width difference from Spectrum fonts that Tim H spotted, with Ryan Gray contributing a softer rounded variant (#6907). Carl's **TS2050 modem refurbishment + serial conversion** thread (spanning two years) keeps producing usable BBS-capable serial ports for real hardware — the canonical answer being to just tap the **8251's RX/TX pins 3 and 19**, no need to disconnect the pulse-dial circuit (#5417, #9033). The **Timex Computer 3256 prototype** thread drifts in here as the imagined "what an upgraded 2068 would have looked like in 1986" reference point that hardware designers keep circling back to (#5103).

## Key threads

- [Switchable Timex Sinclair 2068 ROM modification](https://archive.org/details/ts2068messages) ([archive.org](https://archive.org/details/ts2068messages)) — Yahoo-era (2013) precursor: Richard Garrod-Atkinson's blog-documented EPROM-in-HOME/EX-ROM mod with the channel 2/3 switch repurposed as a Spectrum/TS2068 ROM select — conceptual ancestor of David's modern Spectrum-ROM switcher and Carl's IF1/Microdrive clone integration.
- [TS1510 on ebay (becomes Carl Miles's TS1510 clone)](../threads/t/ts1510-on-ebay-5854.md) ([#5854 on groups.io](https://ts2068.groups.io/g/main/message/5854)) — An eBay listing turned into the group's flagship hardware project — Carl Miles's built-up, documented, redesigned-and-sold TS1510 cartridge-player clone, with Ryan Gray's p2ts1510 ROM-creation utility.
- [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) ([#7339 on groups.io](https://ts2068.groups.io/g/main/message/7339)) — The v2 redesign with beveled connectors and 512K cartridge — proof the TS1510 project has matured from prototype to repeatable small batches shipped internationally (France, NJ, VCF).
- [First steps in getting Microdrives running on a TS2068](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) ([#8607 on groups.io](https://ts2068.groups.io/g/main/message/8607)) — Carl's 2025 TS2068 Interface Zero board (IF1 ULA+ROM + Brzozowski's SINCUS Interface Zero + David's Spectrum-ROM switcher) — with Jeff Burrell flagging the IF1-vs-TS2068 system-variable collision that frames the work still to do.
- [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) ([#874 on groups.io](https://ts2068.groups.io/g/main/message/874)) — Jeff Burrell's FPGA dev-board work booting the 2068 as a Spectrum with UnoDos / esxDos ROMs in the correct memory map — also where François Lanciault makes the case for reusing Interface 1 / Microdrive command syntax for SD storage.
- [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) ([#306 on groups.io](https://ts2068.groups.io/g/main/message/306)) — Jeff Burrell's FPGA-mirrored-VRAM video upgrade (VGA out, LROS/AROS-compliant boot ROM, room for ULAplus) — the architectural sketch the later FPGA work builds on, with ZX-VGA-JOY/ZX-HD/Spectrum-SE-on-Uno prior art mapped out.
- [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) ([#4074 on groups.io](https://ts2068.groups.io/g/main/message/4074)) — Eduardo Fuentes's 8K-banked memory board for a clean 0-64K plain-RAM window (ULA always reads display from HOME RAM, so video survives) paired with Gustavo Pane's CP/M 2.2 implementation matching the original Timex floppy format.
- [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) ([#6932 on groups.io](https://ts2068.groups.io/g/main/message/6932)) — Josef Jelinek's call for a cleaner 2068 main PCB, Claudius's WiP redesign, Don Dindang's Harlequin-derived TC2048 clone, and Claudius's catch of the 15-T-state /INT offset that breaks border demos on real Timex hardware — the 'do we want a perfect Timex clone?' open question.
- [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) ([#5417 on groups.io](https://ts2068.groups.io/g/main/message/5417)) — Two-year arc of converting the 2050 modem to RS232 — Carl's case-repaint and proper TIMEX label work, plus the canonical 'just tap 8251 pins 3 and 19' answer from David.
- [Larken 256K RamDisk](../threads/t/larken-256k-ramdisk-576.md) ([#576 on groups.io](https://ts2068.groups.io/g/main/message/576)) — Long reverse-engineering thread on the Larken — Neil C.'s screenshots from Eric Johnson's collection, then ChazzMan trying to reconcile the schematic's 'no order' A0-A14 labels with a buildable double-sided PCB (answer: wire straight through).
- [2068 relay board](../threads/t/2068-relay-board-1589.md) ([#1589 on groups.io](https://ts2068.groups.io/g/main/message/1589)) — Willie Jones's request that turned into two routed EasyEDA boards from David (original prototype and a simpler 74x688/HCT redesign) — illustrates how the group does collaborative hardware, with Jim Stephens's Powerful Projects book as the standard reference.
- [Timex Digitizer (Willie Jones / Tim H)](../threads/t/timex-digitizer-was-even-more-newsletters-featuring-willie-j-1654.md) ([#1654 on groups.io](https://ts2068.groups.io/g/main/message/1654)) — Recreating the SMUG-newsletter digitizer in KiCad: Tim H schematic, Willie Jones routing as apprenticeship in PCB layout, shrunk to a 100x100 mm budget panel — preservation by re-fab.
- [TS Pico Enclosure](../threads/t/ts-pico-enclosure-5213.md) ([#5213 on groups.io](https://ts2068.groups.io/g/main/message/5213)) — Jon's resin-3D-printed TS Pico enclosure styled after the 2068's case, sized to slot 1 of the expansion board, with David proposing a sprayed-and-painted batch — clear example of the community productizing each other's work.
- [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) ([#1912 on groups.io](https://ts2068.groups.io/g/main/message/1912)) — Tim H restores a ZX Printer with a 3D-printed belt and drives it from an Arduino Mega via a custom ZX edge-connector shield — small but emblematic of the group's range.

## All threads (263)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [TS1510 on ebay](../threads/t/ts1510-on-ebay-5854.md) [↳ #5962](https://ts2068.groups.io/g/main/message/5962) 📎 | [81 💬](https://ts2068.groups.io/g/main/message/5854) | 2024-03-18 | Carl Miles |
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-25 | JEFFREY L BURRELL |
| ⭐ [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) [↳ #5493](https://ts2068.groups.io/g/main/message/5493) 📎 | [53 💬](https://ts2068.groups.io/g/main/message/5417) | 2026-02-10 | Adam Trionfo |
| ⭐ [Timex Computer 3256 Prototype](../threads/t/timex-computer-3256-prototype-4317.md) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/4317) | 2023-12-09 | Adam Trionfo |
| ⭐ [Timex Digitizer was: Even more newsletters, featuring Willie Jones!](../threads/t/timex-digitizer-was-even-more-newsletters-featuring-willie-j-1654.md) [↳ #1693](https://ts2068.groups.io/g/main/message/1693) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/1654) | 2022-07-20 | David Anderson |
| ⭐ [2068 relay board](../threads/t/2068-relay-board-1589.md) 📎 | [43 💬](https://ts2068.groups.io/g/main/message/1589) | 2022-07-06 | Tim H |
| ⭐ [Larken 256K RamDisk](../threads/t/larken-256k-ramdisk-576.md) [↳ #1685](https://ts2068.groups.io/g/main/message/1685) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/576) | 2022-06-28 | Neil C. |
| ⭐ [Archiving "Timeblasters" by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) [↳ #3365](https://ts2068.groups.io/g/main/message/3365) 📎 | [37 💬](https://ts2068.groups.io/g/main/message/3129) | 2023-05-05 | Adam Trionfo |
| ⭐ [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) 📎 | [36 💬](https://ts2068.groups.io/g/main/message/306) | 2022-05-23 | JEFFREY L BURRELL |
| ⭐ [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase...](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/7339) | 2026-03-09 | Carl Miles |
| ⭐ [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| ⭐ [Renumber Programs](../threads/t/renumber-programs-4663.md) [↳ #4871](https://ts2068.groups.io/g/main/message/4871) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [Digest Number 261](../threads/t/digest-number-261-1000654.md) | [28 💬](https://archive.org/details/ts2068messages) | 2005-07-09 | James Diffendaffer |
| ⭐ [First steps in getting Microdrives running on a TS2068...](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8607) | 2025-11-09 | Carl Miles |
| ⭐ [Switchable Timex Sinclair 2068 ROM modification](../threads/t/switchable-timex-sinclair-2068-rom-modification-1003483.md) 📎 | [26 💬](https://archive.org/details/ts2068messages) | 2019-06-23 | Richard Atkinson |
| ⭐ [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6932) | 2024-08-25 | josef.jelinek |
| ⭐ [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/1912) | 2022-10-09 | Tim H |
| ⭐ [ZX81 / TS1000 Motherboard](../threads/t/zx81-ts1000-motherboard-6907.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6907) | 2025-04-01 | Ryan Gray |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [TS2068 twister boards](../threads/t/ts2068-twister-boards-1002527.md) | [22 💬](https://archive.org/details/ts2068messages) | 2011-01-21 | zxbruno |
| ⭐ [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3762) | 2023-06-20 | Michael A. Druckenmiller |
| ⭐ [New Mexico Timex Companies; was: ROM code calls in the 2068](../threads/t/new-mexico-timex-companies-was-rom-code-calls-in-the-2068-2770.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/2770) | 2023-05-19 | Adam Trionfo |
| ⭐ [TS2068 Sound Issue](../threads/t/ts2068-sound-issue-5733.md) [↳ #5771](https://ts2068.groups.io/g/main/message/5771) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5733) | 2024-01-25 | Carl Miles |
| ⭐ [TS1510 clone](../threads/t/ts1510-clone-1002322.md) 📎 | [21 💬](https://archive.org/details/ts2068messages) | 2009-07-22 | Luis Alberto D'Ardis |
| ⭐ [TS2068 Spectrum ROM/emulator board/etc](../threads/t/ts2068-spectrum-rom-emulator-board-etc-1002809.md) | [18 💬](https://archive.org/details/ts2068messages) | 2011-05-24 | pxx1_2000_32724 |
| ⭐ [Interesting announcements from last night’s Load ZX Museum livestream](../threads/t/interesting-announcements-from-last-night-s-load-zx-museum-l-4623.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4623) | 2023-11-03 | David Anderson |
| ⭐ [JLO Disk Boards & Printer Board](../threads/t/jlo-disk-boards-printer-board-4111.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/4111) | 2024-09-13 | Adam Trionfo |
| ⭐ [YUV to RGB conversion PCB from David...](../threads/t/yuv-to-rgb-conversion-pcb-from-david-5594.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/5594) | 2024-01-14 | Carl Miles |
| ⭐ [TS Pico interface](../threads/t/ts-pico-interface-2304.md) | [16 💬](https://ts2068.groups.io/g/main/message/2304) | 2022-11-25 | Ricardo Calcagno |
| ⭐ [2068 ROM Sources](../threads/t/2068-rom-sources-1000358.md) [↳](../threads/t/2068-rom-sources-1000358.md) | [16 💬](https://archive.org/details/ts2068messages) | 2004-08-03 | aralbrec |
| ⭐ [Twister Board](../threads/t/twister-board-1000075.md) 📎 | [16 💬](https://archive.org/details/ts2068messages) | 2011-09-08 | Hector Jorge Picone |
| ⭐ [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3831) | 2023-06-22 | Michael A. Druckenmiller |
| ⭐ [Potential full color video solution](../threads/t/potential-full-color-video-solution-386.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/386) | 2021-10-27 | David Anderson |
| ⭐ [Video Board Update](../threads/t/video-board-update-3253.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3253) | 2023-05-16 | JEFFREY L BURRELL |
| ⭐ [Sinclair ZX80 and the Chroma80](../threads/t/sinclair-zx80-and-the-chroma80-6152.md) [↳ #6224](https://ts2068.groups.io/g/main/message/6224) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/6152) | 2024-03-30 | Carl Miles |
| ⭐ [A glorious day!](../threads/t/a-glorious-day-66.md) [↳ #79](https://ts2068.groups.io/g/main/message/79) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/66) | 2022-03-31 | Adam Trionfo |
| ⭐ [JLO Disk Interface](../threads/t/jlo-disk-interface-384.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/384) | 2022-01-28 | Willie Jones |
| ⭐ [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| ⭐ [Michaud/SMUG video digitizer](../threads/t/michaud-smug-video-digitizer-1773.md) | [13 💬](https://ts2068.groups.io/g/main/message/1773) | 2022-07-17 | David Anderson |
| ⭐ [FPGA TS2068](../threads/t/fpga-ts2068-1003800.md) | [12 💬](https://archive.org/details/ts2068messages) | 2016-05-16 | jburrell7 |
| ⭐ [Terminator 1000 - batery powered Timex 1000](../threads/t/terminator-1000-batery-powered-timex-1000-6703.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6703) | 2024-07-01 | Greg Skuza |
| ⭐ [Investigating the Spectrum's RS232 Interface (ZX Interface 1), for a potential 2](../threads/t/investigating-the-spectrum-s-rs232-interface-zx-interface-1--6293.md) [↳ #6326](https://ts2068.groups.io/g/main/message/6326) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6293) | 2024-03-14 | Jon |
| ⭐ [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| ⭐ [RGB Adapter for T/S 2068](../threads/t/rgb-adapter-for-t-s-2068-1003205.md) 📎 | [11 💬](https://archive.org/details/ts2068messages) | 2012-03-10 | Rod H |
| ⭐ [FPGA Version of TS2068 - Need Opinions](../threads/t/fpga-version-of-ts2068-need-opinions-1002405.md) | [11 💬](https://archive.org/details/ts2068messages) | 2009-08-24 | cheveron |
| ⭐ [Hardware help?](../threads/t/hardware-help-2852.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/2852) | 2023-02-25 | David Anderson |
| ⭐ [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7205) | 2024-10-23 | Ricardo Calcagno |
| ⭐ [Timex 2068 cartridges... home made ones too](../threads/t/timex-2068-cartridges-home-made-ones-too-1000944.md) | [10 💬](https://archive.org/details/ts2068messages) | 2006-05-15 | M. Emrah Oral |
| ⭐ [Request: Twister board feedback](../threads/t/request-twister-board-feedback-1003054.md) | [9 💬](https://archive.org/details/ts2068messages) | 2012-07-06 | Al Hartman |
| ⭐ [CDs as a storage device -- my successes and failures thus far](../threads/t/cds-as-a-storage-device-my-successes-and-failures-thus-far-1000519.md) | [9 💬](https://archive.org/details/ts2068messages) | 2004-10-24 | Bruno Florindo |
| ⭐ [rare schematic](../threads/t/rare-schematic-1002935.md) | [9 💬](https://archive.org/details/ts2068messages) | 2011-08-11 | sssteve5 |
| ⭐ [ZX-Wespi-Nano project](../threads/t/zx-wespi-nano-project-8677.md) | [9 💬](https://ts2068.groups.io/g/main/message/8677) | 2025-11-18 | larry lorenson |
| ⭐ [Power Circuitry Replacement](../threads/t/power-circuitry-replacement-5314.md) | [9 💬](https://ts2068.groups.io/g/main/message/5314) | 2023-12-26 | David Anderson |
| ⭐ [Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 - Br](../threads/t/starting-to-design-a-ts1560-bus-expansion-unit-for-the-zx81--7715.md) | [9 💬](https://ts2068.groups.io/g/main/message/7715) | 2025-02-10 | David Anderson |
| ⭐ [ROM replacement services](../threads/t/rom-replacement-services-1001266.md) | [9 💬](https://archive.org/details/ts2068messages) | 2007-05-09 | Jarek Adamski |
| ⭐ [FuJinet](../threads/t/fujinet-7204.md) | [9 💬](https://ts2068.groups.io/g/main/message/7204) | 2024-10-15 | Floppy Days Podcast - Ra |
| ⭐ [TS-2068 128K](../threads/t/ts-2068-128k-1003565.md) | [9 💬](https://archive.org/details/ts2068messages) | 2019-08-03 | fuentesea |
| ⭐ [TS2068 and arduino](../threads/t/ts2068-and-arduino-1003062.md) | [8 💬](https://archive.org/details/ts2068messages) | 2014-12-29 | marcel.racine22 |
| ⭐ [Have Twister board, now what?](../threads/t/have-twister-board-now-what-1003043.md) | [8 💬](https://archive.org/details/ts2068messages) | 2011-09-08 | Mark Martin |
| ⭐ [Would anyone be interested in a TS2068 version of the DTV64?](../threads/t/would-anyone-be-interested-in-a-ts2068-version-of-the-dtv64-1002924.md) | [8 💬](https://archive.org/details/ts2068messages) | 2011-07-06 | cheveron |
| ⭐ [Timex Sinclair PROM Burner](../threads/t/timex-sinclair-prom-burner-6089.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/6089) | 2024-02-21 | andy |
| ⭐ [Convert TS2068 into ZX Spectrum 128K](../threads/t/convert-ts2068-into-zx-spectrum-128k-1001909.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-07-03 | zxbruno |
| ⭐ [TS 2068 Edge Connector Source / Advice for RGB Connection](../threads/t/ts-2068-edge-connector-source-advice-for-rgb-connection-1001437.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-01-07 | Adam Trionfo |
| ⭐ [Yamaha Sound from Speaker or TV](../threads/t/yamaha-sound-from-speaker-or-tv-1003913.md) 📎 | [7 💬](https://archive.org/details/ts2068messages) | 2017-04-04 | Adam Trionfo |
| ⭐ [Been busy but have some good news (twister board)](../threads/t/been-busy-but-have-some-good-news-twister-board-1002104.md) | [7 💬](https://archive.org/details/ts2068messages) | 2009-04-01 | zxbruno |
| ⭐ [TS2068 FujiNet](../threads/t/ts2068-fujinet-1328.md) | [7 💬](https://ts2068.groups.io/g/main/message/1328) | 2022-04-30 | thatoldnerd |
| ⭐ [Serial Port Works](../threads/t/serial-port-works-4023.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4023) | 2023-07-18 | kevin.personal |
| ⭐ [redesigned ts1510 clone](../threads/t/redesigned-ts1510-clone-7353.md) | [7 💬](https://ts2068.groups.io/g/main/message/7353) | 2024-12-15 | larry lorenson |
| ⭐ [Proposal for FPGA based advanced 2068](../threads/t/proposal-for-fpga-based-advanced-2068-51.md) | [7 💬](https://ts2068.groups.io/g/main/message/51) | 2021-05-15 | jburrell7 |
| ⭐ [Hybrid 2068/spectrum 48k rom mod](../threads/t/hybrid-2068-spectrum-48k-rom-mod-1003549.md) | [6 💬](https://archive.org/details/ts2068messages) | 2014-03-31 | quantam2001 |
| ⭐ [TS2068 switchable ROM Method](../threads/t/ts2068-switchable-rom-method-1003516.md) | [6 💬](https://archive.org/details/ts2068messages) | 2014-01-07 | Chris Raynak |
| ⭐ [T/S 2068 version of a ZXSpand](../threads/t/t-s-2068-version-of-a-zxspand-1003185.md) | [6 💬](https://archive.org/details/ts2068messages) | 2012-06-20 | John |
| ⭐ [New FPGA Board](../threads/t/new-fpga-board-2362.md) | [6 💬](https://ts2068.groups.io/g/main/message/2362) | 2022-11-19 | JEFFREY L BURRELL |
| ⭐ ["Building the Backplane Connector"](../threads/t/building-the-backplane-connector-1002568.md) | [6 💬](https://archive.org/details/ts2068messages) | 2010-03-07 | Adam Trionfo |
| ⭐ [Lack of cartridge port on updated 2068](../threads/t/lack-of-cartridge-port-on-updated-2068-4337.md) | [6 💬](https://ts2068.groups.io/g/main/message/4337) | 2023-09-21 | David Anderson |
| ⭐ [TS-1500 Schematic](../threads/t/ts-1500-schematic-966.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/966) | 2022-03-10 | Carl Miles |
| ⭐ [Timex Sinclair Online User Group Meeting Sunday, Sept 17](../threads/t/timex-sinclair-online-user-group-meeting-sunday-sept-17-4268.md) | [6 💬](https://ts2068.groups.io/g/main/message/4268) | 2023-09-16 | David Anderson |
| ⭐ [A breakthrough!](../threads/t/a-breakthrough-3936.md) | [6 💬](https://ts2068.groups.io/g/main/message/3936) | 2023-06-30 | David Anderson |
| ⭐ [TS2068 Cartridge Boards - Somethings Wrong](../threads/t/ts2068-cartridge-boards-somethings-wrong-3111.md) [↳ #3507](https://ts2068.groups.io/g/main/message/3507) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3111) | 2023-05-15 | David Anderson |
| ⭐ [TS2068 simple upgrade: 512kB RAM, 128kB PEROM](../threads/t/ts2068-simple-upgrade-512kb-ram-128kb-perom-1000751.md) | [5 💬](https://archive.org/details/ts2068messages) | 2005-08-14 | Jarek Adamski |
| ⭐ [TS2068 Expansion Interface Specification](../threads/t/ts2068-expansion-interface-specification-1000420.md) | [5 💬](https://archive.org/details/ts2068messages) | 2004-07-12 | Jack Boatwright |
| ⭐ [Redesigned TS1510 Clone Cartridge & Interface PCBs have arrived...](../threads/t/redesigned-ts1510-clone-cartridge-interface-pcbs-have-arrive-7278.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7278) | 2024-11-11 | Carl Miles |
| ⭐ [ROM Cartridge Address Decoding](../threads/t/rom-cartridge-address-decoding-1003730.md) | [4 💬](https://archive.org/details/ts2068messages) | 2015-08-28 | Mark J. Blair |
| ⭐ [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| ⭐ [Twister board schematic](../threads/t/twister-board-schematic-1003489.md) 📎 | [4 💬](https://archive.org/details/ts2068messages) | 2013-11-11 | Phoebus Dokos |
| ⭐ [PCB files for the Twister Project](../threads/t/pcb-files-for-the-twister-project-1003346.md) | [4 💬](https://archive.org/details/ts2068messages) | 2012-08-30 | Oscar Arthur Koepke |
| ⭐ [Ariel Ranieri’s EPROM cartridges](../threads/t/ariel-ranieri-s-eprom-cartridges-2355.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2355) | 2022-11-19 | David Anderson |
| ⭐ [Starting the upgrade to Adam's TS2068 - Power Supply and AY Stereo Sound](../threads/t/starting-the-upgrade-to-adam-s-ts2068-power-supply-and-ay-st-8691.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8691) | 2025-10-27 | Carl Miles |
| ⭐ [Twister boards (update)](../threads/t/twister-boards-update-1002662.md) | [4 💬](https://archive.org/details/ts2068messages) | 2010-04-17 | zxbruno |
| ⭐ [2068 expansion interface mock up](../threads/t/2068-expansion-interface-mock-up-949.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/949) | 2022-03-09 | Willie Jones |
| ⭐ [RAS/CAS timing from SCLD to lower RAM](../threads/t/ras-cas-timing-from-scld-to-lower-ram-4290.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4290) | 2023-09-15 | David Anderson |
| ⭐ [Hi-Res Upgrade](../threads/t/hi-res-upgrade-7815.md) | [4 💬](https://ts2068.groups.io/g/main/message/7815) | 2025-03-09 | larry lorenson |
| ⭐ [JLO DIsk Boards A & B and Printer Interface](../threads/t/jlo-disk-boards-a-b-and-printer-interface-4081.md) | [4 💬](https://ts2068.groups.io/g/main/message/4081) | 2023-08-03 | Willie Jones |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [Pinout of Oliger expansion board](../threads/t/pinout-of-oliger-expansion-board-583.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/583) | 2021-12-28 | David Anderson |
| ⭐ [ZX81/TS1000/TS1500 System ROM Replacement Cartridge and Interface PCB running SP](../threads/t/zx81-ts1000-ts1500-system-rom-replacement-cartridge-and-inte-7465.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7465) | 2024-12-21 | Carl Miles |
| ⭐ [New Replacement Faceplates / Keyboard Overlays](../threads/t/new-replacement-faceplates-keyboard-overlays-1004041.md) | [4 💬](https://archive.org/details/ts2068messages) | 2019-02-14 | Rich M |
| ⭐ [Modified Openspand - Sneek Peak](../threads/t/modified-openspand-sneek-peak-9471.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9471) | 2026-06-05 | Don Crawford |
| ⭐ [TS1500 cost reduction version Diagram](../threads/t/ts1500-cost-reduction-version-diagram-9393.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9393) | 2026-05-19 | Joao Diogo Ramos |
| ⭐ [ZX81+38 clones](../threads/t/zx81-38-clones-6757.md) | [3 💬](https://ts2068.groups.io/g/main/message/6757) | 2024-07-10 | RichJ |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [TS1000 expansion connector](../threads/t/ts1000-expansion-connector-8349.md) | [3 💬](https://ts2068.groups.io/g/main/message/8349) | 2025-07-25 | Jim Lawson |
| ⭐ [Dan's Roy's ZX81 Motherboard Upgrade](../threads/t/dan-s-roy-s-zx81-motherboard-upgrade-1369.md) | [3 💬](https://ts2068.groups.io/g/main/message/1369) | 2022-05-03 | Adam Trionfo |
| ⭐ [Cartridge door (3D model)](../threads/t/cartridge-door-3d-model-829.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/829) | 2022-02-21 | Claudius |
| ⭐ [Cartridge Board with Zif Socket](../threads/t/cartridge-board-with-zif-socket-769.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/769) | 2022-02-15 | Willie Jones |
| ⭐ [FPGA Board Update](../threads/t/fpga-board-update-442.md) | [3 💬](https://ts2068.groups.io/g/main/message/442) | 2021-11-08 | JEFFREY L BURRELL |
| ⭐ [Spectrum 1-chip IDE interface <--> 2068?](../threads/t/spectrum-1-chip-ide-interface-2068-1000775.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-09-12 | bryankvines |
| ⭐ [follow up on ZX81 clone project](../threads/t/follow-up-on-zx81-clone-project-6770.md) | [2 💬](https://ts2068.groups.io/g/main/message/6770) | 2024-07-11 | RichJ |
| ⭐ [TS2068 expansion port and cartridge port pinout diagrams?](../threads/t/ts2068-expansion-port-and-cartridge-port-pinout-diagrams-1003450.md) | [2 💬](https://archive.org/details/ts2068messages) | 2013-04-27 | unbonnevie |
| ⭐ [Digital ZX81/TS1000 back porch mod for 2C184 or earlier ULA](../threads/t/digital-zx81-ts1000-back-porch-mod-for-2c184-or-earlier-ula-9061.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9061) | 2026-03-04 | RichJ |
| ⭐ [EPROM copier](../threads/t/eprom-copier-6429.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6429) | 2024-04-02 | RichJ |
| ⭐ [WC2050 Hack to convert to serial port...](../threads/t/wc2050-hack-to-convert-to-serial-port-1000253.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-08-28 | Louis Florit |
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
| [Spectrum Next Availability?](../threads/t/spectrum-next-availability-8764.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/8764) | 2026-01-11 | Adam Trionfo |
| [Who knows how to build their own hardware...](../threads/t/who-knows-how-to-build-their-own-hardware-1001889.md) | [18 💬](https://archive.org/details/ts2068messages) | 2008-06-23 | M. Emrah Oral |
| [Old newsletters to give away](../threads/t/old-newsletters-to-give-away-1001879.md) [↳](../threads/t/old-newsletters-to-give-away-1001879.md) | [17 💬](https://archive.org/details/ts2068messages) | 2008-08-13 | Don Dindang |
| [Christmas tunes played on the TS 2608](../threads/t/christmas-tunes-played-on-the-ts-2608-7378.md) [↳ #7387](https://ts2068.groups.io/g/main/message/7387) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/7378) | 2024-12-05 | Adam Trionfo |
| [Beepers: 21 Electronics Projects for the Timex/Sinclair 1000 and 1500 Book](../threads/t/beepers-21-electronics-projects-for-the-timex-sinclair-1000--3630.md) [↳ #3634](https://ts2068.groups.io/g/main/message/3634) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3630) | 2023-05-31 | Michael A. Druckenmiller |
| [Well I finally added the Z88 to my collection...](../threads/t/well-i-finally-added-the-z88-to-my-collection-7053.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7053) | 2024-09-26 | Carl Miles |
| ["Reel to Reel" cassette player in big iron style.](../threads/t/reel-to-reel-cassette-player-in-big-iron-style-9397.md) [↳ #9449](https://ts2068.groups.io/g/main/message/9449) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/9397) | 2026-06-01 | Michael Hart |
| [Random hardware](../threads/t/random-hardware-3274.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/3274) | 2023-05-10 | Michael A. Druckenmiller |
| [Need additional moderators](../threads/t/need-additional-moderators-1002854.md) [↳](../threads/t/need-additional-moderators-1002854.md) | [12 💬](https://archive.org/details/ts2068messages) | 2011-06-24 | Louis Florit |
| [Robotics and the Sinclair and Timex computers](../threads/t/robotics-and-the-sinclair-and-timex-computers-8584.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/8584) | 2025-10-09 | Richard Rowland |
| [E-Z Keyboard Interface](../threads/t/e-z-keyboard-interface-5556.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5556) | 2024-01-14 | Richard Burt |
| [VCF Midwest in September 2025 - Tables](../threads/t/vcf-midwest-in-september-2025-tables-8135.md) [↳ #8151](https://ts2068.groups.io/g/main/message/8151) | [12 💬](https://ts2068.groups.io/g/main/message/8135) | 2025-05-30 | David Anderson |
| [ZX81 / TS1000 Bus extender](../threads/t/zx81-ts1000-bus-extender-1857.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/1857) | 2022-08-29 | Willie Jones |
| [USB](../threads/t/usb-1000456.md) [↳](../threads/t/usb-1000456.md) | [10 💬](https://archive.org/details/ts2068messages) | 2004-08-04 | aralbrec |
| [TS Online User Group Meeting Monday October 6](../threads/t/ts-online-user-group-meeting-monday-october-6-8568.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8568) | 2025-10-05 | Adam Trionfo |
| [TS Online User Group Meeting Monday March 31⚠️](../threads/t/ts-online-user-group-meeting-monday-march-31-7856.md) [↳ #7871](https://ts2068.groups.io/g/main/message/7871) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7856) | 2025-03-31 | David Anderson |
| [3” disks to borrow?](../threads/t/3-disks-to-borrow-547.md) | [9 💬](https://ts2068.groups.io/g/main/message/547) | 2021-12-18 | Neil C. |
| [T/S 2068 Type-In's](../threads/t/t-s-2068-type-in-s-20.md) [↳ #344](https://ts2068.groups.io/g/main/message/344) | [9 💬](https://ts2068.groups.io/g/main/message/20) | 2021-09-01 | JEFFREY L BURRELL |
| [A little something I'm working on](../threads/t/a-little-something-i-m-working-on-9508.md) | [8 💬](https://ts2068.groups.io/g/main/message/9508) | 2026-06-29 | Luis Alberto D'Ardis |
| [New Interface - Yet Again](../threads/t/new-interface-yet-again-1000437.md) | [8 💬](https://archive.org/details/ts2068messages) | 2004-07-19 | Jeff |
| [Timex 2068 Relay board](../threads/t/timex-2068-relay-board-298.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/298) | 2021-08-13 | Willie Jones |
| [[SpecDrum] - Information](../threads/t/specdrum-information-1001173.md) | [8 💬](https://archive.org/details/ts2068messages) | 2006-12-14 | [CVN].Gitann0 |
| [Compatible low profille keyboard for TS1000 keycaps?](../threads/t/compatible-low-profille-keyboard-for-ts1000-keycaps-9308.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9308) | 2026-04-25 | Michael Hart |
| [Testing my new TSPico and VGA video cards](../threads/t/testing-my-new-tspico-and-vga-video-cards-6687.md) | [7 💬](https://ts2068.groups.io/g/main/message/6687) | 2024-06-26 | JEFFREY L BURRELL |
| [rtty](../threads/t/rtty-1003158.md) | [7 💬](https://archive.org/details/ts2068messages) | 2012-01-11 | Billiam |
| [Twister Boards - good news](../threads/t/twister-boards-good-news-1003021.md) | [7 💬](https://archive.org/details/ts2068messages) | 2011-08-26 | zxspectrum128 |
| [A future project.](../threads/t/a-future-project-7518.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/7518) | 2025-01-08 | Christian Mann |
| [Timex/Sinclair Online User Group Meeting: Sunday, March 19](../threads/t/timex-sinclair-online-user-group-meeting-sunday-march-19-2996.md) | [6 💬](https://ts2068.groups.io/g/main/message/2996) | 2023-03-20 | David Anderson |
| [Romswitch - nice surprise](../threads/t/romswitch-nice-surprise-6752.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6752) | 2024-07-10 | John Lech |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| [Interface Cost](../threads/t/interface-cost-1000555.md) | [6 💬](https://archive.org/details/ts2068messages) | 2004-11-27 | bryankvines |
| [BB-1 Control Module](../threads/t/bb-1-control-module-6143.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6143) | 2024-02-22 | andy |
| [TS 2068 RS-232 output from joystick port details](../threads/t/ts-2068-rs-232-output-from-joystick-port-details-5677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5677) | 2024-01-17 | qwertyfan2000 |
| [Thought experiment - Interfacing a TS2040 Printer to something more modern?](../threads/t/thought-experiment-interfacing-a-ts2040-printer-to-something-1599.md) | [6 💬](https://ts2068.groups.io/g/main/message/1599) | 2022-06-16 | David Anderson |
| [Game Title from zoom meeting](../threads/t/game-title-from-zoom-meeting-8233.md) [↳ #8241](https://ts2068.groups.io/g/main/message/8241) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8233) | 2025-06-23 | Paul Anderson |
| [ZX spectrum keycaps](../threads/t/zx-spectrum-keycaps-8141.md) | [6 💬](https://ts2068.groups.io/g/main/message/8141) | 2025-06-03 | Tim H |
| [2060-like expansion unit ideas](../threads/t/2060-like-expansion-unit-ideas-4719.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4719) | 2023-11-06 | David Anderson |
| [TS 1500 Computer Padded Case](../threads/t/ts-1500-computer-padded-case-7955.md) [↳ #7959](https://ts2068.groups.io/g/main/message/7959) | [6 💬](https://ts2068.groups.io/g/main/message/7955) | 2025-04-19 | SuperMikeNJ |
| [Found this on eBay](../threads/t/found-this-on-ebay-7307.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/7307) | 2024-11-20 | Greg Skuza |
| [ZX81 clone saga continues](../threads/t/zx81-clone-saga-continues-6778.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/6778) | 2024-07-18 | RichJ |
| [to David](../threads/t/to-david-6627.md) | [5 💬](https://ts2068.groups.io/g/main/message/6627) | 2024-07-07 | RichJ |
| [VCF exhibiting](../threads/t/vcf-exhibiting-8988.md) | [5 💬](https://ts2068.groups.io/g/main/message/8988) | 2026-01-20 | David Anderson |
| [Interface PCB](../threads/t/interface-pcb-1000511.md) | [5 💬](https://archive.org/details/ts2068messages) | 2004-09-23 | Jeff |
| [rx-81 zodex (or Budget robitics) expansion board](../threads/t/rx-81-zodex-or-budget-robitics-expansion-board-7829.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7829) | 2025-10-08 | Richard Rowland |
| [projects update](../threads/t/projects-update-1002714.md) | [5 💬](https://archive.org/details/ts2068messages) | 2010-09-07 | cheveron |
| [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| [TS2068 FPGA implementation](../threads/t/ts2068-fpga-implementation-4166.md) | [5 💬](https://ts2068.groups.io/g/main/message/4166) | 2023-08-25 | Phoebus R. Dokos |
| [Call for topics and questions: Sunday, Mar 19 meeting](../threads/t/call-for-topics-and-questions-sunday-mar-19-meeting-2989.md) | [4 💬](https://ts2068.groups.io/g/main/message/2989) | 2023-03-16 | David Anderson |
| [Repurposing a ZX81 RAM pack](../threads/t/repurposing-a-zx81-ram-pack-6606.md) | [4 💬](https://ts2068.groups.io/g/main/message/6606) | 2024-06-24 | Ryan Gray |
| [TS Expansion Interface](../threads/t/ts-expansion-interface-1000561.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-11-28 | Jeff |
| [FPGA Configuration](../threads/t/fpga-configuration-1000500.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-08-12 | aralbrec |
| [2068 Interface](../threads/t/2068-interface-1000433.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-07-21 | aralbrec |
| [Emulator keyboard](../threads/t/emulator-keyboard-2209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2209) | 2022-10-25 | Ryan Gray |
| [Zebra OS-64](../threads/t/zebra-os-64-455.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/455) | 2022-09-24 | Adam Trionfo |
| [programmable joystick](../threads/t/programmable-joystick-8166.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8166) | 2025-06-03 | larry lorenson |
| [ZX divIDE+ interface / Polish postal service, ZX-Matrix, Sinclair USB](../threads/t/zx-divide-interface-polish-postal-service-zx-matrix-sinclair-1001941.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-07-15 | M. Emrah Oral |
| [Powerful Projects with your Timex/Sinclair](../threads/t/powerful-projects-with-your-timex-sinclair-1001669.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-02-18 | Adam Trionfo |
| [Powerful Projects with your Timex/Sinclair‏](../threads/t/powerful-projects-with-your-timex-sinclair-1001671.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-02-12 | Bill Loguidice |
| [RS232/wifi](../threads/t/rs232-wifi-573.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/573) | 2021-12-21 | David Anderson |
| [ZX80 badge for VCF](../threads/t/zx80-badge-for-vcf-7235.md) | [4 💬](https://ts2068.groups.io/g/main/message/7235) | 2024-10-20 | Lee Hart |
| [Universal Memory Cartridge Board](../threads/t/universal-memory-cartridge-board-1000968.md) | [4 💬](https://archive.org/details/ts2068messages) | 2006-07-19 | Jarek Adamski |
| [ZX81NU ZX81 clone](../threads/t/zx81nu-zx81-clone-7118.md) | [3 💬](https://ts2068.groups.io/g/main/message/7118) | 2024-10-02 | RichJ |
| [Zebra joystick](../threads/t/zebra-joystick-3297.md) | [3 💬](https://ts2068.groups.io/g/main/message/3297) | 2023-04-26 | larry lorenson |
| [Twister boards](../threads/t/twister-boards-9437.md) | [3 💬](https://ts2068.groups.io/g/main/message/9437) | 2026-05-28 | David Laffineuse |
| [New TS2068 Computer Possible?](../threads/t/new-ts2068-computer-possible-1000753.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-09-16 | Jeff |
| [ZX-Spectrum 48k Clone](../threads/t/zx-spectrum-48k-clone-1003569.md) | [3 💬](https://archive.org/details/ts2068messages) | 2014-05-10 | alhartman6 |
| [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-28 | RichJ |
| [Update for TS Interface](../threads/t/update-for-ts-interface-1000551.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-11-17 | Jeff |
| [Updates...](../threads/t/updates-1000535.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-10-24 | indygolunaria |
| [Expansion Interface](../threads/t/expansion-interface-1000480.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-08-25 | Jeff |
| [Interface Codec](../threads/t/interface-codec-1000498.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-08-09 | Jeff |
| [General Interface Stuff](../threads/t/general-interface-stuff-1000489.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-08-05 | Jeff |
| [Interface Schematics](../threads/t/interface-schematics-1000455.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-07-19 | Jeff |
| [Some Projects](../threads/t/some-projects-1000409.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-07-07 | Jack |
| [YAMOD.ATBUS - fast IDE multiplexer](../threads/t/yamod-atbus-fast-ide-multiplexer-1000403.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-07-06 | Jarek Adamski |
| [CD-ROM for TS computers](../threads/t/cd-rom-for-ts-computers-1000326.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-01-21 | stevenreardon |
| [TS-2068 /1000 Files (PDF's) of Hardware](../threads/t/ts-2068-1000-files-pdf-s-of-hardware-1001651.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Neil |
| [Wireless ZX Spectrum :)‏](../threads/t/wireless-zx-spectrum-1001587.md) | [3 💬](https://archive.org/details/ts2068messages) | 2008-02-14 | Adam Trionfo |
| [zx wespi board](../threads/t/zx-wespi-board-7791.md) | [3 💬](https://ts2068.groups.io/g/main/message/7791) | 2025-03-11 | larry lorenson |
| [Good Morning - Where's my head at](../threads/t/good-morning-where-s-my-head-at-4193.md) | [3 💬](https://ts2068.groups.io/g/main/message/4193) | 2023-08-22 | David Anderson |
| [ROM replacement on the 2068](../threads/t/rom-replacement-on-the-2068-1001275.md) | [3 💬](https://archive.org/details/ts2068messages) | 2007-05-29 | Rod H |
| [Questions about ts2068cart](../threads/t/questions-about-ts2068cart-1003980.md) [↳](../threads/t/questions-about-ts2068cart-1003980.md) | [2 💬](https://archive.org/details/ts2068messages) | 2017-12-12 | shanedownes |
| [Question for the technical guys](../threads/t/question-for-the-technical-guys-1000868.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-12-25 | Paulo Leite |
| [TS2068 Power supply & Rom Switch](../threads/t/ts2068-power-supply-rom-switch-1003556.md) | [2 💬](https://archive.org/details/ts2068messages) | 2014-01-31 | rjburt56 |
| [Overload the Buss](../threads/t/overload-the-buss-1003356.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-09-19 | pxx1_2000_32724 |
| [Hackaday on the 1000 keyboard](../threads/t/hackaday-on-the-1000-keyboard-2230.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2230) | 2022-10-25 | David Anderson |
| [New bus interface for ZX Spectrum!](../threads/t/new-bus-interface-for-zx-spectrum-1000235.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-07-19 | Jarek Adamski |
| [Sound Signal on P1 Connector](../threads/t/sound-signal-on-p1-connector-1002563.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-03-05 | Adam Trionfo |
| [Spectrenstein Mk I](../threads/t/spectrenstein-mk-i-8332.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8332) | 2025-07-21 | Christian Mann |
| [ZX keyboard beeper](../threads/t/zx-keyboard-beeper-1391.md) | [2 💬](https://ts2068.groups.io/g/main/message/1391) | 2022-05-05 | Jeff Mazur |
| [RC2014 Pro - Homebrew Z80 Computer Kit](../threads/t/rc2014-pro-homebrew-z80-computer-kit-4384.md) | [2 💬](https://ts2068.groups.io/g/main/message/4384) | 2023-09-27 | John Mobley |
| [FPGA Board Blurb](../threads/t/fpga-board-blurb-3829.md) | [2 💬](https://ts2068.groups.io/g/main/message/3829) | 2023-06-19 | JEFFREY L BURRELL |
| Zx81Nu info | [1 💬](https://ts2068.groups.io/g/main/message/7130) | 2024-10-03 | RichJ |
| [TS2068 Cartridge Board](../threads/t/ts2068-cartridge-board-1004001.md) | [1 💬](https://archive.org/details/ts2068messages) | 2018-07-06 | alhartman6 |
| S-100 connection | [1 💬](https://ts2068.groups.io/g/main/message/9524) | 2026-06-29 | David Anderson |
| [Network interface on 8251 USART](../threads/t/network-interface-on-8251-usart-1000938.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-04-05 | Jarek Adamski |
| [ZX1541 - new schematics and description, etc...](../threads/t/zx1541-new-schematics-and-description-etc-1000937.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-03-24 | Jarek Adamski |
| [NTSC beta tester wanted](../threads/t/ntsc-beta-tester-wanted-1000928.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-03-11 | Andrew Owen |
| [Build a Microcomputer-Controlled Robot by B.C. Taylor](../threads/t/build-a-microcomputer-controlled-robot-by-b-c-taylor-1003824.md) | [1 💬](https://archive.org/details/ts2068messages) | 2015-12-08 | des.1950 |
| [TS-2068 Cartridge Boards...](../threads/t/ts-2068-cartridge-boards-1003797.md) | [1 💬](https://archive.org/details/ts2068messages) | 2015-11-10 | alhartman6 |
| [TSPico beta testing and ZX81+38 clone](../threads/t/tspico-beta-testing-and-zx81-38-clone-6639.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6639) | 2024-06-12 | RichJ |
| [Bus splitter - request for comments.](../threads/t/bus-splitter-request-for-comments-1000644.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-03-23 | Jarek Adamski |
| [ZX Spectrum Laptop](../threads/t/zx-spectrum-laptop-1003344.md) | [1 💬](https://archive.org/details/ts2068messages) | 2012-08-20 | pxx1_2000_32724 |
| [CD as a mass storage device -- Success and failure so far.](../threads/t/cd-as-a-mass-storage-device-success-and-failure-so-far-1000524.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-09-17 | hatulzabad |
| [FPGA Configuration Redux](../threads/t/fpga-configuration-redux-1000508.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-08-15 | Jeff |
| Quicksilva ZX80/ZX81 Hardware | [1 💬](https://ts2068.groups.io/g/main/message/6375) | 2024-03-18 | Adam Trionfo |
| [ROM Chips](../threads/t/rom-chips-1003056.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-10-04 | Rich M |
| potential topic for hardware folks to explore | [1 💬](https://ts2068.groups.io/g/main/message/6292) | 2024-03-10 | Paul Holmgren |
| [Highspeed Bus Expansion](../threads/t/highspeed-bus-expansion-1000410.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-06 | Jeff |
| [My idea for memory upgrade](../threads/t/my-idea-for-memory-upgrade-1000407.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-06 | Jarek Adamski |
| [2068 Project](../threads/t/2068-project-1000405.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-01 | Jeff |
| [2068 Expansion](../threads/t/2068-expansion-1000391.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-06-25 | Jeff |
| [ROMSWITCH](../threads/t/romswitch-1002874.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-05-21 | pxx1_2000_32724 |
| [Hardware Hacking on the TS2068 - Redo](../threads/t/hardware-hacking-on-the-ts2068-redo-1000334.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-02-17 | jburrell7 |
| [Hardware Hacking on the 2068](../threads/t/hardware-hacking-on-the-2068-1000330.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-02-17 | jburrell7 |
| [SP0256-AL2 and CTS256-AL2 chipsets](../threads/t/sp0256-al2-and-cts256-al2-chipsets-1000259.md) 📎 | [1 💬](https://archive.org/details/ts2068messages) | 2003-09-13 | Stephen Wenzler |
| [Suntronics Full Size Keyboard Conversion](../threads/t/suntronics-full-size-keyboard-conversion-1000233.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-06-26 | Louis Florit |
| [I'M ALIVE ;) (TS audio output)](../threads/t/i-m-alive-ts-audio-output-1002561.md) | [1 💬](https://archive.org/details/ts2068messages) | 2010-03-04 | MISTER BEEP |
| [ebay: Byteback module....](../threads/t/ebay-byteback-module-1000059.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-06-17 | Louis Florit |
| [FPGA Stuff](../threads/t/fpga-stuff-1000486.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-26 | Jeff |
| [24 Bit Addressing Concept Maybe](../threads/t/24-bit-addressing-concept-maybe-5040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/5040) | 2023-11-30 | Michael A. Druckenmiller |
| [Audio Card](../threads/t/audio-card-1000483.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-24 | Jeff |
| [Where to submit hardware to be made?](../threads/t/where-to-submit-hardware-to-be-made-1002118.md) | [1 💬](https://archive.org/details/ts2068messages) | 2009-03-23 | zxbruno |
| TS2068 update opinion | [1 💬](https://ts2068.groups.io/g/main/message/8013) | 2025-05-05 | Jay M |
| 3D printed cases | [1 💬](https://ts2068.groups.io/g/main/message/4119) | 2023-08-13 | Floppy Days Podcast - Ra |
| Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 | [1 💬](https://ts2068.groups.io/g/main/message/7740) | 2025-02-10 | larry lorenson |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-26 | JEFFREY L BURRELL |
| 2023-06-27 Serial Port Update | [1 💬](https://ts2068.groups.io/g/main/message/3909) | 2023-06-27 | Michael A. Druckenmiller |
| [TS1510 new system and info on the ZX81NU build PCB I sent to you.](../threads/t/ts1510-new-system-and-info-on-the-zx81nu-build-pcb-i-sent-to-7497.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7497) | 2025-01-03 | RichJ |
| TS1500 cartridge systems | [1 💬](https://ts2068.groups.io/g/main/message/7463) | 2024-12-19 | RichJ |
| ZX Spectrum single-board computer with a built-in keyboard and display | [1 💬](https://ts2068.groups.io/g/main/message/7336) | 2024-11-21 | peyton.bratton |
| Amplifying the AY-3-8912 through jack | [1 💬](https://ts2068.groups.io/g/main/message/7239) | 2024-10-22 | Fabrizio |
| [Timex Sinclair Online User Group Meeting Sunday, Oct 15](../threads/t/timex-sinclair-online-user-group-meeting-sunday-oct-15-4442.md) | [5 💬](https://ts2068.groups.io/g/main/message/4442) | 2023-10-24 | David Anderson |
| [Computer Kits; was: RE: Average age of group members‏](../threads/t/computer-kits-was-re-average-age-of-group-members-1001638.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-11 | Adam Trionfo |
| [zx81NU PCB](../threads/t/zx81nu-pcb-7270.md) | [2 💬](https://ts2068.groups.io/g/main/message/7270) | 2024-10-29 | RichJ |
| To Carl | [1 💬](https://ts2068.groups.io/g/main/message/6629) | 2024-05-31 | RichJ |
| Next group Zoom meeting: Sunday, Nov 19 | [1 💬](https://ts2068.groups.io/g/main/message/4812) | 2023-11-13 | David Anderson |
| Reminder: Zoom meeting on Monday, Nov 6th | [1 💬](https://ts2068.groups.io/g/main/message/4645) | 2023-10-31 | David Anderson |
| This evening’s meeting: Clark Calkins, Ingo’s big ZX adventures | [1 💬](https://ts2068.groups.io/g/main/message/3948) | 2023-07-03 | David Anderson |