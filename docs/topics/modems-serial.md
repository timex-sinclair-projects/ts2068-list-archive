# Modems, serial & RS-232

*Modems, RS-232/serial ports, terminals, BBS access, VoIP-with-modems, and the Timex 2050 modem.*

**36 threads · 403 messages · 2021-12-10 → 2026-02-10**

The recurring goal in this topic is getting a TS2068 (or related Sinclair machine) online — to a BBS, to Telnet/telehack, or to another computer — and the discussion splits between using period-correct hardware and building modern replacements. The original path is the **Timex/Sinclair 2050 (Westridge) modem**, a 300-baud unit driven by the MTERM terminal software. Several members own or sell these (Carl Miles even documented a rare unit with an actual "TS2050" label, which the group believes mostly never shipped before Timex left the market), and François Lanciault offered to scan the full set of MTERM manuals, which were not yet archived. A known limitation: the 2050 is 300 baud and pulse/tone dialing matters when calling out.

The big practical hurdle, raised repeatedly (Adam Trionfo, David Anderson, Mark Martin), is that almost nobody has a real landline anymore. The consensus workaround is **VoIP** for genuine hardware dialing, with the caveat that VoIP compression often degrades modem throughput, plus **Telnet to internet BBSs** for everyone else. Adam's "Baud Day" gathering (3/12/24) is the best worked example: real Atari and TS2068+2050 hardware over one VoIP line, plus iPad MuffinTerm and Windows telnet clients hitting BBSs — including two Sinclair-dedicated boards (Sinclair Retro BBS in Italy and another, found via the Telnet BBS Guide).

On the hardware-building side, the standard plan is an **Intel 8251 UART mapped to I/O ports** (the 2050 internally is an 8251; ports 73/77 or 126/127 come up) wired to a serial line, and increasingly to a **WiFi module** to replace the phone line entirely. David Anderson has been building a Pico-with-WiFi board that emulates the 8251 and bridges to WiFi; Ricardo Calcagno notes the Pico in the TS-Pico can be swapped for a Pico W / Pico 2W (pin-compatible) to add WiFi/Bluetooth, with most Pico source slated to be released so enthusiasts can build such projects. Michael A. Druckenmiller Sr. actually fabricated TS2068 serial-port cards (ordered 10 bare boards): he got Print#4 / List#4 output working (driver living in BASIC lines 1–2), but input was harder, the first board revision had mechanical fit problems (case interference, DB9 placement) requiring a v2, and Carl Miles flagged JLCPCB as far cheaper than the original quote. A separate, cheaper route is the **WiFi modem via the joystick port** (an Argentine retrocomputación project using the AY chip's bidirectional port with Microterm TMX software); Martin notes the AY port can push 115.2 kBd transmit / 57.6 kBd receive with a MAX232 and a few parts.

Terminal software discussed includes **MTERM**, **Z-Term 64 / Specterm 64** (64-column, needs the OS-64 cartridge/.dck mounted first — a common gotcha), **MuffinTerm** (iOS), and Platoterm running on an emulated Spectrum. Related side-threads cover HAM radio (the QZX newsletter and several Timex ham-radio programs; getting licensed) and using a Raspberry Pi on the TS serial port as a universal print server. Still open: a clean, supported, modern WiFi+serial board for the 2068 (and a Spectrum-IF1-compatible RS232 mode) remains in-progress rather than finished, and the BASIC-only crowd should note that bitwise AND/OR for reading UART status bits isn't native — you need machine code or the INT division trick Jeffrey Burrell posted.

## Key threads

