# Repair & restoration

*Repair and restoration — power supplies, capacitors, keyboard membranes, dead machines, diagnostics, recapping.*

**114 threads · 845 messages · 2021-05-21 → 2026-06-03**

Repair and restoration is one of the most active threads on the list, and the community has built up a reliable playbook. The recurring resident expert is **Carl Miles**, who has resurrected numerous dead machines (often Ryan's and Ian's units, or Bill Miller collection finds) and writes up his diagnostics in detail; **David Anderson**, **Jeffrey Burrell**, and **Eduardo Fuentes** are the other go-to troubleshooters. The classic dead-machine symptom set is well understood: a hung black-and-white/garbage screen on a TS2068 usually points to a dead Z80 (the SCLD will still generate a video signal with no CPU activity, so garbage on screen but no boot strongly implicates the Z80), while hot-to-the-touch RAM chips mean dead RAM. The standard procedure is to socket and swap suspect chips one at a time, check the +5V / +12V / -5V rails with a meter, and feel for overheating ICs. A cautionary tale runs through several threads: plugging a divMMC (e.g. divMMC Future) **directly into the 2068 without a 'twister' board** can fry the RAM and Z80 — confirmed by more than one member who learned it the hard way.

Power supplies are the single most common topic. The 2068 needs **15V 1A with a tip-NEGATIVE 5.5/2.1mm barrel** — the tricky part, since modern supplies are almost universally tip-positive, so you snip and rewire the connector. Jameco part #191652 (15VDC 1A) is a frequently cited replacement, and Carl Miles makes/sells modern switching-adapter supplies (with correct polarity, tip, and an inline switch) for the TS1000/1500/ZX81/Spectrum. Note the TS2040 thermal printer is different: it wants 24V AC, and a weak/low-line supply makes prints come out faint — a variac to boost line voltage fixes light printing.

On **recapping**, the consensus pushes back on reflexive cap replacement: because the TS2068 dates to the early '80s (Samyoung caps), it predates the late-'90s/2000s 'capacitor plague,' so blanket recapping isn't necessary — better to test with an LCR/ESR meter and replace only out-of-spec caps. That said, internal power-supply 'surgery' is the recommended path to **better video**: replace the underpowered 78L12 with a 78M12 (or 7812), and swap the 5V section for a modern TRACO/RECOM/7805-type regulator, which markedly cleans up composite and RF output. **Keyboard membranes** are a solved problem for the small machines: new ZX81-style membranes (which fit the TS1000) come from RWAP Software, ZX Renew, and formerly Tynemouth Software; the TS1000 version is a blank membrane with a lettering sticker on top, considered slightly less nice than the combined ZX81 part.

