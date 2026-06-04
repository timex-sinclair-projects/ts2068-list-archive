# Repair & restoration

*Repair and restoration — power supplies, capacitors, keyboard membranes, dead machines, diagnostics, recapping.*

**126 threads · 760 messages · 2021-06-05 → 2026-06-03**

Repair and restoration is one of the most active areas on the list, and the resident expert is **Carl Miles**, who functions as the group's bench technician — diagnosing and reviving dead machines mailed in by Ryan Gray, Ian, Randy Kindig and others (including Bill Miller collection finds) and writing up each repair step-by-step. **David Anderson**, **Jeffrey Burrell**, and **Eduardo Fuentes** round out the troubleshooters. The classic TS2068 fault tree is well understood: a machine that boots to bars/garbage but runs no code points to bad lower 16K RAM, a dead clock crystal, CPU, SCLD, ROM/EXROM, or a shorted address/data bus — the SCLD still generates video with no CPU activity, so a picture with no boot strongly implicates the digital side, not the video circuit. The standard procedure is to socket and swap suspect chips one at a time, check the +5V/+12V/-5V rails with a meter, and feel for overheating ICs (Eduardo Fuentes' touch-the-RAM trick to find the hot culprit). Carl's revival of Ryan's original 2068 — replacing all six memory chips and the Z80 — is the canonical example, and he even rebuilt Ryan's dead 30-year-old donor machine into a working test mule for other 2068s and Spectrums.

Power supplies are the single most-discussed failure mode. The original 2068's weak '5V 1A' regulator is blamed (via a reprinted UPDATE Jan '89 warning) for the ~150,000 machines historically lost to regulator failures, so the consensus is to move to a modern switching supply and upgrade the internal regulators. **Jameco part #191652 (15VDC 1A)** is the frequently-cited replacement, and the **R-78E5** switching module is the favored drop-in for the 7805 — it also kills the audio hiss that's baked into the 2068's switch-mode-derived AY supply. A live caution: modern adapters' higher unloaded voltage matters because peripherals (ZX Printer, Interface 1, Microdrives) draw the unregulated 9V line directly, and the internal DC-DC converter feeds +12/-12/-5V off it. The TS2040 thermal printer is a separate case — it wants ~24V AC, and weak/low line voltage makes prints come out faint, fixable with a variac to boost the line.

On **recapping**, the group reached an evidence-based position against reflexive replacement: Carl measured every electrolytic in Adam's 2068 with an LCR meter and found the 40-year-old Samyoung caps essentially all good (only C41 and C60 'marginal' and worth watching), so he generally does NOT recap 2068s during repair — the cap spreadsheet was deliberately archived as a reference. By contrast, the TS1500s he later got from Mowgli did have a genuinely failing cap (C20), proving the 'test before you replace' rule cuts both ways. **Keyboard membranes** are a solved problem for the small machines: snapped/delaminated ZX81-style mylar (which fits the TS1000) is replaced with new membranes from **RWAP Software** and **ZX Renew**, with tactile-keyboard alternatives on eBay. For a dead ZX81/TS1000 ULA, members point to the **VLA81** modern replacement from vretrodesign.

