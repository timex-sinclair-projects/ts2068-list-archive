# Repair & restoration

*Repair and restoration — power supplies, capacitors, keyboard membranes, dead machines, diagnostics, recapping.*

**127 threads · 1063 messages · 2021-05-21 → 2026-06-03**

Repair and restoration is one of the most active areas on the list, and the resident expert is **Carl Miles**, who functions as the group's bench technician — diagnosing and reviving dead machines mailed in by Ryan Gray, Ian, Randy Kindig, David Laffineuse and others (including Bill Miller collection finds) and writing up each repair step-by-step. **David Anderson**, **Jeffrey Burrell**, and **Eduardo Fuentes** round out the troubleshooters. The classic TS2068 fault tree is well understood: a machine that boots to bars/garbage but runs no code points to bad lower 16K RAM, a dead clock crystal, CPU, SCLD, ROM/EXROM, or a shorted address/data bus — the SCLD still generates video with no CPU activity, so a picture with no boot strongly implicates the digital side, not the video circuit. The standard procedure is to socket and swap suspect chips one at a time, check the +5V/+12V/-5V rails with a meter, and feel for overheating ICs (Eduardo Fuentes' touch-the-RAM trick to find the hot culprit). Carl's revival of Ryan's original 2068 — replacing all six memory chips and the Z80 — is the canonical example, and he even rebuilt Ryan's dead 30-year-old donor machine into a working test mule for other 2068s and Spectrums. The cautionary tale of 2025–2026 is **David Laffineuse's TS2068**: he plugged a divMMC Future directly into the expansion bus (no twister), which fried RAM, the Z80, blew traces near U13, and after he socketed and swapped all the TTL the machine still wouldn't boot — ultimately shipped to Carl in Rio Rancho after Carl's May 2026 retirement freed up bench time.

Power supplies are the single most-discussed failure mode. The original 2068's weak '5V 1A' regulator is blamed (via a reprinted UPDATE Jan '89 warning) for the ~150,000 machines historically lost to regulator failures, so the consensus is to move to a modern switching supply and upgrade the internal regulators. **Jameco part #191652 (15VDC 1A)** is the frequently-cited replacement, and the **R-78E5** switching module is the favored drop-in for the 7805 — it also kills the audio hiss that's baked into the 2068's switch-mode-derived AY supply. A live caution: modern adapters' higher unloaded voltage matters because peripherals (ZX Printer, Interface 1, Microdrives) draw the unregulated 9V line directly, and the internal DC-DC converter feeds +12/-12/-5V off it. The TS2040 thermal printer is a separate case — it wants ~24V AC, and the "why 24V?" question got answered in passing in a cash-register history video; the parallel "can I run a TS2068/1000/1500 from USB-C?" thread converged on dedicated USB-C trigger cables that negotiate 9V (safe) or 12V via PD-aware bricks, with 20V being too high for the 2068 unless an internal buck mod is in place.

On **recapping**, the group reached an evidence-based position against reflexive replacement: Carl measured every electrolytic in Adam's 2068 with an LCR meter and found the 40-year-old Samyoung caps essentially all good (only C41 and C60 'marginal' and worth watching), so he generally does NOT recap 2068s during repair — the cap spreadsheet was deliberately archived as a reference. By contrast, the TS1500s he later got from Mowgli did have a genuinely failing cap (C20), proving the 'test before you replace' rule cuts both ways. **Keyboard membranes** are a solved problem for the small machines: snapped/delaminated ZX81-style mylar (which fits the TS1000) is replaced with new membranes from **RWAP Software** and **ZX Renew**, with tactile-keyboard alternatives on eBay and Carl's own external-keyboard PCB design (now being re-spun by David at JLCPCB to also fit inside the 2068). For a dead ZX81/TS1000 ULA, members point to the **VLA81** modern replacement from vretrodesign.

