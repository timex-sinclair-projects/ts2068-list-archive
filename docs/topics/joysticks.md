# Joysticks & controllers

*Joysticks and game controllers, Kempston, and joystick interfaces.*

**14 threads · 65 messages · 2022-03-26 → 2025-06-03**

The single most important takeaway, repeated across several threads, is that the **TS2068 uses a standard Atari 2600-style 9-pin joystick port** (digital up/down/left/right plus one fire button; no paddle support). Adam Trionfo confirms ordinary Atari 2600/7800 sticks work, and an Atari 7800 controller is a common everyday choice. When Stano had trouble getting a joystick working with a Montezuma's Revenge cartridge, the consensus was that the *game* didn't implement the joystick (it was a Spectrum port), not that the hardware was at fault — the standard test is to try an official tape game first. Carl Miles posted a detailed pin-by-pin comparison table of the TS2068 port against Atari, C64, Amiga, MSX and other platforms, useful for checking whether a foreign controller is safe to plug in.

The **ZX81/TS1000 situation is different and harder**: those machines have no native joystick port, so a joystick must hang off the expansion bus and impersonate keyboard input. David Anderson repeatedly points people to the joystick articles indexed at timexsinclair.com (e.g. James Stephens' "Adding A Joystick To The Timex-Sinclair 1000" in SYNC v3n4, July/Aug 1983, which uses Atari 2600 sticks acting as cursor keys). A recurring open problem is that different games read different keys (some use 5/6/7/8, others not), so a fixed adapter won't suit every program — the historical answer was a jumper-array adapter, and David suggests a modern Arduino-based solution could emulate the keyboard. Larry Lorenson is actively working in this space, recommending the **programmable JOY81/ProgJoy board** (from sinclairzxworld; two GALs + 2K SRAM, settings retained until power-off, works with ZXpand and ZX-Wespi), and trying to document a Wilf Rigter schematic.

On the hardware-project front, **Carl Miles has integrated the JOY81 programmable joystick directly into his TS1068 PCB** (alongside ZX-Wespi video, 512K RAM, M1NOT, etc.), tested working on rev 0.1a, and it's slated for Ingo's Kilozed case. Larken/Zebra and Stewart Newfeld's Wico trackball adapters come up as the historically-known programmable/adaptable solutions for the 1000. A clever side-thread explores **repurposing the 2068 joystick port for RS-232 output** (it connects to the AY chip's bi-directional port); Martin "Silo" reports having written code transmitting at 115.2 kBd via the AY port, and Johnny Red (Joao Encarnado) planned a Timex Computer World page on the technique — still an active/experimental thread rather than a finished product.

Collector-wise, the official **Timex TS2090 "Command Stick"** is rare and commands $80–$100 on eBay/Etsy despite being a ~$20 joystick in 1983. Beyond the Wico trackball adaptations, no one recalls custom controllers ever being made specifically for the 1000 or 2068.

## Key threads

- [TS2068 Joystick Compatibility](https://ts2068.groups.io/g/main/message/1345) ([#1345 on groups.io](https://ts2068.groups.io/g/main/message/1345)) — States the core fact: the 2068 uses standard Atari 2600 9-pin sticks (no paddles), and joystick trouble usually means the game lacks joystick support.
- [Atari 7800 Controller on T/S 2068? ("The Timex 1000 isn't a 2068")](../threads/t/online-user-group-meeting-feb-7-9pm-est-705.md) ([#705 on groups.io](https://ts2068.groups.io/g/main/message/705)) — Carl Miles' detailed pin-by-pin port comparison table lets you check if an Atari/other-platform controller is safe to plug into the 2068.
- [ZX81 Joystick Plans?](https://ts2068.groups.io/g/main/message/1052) ([#1052 on groups.io](https://ts2068.groups.io/g/main/message/1052)) — Points to the canonical SYNC and timexsinclair.com hardware-project articles for adding an Atari joystick to the keyboard-only ZX81/TS1000.
- [programmable joystick](https://ts2068.groups.io/g/main/message/283) ([#283 on groups.io](https://ts2068.groups.io/g/main/message/283)) — Covers the programmable JOY81/ProgJoy board and Carl Miles integrating it into his TS1068 PCB — the leading modern solution.
- [Zebra joystick](https://ts2068.groups.io/g/main/message/1019) ([#1019 on groups.io](https://ts2068.groups.io/g/main/message/1019)) — Explains the central ZX81 problem — games read different keys — and surveys solutions (Zebra adapter, jumper arrays, possible Arduino emulation).
- [TS 2068 RS-232 output from joystick port details](https://ts2068.groups.io/g/main/message/719) ([#719 on groups.io](https://ts2068.groups.io/g/main/message/719)) — Active experiment using the joystick port (via the AY bi-directional port) for RS-232, with reports of 115.2 kBd transmission.
- [Another TS2090 Joystick up on eBay](https://ts2068.groups.io/g/main/message/409) ([#409 on groups.io](https://ts2068.groups.io/g/main/message/409)) — Documents the rarity and collector pricing ($80–$100) of the official Timex TS2090 Command Stick.

## All threads (14)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [TS 2068 RS-232 output from joystick port details](../threads/t/ts-2068-rs-232-output-from-joystick-port-details-5677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5677) | 2024-01-17 | qwertyfan2000 |
| ⭐ [TS2068 Joystick Compatibility](../threads/t/ts2068-joystick-compatibility-1120.md) | [2 💬](https://ts2068.groups.io/g/main/message/1120) | 2022-03-26 | Adam Trionfo |
| [The Timex 1000 isn't a 2068](../threads/t/the-timex-1000-isn-t-a-2068-62.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/62) | 2024-02-02 | Adam Trionfo |
| [Long Shot…](../threads/t/long-shot-4364.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4364) | 2023-09-27 | David Anderson |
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