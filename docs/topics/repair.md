# Repair & restoration

*Repair and restoration — power supplies, capacitors, keyboard membranes, dead machines, diagnostics, recapping.*

**184 threads · 1386 messages · 2002-11-12 → 2026-06-06**

Repair and restoration is one of the most active threads on the list across both eras, but the cast and tooling changed dramatically between Yahoo and groups.io. In the **Yahoo era (2001–2019)** the resident diagnostician was **Eduardo Fuentes** in Argentina, and the entire fault tree the group still uses for a dead 2068 was first laid out by him: suspect a faulty UA78L12 regulator near the video modulator or a bad LM1889 in the modulator box for missing video; piggy-back a known-good 4416 onto U12/U13 (8000–BFFF) or U17/U18 (C000–FFFF) to isolate bad upper RAM; turn the machine on and feel each lower-RAM chip with a fingertip — the hot one is the culprit. The 2013 'TS 2068 Video Problem' thread already had members measuring **19.34V on the supposedly +15V** expansion-bus pin with a Fluke and asking on-list whether that was normal. The other defining Yahoo-era contribution came from **vbtinfo (Vsevolod)** in 2008–2009: scoping the +5V rail he found small switching pulses leaking from the internal SMPS into U3 (the SCLD), proved it was a design flaw rather than a fault, and published the mod that **adds a Radio Shack 7805 to power the SCLD directly** off the pad near pin 43 (lifting the original jumper to C67). That mod is the direct ancestor of every modern 'clean up the 2068 video' recipe.

In the **groups.io era (2020→)** the bench work moved to **Carl Miles** in New Mexico, who functions as the group's de-facto repair shop — diagnosing and reviving dead machines mailed in by Ryan Gray, Ian, Randy Kindig, the Bill Miller collection, and others, and posting step-by-step narratives. Eduardo Fuentes still appears (he gives the touch-the-RAM tip again in the 2023 'Toasted TS2068' thread, 15 years after he first wrote it on Yahoo), and Carl's fault-tree for a machine that boots to bars but runs no code — bad lower 16K RAM, dead crystal, CPU, SCLD, ROM/EXROM, or shorted address/data bus — is the same one Eduardo published, just expanded. The canonical modern example is Carl replacing all six memory chips and the Z80 in Ryan's original 1983 2068 (thread 5242), and then rebuilding Ryan's 30-year-old dead donor unit into a working test mule. Recurring diagnostic wisdom that survived from Yahoo: piggy-back-then-replace for RAM, watch for invisibly bent socket pins (Mike Druckenmiller), and use a scope that can lock on a specific scan line for video work (David).

**Power supplies** are the single most-discussed failure mode in both eras. The Yahoo archive carries the reprinted **UPDATE Jan. '89 warning** blaming voltage-regulator failures for roughly 150,000 abandoned TS-2068s, and the groups.io consensus is built on top of it: move to a modern switching brick, replace the original 5V switching regulator with an **R-78E5** drop-in (which also kills the audio hiss Vsevolod first traced to SMPS noise), and use **Jameco #191652 (15VDC 1A)** as the canonical replacement adapter. A live caution thread across both eras: peripherals like the ZX Printer, Interface 1 and Microdrives pull the unregulated 9V line directly, and the internal DC-DC converter derives +12V/-12V/-5V from it, so a higher unloaded modern-adapter voltage matters. The TS2040 thermal printer is its own case — 24V AC at ~1.2A, with print darkness tracking line voltage (RichJ uses a variac to push to 125 VAC for dark prints). The TS1500/TS1000 ULA story closes a long-running gap: when a ZX81-family ULA dies, the modern answer is the **VLA81** from vretrodesign, and snapped/delaminated mylar keyboards get replaced with new membranes from **RWAP Software** and **ZX Renew**.

