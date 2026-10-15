# Joysticks & controllers

*Joysticks and game controllers, Kempston, and joystick interfaces.*

**25 threads · 211 messages · 2003-02-19 → 2026-10-05**

The core technical fact was settled on the Yahoo list in 2010. MISTER BEEP noticed that, unlike the TC2048's built-in Kempston port, the TS2068's two 9-pin joystick ports are **not** Kempston. Fred explained they use a Timex-specific scheme read through the AY sound chip, so Spectrum games need hacked versions or a Twister board plus a Kempston interface. Darrell S posted the full pinout: pins 1-4 for directions, pin 6 for fire, pin 7 +5V, pin 8 read strobe, pin 9 ground, all active-low. Other Yahoo threads covered the TS2090 Command Stick and joystick interface. In 2012 Rod H asked whether the TS2090 was the "holy grail" of Timex hardware. Jack Boatwright ranked the TS1510 cartridge player higher, and Al Hartman noted that Zebra sold the sticks to the end and that the TS2090 adapter is essentially a Timex Portugal-branded Kempston interface. As early as 2003, Alvin Albrecht and Jarek Adamski (Yarek) were sketching how a PC mouse could be wired to the 2068 joystick connector or turned into Kempston-mouse port data.

In the groups.io era the practical answers became "any Atari 2600-style stick works." Carl Miles mapped the Atari and Timex pinouts, and Adam Trionfo confirmed that his Edladdin Atari 7800 controller and a Hyperkin Trooper work safely. Adam also told Stano Hrda that the 2068 cannot use paddles, and that a Spectrum port like his Montezuma's Revenge cartridge may simply not support the 2068 port. Kevin Steinhaus translated a Portuguese joystick tester that checks both TS2068 ports and Kempston. Carl debugged a "LEFT always pressed" fault on Adam's machine with a short `STICK` test program (after Adam caught a typo in it). On the Spectrum-compatibility side, David Anderson added built-in Kempston to the Twister board, Kevin wired Kempston onto an RGB-to-HDMI adapter, and David pointed out that ZX-VGA-JOY needs a Twister and only handles Spectrum video, recommending Jeff Burrell's PicoVideo instead. Collectors tracked Command Sticks on eBay and Etsy; one sold for $81 in 2022 and another listed at $100 in 2025.

Related threads covered ZX81/TS1000 joysticks: Zebra's adaptor, competing port standards (per Claudius), ZXpand+ key mapping, and Larry Lorenson's GAL-based programmable JOY81, which Carl integrated into his TS1068 board. In 2024 Bruno Florindo revived the mouse question, and in 2026 Jon's ZXDesk port prompted talk of a Commodore 1351 adapter (usable only in joystick mode) and Wico trackballs. Several threads only drifted into joysticks: zxbruno's 2009 Zebra Graphics Designer preservation dispute (which included a Polish article on importing Quickshot joysticks), a serial-card thread asking whether the AY joystick ports could do bit-banged serial (no: they are input-only behind diodes), the Multi-Draw manual and PD-catalog threads, Zoom meeting topic lists, the ABQ user-group meeting report, and the BackBit thread where Ryan Gray mapped a Genesis pad to keys in FUSE for Q*Bert.

## Key threads

- [TS2068 JOYSTICK ports?](https://ts2068.groups.io/g/main/message/1806) ([#1806 on groups.io](https://ts2068.groups.io/g/main/message/1806)) — Establishes that the TS2068 ports are AY-based rather than Kempston, and gives the full pinout.
- [TS2090 joystick on ebay](https://ts2068.groups.io/g/main/message/1690) ([#1690 on groups.io](https://ts2068.groups.io/g/main/message/1690)) — How rare the TS2090 is, and Al Hartman's note that its adapter is a rebadged Kempston.
- [Hello](https://ts2068.groups.io/g/main/message/2316) ([#2316 on groups.io](https://ts2068.groups.io/g/main/message/2316)) — 2003 discussion of wiring a mouse to the 2068 joystick connector.
- [The Timex 1000 isn't a 2068](../threads/t/zmakebas-and-basic-backslash-752.md) ([#752 on groups.io](https://ts2068.groups.io/g/main/message/752)) — Atari/Timex pinout comparison confirming Atari 7800 controllers are safe on the 2068.
- [TS2068 Joystick Compatibility](../threads/t/zx-spectrum-software-catalog-1392.md) ([#1392 on groups.io](https://ts2068.groups.io/g/main/message/1392)) — Atari 2600 sticks work, paddles do not, and Spectrum ports may ignore the 2068 port.
- [ABQ User Group Meeting - Sat. Feb. 1, 2025](https://ts2068.groups.io/g/main/message/422) ([#422 on groups.io](https://ts2068.groups.io/g/main/message/422)) — Hands-on joystick-port troubleshooting with a STICK test program.
- [T/S 2068 PD Software Catalog?](https://ts2068.groups.io/g/main/message/1448) ([#1448 on groups.io](https://ts2068.groups.io/g/main/message/1448)) — Ends with a translated joystick tester covering both TS2068 ports and Kempston.
- [TS2068 Serial Port Cards - Busted](https://ts2068.groups.io/g/main/message/973) ([#973 on groups.io](https://ts2068.groups.io/g/main/message/973)) — Explains why the AY-based joystick ports are input-only.
- [ZX81 Joystick Plans?](https://ts2068.groups.io/g/main/message/1099) ([#1099 on groups.io](https://ts2068.groups.io/g/main/message/1099)) — Overview of ZX81/TS1000 joystick standards and add-ons.
- [programmable joystick](../threads/t/getting-the-bright-signal-331.md) ([#331 on groups.io](https://ts2068.groups.io/g/main/message/331)) — The GAL-based programmable JOY81, now built into Carl's TS1068 board.
- [2068 mouse was ZXDesk 2068 port](../threads/t/audio-digitizing-programs-8.md) ([#8 on groups.io](https://ts2068.groups.io/g/main/message/8)) — Latest discussion of mouse and trackball options through the joystick port.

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