Still-open or harder problems: sourcing the **TS2068 SCLD** (custom chip) — the group chased a lead about CATS user-group's old stock of ~100 chips (contact Tom Bent), but there's no easy modern supply. There is **no dedicated TS2068 diagnostic cartridge** (members suggested using a TS-Pico autoboot diag, or Brendan Alford's testrom.bin burned to a 27128 EPROM in a Command Cartridge). The original TS2068 PCB is widely criticized as cheap/bodge-wire-laden, and while some wish for a redesigned board matching the schematic (and note the Portuguese TC2068 fixed many issues), no community PCB redesign has materialized — the TC boards are effectively unobtainium. For battery/connector corrosion (e.g. Cambridge Z88), the advice is dilute vinegar to neutralize alkaline leakage, flush with distilled water, then 70% isopropyl, with a pencil-eraser-plus-mineral-oil trick for contacts.

## Key threads

- [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) ([#5242 on groups.io](https://ts2068.groups.io/g/main/message/5242)) — Carl Miles's detailed, narrated repair logs are the closest thing to a TS2068 troubleshooting tutorial on the list.
- [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) ([#7969 on groups.io](https://ts2068.groups.io/g/main/message/7969)) — Canonical divMMC-without-twister damage case: dead Z80, hot RAM, blown trace, and the step-by-step diagnostic that recovered it.
- [T/S 2068 Power Supply Replacement](../threads/t/t-s-2068-power-supply-replacement-773.md) ([#773 on groups.io](https://ts2068.groups.io/g/main/message/773)) — Definitive answer on PSU specs (15V 1A, tip-negative 5.5/2.1mm) and the Jameco #191652 replacement.
- [My Alternate T/S 2068 Computer - Recapping?](../threads/t/my-alternate-t-s-2068-computer-recapping-7677.md) ([#7677 on groups.io](https://ts2068.groups.io/g/main/message/7677)) — Clear consensus on when (not) to recap: early-'80s caps predate the capacitor plague; test with ESR meter rather than blanket-replace.
- [A glorious day! (resurrected TS2068)](../threads/t/a-glorious-day-66.md) ([#66 on groups.io](https://ts2068.groups.io/g/main/message/66)) — David Anderson's video-improvement 'surgery' recipe: 78L12->78M12 and modern 7805/TRACO/RECOM regulators.
- [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) ([#1956 on groups.io](https://ts2068.groups.io/g/main/message/1956)) — The membrane-replacement answer: RWAP, ZX Renew, Tynemouth; ZX81 parts fit the TS1000.
- [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) ([#5478 on groups.io](https://ts2068.groups.io/g/main/message/5478)) — Best lead on the hardest sourcing problem — the custom SCLD chip — via the old CATS group stock and Tom Bent.
- [Toasted TS2068](../threads/t/toasted-ts2068-4275.md) ([#4275 on groups.io](https://ts2068.groups.io/g/main/message/4275)) — Concise diagnostic walkthrough for an overheating machine: check PSU output, then feel for the hot chip.

## All threads (114)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [Regarding Improving Stock Video](../threads/t/regarding-improving-stock-video-1953.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/1953) | 2023-01-15 | Frederic Freakazoid |
| ⭐ [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/5242) | 2024-01-07 | Carl Miles |
| ⭐ [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6932) | 2024-08-25 | josef.jelinek@gmail.com |
| ⭐ [Slightly off topic… TS1000 Help](../threads/t/slightly-off-topic-ts1000-help-6651.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/6651) | 2024-06-23 | Patrick Leclerc |
| ⭐ [T/S 2068 Power Supply Replacement](../threads/t/t-s-2068-power-supply-replacement-773.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/773) | 2022-02-22 | David Anderson |
| ⭐ [TS2068 Sound Issue](../threads/t/ts2068-sound-issue-5733.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5733) | 2024-01-25 | Carl Miles |
| ⭐ [A sad day...](../threads/t/a-sad-day-23.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/23) | 2021-11-03 | Adam Trionfo |
| ⭐ [Toasted TS2068](../threads/t/toasted-ts2068-4275.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4275) | 2023-09-14 | Floppy Days Podcast - Ra |
| ⭐ [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) | [18 💬](https://ts2068.groups.io/g/main/message/7642) | 2025-02-02 | Adam Trionfo |
| ⭐ [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1956) | 2022-09-12 | Kevin Dorff |
| ⭐ [Starting from Zero...](../threads/t/starting-from-zero-1217.md) | [16 💬](https://ts2068.groups.io/g/main/message/1217) | 2022-04-22 | Adam Trionfo |
| ⭐ [A glorious day!](../threads/t/a-glorious-day-66.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/66) | 2022-03-31 | Adam Trionfo |
| ⭐ [Timex 1500 LOAD"" issue](../threads/t/timex-1500-load-issue-4167.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/4167) | 2023-08-18 | chapas |
| ⭐ [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5478) | 2024-01-05 | David Anderson |
| ⭐ [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| ⭐ [TS1000/1500/ZX81 power supply](../threads/t/ts1000-1500-zx81-power-supply-8385.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/8385) | 2025-09-16 | Carl Miles |
| ⭐ [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7969) | 2026-06-03 | David Laffineuse |
| ⭐ [Help with T/S 2068 Repair](../threads/t/help-with-t-s-2068-repair-6608.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6608) | 2024-05-30 | patrick.jl.leclerc@gmail |
| ⭐ [T/S Video Board/Monitor Questions](../threads/t/t-s-video-board-monitor-questions-8706.md) | [11 💬](https://ts2068.groups.io/g/main/message/8706) | 2025-10-31 | Adam Trionfo |
| ⭐ [TS2068 ROMS](../threads/t/ts2068-roms-9381.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9381) | 2026-05-20 | Joe VandeZande |
| ⭐ [Power Circuitry Replacement](../threads/t/power-circuitry-replacement-5314.md) | [9 💬](https://ts2068.groups.io/g/main/message/5314) | 2023-12-26 | David Anderson |
| ⭐ [TS2068: R69 value in composite video output circuit?](../threads/t/ts2068-r69-value-in-composite-video-output-circuit-4013.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/4013) | 2023-08-24 | Brett Hallen |
| ⭐ [TS2040 Thermal Printer Schematic](../threads/t/ts2040-thermal-printer-schematic-4004.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4004) | 2023-07-12 | Michael A. Druckenmiller |
| ⭐ [Battery powering a TS2068?](../threads/t/battery-powering-a-ts2068-3467.md) | [7 💬](https://ts2068.groups.io/g/main/message/3467) | 2023-05-12 | Michael A. Druckenmiller |
| ⭐ [Bad TS2068](../threads/t/bad-ts2068-7980.md) | [6 💬](https://ts2068.groups.io/g/main/message/7980) | 2025-04-28 | Paul Holmgren |
| ⭐ [TS2068 Internal Power Supply Replacement / Repair](../threads/t/ts2068-internal-power-supply-replacement-repair-295.md) | [6 💬](https://ts2068.groups.io/g/main/message/295) | 2021-09-02 | Carl Miles |
| ⭐ [Connect TS2068 to monitor](../threads/t/connect-ts2068-to-monitor-8365.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8365) | 2025-08-01 | Daniel Santos |
| ⭐ [Diagnostic Cartridge for T/S 2068](../threads/t/diagnostic-cartridge-for-t-s-2068-2088.md) | [4 💬](https://ts2068.groups.io/g/main/message/2088) | 2022-10-14 | Adam Trionfo |
| ⭐ [Starting the upgrade to Adam's TS2068 - Power Supply and AY Stereo Sound](../threads/t/starting-the-upgrade-to-adam-s-ts2068-power-supply-and-ay-st-8691.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8691) | 2025-10-27 | Carl Miles |
| ⭐ [My TS1000 3D Printed Case](../threads/t/my-ts1000-3d-printed-case-1856.md) | [4 💬](https://ts2068.groups.io/g/main/message/1856) | 2022-09-10 | Kevin Dorff |
| ⭐ [TS2068 with defective ROM ?](../threads/t/ts2068-with-defective-rom-428.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/428) | 2022-04-12 | François Lanciault |
| ⭐ [RAS/CAS timing from SCLD to lower RAM](../threads/t/ras-cas-timing-from-scld-to-lower-ram-4290.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4290) | 2023-09-15 | David Anderson |
| ⭐ [Horizontal bars display on power up,](../threads/t/horizontal-bars-display-on-power-up-568.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/568) | 2021-12-20 | kirk@mad-sci.com |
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
| [My Alternate T/S 2068 Computer - Recapping?](../threads/t/my-alternate-t-s-2068-computer-recapping-7677.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/7677) | 2026-01-15 | Carl Miles |
| [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| [Cambridge Z88](../threads/t/cambridge-z88-7166.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/7166) | 2024-10-12 | Greg Skuza |
| [E-Z Keyboard Interface](../threads/t/e-z-keyboard-interface-5556.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5556) | 2024-01-14 | Richard Burt |
| [Repairs](../threads/t/repairs-643.md) | [11 💬](https://ts2068.groups.io/g/main/message/643) | 2022-01-12 | Richard Burt |
| [Anyone seen my Timex Sinclair 2065 Microdrive?](../threads/t/anyone-seen-my-timex-sinclair-2065-microdrive-5779.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/5779) | 2024-01-28 | Carl Miles |
| [ZX81 and TS1000 on Adrian’s Digital Basement](../threads/t/zx81-and-ts1000-on-adrian-s-digital-basement-7913.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7913) | 2025-04-07 | Timothy Swenson |
| [Arrived: Timex Sinclair 2068 - with an issue](../threads/t/arrived-timex-sinclair-2068-with-an-issue-7114.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7114) | 2024-10-05 | Thomas Hynes |
| [2068 Upgrades](../threads/t/2068-upgrades-4449.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/4449) | 2023-10-17 | Willie Jones |
| [This is just turning into a comedy of errors](../threads/t/this-is-just-turning-into-a-comedy-of-errors-7153.md) | [8 💬](https://ts2068.groups.io/g/main/message/7153) | 2024-10-07 | Thomas Hynes |
| [Still lookng for a power source 2068](../threads/t/still-lookng-for-a-power-source-2068-7142.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7142) | 2024-10-06 | Thomas Hynes |
| [Compatible low profille keyboard for TS1000 keycaps?](../threads/t/compatible-low-profille-keyboard-for-ts1000-keycaps-9308.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9308) | 2026-04-25 | Michael Hart |
| [ZX81 clone](../threads/t/zx81-clone-6618.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6618) | 2024-06-01 | David Anderson |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [Adrian has his first look at the TS2068](../threads/t/adrian-has-his-first-look-at-the-ts2068-2159.md) | [7 💬](https://ts2068.groups.io/g/main/message/2159) | 2022-10-21 | Joao Encarnado |
| [TS-1500 unknown port](../threads/t/ts-1500-unknown-port-4861.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4861) | 2023-11-18 | François Lanciault |
| [A problem with the DK'TRONICS keyboard.](../threads/t/a-problem-with-the-dk-tronics-keyboard-8072.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8072) | 2025-05-19 | Christian Mann |
| [Timex 1000 Weird Motherboard Wire](../threads/t/timex-1000-weird-motherboard-wire-2515.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/2515) | 2022-12-20 | Adam Trionfo |
| [Any ZX Spectrum boards?](../threads/t/any-zx-spectrum-boards-8060.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8060) | 2025-05-18 | Christian Mann |
| [A mystery from the Bill Miller collection](../threads/t/a-mystery-from-the-bill-miller-collection-4654.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4654) | 2023-11-01 | David Anderson |
| [My 2068 and MC-10](../threads/t/my-2068-and-mc-10-7977.md) | [6 💬](https://ts2068.groups.io/g/main/message/7977) | 2025-04-28 | Christian Mann |
| [TS-1500 Schematic](../threads/t/ts-1500-schematic-966.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/966) | 2022-03-10 | Carl Miles |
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
| [dug out 'Treasures??' for the hardware types??](../threads/t/dug-out-treasures-for-the-hardware-types-7823.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7823) | 2025-05-20 | Paul Holmgren |
| [1st Post Finally!](../threads/t/1st-post-finally-7274.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7274) | 2024-11-06 | peyton.bratton@gmail.com |
| [TS1000 On The Way](../threads/t/ts1000-on-the-way-4458.md) | [3 💬](https://ts2068.groups.io/g/main/message/4458) | 2023-10-20 | JEFFREY L BURRELL |
| [Bad 2068?!](../threads/t/bad-2068-9454.md) | [2 💬](https://ts2068.groups.io/g/main/message/9454) | 2026-06-02 | RichJ |
| [I know a couple of folks were looking for TS2068 cases a little while ago..](../threads/t/i-know-a-couple-of-folks-were-looking-for-ts2068-cases-a-lit-910.md) | [2 💬](https://ts2068.groups.io/g/main/message/910) | 2022-03-02 | Scott Hardin |
| [Christian's flaky 2068](../threads/t/christian-s-flaky-2068-7491.md) | [2 💬](https://ts2068.groups.io/g/main/message/7491) | 2025-01-01 | David Anderson |
| [Okay 3rd time is a Power Supply](../threads/t/okay-3rd-time-is-a-power-supply-7154.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7154) | 2024-10-06 | Thomas Hynes |
| Great | [1 💬](https://ts2068.groups.io/g/main/message/9436) | 2026-05-27 | RichJ |
| [1000 board for the Motherboard list.](../threads/t/1000-board-for-the-motherboard-list-8071.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/8071) | 2025-05-18 | Christian Mann |