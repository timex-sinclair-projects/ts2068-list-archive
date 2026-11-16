# Joysticks & controllers

*Joysticks and game controllers, Kempston, and joystick interfaces.*

**25 threads · 211 messages · 2003-02-19 → 2026-10-05**

The TS2068's joystick ports use standard 9-pin Atari-compatible connectors but are read through the AY sound chip — not as a Kempston interface — which catches many newcomers off guard. The list repeatedly clarified this distinction: Spectrum software written for Kempston will not work on the native ports without modification, while any standard five-switch Atari 2600-style joystick (or modern equivalents like the Hyperkin Tropper or Atari 7800 controller) plugs straight in and works. The TC2048, by contrast, has a built-in Kempston. The TS2090 "Command Stick," Timex's own branded peripheral, turns out to be a Kempston-adapter add-on rather than a native-port device — it surfaces occasionally on eBay and Etsy at prices well above its original 1983 cost.

Testing and diagnostics came up in several threads. A short BASIC program using the STICK(1,1)/STICK(2,2) commands became the community's standard sanity-check; Carl Miles shared it at the February 2025 ABQ meeting and a subtle typo in the posted version — STICK(2,1) on line 12 instead of STICK(1,2) — caused Adam Trionfo's right port to appear dead before the error was spotted. Kevin Steinhaus also shared a bilingual joystick-tester program originally written by Ariel in Portugal, which auto-detects whether it's running on a 2068 (loading a second tape block for the STICK command) and covers both native ports and a Kempston interface.

The ZX81/TS1000 side of the topic is messier: no single standard existed for joystick expansion on that platform, with multiple incompatible port-address schemes documented in the community's references. The ZXpand+ and the JOY81 (two GAL chips plus 2K SRAM) offer software-configurable key-mapping as a modern solution; Carl Miles integrated JOY81 into his TS1068 all-in-one PCB. The programmability solves the perennial problem that different TS1000 games expect joystick directions mapped to different keys.

Several threads drifted into joystick territory from other starting points. The "TS2068 Serial Port Cards - Busted" thread turned into a technical discussion of whether the joystick port diodes prevent the lines from being driven as outputs for serial use (conclusion: yes, input-only). The "ZXDesk 2068 port" thread and a March 2024 Zoom-meeting planning thread both evolved into discussions of possible mouse interfaces for the 2068 — the joystick connector has enough pins (+5V, GND, strobe, five data lines) to support a mouse with a PIC or similar controller, and a group order of Velesoft PS/2-to-joystick-port mouse interfaces had been organised years earlier in Europe.

## Key threads