On **recapping** the group reached an evidence-based position the Yahoo era never had the tools for: Carl's LCR-meter survey of Adam's 40-year-old Samyoung electrolytics found them essentially all good (only C41 and C60 marginal), so the modern rule is **test before you replace**, and the cap spreadsheet was deliberately archived as a reference. The same meter then caught a genuinely failing C20 in Mowgli's TS1500 — proving the rule cuts both ways. Still-open hard problems carried forward: sourcing the custom **TS2068 SCLD** (no modern equivalent exists; a CATS newsletter lead on ~100 spares — via Mark Fisher — is the current best hope), the lack of a dedicated 2068 diagnostic cartridge (a proposed TS-Pico autoboot diag is the workaround Jeff K suggested), and the open question from Josef Jelinek's 'Any TS2068 PCB updates?' thread of whether a faithful 2068 clone (Claudius's WiP board, Don Dindang's Harlequin-2048) should match the TC2048/2068 /INT timing — shifted 15 T-states from Spectrum timing, which is what makes top-border demos crash on real Portuguese hardware. A characteristic groups.io-era detail is how repair has become social: in-person ABQ meetings double as a repair bench (Carl examines Adam's ZX8-CCB composite mod live on May 13, 2023 and finds the NAND gates 'too hot to touch' / dead), and Carl's narrative posts on Ian's and Ryan's machines effectively serve as the documentation the group didn't have when the machines were new.

## Key threads

- [TS 2068 Video Problem](../threads/t/ts-2068-video-problem-1003422.md) ([archive.org](https://archive.org/details/ts2068messages)) — The canonical Yahoo-era fault-tree: Eduardo Fuentes's UA78L12-or-LM1889 video diagnosis plus piggy-back-known-good 4416 to isolate upper RAM (U12/U13 for 8000–BFFF, U17/U18 for C000–FFFF). The whole modern community workflow descends from this.
- [Video Blurry / Video fix for TS2068](https://archive.org/details/ts2068messages) ([archive.org](https://archive.org/details/ts2068messages)) — Vsevolod scopes the +5V rail, proves SMPS noise into the SCLD is a *design flaw* not a fault, and publishes the Radio Shack 7805 mod that powers the SCLD directly off the pad near pin 43. Direct ancestor of every later 'clean up 2068 video' recipe.
- [I Got My Spectrum divMMC Today! / UPDATE Jan. '89 power warning](https://ts2068.groups.io/g/main/message/699) ([#699 on groups.io](https://ts2068.groups.io/g/main/message/699)) — Reprints the UPDATE-magazine warning attributing ~150,000 abandoned TS2068s to voltage-regulator failure, then connects it to the modern reality that Twister boards + divMMCs overrun the original 5V 1A regulator — the foundation for the R-78E5 + modern-brick consensus.
- [T/S 2068 Power Supply Replacement](../threads/t/t-s-2068-power-supply-replacement-773.md) ([#773 on groups.io](https://ts2068.groups.io/g/main/message/773)) — Establishes Jameco #191652 (15VDC 1A) as the canonical replacement adapter, plus the Carl Miles primer on the original switching-vs-linear supply. The reference everyone cites.
- [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) ([#5242 on groups.io](https://ts2068.groups.io/g/main/message/5242)) — Carl's narrative-style repair documentation — replaces all six memory chips and the Z80 in Ryan's original 1983 2068, then turns Ryan's dead donor into a working test mule. Jeff K's TS-Pico-autoboot-diag idea also surfaces here.
- [My Alternate T/S 2068 Computer - Recapping?](../threads/t/my-alternate-t-s-2068-computer-recapping-7677.md) ([#7677 on groups.io](https://ts2068.groups.io/g/main/message/7677)) — Carl's LCR-meter survey of Adam's 40-year-old Samyoung electrolytics finds them essentially all good (only C41/C60 marginal) — establishes the 'test before you replace' rule, and the spreadsheet is later reused on Mowgli's TS1500 (where C20 *does* need replacing).
- [ZX Spectrum 48K Repair - Jan 2024 - Bill Miller Collection](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) ([#5525 on groups.io](https://ts2068.groups.io/g/main/message/5525)) — Cross-platform repair work — diagnostic cart shows no errors, voltages on -5V/+12V drift, Carl tracks down the issue and brings the machine back. Also where the 9V-rail dependency for ZX Printer / IF1 / Microdrives is re-established.
- [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) ([#5478 on groups.io](https://ts2068.groups.io/g/main/message/5478)) — Carl spots a CATS-newsletter note that the group bought ~100 SCLD chips for future repairs (Mark Fisher era); the canonical lead for the single hardest part to source on a 2068.
- [Slightly off topic… TS1000 Help](../threads/t/slightly-off-topic-ts1000-help-6651.md) ([#6651 on groups.io](https://ts2068.groups.io/g/main/message/6651)) — Modern TS1000 onboarding: composite-vs-RF diagnosis, the VLA81 from vretrodesign as the modern ZX81-family ULA replacement, and the Memotech 'ZX81 killer' Mempack warning — the reference path for newcomers to the 1K/16K machines.
- [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) ([#1956 on groups.io](https://ts2068.groups.io/g/main/message/1956)) — Establishes RWAP Software and ZX Renew as the modern membrane sources, plus the tactile-replacement-keyboard option — the canonical answer for delaminated/snapped mylars.
- [Toasted TS2068 (Randy Kindig)](../threads/t/toasted-ts2068-4275.md) ([#4275 on groups.io](https://ts2068.groups.io/g/main/message/4275)) — Real-world novice-walks-machine-through-diagnosis thread — Randy describes the symptoms at VCFMW, Eduardo gives the 15-year-old touch-the-RAM tip, Carl offers free hands-on, Adam asks for it to be compiled into a Hardware Fixes FAQ.
- [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) ([#7642 on groups.io](https://ts2068.groups.io/g/main/message/7642)) — RichJ explains TS2040 thermal-printer darkness tracks line voltage (24VAC ~1.2A nominal, variac to ~125 VAC for dark prints) — the canonical diagnosis for 'why is my 2040 printing faintly?'

## All threads (184)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [ABQ User Group "Meeting" - Sat. Feb. 25, 2023](../threads/t/abq-user-group-meeting-sat-feb-25-2023-2936.md) [↳ #2965](https://ts2068.groups.io/g/main/message/2965) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/2936) | 2023-05-16 | Adam Trionfo |
| ⭐ [Test for a non-working Cartridge?](../threads/t/test-for-a-non-working-cartridge-1002938.md) | [41 💬](https://archive.org/details/ts2068messages) | 2011-08-11 | Jack Boatwright |
| ⭐ [Regarding Improving Stock Video](../threads/t/regarding-improving-stock-video-1953.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/1953) | 2023-01-15 | Frederic Freakazoid |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/5242) | 2024-01-07 | Carl Miles |
| ⭐ [Digest Number 261](../threads/t/digest-number-261-1000654.md) | [28 💬](https://archive.org/details/ts2068messages) | 2005-07-09 | James Diffendaffer |
| ⭐ [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6932) | 2024-08-25 | josef.jelinek |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) [↳ #698](https://ts2068.groups.io/g/main/message/698) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [Slightly off topic… TS1000 Help](../threads/t/slightly-off-topic-ts1000-help-6651.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/6651) | 2024-06-23 | Patrick Leclerc |
| ⭐ [Video Blurry; was: TS 2068 - Sound/Hissing Problem](../threads/t/video-blurry-was-ts-2068-sound-hissing-problem-1001405.md) | [24 💬](https://archive.org/details/ts2068messages) | 2009-09-16 | Richard Atkinson |
| ⭐ [T/S 2068 Power Supply Replacement](../threads/t/t-s-2068-power-supply-replacement-773.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/773) | 2022-02-22 | David Anderson |
| ⭐ [My Alternate T/S 2068 Computer - Recapping?](../threads/t/my-alternate-t-s-2068-computer-recapping-7677.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/7677) | 2026-01-15 | Carl Miles |
| ⭐ [TS2068 Sound Issue](../threads/t/ts2068-sound-issue-5733.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5733) | 2024-01-25 | Carl Miles |
| ⭐ [Toasted TS2068](../threads/t/toasted-ts2068-4275.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4275) | 2023-09-14 | Floppy Days Podcast - Ra |
| ⭐ [Picked these up recently from Argentina...](../threads/t/picked-these-up-recently-from-argentina-6736.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6736) | 2024-07-09 | Carl Miles |
| ⭐ [TS 2068 Video Problem](../threads/t/ts-2068-video-problem-1003422.md) | [15 💬](https://archive.org/details/ts2068messages) | 2013-04-28 | mark_ull |
| ⭐ [A glorious day!](../threads/t/a-glorious-day-66.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/66) | 2022-03-31 | Adam Trionfo |
| ⭐ [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| ⭐ [2068 Video (color) problem...](../threads/t/2068-video-color-problem-1000826.md) | [14 💬](https://archive.org/details/ts2068messages) | 2005-12-12 | Φοίβος Ρ. Ντόκος |
| ⭐ [Tilez [from Ryan's old tapes]](../threads/t/tilez-from-ryan-s-old-tapes-2627.md) [↳ #3007](https://ts2068.groups.io/g/main/message/3007) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2627) | 2023-03-20 | Ryan Gray |
| ⭐ [JLO Disk Interface](../threads/t/jlo-disk-interface-384.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/384) | 2022-01-28 | Willie Jones |
| ⭐ [TS1000/1500/ZX81 power supply](../threads/t/ts1000-1500-zx81-power-supply-8385.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/8385) | 2025-09-16 | Carl Miles |
| ⭐ [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7969) | 2026-06-03 | David Laffineuse |
| ⭐ [Terminator 1000 - batery powered Timex 1000](../threads/t/terminator-1000-batery-powered-timex-1000-6703.md) [↳ #6713](https://ts2068.groups.io/g/main/message/6713) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6703) | 2024-07-01 | Greg Skuza |
| ⭐ [Composite TVs and Monitors](../threads/t/composite-tvs-and-monitors-5508.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5508) | 2024-01-17 | andy |
| ⭐ [Help with T/S 2068 Repair](../threads/t/help-with-t-s-2068-repair-6608.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6608) | 2024-05-30 | patrick.jl.leclerc |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| ⭐ [T/S Video Board/Monitor Questions](../threads/t/t-s-video-board-monitor-questions-8706.md) | [11 💬](https://ts2068.groups.io/g/main/message/8706) | 2025-10-31 | Adam Trionfo |
| ⭐ [TS1500 Keyboard Membranes](../threads/t/ts1500-keyboard-membranes-1002485.md) | [11 💬](https://archive.org/details/ts2068messages) | 2009-10-28 | Timex |
| ⭐ [Timex/Sinclair 1000 RF out to TV](../threads/t/timex-sinclair-1000-rf-out-to-tv-2470.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/2470) | 2022-12-22 | Ryan Gray |
| ⭐ [TS2068 ROMS](../threads/t/ts2068-roms-9381.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9381) | 2026-05-20 | Joe VandeZande |
| ⭐ [TS2068 Power supply](../threads/t/ts2068-power-supply-1003525.md) 📎 | [9 💬](https://archive.org/details/ts2068messages) | 2014-01-17 | Richard Burt |
| ⭐ [Keyboard Membranes](../threads/t/keyboard-membranes-1002772.md) | [9 💬](https://archive.org/details/ts2068messages) | 2010-12-21 | Rich M |
| ⭐ [Why does the TS2040 use 24v?](../threads/t/why-does-the-ts2040-use-24v-8558.md) [↳ #8559](https://ts2068.groups.io/g/main/message/8559) | [9 💬](https://ts2068.groups.io/g/main/message/8558) | 2025-09-30 | Josef Jelinek |
| ⭐ [Power Circuitry Replacement](../threads/t/power-circuitry-replacement-5314.md) | [9 💬](https://ts2068.groups.io/g/main/message/5314) | 2023-12-26 | David Anderson |
| ⭐ [ROM replacement services](../threads/t/rom-replacement-services-1001266.md) | [9 💬](https://archive.org/details/ts2068messages) | 2007-05-09 | Jarek Adamski |
| ⭐ [TS2068: R69 value in composite video output circuit?](../threads/t/ts2068-r69-value-in-composite-video-output-circuit-4013.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/4013) | 2023-08-24 | Brett Hallen |
| ⭐ [TS1500 and 16k RAM pack](../threads/t/ts1500-and-16k-ram-pack-3517.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3517) | 2023-05-16 | Ryan Gray |
| ⭐ [TS2040 Thermal Printer Schematic](../threads/t/ts2040-thermal-printer-schematic-4004.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4004) | 2023-07-12 | Michael A. Druckenmiller |
| ⭐ [Battery powering a TS2068?](../threads/t/battery-powering-a-ts2068-3467.md) | [7 💬](https://ts2068.groups.io/g/main/message/3467) | 2023-05-12 | Michael A. Druckenmiller |
| ⭐ [TS2068 Keyboard Membrane Conductive Strip](../threads/t/ts2068-keyboard-membrane-conductive-strip-1003577.md) 📎 | [6 💬](https://archive.org/details/ts2068messages) | 2014-06-26 | Rich M |
| ⭐ [TS-1500 Schematic](../threads/t/ts-1500-schematic-966.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/966) | 2022-03-10 | Carl Miles |
| ⭐ [TS2068 Internal Power Supply Replacement / Repair](../threads/t/ts2068-internal-power-supply-replacement-repair-295.md) | [6 💬](https://ts2068.groups.io/g/main/message/295) | 2021-09-02 | Carl Miles |
| ⭐ [ts 1500 schematic](../threads/t/ts-1500-schematic-1003149.md) | [5 💬](https://archive.org/details/ts2068messages) | 2011-12-29 | Billiam |
| ⭐ [Connect TS2068 to monitor](../threads/t/connect-ts2068-to-monitor-8365.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8365) | 2025-08-01 | Daniel Santos |
| ⭐ ["12-Volt Modification" [To Get a Clean Composite Picture]](../threads/t/12-volt-modification-to-get-a-clean-composite-picture-1001452.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-01-07 | Adam Trionfo |
| ⭐ [S-Video / Composite Video Color Fix..](../threads/t/s-video-composite-video-color-fix-1004023.md) 📎 | [5 💬](https://archive.org/details/ts2068messages) | 2019-04-18 | rowokii |
| ⭐ [Diagnostic Cartridge for T/S 2068](../threads/t/diagnostic-cartridge-for-t-s-2068-2088.md) | [4 💬](https://ts2068.groups.io/g/main/message/2088) | 2022-10-14 | Adam Trionfo |
| ⭐ [Starting the upgrade to Adam's TS2068 - Power Supply and AY Stereo Sound](../threads/t/starting-the-upgrade-to-adam-s-ts2068-power-supply-and-ay-st-8691.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8691) | 2025-10-27 | Carl Miles |
| ⭐ [My TS1000 3D Printed Case](../threads/t/my-ts1000-3d-printed-case-1856.md) | [4 💬](https://ts2068.groups.io/g/main/message/1856) | 2022-09-10 | Kevin Dorff |
| ⭐ [TS2068 with defective ROM ?](../threads/t/ts2068-with-defective-rom-428.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/428) | 2022-04-12 | François Lanciault |
| ⭐ [RAS/CAS timing from SCLD to lower RAM](../threads/t/ras-cas-timing-from-scld-to-lower-ram-4290.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4290) | 2023-09-15 | David Anderson |
| ⭐ [Horizontal bars display on power up,](../threads/t/horizontal-bars-display-on-power-up-568.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/568) | 2021-12-20 | kirk |
| ⭐ [A happy day!](../threads/t/a-happy-day-58.md) | [4 💬](https://ts2068.groups.io/g/main/message/58) | 2021-05-21 | exile_in_paradise |
| ⭐ [New Replacement Faceplates / Keyboard Overlays](../threads/t/new-replacement-faceplates-keyboard-overlays-1004041.md) | [4 💬](https://archive.org/details/ts2068messages) | 2019-02-14 | Rich M |
| ⭐ [Defective 2068](../threads/t/defective-2068-9431.md) | [3 💬](https://ts2068.groups.io/g/main/message/9431) | 2026-05-27 | David Laffineuse |
| ⭐ [TS1500 cost reduction version Diagram](../threads/t/ts1500-cost-reduction-version-diagram-9393.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9393) | 2026-05-19 | Joao Diogo Ramos |
| ⭐ [Dead Spider mod](../threads/t/dead-spider-mod-9277.md) | [3 💬](https://ts2068.groups.io/g/main/message/9277) | 2026-04-17 | Gus Lahoski |
| ⭐ [TS 2068 Schematic](../threads/t/ts-2068-schematic-6624.md) | [3 💬](https://ts2068.groups.io/g/main/message/6624) | 2024-05-30 | David Anderson |
| ⭐ [Quick question on a ZX-80](../threads/t/quick-question-on-a-zx-80-8346.md) | [3 💬](https://ts2068.groups.io/g/main/message/8346) | 2025-07-24 | Tim H |
| ⭐ [No video output on my 2068.](../threads/t/no-video-output-on-my-2068-7557.md) | [3 💬](https://ts2068.groups.io/g/main/message/7557) | 2025-01-20 | Christian Mann |
| ⭐ [TS1500 composite video output](../threads/t/ts1500-composite-video-output-3012.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3012) | 2023-03-20 | Claudius |
| ⭐ [TIMEX TC2048 Schematics](../threads/t/timex-tc2048-schematics-1000621.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-03-09 | displayhelp |
| ⭐ [Blown up TS2068](../threads/t/blown-up-ts2068-6485.md) | [2 💬](https://ts2068.groups.io/g/main/message/6485) | 2024-04-14 | RichJ |
| ⭐ [Spider Mod for ZX Spectrum 48 Series 2 PCB](../threads/t/spider-mod-for-zx-spectrum-48-series-2-pcb-6283.md) | [2 💬](https://ts2068.groups.io/g/main/message/6283) | 2024-03-09 | John Lech |
| ⭐ [2068 power](../threads/t/2068-power-8551.md) | [2 💬](https://ts2068.groups.io/g/main/message/8551) | 2025-09-29 | RichJ |
| ⭐ [TS Pico and diagnostics ROM/DCK](../threads/t/ts-pico-and-diagnostics-rom-dck-5321.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5321) | 2023-12-26 | Ricardo Calcagno |
| ⭐ [Mahjongg ZX81+38 clone "NO DELETE" fix!](../threads/t/mahjongg-zx81-38-clone-no-delete-fix-7135.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7135) | 2024-10-04 | RichJ |
| ⭐ Sucessful replacement of AY-3-8912 with AY-3-8912A | [1 💬](https://ts2068.groups.io/g/main/message/3325) | 2023-04-26 | Ricardo Calcagno |
| ⭐ Bad L2 | [1 💬](https://ts2068.groups.io/g/main/message/9475) | 2026-06-06 | RichJ |
| ⭐ No plus 5 volts | [1 💬](https://ts2068.groups.io/g/main/message/9435) | 2026-05-27 | RichJ |
| ⭐ Production improved | [1 💬](https://ts2068.groups.io/g/main/message/9236) | 2026-04-11 | Gus Lahoski |
| ⭐ PCB repair soldering/unsoldering techniques | [1 💬](https://ts2068.groups.io/g/main/message/5998) | 2024-02-10 | RichJ |
| ⭐ TS2068 repair vs. symptoms | [1 💬](https://ts2068.groups.io/g/main/message/5364) | 2023-12-29 | RichJ |
| ⭐ 15 volt PS for TS2068 | [1 💬](https://ts2068.groups.io/g/main/message/1389) | 2022-05-04 | David Anderson |
| ⭐ Horizontal bars display on power up | [1 💬](https://ts2068.groups.io/g/main/message/579) | 2021-12-20 | Ricardo Calcagno |
| ⭐ update regarding ZX81+38 problems | [1 💬](https://ts2068.groups.io/g/main/message/7175) | 2024-10-09 | RichJ |
| [A sad day...](../threads/t/a-sad-day-23.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/23) | 2021-11-03 | Adam Trionfo |
| [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) | [18 💬](https://ts2068.groups.io/g/main/message/7642) | 2025-02-02 | Adam Trionfo |
| [TS1000 keyboard repair options?](../threads/t/ts1000-keyboard-repair-options-1956.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1956) | 2022-09-12 | Kevin Dorff |
| [Timex 1500 LOAD"" issue](../threads/t/timex-1500-load-issue-4167.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/4167) | 2023-08-18 | chapas |
| [Potential source for the TS2068 SCLD Chip?](../threads/t/potential-source-for-the-ts2068-scld-chip-5478.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5478) | 2024-01-05 | David Anderson |
| [Cambridge Z88](../threads/t/cambridge-z88-7166.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/7166) | 2024-10-12 | Greg Skuza |
| [Well I finally added the Z88 to my collection...](../threads/t/well-i-finally-added-the-z88-to-my-collection-7053.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7053) | 2024-09-26 | Carl Miles |
| [Question about ntsc video output](../threads/t/question-about-ntsc-video-output-1000603.md) [↳](../threads/t/question-about-ntsc-video-output-1000603.md) | [12 💬](https://archive.org/details/ts2068messages) | 2005-03-06 | Peter Z Lakatos |
| [E-Z Keyboard Interface](../threads/t/e-z-keyboard-interface-5556.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5556) | 2024-01-14 | Richard Burt |
| [TS Online User Group Meeting Monday June 2](../threads/t/ts-online-user-group-meeting-monday-june-2-8153.md) [↳ #8312](https://ts2068.groups.io/g/main/message/8312) | [12 💬](https://ts2068.groups.io/g/main/message/8153) | 2025-07-18 | David Anderson |
| [help with 'dead' t/s 2068](../threads/t/help-with-dead-t-s-2068-1000284.md) | [11 💬](https://archive.org/details/ts2068messages) | 2003-11-21 | Alvin |
| [Easy question of the day and strange thoughts](../threads/t/easy-question-of-the-day-and-strange-thoughts-8468.md) [↳ #8480](https://ts2068.groups.io/g/main/message/8480) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/8468) | 2025-09-19 | Mark Scheck |
| [Repairs](../threads/t/repairs-643.md) | [11 💬](https://ts2068.groups.io/g/main/message/643) | 2022-01-12 | Richard Burt |
| [TS 2068 --> CGA monitor. No BRIGHT ?](../threads/t/ts-2068-cga-monitor-no-bright-1001809.md) [↳](../threads/t/ts-2068-cga-monitor-no-bright-1001809.md) | [10 💬](https://archive.org/details/ts2068messages) | 2008-04-18 | M. Emrah Oral |
| [ZX81 and TS1000 on Adrian’s Digital Basement](../threads/t/zx81-and-ts1000-on-adrian-s-digital-basement-7913.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7913) | 2025-04-07 | Timothy Swenson |
| [Arrived: Timex Sinclair 2068 - with an issue](../threads/t/arrived-timex-sinclair-2068-with-an-issue-7114.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7114) | 2024-10-05 | Thomas Hynes |
| [2068 video problem](../threads/t/2068-video-problem-1003623.md) 📎 | [9 💬](https://archive.org/details/ts2068messages) | 2015-04-27 | Bob Aviles |
| [2068 Upgrades](../threads/t/2068-upgrades-4449.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/4449) | 2023-10-17 | Willie Jones |
| [Solder pad problem](../threads/t/solder-pad-problem-1001614.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-01-11 | Adam Trionfo |
| [This is just turning into a comedy of errors](../threads/t/this-is-just-turning-into-a-comedy-of-errors-7153.md) | [8 💬](https://ts2068.groups.io/g/main/message/7153) | 2024-10-07 | Thomas Hynes |
| [Still lookng for a power source 2068](../threads/t/still-lookng-for-a-power-source-2068-7142.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7142) | 2024-10-06 | Thomas Hynes |
| [Compatible low profille keyboard for TS1000 keycaps?](../threads/t/compatible-low-profille-keyboard-for-ts1000-keycaps-9308.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9308) | 2026-04-25 | Michael Hart |
| [ZX81 clone](../threads/t/zx81-clone-6618.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6618) | 2024-06-01 | David Anderson |
| [TS-1500 unknown port](../threads/t/ts-1500-unknown-port-4861.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4861) | 2023-11-18 | François Lanciault |
| [A problem with the DK'TRONICS keyboard.](../threads/t/a-problem-with-the-dk-tronics-keyboard-8072.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8072) | 2025-05-19 | Christian Mann |
| [Technical Help Needed](../threads/t/technical-help-needed-1001247.md) | [7 💬](https://archive.org/details/ts2068messages) | 2007-05-17 | Paulo Leite |
| [Timex 1000 Weird Motherboard Wire](../threads/t/timex-1000-weird-motherboard-wire-2515.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/2515) | 2022-12-20 | Adam Trionfo |
| [Any ZX Spectrum boards?](../threads/t/any-zx-spectrum-boards-8060.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8060) | 2025-05-18 | Christian Mann |
| [Bad TS2068](../threads/t/bad-ts2068-7980.md) | [6 💬](https://ts2068.groups.io/g/main/message/7980) | 2025-04-28 | Paul Holmgren |
| [My 2068 and MC-10](../threads/t/my-2068-and-mc-10-7977.md) | [6 💬](https://ts2068.groups.io/g/main/message/7977) | 2025-04-28 | Christian Mann |
| [TS1500](../threads/t/ts1500-165.md) [↳ #178](https://ts2068.groups.io/g/main/message/178) | [6 💬](https://ts2068.groups.io/g/main/message/165) | 2021-07-01 | toyer1 |
| [Memory chips](../threads/t/memory-chips-1000903.md) | [5 💬](https://archive.org/details/ts2068messages) | 2006-02-28 | Senen Racki |
| [ZX81 clone saga continues](../threads/t/zx81-clone-saga-continues-6778.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/6778) | 2024-07-18 | RichJ |
| [TS 2068 Colors not displaying correctly](../threads/t/ts-2068-colors-not-displaying-correctly-1003042.md) | [5 💬](https://archive.org/details/ts2068messages) | 2011-11-08 | beanz991 |
| [Timex 2040 printer - schematic wanted](../threads/t/timex-2040-printer-schematic-wanted-1884.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1884) | 2022-08-23 | Claudius |
| [TS2040 printer power supply](../threads/t/ts2040-printer-power-supply-4345.md) | [5 💬](https://ts2068.groups.io/g/main/message/4345) | 2023-09-23 | Floppy Days Podcast - Ra |
| [New labels for my DK'Tronics keyboard.](../threads/t/new-labels-for-my-dk-tronics-keyboard-7807.md) | [5 💬](https://ts2068.groups.io/g/main/message/7807) | 2025-03-02 | Christian Mann |
| [TS2068 board - faulty unit needed](../threads/t/ts2068-board-faulty-unit-needed-3924.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3924) | 2023-07-30 | Claudius |
| [terribly fuzzy and black and white video..](../threads/t/terribly-fuzzy-and-black-and-white-video-1000893.md) | [4 💬](https://archive.org/details/ts2068messages) | 2006-02-23 | Stephen Wenzler |
| [TS1000 Display Question](../threads/t/ts1000-display-question-6911.md) | [4 💬](https://ts2068.groups.io/g/main/message/6911) | 2024-08-23 | Carlos M. Nunez, M.D. |
| [2068 IC kits from China?](../threads/t/2068-ic-kits-from-china-6895.md) | [4 💬](https://ts2068.groups.io/g/main/message/6895) | 2024-08-06 | Patrick Leclerc |
| [Mystery Board](../threads/t/mystery-board-9095.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/9095) | 2026-03-17 | Joe VandeZande |
| [TS-Pico DIY Build Notes](../threads/t/ts-pico-diy-build-notes-5305.md) | [4 💬](https://ts2068.groups.io/g/main/message/5305) | 2023-12-22 | Ricardo Calcagno |
| [The bad, noisy, disreputable TS 2068](../threads/t/the-bad-noisy-disreputable-ts-2068-1001685.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-02-22 | george.orr1 |
| [Need help with my TS2068](../threads/t/need-help-with-my-ts2068-1001374.md) | [4 💬](https://archive.org/details/ts2068messages) | 2007-10-03 | zxbruno |
| [Problem with power supply or TS2068](../threads/t/problem-with-power-supply-or-ts2068-1000832.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-12-12 | jfroco |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [Timex Sinclair 2020 replacement belts](../threads/t/timex-sinclair-2020-replacement-belts-6813.md) | [3 💬](https://ts2068.groups.io/g/main/message/6813) | 2024-07-21 | Patrick Leclerc |
| [Unstable TS2068.](../threads/t/unstable-ts2068-1000757.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-08-16 | Jarek Adamski |
| [2068 power supply](../threads/t/2068-power-supply-1003310.md) | [3 💬](https://archive.org/details/ts2068messages) | 2012-07-19 | Mark Scheck |
| [Voltage converter in Timex FDD 3](../threads/t/voltage-converter-in-timex-fdd-3-1000542.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-10-29 | Jarek Adamski |
| [Keyboard connectors for ZX81/TS1000](../threads/t/keyboard-connectors-for-zx81-ts1000-8626.md) | [3 💬](https://ts2068.groups.io/g/main/message/8626) | 2025-10-21 | T2 |
| [Display help!](../threads/t/display-help-1002681.md) | [3 💬](https://archive.org/details/ts2068messages) | 2010-05-12 | mwilliwood |
| [TC2048 rescued from old storage place](../threads/t/tc2048-rescued-from-old-storage-place-1002119.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | zxbruno |
| [Diagnostic rom for the ts1000/zx81](../threads/t/diagnostic-rom-for-the-ts1000-zx81-8116.md) | [3 💬](https://ts2068.groups.io/g/main/message/8116) | 2025-05-27 | John Mobley |
| [TS 1500 faceplate](../threads/t/ts-1500-faceplate-1066.md) | [3 💬](https://ts2068.groups.io/g/main/message/1066) | 2022-03-21 | David Anderson |
| [TS1000 Keyboard](../threads/t/ts1000-keyboard-936.md) | [3 💬](https://ts2068.groups.io/g/main/message/936) | 2022-03-12 | Jimmy Ipock |
| [TS2068 power supply](../threads/t/ts2068-power-supply-4255.md) | [3 💬](https://ts2068.groups.io/g/main/message/4255) | 2023-09-10 | Floppy Days Podcast - Ra |
| [2068 Key Board](../threads/t/2068-key-board-3916.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3916) | 2023-06-28 | Willie Jones |
| [ROM replacement on the 2068](../threads/t/rom-replacement-on-the-2068-1001275.md) | [3 💬](https://archive.org/details/ts2068messages) | 2007-05-29 | Rod H |
| [Wow](../threads/t/wow-9460.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9460) | 2026-06-02 | RichJ |
| [TS2068 has sound but no beep](../threads/t/ts2068-has-sound-but-no-beep-1003845.md) | [2 💬](https://archive.org/details/ts2068messages) | 2016-02-02 | des.1950 |
| [Broken T/S 2068 repair tips request; extra PCB on mobo](../threads/t/broken-t-s-2068-repair-tips-request-extra-pcb-on-mobo-2875.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2875) | 2023-02-23 | qwertyfan2000 |
| [TS2068 Power supply & Rom Switch](../threads/t/ts2068-power-supply-rom-switch-1003556.md) | [2 💬](https://archive.org/details/ts2068messages) | 2014-01-31 | rjburt56 |
| [Spectrum board testing](../threads/t/spectrum-board-testing-9159.md) | [2 💬](https://ts2068.groups.io/g/main/message/9159) | 2026-04-02 | Gus Lahoski |
| [Just got a TS2068 -- but no video/TV output?](../threads/t/just-got-a-ts2068-but-no-video-tv-output-1003447.md) | [2 💬](https://archive.org/details/ts2068messages) | 2013-04-28 | unbonnevie |
| [Overload the Buss](../threads/t/overload-the-buss-1003356.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-09-19 | pxx1_2000_32724 |
| [Larken Drive Cable issues (I think)](../threads/t/larken-drive-cable-issues-i-think-1003273.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-07-02 | pxx1_2000_32724 |
| [dead ts2068](../threads/t/dead-ts2068-1000333.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-02-17 | David |
| [TS2068 Keyboard?](../threads/t/ts2068-keyboard-1000126.md) | [2 💬](https://archive.org/details/ts2068messages) | 2002-11-12 | Pat Wisniewski |
| [EZ-Key keyboard](../threads/t/ez-key-keyboard-1550.md) | [2 💬](https://ts2068.groups.io/g/main/message/1550) | 2022-06-08 | David Anderson |
| [TS2068 board repair](../threads/t/ts2068-board-repair-4966.md) | [2 💬](https://ts2068.groups.io/g/main/message/4966) | 2023-11-22 | Ian Baronofsky |
| [2068 SCLD](../threads/t/2068-scld-4873.md) | [2 💬](https://ts2068.groups.io/g/main/message/4873) | 2023-11-18 | Floppy Days Podcast - Ra |
| [Replace Voltage Regulator in 2068 with 78M12?‏](../threads/t/replace-voltage-regulator-in-2068-with-78m12-1001449.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-06 | Adam Trionfo |
| [Strange Colors with my TS 2068](../threads/t/strange-colors-with-my-ts-2068-1001418.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-03 | Adam Trionfo |
| [TS 2068 - Sound/Hissing Problem](../threads/t/ts-2068-sound-hissing-problem-1001403.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-02 | Adam Trionfo |
| [2068 Power supply mod - Dave's U-Tube video](../threads/t/2068-power-supply-mod-dave-s-u-tube-video-3842.md) | [2 💬](https://ts2068.groups.io/g/main/message/3842) | 2023-06-20 | Willie Jones |
| [Restoration of a TC-2048](../threads/t/restoration-of-a-tc-2048-240.md) | [2 💬](https://ts2068.groups.io/g/main/message/240) | 2021-07-13 | David Anderson |
| [TS 2068 SPEAKER HELP](../threads/t/ts-2068-speaker-help-1003978.md) | [2 💬](https://archive.org/details/ts2068messages) | 2017-11-13 | beanz991 |
| [TS2068 in Need of Repair](../threads/t/ts2068-in-need-of-repair-1000779.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-09-14 | Paulo Leite |
| A Monumental Breakthrough | [1 💬](https://ts2068.groups.io/g/main/message/9193) | 2026-04-03 | Gus Lahoski |
| My trip to Dundee, Scotland | [1 💬](https://ts2068.groups.io/g/main/message/9147) | 2026-03-30 | Gus Lahoski |
| [Timex Motherboard](../threads/t/timex-motherboard-1000636.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-03-12 | eric johnson |
| Power issue | [1 💬](https://ts2068.groups.io/g/main/message/8550) | 2025-09-28 | David Laffineuse |
| [Suntronics Full Size Keyboard Conversion](../threads/t/suntronics-full-size-keyboard-conversion-1000233.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-06-26 | Louis Florit |
| [How hot is your TS2068?](../threads/t/how-hot-is-your-ts2068-1002120.md) | [1 💬](https://archive.org/details/ts2068messages) | 2009-03-23 | zxbruno |
| [Lessons Learning From Soldering Mistakes](../threads/t/lessons-learning-from-soldering-mistakes-1001615.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-01-10 | Adam Trionfo |
| TS 1500 keyboard mats | [1 💬](https://ts2068.groups.io/g/main/message/655) | 2022-01-13 | David Anderson |
| [Replace Voltage Regulator in 2068 with 78M12?](../threads/t/replace-voltage-regulator-in-2068-with-78m12-1001451.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-01-06 | Adam Trionfo |
| [Strange Colors with my TS 2068‏](../threads/t/strange-colors-with-my-ts-2068-1001427.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-01-04 | Adam Trionfo |
| [Extra powersupply](../threads/t/extra-powersupply-1001144.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-11-27 | Tony |
| [old hardware](../threads/t/old-hardware-5654.md) [↳ #6466](https://ts2068.groups.io/g/main/message/6466) | [9 💬](https://ts2068.groups.io/g/main/message/5654) | 2024-04-11 | Paul Holmgren |
| [dug out 'Treasures??' for the hardware types??](../threads/t/dug-out-treasures-for-the-hardware-types-7823.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7823) | 2025-05-20 | Paul Holmgren |
| [1st Post Finally!](../threads/t/1st-post-finally-7274.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7274) | 2024-11-06 | peyton.bratton |
| [TS1000 On The Way](../threads/t/ts1000-on-the-way-4458.md) | [3 💬](https://ts2068.groups.io/g/main/message/4458) | 2023-10-20 | JEFFREY L BURRELL |
| [Bad 2068?!](../threads/t/bad-2068-9454.md) | [2 💬](https://ts2068.groups.io/g/main/message/9454) | 2026-06-02 | RichJ |
| [Wanted:  T/S 2068 States and Capitals cartridge, 2068 pwr supply, educational sw](../threads/t/wanted-t-s-2068-states-and-capitals-cartridge-2068-pwr-suppl-1003160.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-01-09 | jon0x0 |
| [I know a couple of folks were looking for TS2068 cases a little while ago..](../threads/t/i-know-a-couple-of-folks-were-looking-for-ts2068-cases-a-lit-910.md) | [2 💬](https://ts2068.groups.io/g/main/message/910) | 2022-03-02 | Scott Hardin |
| [Christian's flaky 2068](../threads/t/christian-s-flaky-2068-7491.md) | [2 💬](https://ts2068.groups.io/g/main/message/7491) | 2025-01-01 | David Anderson |
| [Okay 3rd time is a Power Supply](../threads/t/okay-3rd-time-is-a-power-supply-7154.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7154) | 2024-10-06 | Thomas Hynes |
| Great | [1 💬](https://ts2068.groups.io/g/main/message/9436) | 2026-05-27 | RichJ |
| [1000 board for the Motherboard list.](../threads/t/1000-board-for-the-motherboard-list-8071.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/8071) | 2025-05-18 | Christian Mann |
| [Replacement TS2068-- All Right!](../threads/t/replacement-ts2068-all-right-1001654.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-02-02 | Adam Trionfo |
| [TS2020 for sale - needs repair](../threads/t/ts2020-for-sale-needs-repair-1001318.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-07-31 | zxbruno |
| [2 Timex Sinclair 2068s. For parts or to be repaired.](../threads/t/2-timex-sinclair-2068s-for-parts-or-to-be-repaired-1001317.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-07-31 | zxbruno |