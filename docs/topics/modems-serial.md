# Modems, serial & RS-232

*Modems, RS-232/serial ports, terminals, BBS access, VoIP-with-modems, and the Timex 2050 modem.*

**61 threads · 625 messages · 2001-12-21 → 2026-10-12**

The Westridge/Timex 2050 modem connects the two eras of this topic. In the Yahoo years members mainly wanted documentation and a serial port. Robert Allen Turner asked for 2050 specs in 2002 so he could build a compatible serial port. Louis Florit hosted the "WC2050 Serial Conversion Hack" instructions on timexsinclair.org, and in 2003 Senen Racki uploaded a modem schematic to the group's files after Stephen Wenzler asked how to restore one or strip it down to a plain RS-232 board. In 2007 Bruno (zxbruno) asked whether the 2050, the Byte-Back modem or the Prism VTX-5000 had any modern use. The consensus was that they were mostly collectibles, though Louis wanted to run a 2068 BBS on the internet through a host PC. Bruno and Johnny Red then worked to preserve the TS1000 side of the Smart Terminal tape (Fred noted that ZX81 software belongs in .p files rather than TZX). In the 2008 "average age" thread, Senen recalled sending programs over phone lines at tape speed (2400 bps) without any modem, but that thread was mostly nostalgia.

The groups.io era made this practical work. Mike Druckenmiller designed a 6850-based serial card on ports 126/127 and ordered 10 boards in June 2023, but version 1 was "busted": the riser was too short to fit under the 2068's cover. Its BASIC test code also led to the bit-testing thread. Ryan Gray pointed out that the TS2060 spec planned channel-based serial ("T"/"B") and parallel ("C"/"G") interfaces modelled on the Interface 1. The group concluded that the 2068's joystick ports are input-only behind diodes rather than wired straight to the AY, so bit-banged serial through them is limited. Adam Trionfo's 84-message VoIP thread followed his attempt to get a landline for BBS calling and branched into tape-recovery advice and Jon's PicoWifiModem, which he used to reach the Magnum BBS over telnet. A Telnet BBS Guide search for "Baud Day" 2024 turned up Sinclair-specific BBSes.

From 2023 the 2050 itself became a project. Carl Miles showed a rare unit with an actual "Timex Sinclair 2050" label (David Anderson updated the timexsinclair.com page so Wikipedia could cite it), and 2050s from the Bill Miller collection were passed around for restoration and serial conversion. In 2025 David confirmed that a 4-pin RS232-to-TTL module can be wired straight to the 8251's RX/TX pins (3 and 19) without removing the dial circuitry. Other routes followed: Jorge Castillo's Wi-Fi modem through the joystick port with Microterm (shared by Ricardo Calcagno and built by Argentine members), Jon's study of ZX Interface 1 RS-232 compatibility for a possible TS-Pico expansion, and Carl's 2025 Interface 1 clone ("Interface Zero") with a network/RS-232 daughterboard, where Jeff Burrell warned that IF1 system variables clash with the 2068's. Willie Jones and Paul Holmgren, authors of the ISTUG BBS, joined the list and offered the 2068 BBS code. Several threads only drifted here: the ABQ meeting minutes (Carl's repainted 2050), the HAM-license thread (Argentine radio broadcasts of Spectrum programs), Senen's surplus COM210/COM220 Hayes modems, and the "Long Shot" identification of an MSD Commodore RS-232 adapter.

## Key threads