Still-open or harder problems: sourcing the custom **TS2068 SCLD** — Carl chased a CATS user-group newsletter mention of ~100 spare chips, but there's no easy modern supply — and the lack of a dedicated **TS2068 diagnostic cartridge** (members floated using a TS-Pico autoboot diag instead, while Carl turned up his own 1985 Sinware-era Diagnostic Cartridge sources and Brendan Alford's testrom.bin is the current go-to for stuck-machine triage). Several threads drift into repair from elsewhere or back out: a 'sad day' dead-2068 plea became Carl's first standing offer to fix machines; the 'I Got My Spectrum divMMC Today!' thread closed on a 1989 UPDATE Magazine reprint warning about the 2068's voltage-regulator death toll, foreshadowing the Laffineuse incident; the ABQ user-group meetings doubled as repair logs (a dead ZX8-CCB composite mod found with its NAND gates too-hot-to-touch in Adam's TS1000); a Timex 1500 LOAD"" fault that looked like a ULA/ROM problem turned out to be insufficient tape-input audio level; and Josef Jelinek's "any TS2068 PCB updates?" thread spun off Claudius's WiP replacement-board schematic and Don Dindang's Timex-Harlequin-2048 clone, raising the preservation question of whether a faithful clone should match the TC2048/2068 /INT timing (shifted 15 T-states) or default to Spectrum timing for compatibility. Recurring diagnostic wisdom: watch for invisibly bent socket pins making intermittent contact (Mike Druckenmiller), use a scope that can lock on a specific scan line for video work (David Anderson), and never insert a divMMC without a twister between it and the 2068.

## Key threads

- [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) ([#5242 on groups.io](https://ts2068.groups.io/g/main/message/5242)) — Carl Miles's narrated bench log of reviving multiple 2068s — socketing/swapping all six RAMs and the Z80 — the closest thing to a 2068 troubleshooting tutorial.
- [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) ([#7969 on groups.io](https://ts2068.groups.io/g/main/message/7969)) — Year-long modern cautionary tale: divMMC-without-twister kills a 2068's Z80, RAM, and traces; ends with Carl Miles (post-retirement) taking the board for expert revival.
- [A sad day...](https://ts2068.groups.io/g/main/message/39) ([#39 on groups.io](https://ts2068.groups.io/g/main/message/39)) — Origin of Carl as the group's repairman; establishes the 'dead 2068 = likely power supply' first-check and his standing offer to fix machines.
- [My Alternate T/S 2068 Computer - Recapping?](https://ts2068.groups.io/g/main/message/8979) ([#8979 on groups.io](https://ts2068.groups.io/g/main/message/8979)) — Carl's LCR-meter measurements show 40-year-old Samyoung caps are mostly fine, grounding the group's 'test before recapping' consensus.
- [T/S 2068 Power Supply Replacement](https://ts2068.groups.io/g/main/message/774) ([#774 on groups.io](https://ts2068.groups.io/g/main/message/774)) — Definitive PSU answer: Jameco #191652 (15V 1A), upgrading internal regulators, and ending the 5V switching-regulator hiss.
- [Toasted TS2068](https://ts2068.groups.io/g/main/message/4286) ([#4286 on groups.io](https://ts2068.groups.io/g/main/message/4286)) — Clear articulation of the bars-on-screen fault tree (RAM/crystal/CPU/SCLD/ROM/bus short) plus the touch-the-chips and bent-pin diagnostic tips.
- [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) ([#5478 on groups.io](https://ts2068.groups.io/g/main/message/5478)) — Hunt for the irreplaceable custom SCLD via a CATS newsletter lead — the central spare-parts sourcing problem for 2068 repairs.
- [TS1000 keyboard repair options?](https://ts2068.groups.io/g/main/message/1960) ([#1960 on groups.io](https://ts2068.groups.io/g/main/message/1960)) — Definitive answer on snapped keyboard mylar: replacement membranes from RWAP and ZX Renew, with tactile alternatives.
- [Slightly off topic... TS1000 Help](https://ts2068.groups.io/g/main/message/6659) ([#6659 on groups.io](https://ts2068.groups.io/g/main/message/6659)) — Walks a newcomer through diagnosing a dead TS1000 and points to the VLA81 modern ZX81 ULA replacement as a fix.
- [Why does the TS2040 use 24v?](../threads/t/why-does-the-ts2040-use-24v-8558.md) ([#8558 on groups.io](https://ts2068.groups.io/g/main/message/8558)) — Drifted into a practical USB-C-power survey for TS2068/1000/1500 — 9V PD trigger cables safe, 20V dangerous without an internal buck mod.
- [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) ([#6932 on groups.io](https://ts2068.groups.io/g/main/message/6932)) — Hardware-fidelity thread: Claudius's WiP replacement-board schematic and Don Dindang's Harlequin-2048 clone surface the /INT-timing decision for any faithful 2068 clone.

## All threads (127)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [ABQ User Group "Meeting" - Sat. Feb. 25, 2023](../threads/t/abq-user-group-meeting-sat-feb-25-2023-2936.md) [↳ #2965](https://ts2068.groups.io/g/main/message/2965) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/2936) | 2023-05-16 | Adam Trionfo |
| ⭐ [Regarding Improving Stock Video](../threads/t/regarding-improving-stock-video-1953.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/1953) | 2023-01-15 | Frederic Freakazoid |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/5242) | 2024-01-07 | Carl Miles |
| ⭐ [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6932) | 2024-08-25 | josef.jelinek |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) [↳ #698](https://ts2068.groups.io/g/main/message/698) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [Slightly off topic… TS1000 Help](../threads/t/slightly-off-topic-ts1000-help-6651.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/6651) | 2024-06-23 | Patrick Leclerc |
| ⭐ [T/S 2068 Power Supply Replacement](../threads/t/t-s-2068-power-supply-replacement-773.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/773) | 2022-02-22 | David Anderson |
| ⭐ [My Alternate T/S 2068 Computer - Recapping?](../threads/t/my-alternate-t-s-2068-computer-recapping-7677.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/7677) | 2026-01-15 | Carl Miles |
| ⭐ [TS2068 Sound Issue](../threads/t/ts2068-sound-issue-5733.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5733) | 2024-01-25 | Carl Miles |
| ⭐ [Toasted TS2068](../threads/t/toasted-ts2068-4275.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4275) | 2023-09-14 | Floppy Days Podcast - Ra |
| ⭐ [Picked these up recently from Argentina...](../threads/t/picked-these-up-recently-from-argentina-6736.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6736) | 2024-07-09 | Carl Miles |
| ⭐ [A glorious day!](../threads/t/a-glorious-day-66.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/66) | 2022-03-31 | Adam Trionfo |
| ⭐ [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| ⭐ [Tilez [from Ryan's old tapes]](../threads/t/tilez-from-ryan-s-old-tapes-2627.md) [↳ #3007](https://ts2068.groups.io/g/main/message/3007) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2627) | 2023-03-20 | Ryan Gray |
| ⭐ [JLO Disk Interface](../threads/t/jlo-disk-interface-384.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/384) | 2022-01-28 | Willie Jones |
| ⭐ [TS1000/1500/ZX81 power supply](../threads/t/ts1000-1500-zx81-power-supply-8385.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/8385) | 2025-09-16 | Carl Miles |
| ⭐ [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7969) | 2026-06-03 | David Laffineuse |
| ⭐ [Terminator 1000 - batery powered Timex 1000](../threads/t/terminator-1000-batery-powered-timex-1000-6703.md) [↳ #6713](https://ts2068.groups.io/g/main/message/6713) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6703) | 2024-07-01 | Greg Skuza |
| ⭐ [Composite TVs and Monitors](../threads/t/composite-tvs-and-monitors-5508.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5508) | 2024-01-17 | andy |
| ⭐ [Help with T/S 2068 Repair](../threads/t/help-with-t-s-2068-repair-6608.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6608) | 2024-05-30 | patrick.jl.leclerc |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| ⭐ [T/S Video Board/Monitor Questions](../threads/t/t-s-video-board-monitor-questions-8706.md) | [11 💬](https://ts2068.groups.io/g/main/message/8706) | 2025-10-31 | Adam Trionfo |
| ⭐ [Timex/Sinclair 1000 RF out to TV](../threads/t/timex-sinclair-1000-rf-out-to-tv-2470.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/2470) | 2022-12-22 | Ryan Gray |
| ⭐ [TS2068 ROMS](../threads/t/ts2068-roms-9381.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9381) | 2026-05-20 | Joe VandeZande |
| ⭐ [Why does the TS2040 use 24v?](../threads/t/why-does-the-ts2040-use-24v-8558.md) [↳ #8559](https://ts2068.groups.io/g/main/message/8559) | [9 💬](https://ts2068.groups.io/g/main/message/8558) | 2025-09-30 | Josef Jelinek |
| ⭐ [Power Circuitry Replacement](../threads/t/power-circuitry-replacement-5314.md) | [9 💬](https://ts2068.groups.io/g/main/message/5314) | 2023-12-26 | David Anderson |
| ⭐ [TS2068: R69 value in composite video output circuit?](../threads/t/ts2068-r69-value-in-composite-video-output-circuit-4013.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/4013) | 2023-08-24 | Brett Hallen |
| ⭐ [TS1500 and 16k RAM pack](../threads/t/ts1500-and-16k-ram-pack-3517.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3517) | 2023-05-16 | Ryan Gray |
| ⭐ [TS2040 Thermal Printer Schematic](../threads/t/ts2040-thermal-printer-schematic-4004.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4004) | 2023-07-12 | Michael A. Druckenmiller |
| ⭐ [Battery powering a TS2068?](../threads/t/battery-powering-a-ts2068-3467.md) | [7 💬](https://ts2068.groups.io/g/main/message/3467) | 2023-05-12 | Michael A. Druckenmiller |
| ⭐ [TS-1500 Schematic](../threads/t/ts-1500-schematic-966.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/966) | 2022-03-10 | Carl Miles |
| ⭐ [TS2068 Internal Power Supply Replacement / Repair](../threads/t/ts2068-internal-power-supply-replacement-repair-295.md) | [6 💬](https://ts2068.groups.io/g/main/message/295) | 2021-09-02 | Carl Miles |
| ⭐ [Connect TS2068 to monitor](../threads/t/connect-ts2068-to-monitor-8365.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8365) | 2025-08-01 | Daniel Santos |
| ⭐ [Diagnostic Cartridge for T/S 2068](../threads/t/diagnostic-cartridge-for-t-s-2068-2088.md) | [4 💬](https://ts2068.groups.io/g/main/message/2088) | 2022-10-14 | Adam Trionfo |
| ⭐ [Starting the upgrade to Adam's TS2068 - Power Supply and AY Stereo Sound](../threads/t/starting-the-upgrade-to-adam-s-ts2068-power-supply-and-ay-st-8691.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8691) | 2025-10-27 | Carl Miles |
| ⭐ [My TS1000 3D Printed Case](../threads/t/my-ts1000-3d-printed-case-1856.md) | [4 💬](https://ts2068.groups.io/g/main/message/1856) | 2022-09-10 | Kevin Dorff |
| ⭐ [TS2068 with defective ROM ?](../threads/t/ts2068-with-defective-rom-428.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/428) | 2022-04-12 | François Lanciault |
| ⭐ [RAS/CAS timing from SCLD to lower RAM](../threads/t/ras-cas-timing-from-scld-to-lower-ram-4290.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4290) | 2023-09-15 | David Anderson |
| ⭐ [Horizontal bars display on power up,](../threads/t/horizontal-bars-display-on-power-up-568.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/568) | 2021-12-20 | kirk |
| ⭐ [A happy day!](../threads/t/a-happy-day-58.md) | [4 💬](https://ts2068.groups.io/g/main/message/58) | 2021-05-21 | exile_in_paradise |
| ⭐ [Defective 2068](../threads/t/defective-2068-9431.md) | [3 💬](https://ts2068.groups.io/g/main/message/9431) | 2026-05-27 | David Laffineuse |
| ⭐ [TS1500 cost reduction version Diagram](../threads/t/ts1500-cost-reduction-version-diagram-9393.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9393) | 2026-05-19 | Joao Diogo Ramos |
| ⭐ [Dead Spider mod](../threads/t/dead-spider-mod-9277.md) | [3 💬](https://ts2068.groups.io/g/main/message/9277) | 2026-04-17 | Gus Lahoski |
| ⭐ [TS 2068 Schematic](../threads/t/ts-2068-schematic-6624.md) | [3 💬](https://ts2068.groups.io/g/main/message/6624) | 2024-05-30 | David Anderson |
| ⭐ [Quick question on a ZX-80](../threads/t/quick-question-on-a-zx-80-8346.md) | [3 💬](https://ts2068.groups.io/g/main/message/8346) | 2025-07-24 | Tim H |
| ⭐ [No video output on my 2068.](../threads/t/no-video-output-on-my-2068-7557.md) | [3 💬](https://ts2068.groups.io/g/main/message/7557) | 2025-01-20 | Christian Mann |
| ⭐ [TS1500 composite video output](../threads/t/ts1500-composite-video-output-3012.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3012) | 2023-03-20 | Claudius |
| ⭐ [Blown up TS2068](../threads/t/blown-up-ts2068-6485.md) | [2 💬](https://ts2068.groups.io/g/main/message/6485) | 2024-04-14 | RichJ |
| ⭐ [Spider Mod for ZX Spectrum 48 Series 2 PCB](../threads/t/spider-mod-for-zx-spectrum-48-series-2-pcb-6283.md) | [2 💬](https://ts2068.groups.io/g/main/message/6283) | 2024-03-09 | John Lech |
| ⭐ [2068 power](../threads/t/2068-power-8551.md) | [2 💬](https://ts2068.groups.io/g/main/message/8551) | 2025-09-29 | RichJ |
| ⭐ [TS Pico and diagnostics ROM/DCK](../threads/t/ts-pico-and-diagnostics-rom-dck-5321.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5321) | 2023-12-26 | Ricardo Calcagno |
| ⭐ [Mahjongg ZX81+38 clone "NO DELETE" fix!](../threads/t/mahjongg-zx81-38-clone-no-delete-fix-7135.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7135) | 2024-10-04 | RichJ |
| ⭐ No plus 5 volts | [1 💬](https://ts2068.groups.io/g/main/message/9435) | 2026-05-27 | RichJ |
| ⭐ Production improved | [1 💬](https://ts2068.groups.io/g/main/message/9236) | 2026-04-11 | Gus Lahoski |
| ⭐ PCB repair soldering/unsoldering techniques | [1 💬](https://ts2068.groups.io/g/main/message/5998) | 2024-02-10 | RichJ |
| ⭐ TS2068 repair vs. symptoms | [1 💬](https://ts2068.groups.io/g/main/message/5364) | 2023-12-29 | RichJ |
| ⭐ 15 volt PS for TS2068 | [1 💬](https://ts2068.groups.io/g/main/message/1389) | 2022-05-04 | David Anderson |
| ⭐ Horizontal bars display on power up | [1 💬](https://ts2068.groups.io/g/main/message/579) | 2021-12-20 | Ricardo Calcagno |
| ⭐ update regarding ZX81+38 problems | [1 💬](https://ts2068.groups.io/g/main/message/7175) | 2024-10-09 | RichJ |
| ⭐ Sucessful replacement of AY-3-8912 with AY-3-8912A | [1 💬](https://ts2068.groups.io/g/main/message/3325) | 2023-04-26 | Ricardo Calcagno |
| [A sad day...](../threads/t/a-sad-day-23.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/23) | 2021-11-03 | Adam Trionfo |
| [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) | [18 💬](https://ts2068.groups.io/g/main/message/7642) | 2025-02-02 | Adam Trionfo |
| [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1956) | 2022-09-12 | Kevin Dorff |
| [Timex 1500 LOAD"" issue](../threads/t/timex-1500-load-issue-4167.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/4167) | 2023-08-18 | chapas |
| [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5478) | 2024-01-05 | David Anderson |
| [Cambridge Z88](../threads/t/cambridge-z88-7166.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/7166) | 2024-10-12 | Greg Skuza |
| [Well I finally added the Z88 to my collection...](../threads/t/well-i-finally-added-the-z88-to-my-collection-7053.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7053) | 2024-09-26 | Carl Miles |
| [E-Z Keyboard Interface](../threads/t/e-z-keyboard-interface-5556.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5556) | 2024-01-14 | Richard Burt |
| [TS Online User Group Meeting Monday June 2](../threads/t/ts-online-user-group-meeting-monday-june-2-8153.md) [↳ #8312](https://ts2068.groups.io/g/main/message/8312) | [12 💬](https://ts2068.groups.io/g/main/message/8153) | 2025-07-18 | David Anderson |
| [Easy question of the day and strange thoughts](../threads/t/easy-question-of-the-day-and-strange-thoughts-8468.md) [↳ #8480](https://ts2068.groups.io/g/main/message/8480) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/8468) | 2025-09-19 | Mark Scheck |
| [Repairs](../threads/t/repairs-643.md) | [11 💬](https://ts2068.groups.io/g/main/message/643) | 2022-01-12 | Richard Burt |
| [ZX81 and TS1000 on Adrian’s Digital Basement](../threads/t/zx81-and-ts1000-on-adrian-s-digital-basement-7913.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7913) | 2025-04-07 | Timothy Swenson |
| [Arrived: Timex Sinclair 2068 - with an issue](../threads/t/arrived-timex-sinclair-2068-with-an-issue-7114.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7114) | 2024-10-05 | Thomas Hynes |
| [2068 Upgrades](../threads/t/2068-upgrades-4449.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/4449) | 2023-10-17 | Willie Jones |
| [This is just turning into a comedy of errors](../threads/t/this-is-just-turning-into-a-comedy-of-errors-7153.md) | [8 💬](https://ts2068.groups.io/g/main/message/7153) | 2024-10-07 | Thomas Hynes |
| [Still lookng for a power source 2068](../threads/t/still-lookng-for-a-power-source-2068-7142.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7142) | 2024-10-06 | Thomas Hynes |
| [Compatible low profille keyboard for TS1000 keycaps?](../threads/t/compatible-low-profille-keyboard-for-ts1000-keycaps-9308.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9308) | 2026-04-25 | Michael Hart |
| [ZX81 clone](../threads/t/zx81-clone-6618.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6618) | 2024-06-01 | David Anderson |
| [TS-1500 unknown port](../threads/t/ts-1500-unknown-port-4861.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4861) | 2023-11-18 | François Lanciault |
| [A problem with the DK'TRONICS keyboard.](../threads/t/a-problem-with-the-dk-tronics-keyboard-8072.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8072) | 2025-05-19 | Christian Mann |
| [Timex 1000 Weird Motherboard Wire](../threads/t/timex-1000-weird-motherboard-wire-2515.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/2515) | 2022-12-20 | Adam Trionfo |
| [Any ZX Spectrum boards?](../threads/t/any-zx-spectrum-boards-8060.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8060) | 2025-05-18 | Christian Mann |
| [Bad TS2068](../threads/t/bad-ts2068-7980.md) | [6 💬](https://ts2068.groups.io/g/main/message/7980) | 2025-04-28 | Paul Holmgren |
| [My 2068 and MC-10](../threads/t/my-2068-and-mc-10-7977.md) | [6 💬](https://ts2068.groups.io/g/main/message/7977) | 2025-04-28 | Christian Mann |
| [TS1500](../threads/t/ts1500-165.md) [↳ #178](https://ts2068.groups.io/g/main/message/178) | [6 💬](https://ts2068.groups.io/g/main/message/165) | 2021-07-01 | toyer1 |
| [ZX81 clone saga continues](../threads/t/zx81-clone-saga-continues-6778.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/6778) | 2024-07-18 | RichJ |
| [Timex 2040 printer - schematic wanted](../threads/t/timex-2040-printer-schematic-wanted-1884.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1884) | 2022-08-23 | Claudius |
| [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) | [5 💬](https://ts2068.groups.io/g/main/message/4345) | 2023-09-23 | Floppy Days Podcast - Ra |
| [New labels for my DK'Tronics keyboard.](../threads/t/new-labels-for-my-dk-tronics-keyboard-7807.md) | [5 💬](https://ts2068.groups.io/g/main/message/7807) | 2025-03-02 | Christian Mann |
| [TS2068 board - faulty unit needed](../threads/t/ts2068-board-faulty-unit-needed-3924.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3924) | 2023-07-30 | Claudius |
| [TS1000 Display Question](../threads/t/ts1000-display-question-6911.md) | [4 💬](https://ts2068.groups.io/g/main/message/6911) | 2024-08-23 | Carlos M. Nunez, M.D. |
| [2068 IC kits from China?](../threads/t/2068-ic-kits-from-china-6895.md) | [4 💬](https://ts2068.groups.io/g/main/message/6895) | 2024-08-06 | Patrick Leclerc |
| [Mystery Board](../threads/t/mystery-board-9095.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/9095) | 2026-03-17 | Joe VandeZande |
| [TS-Pico DIY Build Notes](../threads/t/ts-pico-diy-build-notes-5305.md) | [4 💬](https://ts2068.groups.io/g/main/message/5305) | 2023-12-22 | Ricardo Calcagno |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [Timex Sinclair 2020 replacement belts](../threads/t/timex-sinclair-2020-replacement-belts-6813.md) | [3 💬](https://ts2068.groups.io/g/main/message/6813) | 2024-07-21 | Patrick Leclerc |
| [Keyboard connectors for ZX81/TS1000](../threads/t/keyboard-connectors-for-zx81-ts1000-8626.md) | [3 💬](https://ts2068.groups.io/g/main/message/8626) | 2025-10-21 | T2 |
| [Diagnostic rom for the ts1000/zx81](../threads/t/diagnostic-rom-for-the-ts1000-zx81-8116.md) | [3 💬](https://ts2068.groups.io/g/main/message/8116) | 2025-05-27 | John Mobley |
| [TS 1500 faceplate](../threads/t/ts-1500-faceplate-1066.md) | [3 💬](https://ts2068.groups.io/g/main/message/1066) | 2022-03-21 | David Anderson |
| [TS1000 Keyboard](../threads/t/ts1000-keyboard-936.md) | [3 💬](https://ts2068.groups.io/g/main/message/936) | 2022-03-12 | Jimmy Ipock |
| [TS2068 power supply](../threads/t/ts2068-power-supply-4255.md) | [3 💬](https://ts2068.groups.io/g/main/message/4255) | 2023-09-10 | Floppy Days Podcast - Ra |
| [2068 Key Board](../threads/t/2068-key-board-3916.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3916) | 2023-06-28 | Willie Jones |
| [Wow](../threads/t/wow-9460.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9460) | 2026-06-02 | RichJ |
| [Broken T/S 2068 repair tips request; extra PCB on mobo](../threads/t/broken-t-s-2068-repair-tips-request-extra-pcb-on-mobo-2875.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2875) | 2023-02-23 | qwertyfan2000 |
| [Spectrum board testing](../threads/t/spectrum-board-testing-9159.md) | [2 💬](https://ts2068.groups.io/g/main/message/9159) | 2026-04-02 | Gus Lahoski |
| [EZ-Key keyboard](../threads/t/ez-key-keyboard-1550.md) | [2 💬](https://ts2068.groups.io/g/main/message/1550) | 2022-06-08 | David Anderson |
| [TS2068 board repair](../threads/t/ts2068-board-repair-4966.md) | [2 💬](https://ts2068.groups.io/g/main/message/4966) | 2023-11-22 | Ian Baronofsky |
| [2068 SCLD](../threads/t/2068-scld-4873.md) | [2 💬](https://ts2068.groups.io/g/main/message/4873) | 2023-11-18 | Floppy Days Podcast - Ra |
| [2068 Power supply mod - Dave's U-Tube video](../threads/t/2068-power-supply-mod-dave-s-u-tube-video-3842.md) | [2 💬](https://ts2068.groups.io/g/main/message/3842) | 2023-06-20 | Willie Jones |
| [Restoration of a TC-2048](../threads/t/restoration-of-a-tc-2048-240.md) | [2 💬](https://ts2068.groups.io/g/main/message/240) | 2021-07-13 | David Anderson |
| A Monumental Breakthrough | [1 💬](https://ts2068.groups.io/g/main/message/9193) | 2026-04-03 | Gus Lahoski |
| My trip to Dundee, Scotland | [1 💬](https://ts2068.groups.io/g/main/message/9147) | 2026-03-30 | Gus Lahoski |
| Power issue | [1 💬](https://ts2068.groups.io/g/main/message/8550) | 2025-09-28 | David Laffineuse |
| TS 1500 keyboard mats | [1 💬](https://ts2068.groups.io/g/main/message/655) | 2022-01-13 | David Anderson |
| [old hardware](../threads/t/old-hardware-5654.md) [↳ #6466](https://ts2068.groups.io/g/main/message/6466) | [9 💬](https://ts2068.groups.io/g/main/message/5654) | 2024-04-11 | Paul Holmgren |
| [dug out 'Treasures??' for the hardware types??](../threads/t/dug-out-treasures-for-the-hardware-types-7823.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7823) | 2025-05-20 | Paul Holmgren |
| [1st Post Finally!](../threads/t/1st-post-finally-7274.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7274) | 2024-11-06 | peyton.bratton |
| [TS1000 On The Way](../threads/t/ts1000-on-the-way-4458.md) | [3 💬](https://ts2068.groups.io/g/main/message/4458) | 2023-10-20 | JEFFREY L BURRELL |
| [Bad 2068?!](../threads/t/bad-2068-9454.md) | [2 💬](https://ts2068.groups.io/g/main/message/9454) | 2026-06-02 | RichJ |
| [I know a couple of folks were looking for TS2068 cases a little while ago..](../threads/t/i-know-a-couple-of-folks-were-looking-for-ts2068-cases-a-lit-910.md) | [2 💬](https://ts2068.groups.io/g/main/message/910) | 2022-03-02 | Scott Hardin |
| [Christian's flaky 2068](../threads/t/christian-s-flaky-2068-7491.md) | [2 💬](https://ts2068.groups.io/g/main/message/7491) | 2025-01-01 | David Anderson |
| [Okay 3rd time is a Power Supply](../threads/t/okay-3rd-time-is-a-power-supply-7154.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7154) | 2024-10-06 | Thomas Hynes |
| Great | [1 💬](https://ts2068.groups.io/g/main/message/9436) | 2026-05-27 | RichJ |
| [1000 board for the Motherboard list.](../threads/t/1000-board-for-the-motherboard-list-8071.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/8071) | 2025-05-18 | Christian Mann |