# Modems, serial & RS-232

*Modems, RS-232/serial ports, terminals, BBS access, VoIP-with-modems, and the Timex 2050 modem.*

**61 threads · 625 messages · 2001-12-21 → 2026-10-12**

The Westridge/Timex 2050 modem is the central object of this topic across two decades. In the early Yahoo years the group hunted for the modem's schematic so members could restore units or strip them down to plain serial ports. Robert Allen Turner asked for 2050 specs in 2002; Louis Florit had already posted the "WC2050 Serial Conversion Hack" instructions; and in 2003 Senen Racki finally scanned a four-page Zebra Systems schematic and uploaded it to the group files. That same year, rockbobster2mars recounted using a 2068 with a Westridge 2050 and later Specterm to reach a BBS internet gateway from 1990 to 1992 — probably the clearest on-list account of a member having actually used the machine online. The 2007 thread by Bruno (zxbruno) asking whether the modems had any modern use was met mostly with "collectible," though Louis still wanted to run a 2068 BBS via a host PC. Bruno and Johnny Red then worked to preserve the TS1000 side of the Smart Terminal tape.

The groups.io era turned those aspirations into hardware. Mike Druckenmiller designed a 6850-ACIA serial card mapped to ports 126/127, ordered ten bare PCBs in June 2023, and immediately found version 1 was "busted": the riser height was too short to clear the 2068 lid, and the DB9 was too far inboard. That failure thread opened a wider discussion — Johnny Red noted the joystick/AY port could bit-bang up to 9600 baud if line drivers were added, while Eduardo Fuentes pointed out that the diodes between the joystick pins and the AY limit the stock configuration to input only. Meanwhile Ryan Gray's TS2060 thread established that Timex planned proper channel-based serial (streams "T"/"B") and parallel (streams "C"/"G") following the Interface 1 GI-chip model. Mike's parallel BASIC work produced a useful DEF FN bit-testing recipe that Ryan Gray refined and the group adopted for serial status polling.

From late 2023 the 2050 hardware itself got new life. Carl Miles received rare units from the Bill Miller Collection, repainted an "ugly" one, and photographed a unit with an actual "Timex Sinclair 2050" label — proof that factory-branded modems existed even though Timex pulled out before the official launch. David updated timexsinclair.com and the community began referencing it for Wikipedia. Adam Trionfo's 84-message VoIP thread documented his attempt to add a phone line for BBS calling, eventually branching into Jon's report of success: he built a PicoWifiModem and called the Magnum BBS via serial-to-wifi-to-telnet. Ricardo Calcagno shared Jorge Castillo's Argentine project — a WiFi modem wired through the joystick port with Microterm terminal software — which a Spanish-speaking member began building almost immediately. David Anderson confirmed in 2025 that a 4-pin RS232-to-TTL module wires straight to 8251 pins 3 (RX) and 19 (TX) without disturbing the dial circuitry, the clearest serial-conversion answer the group had produced. Carl's 2025 Interface 1 clone ("Interface Zero") includes a network/RS-232 daughterboard, though Jeff Burrell warned that IF1 system variables collide with 2068 ones — that thread (First steps in getting Microdrives) drifted into this topic because the RS-232 work is coupled to the IF1 clone design.

## Key threads

- [Timex 2050 Modem and Serial Port Conversion](https://ts2068.groups.io/g/main/message/5746) ([#5746 on groups.io](https://ts2068.groups.io/g/main/message/5746)) — The main groups.io 2050 restoration thread, covering Carl's repaint and repair work, serial-conversion progress, and the eventual confirmation of 8251 RX/TX wiring.
- [Modems and Voice-Over-IP Lines](https://ts2068.groups.io/g/main/message/6319) ([#6319 on groups.io](https://ts2068.groups.io/g/main/message/6319)) — Adam's VoIP BBS quest, containing Jon's report of calling the Magnum BBS via a PicoWifiModem — the clearest on-list success story for modern BBS connectivity.
- [Serial Port Cards for TS2068 - 10 Ordered](https://ts2068.groups.io/g/main/message/3808) ([#3808 on groups.io](https://ts2068.groups.io/g/main/message/3808)) — Mike Druckenmiller's 6850-based serial card: schematic, PCB fab, and first board delivery.
- [TS2068 Serial Port Cards - Busted](https://ts2068.groups.io/g/main/message/3845) ([#3845 on groups.io](https://ts2068.groups.io/g/main/message/3845)) — Version-1 fit problems and the discussion of joystick/AY port bit-bang serial as an alternative.
- [TS2060 parallel and serial interfaces](https://ts2068.groups.io/g/main/message/4555) ([#4555 on groups.io](https://ts2068.groups.io/g/main/message/4555)) — How Timex planned channel-based serial/parallel following the Interface 1 GI-chip model, and the existing 2068 BBS codebases.
- [Timex/Sinclair 2050 Modem with actual TS2050 Label](https://ts2068.groups.io/g/main/message/5078) ([#5078 on groups.io](https://ts2068.groups.io/g/main/message/5078)) — Photographic proof of a Timex-branded 2050, leading to updated documentation on timexsinclair.com and Wikipedia.
- [Wifi modem for TS-2068 via joystick port](https://ts2068.groups.io/g/main/message/7240) ([#7240 on groups.io](https://ts2068.groups.io/g/main/message/7240)) — Jorge Castillo's joystick-port WiFi modem with Microterm, found and shared by Ricardo Calcagno.
- [Westridge TS-2050 Modem](../threads/t/westridge-ts-2050-modem-1000049.md) ([archive.org](https://archive.org/details/ts2068messages)) — The 2002 request for 2050 specs; Louis Florit's serial-conversion hack instructions, the earliest preserved answer to this question.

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
| [New Member](../threads/t/new-member-267.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/267) | 2021-08-04 | willie46151 |
| [COM210: Telephone Modem](../threads/t/com210-telephone-modem-4126.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4126) | 2023-08-14 | Senen Rački |
| ["Baud Day" Celebration on 3/12/24](../threads/t/baud-day-celebration-on-3-12-24-6223.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6223) | 2024-04-01 | Adam Trionfo |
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
| [VOIP](../threads/t/voip-1000648.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-04-09 | Eric Johnson |
| [wifi modem is getting there](../threads/t/wifi-modem-is-getting-there-9960.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9960) | 2026-10-12 | ArcadeDanger Danger |
| [115200bps in Timex FDD 3000?](../threads/t/115200bps-in-timex-fdd-3000-1000588.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-12-22 | Jarek Adamski |
| [a bit of modem history](../threads/t/a-bit-of-modem-history-6371.md) | [2 💬](https://ts2068.groups.io/g/main/message/6371) | 2024-03-18 | Paul Holmgren |
| [2050 Modem Boards](../threads/t/2050-modem-boards-1003024.md) | [2 💬](https://archive.org/details/ts2068messages) | 2011-08-24 | pxx1_2000_32724 |
| [User Manual for Timex Sinclair 2050 Telecommunications Modem](../threads/t/user-manual-for-timex-sinclair-2050-telecommunications-modem-1001310.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-07-28 | george.orr1 |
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