- [Timex 2050 Modem and Serial Port Conversion](https://ts2068.groups.io/g/main/message/154) ([#154 on groups.io](https://ts2068.groups.io/g/main/message/154)) — The long-running groups.io project to restore 2050 modems and convert them into serial ports, ending with the 8251 RX/TX wiring answer.
- [Modems and Voice-Over-IP Lines](https://ts2068.groups.io/g/main/message/701) ([#701 on groups.io](https://ts2068.groups.io/g/main/message/701)) — Adam Trionfo's attempt to get a phone line for BBS calling, which grew into Wi-Fi modem and serial-to-telnet experiments.
- [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) ([#977 on groups.io](https://ts2068.groups.io/g/main/message/977)) — Mike Druckenmiller's 6850-based serial card design and its first board run.
- [TS2068 Serial Port Cards - Busted](https://ts2068.groups.io/g/main/message/973) ([#973 on groups.io](https://ts2068.groups.io/g/main/message/973)) — The first serial cards' fit problems and the discussion of using the joystick/AY port for serial.
- [TS2060 parallel and serial interfaces](https://ts2068.groups.io/g/main/message/880) ([#880 on groups.io](https://ts2068.groups.io/g/main/message/880)) — How Timex planned to expose serial and parallel I/O through BASIC channels, following the Interface 1 model.
- [Timex/Sinclair 2050 Modem with actual TS2050 Label](https://ts2068.groups.io/g/main/message/831) ([#831 on groups.io](https://ts2068.groups.io/g/main/message/831)) — Proof that Timex-badged 2050s exist, plus Smart Terminal software and manual archives.
- [Westridge TS-2050 Modem](https://ts2068.groups.io/g/main/message/2342) ([#2342 on groups.io](https://ts2068.groups.io/g/main/message/2342)) — The 2002 Yahoo-era request for 2050 specs, answered with the serial conversion hack instructions.
- [TS-2050 modem](https://ts2068.groups.io/g/main/message/2279) ([#2279 on groups.io](https://ts2068.groups.io/g/main/message/2279)) — The 2003 search for the 2050 schematic, which Senen Racki eventually uploaded to the group's files.
- [Wifi modem for TS-2068 via joystick port](https://ts2068.groups.io/g/main/message/519) ([#519 on groups.io](https://ts2068.groups.io/g/main/message/519)) — Jorge Castillo's joystick-port Wi-Fi modem and Microterm terminal software.
- [First steps in getting Microdrives running on a TS2068...](https://ts2068.groups.io/g/main/message/210) ([#210 on groups.io](https://ts2068.groups.io/g/main/message/210)) — Carl Miles' Interface 1 clone with a network/RS-232 daughterboard, and the system-variable conflict it runs into.

## All threads (61)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Modems and Voice-Over-IP Lines](../threads/t/modems-and-voice-over-ip-lines-5281.md) 📎 | [84 💬](https://ts2068.groups.io/g/main/message/5281) | 2024-03-12 | Adam Trionfo |
| ⭐ [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) 📎 | [53 💬](https://ts2068.groups.io/g/main/message/5417) | 2026-02-10 | Adam Trionfo |
| ⭐ [ABQ User Group Meeting - Sat. Feb. 3, 2024](../threads/t/abq-user-group-meeting-sat-feb-3-2024-5879.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/5879) | 2024-02-08 | Adam Trionfo |
| ⭐ [TS2060 parallel and serial interfaces](../threads/t/ts2060-parallel-and-serial-interfaces-4519.md) [↳ #4541](https://ts2068.groups.io/g/main/message/4541) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/4519) | 2023-10-24 | David Anderson |
| ⭐ [First steps in getting Microdrives running on a TS2068...](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8607) | 2025-11-09 | Carl Miles |
| ⭐ [How to do Binary Comparison (BIT Test) in Timex Basic](../threads/t/how-to-do-binary-comparison-bit-test-in-timex-basic-3958.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3958) | 2023-07-26 | kevin.personal |
| ⭐ [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3762) | 2023-06-20 | Michael A. Druckenmiller |
| ⭐ [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3831) | 2023-06-22 | Michael A. Druckenmiller |
| ⭐ [Timex/Sinclair 2050 Modem with actual TS2050 Label](../threads/t/timex-sinclair-2050-modem-with-actual-ts2050-label-5054.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5054) | 2023-12-03 | David Anderson |
| ⭐ [Westridge TS-2050 Modem](../threads/t/westridge-ts-2050-modem-1000049.md) | [12 💬](https://archive.org/details/ts2068messages) | 2002-09-16 | Robert "The R.A.T." Alle |
| ⭐ [Investigating the Spectrum's RS232 Interface (ZX Interface 1), for a potential 2](../threads/t/investigating-the-spectrum-s-rs232-interface-zx-interface-1--6293.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6293) | 2024-03-14 | Jon |
| ⭐ [TS-2050 modem](../threads/t/ts-2050-modem-1000248.md) | [12 💬](https://archive.org/details/ts2068messages) | 2003-10-07 | Stephen Wenzler |
| ⭐ [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7205) | 2024-10-23 | Ricardo Calcagno |
| ⭐ [My guess.....](../threads/t/my-guess-1000263.md) [↳](../threads/t/my-guess-1000263.md) | [8 💬](https://archive.org/details/ts2068messages) | 2003-11-09 | Stephen Wenzler |
| ⭐ [Serial Port Works](../threads/t/serial-port-works-4023.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4023) | 2023-07-18 | kevin.personal |
| ⭐ [MTERM manuals](../threads/t/mterm-manuals-472.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/472) | 2021-12-10 | François Lanciault |
| ⭐ [WC2050 Hack to convert to serial port...](../threads/t/wc2050-hack-to-convert-to-serial-port-1000253.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-08-28 | Louis Florit |
| ⭐ [2050 schematics](../threads/t/2050-schematics-1000274.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-10-03 | Stephen Wenzler |
| [Average age of group members](../threads/t/average-age-of-group-members-1001578.md) | [26 💬](https://archive.org/details/ts2068messages) | 2008-01-31 | Bill Loguidice |
| [HAM License?](../threads/t/ham-license-5419.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/5419) | 2024-01-30 | Adam Trionfo |
| [Oliger Public Domain disks](../threads/t/oliger-public-domain-disks-1002051.md) [↳](../threads/t/oliger-public-domain-disks-1002051.md) | [16 💬](https://archive.org/details/ts2068messages) | 2008-12-30 | Paul Anderson |
| [Those who have the cassette that came with the TS2050](../threads/t/those-who-have-the-cassette-that-came-with-the-ts2050-1002172.md) | [14 💬](https://archive.org/details/ts2068messages) | 2009-04-09 | zxbruno |
| [Regarding the TS2050 and other Sinclair modems](../threads/t/regarding-the-ts2050-and-other-sinclair-modems-1001314.md) | [14 💬](https://archive.org/details/ts2068messages) | 2007-08-02 | zxbruno |
| [COM210: Telephone Modem](../threads/t/com210-telephone-modem-4126.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4126) | 2023-08-14 | Senen Rački |
| ["Baud Day" Celebration on 3/12/24](../threads/t/baud-day-celebration-on-3-12-24-6223.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6223) | 2024-04-01 | Adam Trionfo |
| [New Member](../threads/t/new-member-267.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/267) | 2021-08-04 | willie46151 |
| [Long Shot…](../threads/t/long-shot-4364.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4364) | 2023-09-27 | David Anderson |
| [Ebay auction](../threads/t/ebay-auction-1000011.md) [↳](../threads/t/ebay-auction-1000011.md) | [9 💬](https://archive.org/details/ts2068messages) | 2002-09-14 | Louis Florit |
| [Spectrum Terminal](../threads/t/spectrum-terminal-5647.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5647) | 2024-01-17 | Adam Trionfo |
| [rtty](../threads/t/rtty-1003158.md) | [7 💬](https://archive.org/details/ts2068messages) | 2012-01-11 | Billiam |
| [Westridge 2050 Modems](../threads/t/westridge-2050-modems-5823.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/5823) | 2024-02-26 | Paulo Leite |
| [TS 2068 RS-232 output from joystick port details](../threads/t/ts-2068-rs-232-output-from-joystick-port-details-5677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5677) | 2024-01-17 | qwertyfan2000 |
| [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [Byte-Back BB-1 or BB-68](../threads/t/byte-back-bb-1-or-bb-68-1003888.md) | [5 💬](https://archive.org/details/ts2068messages) | 2016-11-17 | Dan Schenk |
| [RS232/wifi](../threads/t/rs232-wifi-573.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/573) | 2021-12-21 | David Anderson |
| [Timex Sinclair and the internet](../threads/t/timex-sinclair-and-the-internet-1002021.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-12-13 | rockbobster2mars |
| [BBS Newsletters Archive Progress](../threads/t/bbs-newsletters-archive-progress-6027.md) | [4 💬](https://ts2068.groups.io/g/main/message/6027) | 2024-02-12 | David Anderson |
| [Good Morning - Where's my head at](../threads/t/good-morning-where-s-my-head-at-4193.md) | [3 💬](https://ts2068.groups.io/g/main/message/4193) | 2023-08-22 | David Anderson |
| [Westride 2050 modem](../threads/t/westride-2050-modem-3238.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3238) | 2023-04-21 | John Mobley |
| [Phone Line Simulators](../threads/t/phone-line-simulators-7005.md) | [3 💬](https://ts2068.groups.io/g/main/message/7005) | 2024-09-10 | SuperMikeNJ |
| [Regarding the TS2050 and other Sinclair modems (Ethernet/TS2068)](../threads/t/regarding-the-ts2050-and-other-sinclair-modems-ethernet-ts20-1001341.md) | [3 💬](https://archive.org/details/ts2068messages) | 2007-08-08 | kb0oyz |
| ["Sinclair Survival" and ""Across the Pond" Timex Columns](../threads/t/sinclair-survival-and-across-the-pond-timex-columns-6024.md) | [3 💬](https://ts2068.groups.io/g/main/message/6024) | 2024-02-13 | Adam Trionfo |
| [wifi modem is getting there](../threads/t/wifi-modem-is-getting-there-9960.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9960) | 2026-10-12 | ArcadeDanger Danger |
| [115200bps in Timex FDD 3000?](../threads/t/115200bps-in-timex-fdd-3000-1000588.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-12-22 | Jarek Adamski |
| [a bit of modem history](../threads/t/a-bit-of-modem-history-6371.md) | [2 💬](https://ts2068.groups.io/g/main/message/6371) | 2024-03-18 | Paul Holmgren |
| [2050 Modem Boards](../threads/t/2050-modem-boards-1003024.md) | [2 💬](https://archive.org/details/ts2068messages) | 2011-08-24 | pxx1_2000_32724 |
| [User Manual for Timex Sinclair 2050 Telecommunications Modem](../threads/t/user-manual-for-timex-sinclair-2050-telecommunications-modem-1001310.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-07-28 | george.orr1 |
| [VOIP](../threads/t/voip-1000648.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-04-09 | Eric Johnson |
| [Network interface on 8251 USART](../threads/t/network-interface-on-8251-usart-1000938.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-04-05 | Jarek Adamski |
| [TS 2068 Twister and Z-Link](../threads/t/ts-2068-twister-and-z-link-1000063.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-07-20 | Abed Kahale |
| ISTUG TS2068 BBS | [1 💬](https://ts2068.groups.io/g/main/message/7004) | 2024-09-10 | Adam Trionfo |
| potential topic for hardware folks to explore | [1 💬](https://ts2068.groups.io/g/main/message/6292) | 2024-03-10 | Paul Holmgren |
| [RS232 Interface](../threads/t/rs232-interface-1000009.md) | [1 💬](https://archive.org/details/ts2068messages) | 2001-12-21 | rgschimke |
| 2023-06-27 Serial Port Update | [1 💬](https://ts2068.groups.io/g/main/message/3909) | 2023-06-27 | Michael A. Druckenmiller |
| MTerm II available | [1 💬](https://ts2068.groups.io/g/main/message/6077) | 2024-02-14 | David Anderson |
| [IPv4 Subnetting](../threads/t/ipv4-subnetting-1002722.md) | [6 💬](https://archive.org/details/ts2068messages) | 2010-07-15 | pxx1_2000_32724 |
| [BYTE-BACK MODEM @ EBAY](../threads/t/byte-back-modem-ebay-7080.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7080) | 2024-09-27 | Luis D'Ardis. |
| [2050 modem to rs232 zebra kit](../threads/t/2050-modem-to-rs232-zebra-kit-673.md) | [2 💬](https://ts2068.groups.io/g/main/message/673) | 2022-01-18 | Willie Jones |
| Terminal Emulator Idea | [1 💬](https://ts2068.groups.io/g/main/message/4304) | 2023-09-18 | John Mobley |
| phones | [1 💬](https://ts2068.groups.io/g/main/message/5474) | 2024-01-03 | larry lorenson |