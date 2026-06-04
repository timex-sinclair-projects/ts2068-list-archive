# Joysticks & controllers

*Joysticks and game controllers, Kempston, and joystick interfaces.*

**18 threads · 115 messages · 2022-02-03 → 2025-06-03**

The single most repeated takeaway is that the **TS2068 has two built-in Atari 2600-style joystick ports** (digital directions plus one fire button, no paddle support), so ordinary Atari 2600/7800 controllers work safely. Adam Trionfo confirmed this empirically: his Edladdin "Supreme 78" (7800) and a Hyperkin Trooper both run on a real 2068 without damage. Carl Miles posted a detailed pin-by-pin table comparing the 2068 port against Atari, C64, Amiga, MSX and others to check whether a foreign controller is safe. When Stano couldn't get a joystick working with a Montezuma's Revenge cartridge, the consensus was that the *game* (a Spectrum port) simply didn't implement the joystick — not a hardware fault. The ports read via BASIC `STICK(n,m)`, and Carl wrote a short test loop to diagnose Adam's 2068 that seemed stuck reading "LEFT" on both ports; the culprit turned out to be a typo in the test program (line 12 should be `STICK(1,2)`), not the hardware. Kevin Steinhaus shared a polished joystick-tester program (originally by "Areil" in Portugal, translated to English) that checks both 2068 ports plus a Kempston interface and even runs on a stock Spectrum.