- [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) ([#5417 on groups.io](https://ts2068.groups.io/g/main/message/5417)) — Core thread on the 2050 (Westridge) modem and converting one to a serial port for faster modems; explains the 300-baud limit and dialing concerns.
- [Modems and Voice-Over-IP Lines](../threads/t/modems-and-voice-over-ip-lines-5281.md) ([#5281 on groups.io](https://ts2068.groups.io/g/main/message/5281)) — The big 84-message discussion of how to dial real modems today via VoIP, and why VoIP compression can hurt throughput.
- ["Baud Day" Celebration on 3/12/24](../threads/t/baud-day-celebration-on-3-12-24-6223.md) ([#6223 on groups.io](https://ts2068.groups.io/g/main/message/6223)) — Best worked example of actually getting online — real 2068+2050 hardware plus telnet to Sinclair-dedicated BBSs found via the Telnet BBS Guide.
- [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) ([#3762 on groups.io](https://ts2068.groups.io/g/main/message/3762)) — Druckenmiller's DIY 8251 serial card project (with the follow-up 'Busted' thread on fit problems and Print#4/List#4 success).
- [Using the TS2068 as a terminal to telehack (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) ([#8999 on groups.io](https://ts2068.groups.io/g/main/message/8999)) — Recent (2026) thread pointing to Specterm 64 and David's Pico-emulates-8251-over-WiFi work plus Pico W swap for the TS-Pico.
- [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) ([#7205 on groups.io](https://ts2068.groups.io/g/main/message/7205)) — Cheap modern WiFi-modem route using the AY chip's joystick port and Microterm TMX, with members already building it.
- [RS232/wifi](../threads/t/rs232-wifi-573.md) ([#573 on groups.io](https://ts2068.groups.io/g/main/message/573)) — David Anderson's 2050-clone concept: an 8251 mapped to ports 73/77 wired to a WiFi module, the seed of the later Pico WiFi work.
- [MTERM manuals](../threads/t/mterm-manuals-472.md) ([#472 on groups.io](https://ts2068.groups.io/g/main/message/472)) — François Lanciault's offer to scan the full set of (previously unarchived) MTERM 2050/2068 manuals — the key documentation for the original modem.

## All threads (36)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Modems and Voice-Over-IP Lines](../threads/t/modems-and-voice-over-ip-lines-5281.md) 📎 | [84 💬](https://ts2068.groups.io/g/main/message/5281) | 2024-03-12 | Adam Trionfo |
| ⭐ [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) 📎 | [53 💬](https://ts2068.groups.io/g/main/message/5417) | 2026-02-10 | Adam Trionfo |
| ⭐ [TS2060 parallel and serial interfaces](../threads/t/ts2060-parallel-and-serial-interfaces-4519.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/4519) | 2023-10-24 | David Anderson |
| ⭐ [How to do Binary Comparison (BIT Test) in Timex Basic](../threads/t/how-to-do-binary-comparison-bit-test-in-timex-basic-3958.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3958) | 2023-07-26 | kevin.personal@aerialsea |
| ⭐ [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3762) | 2023-06-20 | Michael A. Druckenmiller |
| ⭐ [Timex/Sinclair 2050 Modem with actual TS2050 Label](../threads/t/timex-sinclair-2050-modem-with-actual-ts2050-label-5054.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5054) | 2023-12-03 | David Anderson |
| ⭐ [Investigating the Spectrum's RS232 Interface (ZX Interface 1), for a potential 2](../threads/t/investigating-the-spectrum-s-rs232-interface-zx-interface-1--6293.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6293) | 2024-03-14 | Jon |
| ⭐ [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7205) | 2024-10-23 | Ricardo Calcagno |
| ⭐ [Serial Port Works](../threads/t/serial-port-works-4023.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4023) | 2023-07-18 | kevin.personal@aerialsea |
| ⭐ [TS 2068 RS-232 output from joystick port details](../threads/t/ts-2068-rs-232-output-from-joystick-port-details-5677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5677) | 2024-01-17 | qwertyfan2000 |
| ⭐ [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| ⭐ [MTERM manuals](../threads/t/mterm-manuals-472.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/472) | 2021-12-10 | François Lanciault |
| [HAM License?](../threads/t/ham-license-5419.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/5419) | 2024-01-30 | Adam Trionfo |
| [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3831) | 2023-06-22 | Michael A. Druckenmiller |
| [COM210: Telephone Modem](../threads/t/com210-telephone-modem-4126.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4126) | 2023-08-14 | Senen Rački |
| ["Baud Day" Celebration on 3/12/24](../threads/t/baud-day-celebration-on-3-12-24-6223.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6223) | 2024-04-01 | Adam Trionfo |
| [Long Shot…](../threads/t/long-shot-4364.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4364) | 2023-09-27 | David Anderson |
| [Spectrum Terminal](../threads/t/spectrum-terminal-5647.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5647) | 2024-01-17 | Adam Trionfo |
| [Ham radio](../threads/t/ham-radio-2549.md) | [8 💬](https://ts2068.groups.io/g/main/message/2549) | 2022-12-28 | Adam Trionfo |
| [Westridge 2050 Modems](../threads/t/westridge-2050-modems-5823.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/5823) | 2024-02-26 | Paulo Leite |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [RS232/wifi](../threads/t/rs232-wifi-573.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/573) | 2021-12-21 | David Anderson |
| [BBS Newsletters Archive Progress](../threads/t/bbs-newsletters-archive-progress-6027.md) | [4 💬](https://ts2068.groups.io/g/main/message/6027) | 2024-02-12 | David Anderson |
| [Westride 2050 modem](../threads/t/westride-2050-modem-3238.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3238) | 2023-04-21 | John Mobley |
| [Phone Line Simulators](../threads/t/phone-line-simulators-7005.md) | [3 💬](https://ts2068.groups.io/g/main/message/7005) | 2024-09-10 | SuperMikeNJ |
| ["Sinclair Survival" and ""Across the Pond" Timex Columns](../threads/t/sinclair-survival-and-across-the-pond-timex-columns-6024.md) | [3 💬](https://ts2068.groups.io/g/main/message/6024) | 2024-02-13 | Adam Trionfo |
| [Good Morning - Where's my head at](../threads/t/good-morning-where-s-my-head-at-4193.md) | [3 💬](https://ts2068.groups.io/g/main/message/4193) | 2023-08-22 | David Anderson |
| [a bit of modem history](../threads/t/a-bit-of-modem-history-6371.md) | [2 💬](https://ts2068.groups.io/g/main/message/6371) | 2024-03-18 | Paul Holmgren |
| ISTUG TS2068 BBS | [1 💬](https://ts2068.groups.io/g/main/message/7004) | 2024-09-10 | Adam Trionfo |
| potential topic for hardware folks to explore | [1 💬](https://ts2068.groups.io/g/main/message/6292) | 2024-03-10 | Paul Holmgren |
| 2023-06-27 Serial Port Update | [1 💬](https://ts2068.groups.io/g/main/message/3909) | 2023-06-27 | Michael A. Druckenmiller |
| MTerm II available | [1 💬](https://ts2068.groups.io/g/main/message/6077) | 2024-02-14 | David Anderson |
| [BYTE-BACK MODEM @ EBAY](../threads/t/byte-back-modem-ebay-7080.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7080) | 2024-09-27 | Luis D'Ardis. |
| [2050 modem to rs232 zebra kit](../threads/t/2050-modem-to-rs232-zebra-kit-673.md) | [2 💬](https://ts2068.groups.io/g/main/message/673) | 2022-01-18 | Willie Jones |
| Terminal Emulator Idea | [1 💬](https://ts2068.groups.io/g/main/message/4304) | 2023-09-18 | John Mobley |
| phones | [1 💬](https://ts2068.groups.io/g/main/message/5474) | 2024-01-03 | larry lorenson |