- [TS2068 JOYSTICK ports?](https://archive.org/details/ts2068messages) ([archive.org](https://archive.org/details/ts2068messages)) — Definitive technical reference: full 9-pin pin-out table and explanation that the 2068 reads joystick data via the AY chip, not as a Kempston interface.
- [Atari 7800 Controller on T/S 2068?](../threads/t/the-timex-1000-isn-t-a-2068-62.md) ([#62 on groups.io](https://ts2068.groups.io/g/main/message/62)) — Side-by-side pinout comparison of the 7800 and 2068 connectors, confirming safe compatibility; Adam later reported back that the controller worked without damage.
- [Nice Joystick tester (in T/S 2068 PD Software Catalog? thread)](https://ts2068.groups.io/g/main/message/711) ([#711 on groups.io](https://ts2068.groups.io/g/main/message/711)) — Kevin Steinhaus shared a bilingual joystick-tester that auto-detects the 2068 and tests both native ports plus a Kempston interface — the most practical software tool in the topic.
- [ABQ User Group Meeting - Sat. Feb. 1, 2025](https://ts2068.groups.io/g/main/message/7759) ([#7759 on groups.io](https://ts2068.groups.io/g/main/message/7759)) — Live debugging session using Carl's STICK()-based BASIC test program; a one-character typo made the right port appear dead, illustrating the gotcha with the STICK command's argument order.
- [TS2068 Serial Port Cards - Busted (drifted)](https://ts2068.groups.io/g/main/message/3845) ([#3845 on groups.io](https://ts2068.groups.io/g/main/message/3845)) — Thread drifted into whether the joystick port diodes allow output use for serial; established that the port is input-only by design.
- [2068 mouse was ZXDesk 2068 port (drifted)](https://ts2068.groups.io/g/main/message/9919) ([#9919 on groups.io](https://ts2068.groups.io/g/main/message/9919)) — Thread drifted from a GEOS-like desktop port into a detailed survey of mouse interface options for the 2068 joystick connector, including the Wico trackball and Velesoft PS/2 adapter.
- [programmable joystick](https://ts2068.groups.io/g/main/message/8168) ([#8168 on groups.io](https://ts2068.groups.io/g/main/message/8168)) — Carl Miles revealed that his TS1068 PCB integrates the JOY81 programmable joystick (two GAL chips, 2K SRAM), solving the key-mapping fragmentation problem for TS1000 software.
- [TS2090 joystick on ebay](https://archive.org/details/ts2068messages) ([archive.org](https://archive.org/details/ts2068messages)) — Al Hartman clarified that the TS2090 Command Stick is a Kempston-compatible adapter, not a native-port device — correcting a common misconception about the 'holy grail' peripheral.

## All threads (25)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Some news. Also looking for Zebra Systems Graphics designer](../threads/t/some-news-also-looking-for-zebra-systems-graphics-designer-1002351.md) 📎 | [68 💬](https://archive.org/details/ts2068messages) | 2009-08-22 | Timex |
| ⭐ [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) [↳ #3835](https://ts2068.groups.io/g/main/message/3835) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3831) | 2023-06-22 | Michael A. Druckenmiller |
| ⭐ [TS2068 Joystick Compatibility](../threads/t/ts2068-joystick-compatibility-1120.md) | [2 💬](https://ts2068.groups.io/g/main/message/1120) | 2022-03-26 | Adam Trionfo |
| [The Timex 1000 isn't a 2068](../threads/t/the-timex-1000-isn-t-a-2068-62.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/62) | 2024-02-02 | Adam Trionfo |
| [Multi-Draw 2068 - How to Use it?](../threads/t/multi-draw-2068-how-to-use-it-909.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/909) | 2022-03-04 | Adam Trionfo |
| [2068 mouse was ZXDesk 2068 port](../threads/t/2068-mouse-was-zxdesk-2068-port-9918.md) [↳ #9919](https://ts2068.groups.io/g/main/message/9919) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/9918) | 2026-10-05 | Adam Trionfo |
| [Topics for March 4 Zoom meeting](../threads/t/topics-for-march-4-zoom-meeting-6174.md) [↳ #6193](https://ts2068.groups.io/g/main/message/6193) | [11 💬](https://ts2068.groups.io/g/main/message/6174) | 2024-02-28 | David Anderson |
| [ABQ User Group Meeting - Sat. Feb. 1, 2025](../threads/t/abq-user-group-meeting-sat-feb-1-2025-7673.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7673) | 2025-02-12 | Adam Trionfo |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) [↳ #711](https://ts2068.groups.io/g/main/message/711) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| [ZX81 Joystick Plans?](../threads/t/zx81-joystick-plans-3025.md) | [7 💬](https://ts2068.groups.io/g/main/message/3025) | 2023-03-25 | Adam Trionfo |
| [TS2090 joystick on ebay](../threads/t/ts2090-joystick-on-ebay-1003242.md) | [5 💬](https://archive.org/details/ts2068messages) | 2012-05-09 | Rod H |
| [TS2068 JOYSTICK ports?](../threads/t/ts2068-joystick-ports-1002586.md) | [4 💬](https://archive.org/details/ts2068messages) | 2010-03-14 | MISTER BEEP |
| [programmable joystick](../threads/t/programmable-joystick-8166.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8166) | 2025-06-03 | larry lorenson |
| [Zebra joystick](../threads/t/zebra-joystick-3297.md) | [3 💬](https://ts2068.groups.io/g/main/message/3297) | 2023-04-26 | larry lorenson |
| [Custom Timex/Sinclair Controllers?](../threads/t/custom-timex-sinclair-controllers-4040.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/4040) | 2023-07-23 | Adam Trionfo |
| [ZX-VGA-JOY Compatibility with TS2068](../threads/t/zx-vga-joy-compatibility-with-ts2068-7351.md) | [2 💬](https://ts2068.groups.io/g/main/message/7351) | 2024-11-28 | Patrick Leclerc |
| Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 | [1 💬](https://ts2068.groups.io/g/main/message/7740) | 2025-02-10 | larry lorenson |
| [TS2068 ZX Emulator + Kempston Cartridge](../threads/t/ts2068-zx-emulator-kempston-cartridge-1003755.md) | [1 💬](https://archive.org/details/ts2068messages) | 2015-09-26 | rolandjuno |
| [Hello](../threads/t/hello-1000158.md) [↳](../threads/t/hello-1000158.md) | [6 💬](https://archive.org/details/ts2068messages) | 2003-02-19 | joe schmoe |
| [For collectors - Timex Sinclair Command Stick - quantity 2](../threads/t/for-collectors-timex-sinclair-command-stick-quantity-2-7075.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7075) | 2024-09-27 | Thomas Hynes |
| [Another TS2090 Joystick up on eBay](../threads/t/another-ts2090-joystick-up-on-ebay-7570.md) | [4 💬](https://ts2068.groups.io/g/main/message/7570) | 2025-01-22 | Carl Miles |
| [Timex Command Stick](../threads/t/timex-command-stick-2501.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2501) | 2022-12-19 | Neil C. |
| [(2) TS2068 JOYSTICK ports?](../threads/t/2-ts2068-joystick-ports-1002590.md) | [1 💬](https://archive.org/details/ts2068messages) | 2010-03-14 | MISTER BEEP |
| [TS1000 ZEBRA JOYSTICK / TIMEX SINCLAIR 1510 CARTRIDGE PLAYER](../threads/t/ts1000-zebra-joystick-timex-sinclair-1510-cartridge-player-7490.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7490) | 2025-01-01 | Luis D'Ardis. |