The **ZX81/TS1000 case is harder**: those machines have no native joystick port, so a joystick must hang off the expansion bus and impersonate keyboard input, and there was never a single standard. Claudius pointed to the catalog of competing schemes at problemkaputt.de and to the modern ZX-Pand/zxpand+ standard (Charlie Robson / SirMorris), which exposes an Atari port and lets you software-map directions and fire to any key. David Anderson repeatedly steered people to the joystick hardware-project articles indexed on timexsinclair.com (e.g. James Stephens's "Adding A Joystick To The Timex-Sinclair 1000" in SYNC v3n4, July/Aug 1983, and the ZX-81 Computer Joystick in Sinc-Link V2N2). The recurring open problem: different 1000-era programs read different keys (cursor 5-8, "0", or arbitrary keys), so a fixed adapter won't suit every game. The historical answer was a jumper-array adapter; the group's modern consensus is software-mappable hardware (zxpand+) or an Arduino-style keyboard emulator.

On the **DIY / new-board front**, Larry Lorenson championed the **JOY81 / ProgJoy** programmable joystick from sinclairzxworld (two GALs plus a 2K SRAM, settings retained until power-off, works with ZX-Wespi). Carl Miles has **integrated JOY81 directly into his TS1068 PCB** (alongside ZX-Wespi VGA/composite, 512K RAM, M1NOT mod), tested working on rev 0.1a, slated for Ingo's KiloZed case and possibly for sale at VCF Midwest. Larry's ProgJoy files are stuck in Eagle format and he asked for help converting to Gerbers. Older third-party adapters came up as precedents — Zebra Systems' port-specific adapter and Stewart Newfeld's Wico trackball adaptations — though David noted he's seen essentially no custom 1000/2068 controllers beyond those trackballs.

Collector-wise, the official **Timex TS2090 "Command Stick"** is rare and commands roughly $80-$100 on eBay/Etsy despite being a ~$20 joystick in 1983 (one untested unit at $100, another that sold for $81, a pair listed on Etsy). Notably, a thread that began as Michael Druckenmiller's failed **TS2068 serial-port card** drifted into joysticks: Joao Encarnado (Johnny Red) floated doing serial I/O through the joystick connector, and David Anderson clarified that the 2068's joystick ports are wired for **input only** (diodes sit between the I/O port and the connector), unlike Atari computers where the equivalent ports are bidirectional.

## Key threads

- [ABQ User Group Meeting - Sat. Feb. 1, 2025](https://ts2068.groups.io/g/main/message/7759) ([#7759 on groups.io](https://ts2068.groups.io/g/main/message/7759)) — Carl Miles's STICK-based BASIC joystick-test program and the diagnosis of Adam's 'stuck LEFT' 2068 ports as a program typo, not hardware.
- [ZX81 Joystick Plans?](https://ts2068.groups.io/g/main/message/3029) ([#3029 on groups.io](https://ts2068.groups.io/g/main/message/3029)) — Best survey of ZX81/TS1000 joystick options: the no-single-standard problem, archived SYNC/Sinc-Link plans, and ZX-Pand/zxpand+ key-mapping.
- [programmable joystick](https://ts2068.groups.io/g/main/message/8168) ([#8168 on groups.io](https://ts2068.groups.io/g/main/message/8168)) — JOY81/ProgJoy programmable joystick and Carl Miles integrating it into his TS1068 PCB; the current DIY state of the art.
- [Nice Joystick tester](https://ts2068.groups.io/g/main/message/711) ([#711 on groups.io](https://ts2068.groups.io/g/main/message/711)) — Kevin Steinhaus shares a clever cross-machine joystick tester covering both 2068 ports and Kempston, with a minimal one-line alternative.
- [TS2068 Serial Port Cards - Busted](https://ts2068.groups.io/g/main/message/3850) ([#3850 on groups.io](https://ts2068.groups.io/g/main/message/3850)) — Serial-card thread that drifted into joysticks; David clarifies the 2068 joystick ports are input-only (diodes), unlike bidirectional Atari ports.
- [Atari 7800 Controller on T/S 2068?](https://ts2068.groups.io/g/main/message/63) ([#63 on groups.io](https://ts2068.groups.io/g/main/message/63)) — Establishes the 2068 takes standard Atari 2600/7800 controllers safely, with a full pin-mapping table and later real-hardware confirmation.
- [Zebra joystick](https://ts2068.groups.io/g/main/message/3298) ([#3298 on groups.io](https://ts2068.groups.io/g/main/message/3298)) — Historical Zebra adapter plus the recurring wish for a per-program remappable joystick on the 1000, with an Arduino suggested as a modern fix.
- [Another TS2090 Joystick up on eBay](../threads/t/another-ts2090-joystick-up-on-ebay-7570.md) ([#7570 on groups.io](https://ts2068.groups.io/g/main/message/7570)) — Captures the rarity and collector value of the official TS2090 Command Stick on the marketplace.

## All threads (18)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) [↳ #3835](https://ts2068.groups.io/g/main/message/3835) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3831) | 2023-06-22 | Michael A. Druckenmiller |
| ⭐ [TS2068 Joystick Compatibility](../threads/t/ts2068-joystick-compatibility-1120.md) | [2 💬](https://ts2068.groups.io/g/main/message/1120) | 2022-03-26 | Adam Trionfo |
| [The Timex 1000 isn't a 2068](../threads/t/the-timex-1000-isn-t-a-2068-62.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/62) | 2024-02-02 | Adam Trionfo |
| [Multi-Draw 2068 - How to Use it?](../threads/t/multi-draw-2068-how-to-use-it-909.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/909) | 2022-03-04 | Adam Trionfo |
| [Topics for March 4 Zoom meeting](../threads/t/topics-for-march-4-zoom-meeting-6174.md) [↳ #6193](https://ts2068.groups.io/g/main/message/6193) | [11 💬](https://ts2068.groups.io/g/main/message/6174) | 2024-02-28 | David Anderson |
| [ABQ User Group Meeting - Sat. Feb. 1, 2025](../threads/t/abq-user-group-meeting-sat-feb-1-2025-7673.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7673) | 2025-02-13 | Adam Trionfo |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) [↳ #711](https://ts2068.groups.io/g/main/message/711) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| [ZX81 Joystick Plans?](../threads/t/zx81-joystick-plans-3025.md) | [7 💬](https://ts2068.groups.io/g/main/message/3025) | 2023-03-25 | Adam Trionfo |
| [programmable joystick](../threads/t/programmable-joystick-8166.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8166) | 2025-06-03 | larry lorenson |
| [Custom Timex/Sinclair Controllers?](../threads/t/custom-timex-sinclair-controllers-4040.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/4040) | 2023-07-23 | Adam Trionfo |
| [Zebra joystick](../threads/t/zebra-joystick-3297.md) | [3 💬](https://ts2068.groups.io/g/main/message/3297) | 2023-04-26 | larry lorenson |
| [ZX-VGA-JOY Compatibility with TS2068](../threads/t/zx-vga-joy-compatibility-with-ts2068-7351.md) | [2 💬](https://ts2068.groups.io/g/main/message/7351) | 2024-11-28 | Patrick Leclerc |
| Starting to design a TS1560 "Bus Expansion Unit" for the ZX81/TS1000/TS1500 | [1 💬](https://ts2068.groups.io/g/main/message/7740) | 2025-02-10 | larry lorenson |
| [Another TS2090 Joystick up on eBay](../threads/t/another-ts2090-joystick-up-on-ebay-7570.md) | [4 💬](https://ts2068.groups.io/g/main/message/7570) | 2025-01-22 | Carl Miles |
| [For collectors - Timex Sinclair Command Stick - quantity 2](../threads/t/for-collectors-timex-sinclair-command-stick-quantity-2-7075.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7075) | 2024-09-27 | Thomas Hynes |
| [Timex Command Stick](../threads/t/timex-command-stick-2501.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2501) | 2022-12-19 | Neil C. |
| [TS1000 ZEBRA JOYSTICK / TIMEX SINCLAIR 1510 CARTRIDGE PLAYER](../threads/t/ts1000-zebra-joystick-timex-sinclair-1510-cartridge-player-7490.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7490) | 2025-01-01 | Luis D'Ardis. |