Still-open or harder problems: sourcing the custom **TS2068 SCLD** — Carl chased a CATS user-group newsletter mention of ~100 spare chips, but there's no easy modern supply — and the lack of a dedicated **TS2068 diagnostic cartridge** (members floated using a TS-Pico autoboot diag instead). Several threads drift into repair from elsewhere or back out: a 'sad day' dead-2068 plea became Carl's first standing offer to fix machines and an HDMI-upgrade comparison; the 'glorious day' resurrection thread celebrated a Carl repair before wandering into Spectrum keyboard stickers; the ABQ user-group meetings doubled as repair logs (a dead ZX8-CCB composite mod found with its NAND gates too-hot-to-touch in Adam's TS1000); and a Timex 1500 LOAD"" fault that looked like a ULA/ROM problem turned out to be insufficient tape-input audio level. Recurring diagnostic wisdom: watch for invisibly bent socket pins making intermittent contact (Mike Druckenmiller), and use a scope that can lock on a specific scan line for video work (David Anderson). Adam repeatedly pushed to compile all of this into a 'TS2068 Hardware Fixes FAQ.'

## Key threads

- [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) ([#5242 on groups.io](https://ts2068.groups.io/g/main/message/5242)) — Carl Miles's narrated bench log of reviving multiple 2068s — socketing/swapping all six RAMs and the Z80 — the closest thing to a 2068 troubleshooting tutorial.
- [A sad day...](https://ts2068.groups.io/g/main/message/39) ([#39 on groups.io](https://ts2068.groups.io/g/main/message/39)) — Origin of Carl as the group's repairman; establishes the 'dead 2068 = likely power supply' first-check and his standing offer to fix machines.
- [My Alternate T/S 2068 Computer - Recapping?](https://ts2068.groups.io/g/main/message/8979) ([#8979 on groups.io](https://ts2068.groups.io/g/main/message/8979)) — Carl's LCR-meter measurements show 40-year-old Samyoung caps are mostly fine, grounding the group's 'test before recapping' consensus.
- [T/S 2068 Power Supply Replacement](https://ts2068.groups.io/g/main/message/774) ([#774 on groups.io](https://ts2068.groups.io/g/main/message/774)) — Definitive PSU answer: Jameco #191652 (15V 1A), upgrading internal regulators, and ending the 5V switching-regulator hiss.
- [Toasted TS2068](https://ts2068.groups.io/g/main/message/4286) ([#4286 on groups.io](https://ts2068.groups.io/g/main/message/4286)) — Clear articulation of the bars-on-screen fault tree (RAM/crystal/CPU/SCLD/ROM/bus short) plus the touch-the-chips and bent-pin diagnostic tips.
- [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) ([#5478 on groups.io](https://ts2068.groups.io/g/main/message/5478)) — Hunt for the irreplaceable custom SCLD via a CATS newsletter lead — the central spare-parts sourcing problem for 2068 repairs.
- [TS1000 keyboard repair options?](https://ts2068.groups.io/g/main/message/1960) ([#1960 on groups.io](https://ts2068.groups.io/g/main/message/1960)) — Definitive answer on snapped keyboard mylar: replacement membranes from RWAP and ZX Renew, with tactile alternatives.
- [Slightly off topic... TS1000 Help](https://ts2068.groups.io/g/main/message/6659) ([#6659 on groups.io](https://ts2068.groups.io/g/main/message/6659)) — Walks a newcomer through diagnosing a dead TS1000 and points to the VLA81 modern ZX81 ULA replacement as a fix.

## All threads (126)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-23 | Adam Trionfo |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [Spectrum Next 2.0](../threads/t/spectrum-next-2-0-5764.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5764) | 2024-02-12 | Greg Skuza |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [It Arrives!!! Cry for Joy! Ring the Bells!](../threads/t/it-arrives-cry-for-joy-ring-the-bells-7537.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7537) | 2025-01-21 | Floppy Days Podcast - Ra |
| ⭐ [What makes Z80 special?](../threads/t/what-makes-z80-special-1218.md) | [12 💬](https://ts2068.groups.io/g/main/message/1218) | 2022-04-14 | Adam Trionfo |
| ⭐ [David's image converter and 'The Crown' remastered?](../threads/t/david-s-image-converter-and-the-crown-remastered-9275.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9275) | 2026-04-19 | David Anderson |
| ⭐ [TS Online User Group Meeting Monday October 6](../threads/t/ts-online-user-group-meeting-monday-october-6-8568.md) [↳ #8559](https://ts2068.groups.io/g/main/message/8559) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8568) | 2025-10-05 | Adam Trionfo |
| ⭐ [Why does the TS2040 use 24v?](../threads/t/why-does-the-ts2040-use-24v-8558.md) | [9 💬](https://ts2068.groups.io/g/main/message/8558) | 2025-09-30 | Josef Jelinek |
| ⭐ [CoCoFEST!](../threads/t/cocofest-3091.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3091) | 2023-05-16 | John Mobley |
| ⭐ [Timex/Sinclair Online User Group Meeting: Sunday, March 19](../threads/t/timex-sinclair-online-user-group-meeting-sunday-march-19-2996.md) | [6 💬](https://ts2068.groups.io/g/main/message/2996) | 2023-03-20 | David Anderson |
| ⭐ [Prices on Ebay](../threads/t/prices-on-ebay-2536.md) | [6 💬](https://ts2068.groups.io/g/main/message/2536) | 2022-12-24 | Mark Scheck |
| ⭐ [BB-1 Control Module](../threads/t/bb-1-control-module-6143.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6143) | 2024-02-22 | andy |
| ⭐ [TS 2068 RS-232 output from joystick port details](../threads/t/ts-2068-rs-232-output-from-joystick-port-details-5677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5677) | 2024-01-17 | qwertyfan2000 |
| ⭐ [T/S 2068 Review from](../threads/t/t-s-2068-review-from-965.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/965) | 2022-03-10 | Adam Trionfo |
| ⭐ [Timex Sinclair Online User Group Meeting Sunday, Sept 17](../threads/t/timex-sinclair-online-user-group-meeting-sunday-sept-17-4268.md) | [6 💬](https://ts2068.groups.io/g/main/message/4268) | 2023-09-16 | David Anderson |
| ⭐ [A&J Microdrive](../threads/t/a-j-microdrive-821.md) | [6 💬](https://ts2068.groups.io/g/main/message/821) | 2022-02-23 | Jimmy Ipock |
| ⭐ [TS Tracker demo](../threads/t/ts-tracker-demo-9382.md) | [5 💬](https://ts2068.groups.io/g/main/message/9382) | 2026-05-20 | David Anderson |
| ⭐ ["Dungeons of Ymir" Program Analysis](../threads/t/dungeons-of-ymir-program-analysis-9231.md) | [5 💬](https://ts2068.groups.io/g/main/message/9231) | 2026-04-11 | Adam Trionfo |
| ⭐ [JLO disk system in auction](../threads/t/jlo-disk-system-in-auction-359.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/359) | 2021-09-09 | David Anderson |
| ⭐ [Repurposing a ZX81 RAM pack](../threads/t/repurposing-a-zx81-ram-pack-6606.md) | [4 💬](https://ts2068.groups.io/g/main/message/6606) | 2024-06-24 | Ryan Gray |
| ⭐ [Looks like folks are getting their ZX Spectrum Next (KS2) Kickstarter rewards...](../threads/t/looks-like-folks-are-getting-their-zx-spectrum-next-ks2-kick-5341.md) | [4 💬](https://ts2068.groups.io/g/main/message/5341) | 2023-12-29 | Carl Miles |
| ⭐ [TS Pico External Commands](../threads/t/ts-pico-external-commands-5255.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5255) | 2023-12-27 | Ricardo Calcagno |
| ⭐ [RAS/CAS timing from SCLD to lower RAM](../threads/t/ras-cas-timing-from-scld-to-lower-ram-4290.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4290) | 2023-09-15 | David Anderson |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) [↳ #698](https://ts2068.groups.io/g/main/message/698) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [RS232/wifi](../threads/t/rs232-wifi-573.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/573) | 2021-12-21 | David Anderson |
| ⭐ [Horizontal bars display on power up,](../threads/t/horizontal-bars-display-on-power-up-568.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/568) | 2021-12-20 | kirk |
| ⭐ [Urgent: VCF Midwest tables](../threads/t/urgent-vcf-midwest-tables-9464.md) | [3 💬](https://ts2068.groups.io/g/main/message/9464) | 2026-06-03 | David Anderson |
| ⭐ [ZX81+38 clones](../threads/t/zx81-38-clones-6757.md) | [3 💬](https://ts2068.groups.io/g/main/message/6757) | 2024-07-10 | RichJ |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) [↳ #6713](https://ts2068.groups.io/g/main/message/6713) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [TS 2068 Schematic](../threads/t/ts-2068-schematic-6624.md) | [3 💬](https://ts2068.groups.io/g/main/message/6624) | 2024-05-30 | David Anderson |
| ⭐ [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-29 | RichJ |
| ⭐ [tsPico SD card follow up.](../threads/t/tspico-sd-card-follow-up-6484.md) | [3 💬](https://ts2068.groups.io/g/main/message/6484) | 2024-04-15 | RichJ |
| ⭐ [Binary in REM statements in text files](../threads/t/binary-in-rem-statements-in-text-files-8985.md) | [3 💬](https://ts2068.groups.io/g/main/message/8985) | 2026-01-18 | Ryan Gray |
| ⭐ [T/S 2068, 1500, and 1000 ML Programming and Interfacing Book](../threads/t/t-s-2068-1500-and-1000-ml-programming-and-interfacing-book-8719.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8719) | 2025-11-04 | Adam Trionfo |
| ⭐ ["Sinclair Survival" and ""Across the Pond" Timex Columns](../threads/t/sinclair-survival-and-across-the-pond-timex-columns-6024.md) | [3 💬](https://ts2068.groups.io/g/main/message/6024) | 2024-02-13 | Adam Trionfo |
| ⭐ [TIMEX COMPUTER WORLD WEBSITE AVAILABLE](../threads/t/timex-computer-world-website-available-5507.md) | [3 💬](https://ts2068.groups.io/g/main/message/5507) | 2024-01-07 | Joao Diogo Ramos |
| ⭐ [TS1000 expansion connector](../threads/t/ts1000-expansion-connector-8349.md) | [3 💬](https://ts2068.groups.io/g/main/message/8349) | 2025-07-25 | Jim Lawson |
| ⭐ [I wonder if I sent the messages to the right place??](../threads/t/i-wonder-if-i-sent-the-messages-to-the-right-place-5365.md) | [3 💬](https://ts2068.groups.io/g/main/message/5365) | 2023-12-30 | RichJ |
| ⭐ [Zebra talker](../threads/t/zebra-talker-3755.md) | [3 💬](https://ts2068.groups.io/g/main/message/3755) | 2023-06-08 | Mark Scheck |
| ⭐ [Paper on Converting Spectrum assembly to T/S 2068](../threads/t/paper-on-converting-spectrum-assembly-to-t-s-2068-73.md) | [3 💬](https://ts2068.groups.io/g/main/message/73) | 2021-06-05 | Timothy Swenson |
| ⭐ [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) [↳ #2965](https://ts2068.groups.io/g/main/message/2965) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| ⭐ [A Few Questions](../threads/t/a-few-questions-7177.md) | [3 💬](https://ts2068.groups.io/g/main/message/7177) | 2024-10-09 | Thomas Hynes |
| ⭐ [found if anyone is collecting units - CZERWENY CZ2000](../threads/t/found-if-anyone-is-collecting-units-czerweny-cz2000-7124.md) | [3 💬](https://ts2068.groups.io/g/main/message/7124) | 2024-10-04 | Thomas Hynes |
| ⭐ [TS1500 composite video output](../threads/t/ts1500-composite-video-output-3012.md) [↳ #3007](https://ts2068.groups.io/g/main/message/3007) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3012) | 2023-03-20 | Claudius |
| ⭐ [A program modified by Willie](../threads/t/a-program-modified-by-willie-1163.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1163) | 2022-04-01 | David Anderson |
| ⭐ Great | [1 💬](https://ts2068.groups.io/g/main/message/9436) | 2026-05-27 | RichJ |
| ⭐ No plus 5 volts | [1 💬](https://ts2068.groups.io/g/main/message/9435) | 2026-05-27 | RichJ |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ To Carl | [1 💬](https://ts2068.groups.io/g/main/message/6629) | 2024-05-31 | RichJ |
| ⭐ Tape Archiving Ideas? | [1 💬](https://ts2068.groups.io/g/main/message/2659) | 2023-01-16 | Adam Trionfo |
| ⭐ potential topic for hardware folks to explore | [1 💬](https://ts2068.groups.io/g/main/message/6292) | 2024-03-10 | Paul Holmgren |
| ⭐ [Eightyone Debug window](../threads/t/eightyone-debug-window-2127.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2127) | 2022-10-16 | JEFFREY L BURRELL |
| ⭐ Event: Timex Sinclair User Group Meeting (First Monday) - Monday, November 3, 20 | [1 💬](https://ts2068.groups.io/g/main/message/8697) | 2025-10-28 | Group Notification |
| ⭐ [Memory calculator](../threads/t/memory-calculator-1991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1991) | 2022-09-11 | David Anderson |
| ⭐ What's New at Andertone? | [1 💬](https://ts2068.groups.io/g/main/message/5792) | 2024-01-27 | David Anderson |
| ⭐ "Lemonade Stand" for Timex and C64 Computers | [1 💬](https://ts2068.groups.io/g/main/message/8490) | 2025-09-18 | Adam Trionfo |
| ⭐ Addendum-to Danial Santos re; 2068 to monitor | [1 💬](https://ts2068.groups.io/g/main/message/8376) | 2025-08-02 | RichJ |
| ⭐ This one is for (and about) Stewart Newfeld | [1 💬](https://ts2068.groups.io/g/main/message/1390) | 2022-05-04 | David Anderson |
| ⭐ System Software Question STRMS & CHANS | [1 💬](https://ts2068.groups.io/g/main/message/4211) | 2023-08-25 | Michael A. Druckenmiller |
| ⭐ Timex Sinclair Online User Group Meeting Sunday, July 16 | [1 💬](https://ts2068.groups.io/g/main/message/4011) | 2023-07-12 | David Anderson |
| ⭐ ZX Destroyer | [1 💬](https://ts2068.groups.io/g/main/message/3326) | 2023-04-26 | larry lorenson |
| [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-26 | JEFFREY L BURRELL |
| [MCF Midwest 2025](../threads/t/mcf-midwest-2025-8477.md) [↳ #8480](https://ts2068.groups.io/g/main/message/8480) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8477) | 2025-09-21 | Adam Trionfo |
| [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6932) | 2024-08-25 | josef.jelinek |
| [TS Pico Enclosure](../threads/t/ts-pico-enclosure-5213.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/5213) | 2023-12-23 | Jon |
| [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7969) | 2026-06-03 | David Laffineuse |
| [Games to Learn By Inc. Catalog](../threads/t/games-to-learn-by-inc-catalog-7792.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7792) | 2025-03-03 | Jon |
| [ZXzine #12](../threads/t/zxzine-12-8271.md) [↳ #8312](https://ts2068.groups.io/g/main/message/8312) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/8271) | 2025-07-19 | David Anderson |
| [To Carl re: TS1510 games](../threads/t/to-carl-re-ts1510-games-6987.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6987) | 2024-09-27 | Ryan Gray |
| [This is just turning into a comedy of errors](../threads/t/this-is-just-turning-into-a-comedy-of-errors-7153.md) | [8 💬](https://ts2068.groups.io/g/main/message/7153) | 2024-10-07 | Thomas Hynes |
| [TS-1500 unknown port](../threads/t/ts-1500-unknown-port-4861.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4861) | 2023-11-19 | François Lanciault |
| [Bob Mitcheil Toolkit for the 2068](../threads/t/bob-mitcheil-toolkit-for-the-2068-4446.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4446) | 2023-10-18 | paulholm |
| [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-06 | Ricardo Calcagno |
| [Bad TS2068](../threads/t/bad-ts2068-7980.md) | [6 💬](https://ts2068.groups.io/g/main/message/7980) | 2025-04-29 | Paul Holmgren |
| [Glenside Picnic/Gathering/Outing Sept 23](../threads/t/glenside-picnic-gathering-outing-sept-23-4234.md) | [6 💬](https://ts2068.groups.io/g/main/message/4234) | 2023-09-24 | John Mobley |
| [Video of last night’s roup meeting](../threads/t/video-of-last-night-s-roup-meeting-434.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/434) | 2021-11-04 | Bobby Avi |
| [ZX Spectrum Cartridges](../threads/t/zx-spectrum-cartridges-6676.md) | [5 💬](https://ts2068.groups.io/g/main/message/6676) | 2024-07-22 | Jack Boatwright |
| [Tracking Numbers (Was: 1st Monday meeting 9pm Easter tonight!)](../threads/t/tracking-numbers-was-1st-monday-meeting-9pm-easter-tonight-1546.md) | [5 💬](https://ts2068.groups.io/g/main/message/1546) | 2022-06-08 | David Anderson |
| [A little bit of Timex Sinclair history..](../threads/t/a-little-bit-of-timex-sinclair-history-1074.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1074) | 2022-03-22 | Scott Hardin |
| [TS Online User Group Meeting Monday August 5](../threads/t/ts-online-user-group-meeting-monday-august-5-6872.md) | [4 💬](https://ts2068.groups.io/g/main/message/6872) | 2024-08-07 | David Anderson |
| [My visit to Portugal](../threads/t/my-visit-to-portugal-9097.md) | [4 💬](https://ts2068.groups.io/g/main/message/9097) | 2026-03-20 | Gus Lahoski |
| [When should you say battery and when should you say cell?](../threads/t/when-should-you-say-battery-and-when-should-you-say-cell-4889.md) | [4 💬](https://ts2068.groups.io/g/main/message/4889) | 2023-11-20 | John Mobley |
| [JLO DIsk Boards A & B and Printer Interface](../threads/t/jlo-disk-boards-a-b-and-printer-interface-4081.md) | [4 💬](https://ts2068.groups.io/g/main/message/4081) | 2023-08-03 | Willie Jones |
| [Timex Sinclair Online User Group meeting Sunday, Jan 16 2pm](../threads/t/timex-sinclair-online-user-group-meeting-sunday-jan-16-2pm-656.md) | [4 💬](https://ts2068.groups.io/g/main/message/656) | 2022-01-15 | David Anderson |
| [follow up to our zoom chat](../threads/t/follow-up-to-our-zoom-chat-181.md) [↳ #178](https://ts2068.groups.io/g/main/message/178) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/181) | 2021-07-02 | David Anderson |
| [TS Online User Group Meeting Monday October 7](../threads/t/ts-online-user-group-meeting-monday-october-7-7139.md) | [4 💬](https://ts2068.groups.io/g/main/message/7139) | 2024-10-08 | David Anderson |
| [Bug fix for Timex/Sinclair 2068 States and Capitals cartridge](../threads/t/bug-fix-for-timex-sinclair-2068-states-and-capitals-cartridg-9135.md) | [3 💬](https://ts2068.groups.io/g/main/message/9135) | 2026-04-02 | qwertyfan2000 |
| [For the PASCAL afflicted](../threads/t/for-the-pascal-afflicted-8628.md) | [3 💬](https://ts2068.groups.io/g/main/message/8628) | 2025-10-21 | David Anderson |
| [ZYLOG, ZEELOG, the SUNO voice hates that word](../threads/t/zylog-zeelog-the-suno-voice-hates-that-word-8080.md) | [3 💬](https://ts2068.groups.io/g/main/message/8080) | 2025-05-20 | Thomas Hynes |
| [TS2068 multi-cart](../threads/t/ts2068-multi-cart-4266.md) | [3 💬](https://ts2068.groups.io/g/main/message/4266) | 2023-09-13 | Floppy Days Podcast - Ra |
| [Good Morning - Where's my head at](../threads/t/good-morning-where-s-my-head-at-4193.md) | [3 💬](https://ts2068.groups.io/g/main/message/4193) | 2023-08-22 | David Anderson |
| [TS Online User Group Meeting Monday February 3](../threads/t/ts-online-user-group-meeting-monday-february-3-7669.md) | [3 💬](https://ts2068.groups.io/g/main/message/7669) | 2025-02-03 | David Anderson |
| [Sinclair ZX80/ZX81 Memory Map for ROM and ROM Checksum Calculator](../threads/t/sinclair-zx80-zx81-memory-map-for-rom-and-rom-checksum-calcu-2935.md) | [2 💬](https://ts2068.groups.io/g/main/message/2935) | 2023-02-28 | John Mobley |
| [BSOD](../threads/t/bsod-6792.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6792) | 2024-07-19 | David Anderson |
| [Patching cartridges or ROM using bank switching - an additional resource](../threads/t/patching-cartridges-or-rom-using-bank-switching-an-additiona-9196.md) | [2 💬](https://ts2068.groups.io/g/main/message/9196) | 2026-04-04 | qwertyfan2000 |
| [Converting ZX Spectrum Machine Language programs to run on the TS2068](../threads/t/converting-zx-spectrum-machine-language-programs-to-run-on-t-4967.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4967) | 2023-11-22 | Carl Miles |
| [VCFMW 20: Call For Presentations!](../threads/t/vcfmw-20-call-for-presentations-8125.md) | [2 💬](https://ts2068.groups.io/g/main/message/8125) | 2025-05-27 | David Anderson |
| [.SNA Files with Spin Spectrum emulator](../threads/t/sna-files-with-spin-spectrum-emulator-3844.md) | [2 💬](https://ts2068.groups.io/g/main/message/3844) | 2023-06-20 | Adam Trionfo |
| [Prototype RPG - "Ten Minute Adventure"](../threads/t/prototype-rpg-ten-minute-adventure-7212.md) | [2 💬](https://ts2068.groups.io/g/main/message/7212) | 2024-10-13 | Jeremiah Stoddard |
| [Okay 3rd time is a Power Supply](../threads/t/okay-3rd-time-is-a-power-supply-7154.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7154) | 2024-10-06 | Thomas Hynes |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, May 4, 2026 #c | [1 💬](https://ts2068.groups.io/g/main/message/9320) | 2026-04-28 | Group Notification |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, April 6, 2026  | [1 💬](https://ts2068.groups.io/g/main/message/9149) | 2026-03-31 | Group Notification |
| Call for TS-Pico Beta testers | [1 💬](https://ts2068.groups.io/g/main/message/6638) | 2024-06-12 | David Anderson |
| Timex/Sinclair Online User Group 1st Meeting in 2023! | [1 💬](https://ts2068.groups.io/g/main/message/2532) | 2022-12-21 | David Anderson |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, October 6, 202 | [1 💬](https://ts2068.groups.io/g/main/message/8557) | 2025-09-30 | Group Notification |
| Good news/schedulign conflict for Sunday 18th | [1 💬](https://ts2068.groups.io/g/main/message/1999) | 2022-09-13 | David Anderson |
| Timex Sinclair Online User Group Meeting Sunday, Jan 21 | [1 💬](https://ts2068.groups.io/g/main/message/5636) | 2024-01-15 | David Anderson |
| [1000 board for the Motherboard list.](../threads/t/1000-board-for-the-motherboard-list-8071.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/8071) | 2025-05-18 | Christian Mann |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, May 5, 2025 #c | [1 💬](https://ts2068.groups.io/g/main/message/7991) | 2025-04-29 | Group Notification |
| TS1500 bundle on ebay | [1 💬](https://ts2068.groups.io/g/main/message/7939) | 2025-04-09 | andy |
| [Blank Cassette Tapes used by Jacob Bullock](../threads/t/blank-cassette-tapes-used-by-jacob-bullock-1014.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1014) | 2022-03-14 | Adam Trionfo |
| TS 1500 keyboard mats | [1 💬](https://ts2068.groups.io/g/main/message/655) | 2022-01-13 | David Anderson |
| Reminder: Timex/Sinclair Online User Group Meeting Monday July 3 | [1 💬](https://ts2068.groups.io/g/main/message/3921) | 2023-06-28 | David Anderson |
| A tape/video solution for the ZX81 that may apply to the 2068 | [1 💬](https://ts2068.groups.io/g/main/message/258) | 2021-07-19 | David Anderson |
| [You must see this](../threads/t/you-must-see-this-4465.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4465) | 2023-10-21 | David Anderson |
| [Some art drawn on the TS 2068](../threads/t/some-art-drawn-on-the-ts-2068-898.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/898) | 2022-03-03 | David Anderson |
| [VCFSW - Timex/Sinclair documentation and hardware](../threads/t/vcfsw-timex-sinclair-documentation-and-hardware-9441.md) | [10 💬](https://ts2068.groups.io/g/main/message/9441) | 2026-06-03 | David Anderson |
| [BEFORE I SCAN](../threads/t/before-i-scan-7280.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7280) | 2024-11-08 | Paul Holmgren |
| [Still lookng for a power source 2068](../threads/t/still-lookng-for-a-power-source-2068-7142.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7142) | 2024-10-07 | Thomas Hynes |
| [DEF FuN](../threads/t/def-fun-8087.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8087) | 2025-05-23 | Ryan Gray |
| [tsPico vs. ts2068, and my thoughts](../threads/t/tspico-vs-ts2068-and-my-thoughts-6463.md) [↳ #6466](https://ts2068.groups.io/g/main/message/6466) | [5 💬](https://ts2068.groups.io/g/main/message/6463) | 2024-04-12 | Ricardo Calcagno |
| [Twister boards](../threads/t/twister-boards-9437.md) | [3 💬](https://ts2068.groups.io/g/main/message/9437) | 2026-05-28 | David Laffineuse |
| [Thief game in color](../threads/t/thief-game-in-color-8068.md) | [2 💬](https://ts2068.groups.io/g/main/message/8068) | 2025-05-19 | Ryan Gray |
| [Calendar Printer](../threads/t/calendar-printer-7494.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7494) | 2025-01-03 | Ryan Gray |