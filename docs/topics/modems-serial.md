# Modems, serial & RS-232

*Modems, RS-232/serial ports, terminals, BBS access, VoIP-with-modems, and the Timex 2050 modem.*

**60 threads · 623 messages · 2001-12-21 → 2026-02-10**

The earliest Yahoo-era threads (2002-2003) are dominated by a hunt for documentation on the Westridge/TS2050 modem — Robert "RAT" Turner and Stephen Wenzler both wanted schematics to repair units or to convert them into RS-232 ports, and the community settled around Louis Florit's transcribed Westridge→serial conversion notes hosted at timexsinclair.org and a schematic posted by Senen Rački into the Yahoo files. By 2007 Bruno (zxbruno) and Louis had established the basic answer: yes the 2050 can be hacked into a serial port for the 2068, and yes you could theoretically run BBS software over it, but "why would you?" was the open question. Late-Yahoo-era effort (2008-2009) shifted to *preservation* — Johnny Red built a TS2050 picture page, and there was a push to preserve the rare TS1000 side of the Smart Terminal cassette (the TS2068 side was already archived).

The groups.io era picked the same threads back up but with modern fabrication. Mike Druckenmiller Sr. designed and ordered a real serial-port PCB for the TS2068 in 2023 (#931); the first revision had a mechanical fault — the DB9 sat too far in and the elevation against the case was too short to fit under the 2068's cover (#927) — which prompted side-discussions on whether the AY/joystick port could be bit-banged as serial (Johnny Red had detected state changes on port 502 doing exactly that). Carl Miles received several TS2050 modems from the Bill Miller / David Anderson collections and worked through restoration, repainting, and serial-port conversion (#106), and a long thread on VoIP lines (#655) eventually produced the breakthrough that Jon could just skip the analog modem altogether: a PicoWifiModem bridged serial→wifi→telnet to the Magnum BBS, finally giving the 2068 a working BBS path.

Parallel work attacked the same problem from other angles. An Argentine project (Microterm by Jorge Castillo, #472) put a wifi modem on the joystick port with published source code, and members are building it. Jon (#651) investigated whether a 2068 serial board could also emulate ZX Interface 1 RS-232 for Spectrum-mode compatibility, possibly as a TSPico expansion. Carl's 2025 "Interface Zero" PCB project (#162) closed the loop — a clone of IF1 (real ULA + ROM) with a daughter board carrying the network and RS-232 hardware, putting Microdrive, network and serial all on one TS2068-native board. The TS2060 spec discussion (#834) supplied the historical context: Timex had planned channel-and-stream interfaces (C/G for parallel, T/B for serial) that simply extended IF1's GI-chip approach, which is the same lineage the modern boards are now reviving.

The through-line across both eras is striking: every recurring sub-problem — Westridge schematics, the 2050→serial mod, the missing TS1000 Smart Terminal tape, what to *do* with a working modem once you had one — first surfaced in the early Yahoo years and is being closed out now with real hardware (PCBs, wifi modems, IF1 clones) and a working BBS endpoint at bbs.magnum.uk.net.

## Key threads

- [Westridge TS-2050 Modem (2002)](../threads/t/westridge-ts-2050-modem-1000049.md) ([archive.org](https://archive.org/details/ts2068messages)) — Earliest community ask: Robert Turner wants the schematic to build a serial port; Louis Florit's hosted Westridge→serial conversion writeup becomes the canonical reference cited for the next 20+ years.
- [Regarding the TS2050 and other Sinclair modems (2007)](../threads/t/regarding-the-ts2050-and-other-sinclair-modems-1001314.md) ([archive.org](https://archive.org/details/ts2068messages)) — Bruno and Louis crystallize the Yahoo-era consensus — 2050 can be converted to serial, BBS-on-2068 is conceivable, but nobody has shipped it; sets the agenda that the groups.io era eventually executes on.
- [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) ([#3762 on groups.io](https://ts2068.groups.io/g/main/message/3762)) — Mike Druckenmiller Sr. takes the 1980s schematics and actually fabricates a serial-port PCB — the first time the long-discussed 2068 serial card existed as real hardware.
- [TS2068 Serial Port Cards - Busted](../threads/t/ts2068-serial-port-cards-busted-3831.md) ([#3831 on groups.io](https://ts2068.groups.io/g/main/message/3831)) — Honest post-mortem on rev 1 (DB9 too far in, elevation too short to fit under the case) plus the joystick-port-as-serial side debate (Johnny Red detecting state changes on port 502) — captures the actual engineering iteration.
- [Timex 2050 Modem and Serial Port Conversion](../threads/t/timex-2050-modem-and-serial-port-conversion-5417.md) ([#5417 on groups.io](https://ts2068.groups.io/g/main/message/5417)) — Long-running practical effort: Bill Miller / David Anderson 2050 units distributed, Carl restores and repaints them, multiple members do the Westridge→serial conversion, ending with David confirming the minimal RS232→TTL wiring to the 8251.
- [Modems and Voice-Over-IP Lines](../threads/t/modems-and-voice-over-ip-lines-5281.md) ([#5281 on groups.io](https://ts2068.groups.io/g/main/message/5281)) — The thread that finally produced a working BBS endpoint — Jon builds a PicoWifiModem and reaches Magnum BBS via serial→wifi→telnet, sidestepping the analog phone-line problem the group had been chasing since 2002.
- [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) ([#7205 on groups.io](https://ts2068.groups.io/g/main/message/7205)) — Argentine Microterm project (Jorge Castillo) showing the joystick-port-as-serial path is real and shipping with source code — alternative to the Druckenmiller card.
- [First steps in getting Microdrives running on a TS2068... (Interface Zero clone)](../threads/t/first-steps-in-getting-microdrives-running-on-a-ts2068-8607.md) ([#8607 on groups.io](https://ts2068.groups.io/g/main/message/8607)) — Carl's 2025 PCB clones IF1 (ULA+ROM) plus Wes Brzozowski's Interface Zero, with a daughter board for network and RS-232 — pulls Microdrive, networking and serial onto one TS2068-native board, the modern realization of the TS2060 channel/stream plan from #4519.

## All threads (60)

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
| ["Baud Day" Celebration on 3/12/24](../threads/t/baud-day-celebration-on-3-12-24-6223.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6223) | 2024-04-01 | Adam Trionfo |
| [New Member](../threads/t/new-member-267.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/267) | 2021-08-04 | willie46151 |
| [COM210: Telephone Modem](../threads/t/com210-telephone-modem-4126.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4126) | 2023-08-14 | Senen Rački |
| [Long Shot…](../threads/t/long-shot-4364.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4364) | 2023-09-27 | David Anderson |
| [Ebay auction](../threads/t/ebay-auction-1000011.md) [↳](../threads/t/ebay-auction-1000011.md) | [9 💬](https://archive.org/details/ts2068messages) | 2002-09-14 | Louis Florit |
| [Spectrum Terminal](../threads/t/spectrum-terminal-5647.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5647) | 2024-01-17 | Adam Trionfo |
| [rtty](../threads/t/rtty-1003158.md) | [7 💬](https://archive.org/details/ts2068messages) | 2012-01-11 | Billiam |
| [Westridge 2050 Modems](../threads/t/westridge-2050-modems-5823.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/5823) | 2024-02-26 | Paulo Leite |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [TS 2068 RS-232 output from joystick port details](../threads/t/ts-2068-rs-232-output-from-joystick-port-details-5677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5677) | 2024-01-17 | qwertyfan2000 |
| [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| [Byte-Back BB-1 or BB-68](../threads/t/byte-back-bb-1-or-bb-68-1003888.md) | [5 💬](https://archive.org/details/ts2068messages) | 2016-11-17 | Dan Schenk |
| [RS232/wifi](../threads/t/rs232-wifi-573.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/573) | 2021-12-21 | David Anderson |
| [Timex Sinclair and the internet](../threads/t/timex-sinclair-and-the-internet-1002021.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-12-13 | rockbobster2mars |
| [BBS Newsletters Archive Progress](../threads/t/bbs-newsletters-archive-progress-6027.md) | [4 💬](https://ts2068.groups.io/g/main/message/6027) | 2024-02-12 | David Anderson |
| [Westride 2050 modem](../threads/t/westride-2050-modem-3238.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3238) | 2023-04-21 | John Mobley |
| [Phone Line Simulators](../threads/t/phone-line-simulators-7005.md) | [3 💬](https://ts2068.groups.io/g/main/message/7005) | 2024-09-10 | SuperMikeNJ |
| [Regarding the TS2050 and other Sinclair modems (Ethernet/TS2068)](../threads/t/regarding-the-ts2050-and-other-sinclair-modems-ethernet-ts20-1001341.md) | [3 💬](https://archive.org/details/ts2068messages) | 2007-08-08 | kb0oyz |
| ["Sinclair Survival" and ""Across the Pond" Timex Columns](../threads/t/sinclair-survival-and-across-the-pond-timex-columns-6024.md) | [3 💬](https://ts2068.groups.io/g/main/message/6024) | 2024-02-13 | Adam Trionfo |
| [Good Morning - Where's my head at](../threads/t/good-morning-where-s-my-head-at-4193.md) | [3 💬](https://ts2068.groups.io/g/main/message/4193) | 2023-08-22 | David Anderson |
| [a bit of modem history](../threads/t/a-bit-of-modem-history-6371.md) | [2 💬](https://ts2068.groups.io/g/main/message/6371) | 2024-03-18 | Paul Holmgren |
| [2050 Modem Boards](../threads/t/2050-modem-boards-1003024.md) | [2 💬](https://archive.org/details/ts2068messages) | 2011-08-24 | pxx1_2000_32724 |
| [User Manual for Timex Sinclair 2050 Telecommunications Modem](../threads/t/user-manual-for-timex-sinclair-2050-telecommunications-modem-1001310.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-07-28 | george.orr1 |
| [VOIP](../threads/t/voip-1000648.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-04-09 | Eric Johnson |
| [115200bps in Timex FDD 3000?](../threads/t/115200bps-in-timex-fdd-3000-1000588.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-12-22 | Jarek Adamski |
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