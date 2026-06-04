# Pico / modern interfaces (UnoDos, etc.)

*Modern interfaces and storage — UnoDos, Pico/RP2040 devices, divMMC/ZXMMC, SD-card solutions, USB adapters.*

**101 threads · 617 messages · 2021-08-29 → 2026-06-03**

The dominant story in this topic is the **TS-Pico**, an RP2040/Raspberry Pi Pico-based mass-storage and ROM-switching interface built specifically for the TS2068 (the 2068 historically lacked a native interface like the Spectrum's DivIDE/DivMMC/Dandanator). It was created by Ricardo Calcagno in Argentina (announced in thread #2304) and developed with a team that recurs throughout the threads: Ricardo, Gustavo, Jeff Burrell, Tim Horner, and David Anderson, who sells the hardware via andertone.com. The Pico loads/saves BASIC and CODE, emulates cartridges, switches external ROMs, and stores TAP files on a microSD card. Project home, docs, and wiki live on GitHub (timex-sinclair-projects/TS-Pico). It also ships with a Spectrum/TC2048 ROM so the 2068 can run in ZX Spectrum mode, though that ROM lacks the `tpi:` command support so Spectrum mode is trickier (see #5444).

The single most recurring practical issue is **command syntax confusion**, and the answers are well established. Directory listings use `LOAD "tpi:dir"` (NOT SAVE). The command prefix is `tpi:` (people habitually mistype it as `tipi:`, which is actually the TI-99 interface). A typo, or a stale state, often produces `Invalid I/O device` errors, and the fix is frequently `SAVE "tpi:close"` followed by re-issuing the command, or simply power-cycling the 2068. `R Tape loading error` after saving your own BASIC and re-loading from a mounted TAP is a known stumbling block worked through with the team (#8334, #9011). Because the syntax is fiddly, the community has produced and shared many cheat sheets and quick-reference cards (RichJ's and Jay Carlson's, plus Randy Kindig's one-page Quick Reference now on the GitHub, #5181), and Jay Carlson shared BASIC scripts that chain `cd` commands to navigate directories. Kevin opened a still-somewhat-open design discussion (#6230) about shortening the verbose `tpi:`-prefixed commands to token-based syntax (e.g. a PI token, or `<=`/`>=` for rewind/fast-forward).

Beyond the Pico, the group has covered the **other modern storage/interface options** and the critical compatibility gotchas. The Spectrum DivMMC and DivIDE work on the 2068, but ONLY through a **Twister board** (which provides the Spectrum ROM and signal translation) — plugging a divMMC Future directly into a bare 2068 has destroyed hardware (dead Z80, dead RAM, blown traces; see #7969 and #334). BackBit works but in practice users found it only reliably loaded `.dck` files on the 2068 (#2058). For a new 2068 owner asking "what upgrade first?" the consensus answer is the Twister/Twister-with-RGB board plus a video adapter, then a Pico for storage (#3934). Networking is an active frontier rather than a solved problem: That Old Nerd ported a FujiNet (FPGA-based) adapter to the 2068 (#7204, #1328); the ZX-Wespi / ZX-Wespi Nano (ESP-based, replaces the RF modulator and adds VGA plus a network fileserver) appears; and David Anderson has been working on a Pico-with-wifi to emulate the 2050 modem's 8251 UART and bridge to telnet/BBS/telehack (#8999) — the plain TS-Pico itself has no wifi. Adjacent hardware threads cover the Pico's pass-through expansion board (2/4-slot, needed to stack a video card or JLO/JLO-clone disk system), 3D-printed enclosures (#5213), VGA/HDMI video cards sold alongside the Pico, and TZXduino/PicoROM-style tape-and-cartridge emulators.

## Key threads

- [TS Pico interface](../threads/t/ts-pico-interface-2304.md) ([#2304 on groups.io](https://ts2068.groups.io/g/main/message/2304)) — Ricardo Calcagno's original announcement of the TS-Pico — the origin of the project that dominates this entire topic.
- [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) ([#5039 on groups.io](https://ts2068.groups.io/g/main/message/5039)) — Canonical troubleshooting thread: documents the exact step-by-step boot/test sequence and the 'Invalid I/O device' fix that nearly every new Pico user hits.
- [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) ([#6401 on groups.io](https://ts2068.groups.io/g/main/message/6401)) — Definitive Q&A establishing that directory listing is LOAD "tpi:dir" (not SAVE) and how SD-card/TAP folders must be structured.
- [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) ([#7969 on groups.io](https://ts2068.groups.io/g/main/message/7969)) — Hard-learned warning: plugging a divMMC Future directly into a 2068 without a Twister board can fry the Z80, RAM and traces.
- [How to use ZX Spectrum mode on your TS-Pico](../threads/t/new-how-to-use-zx-spectrum-mode-on-your-ts-pico-5444.md) ([#5444 on groups.io](https://ts2068.groups.io/g/main/message/5444)) — Explains the bundled TC2048/Spectrum ROM and how to run the 2068 in Spectrum mode, with the official wiki instructions.
- [Quick Reference for TS Pico](../threads/t/quick-reference-for-ts-pico-5181.md) ([#5181 on groups.io](https://ts2068.groups.io/g/main/message/5181)) — Randy Kindig's one-page quick-reference, now hosted on the project GitHub — the go-to cheat sheet for Pico commands.
- [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) ([#6230 on groups.io](https://ts2068.groups.io/g/main/message/6230)) — Open design discussion on replacing the verbose tpi: command syntax with tokens — the main still-debated UX question.
- [FuJiNet](../threads/t/fujinet-7204.md) ([#7204 on groups.io](https://ts2068.groups.io/g/main/message/7204)) — That Old Nerd's FPGA FujiNet adapter for the 2068, representative of the active (not-yet-finished) networking frontier alongside ZX-Wespi and the wifi-modem Pico.

## All threads (101)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-25 | JEFFREY L BURRELL |
| ⭐ [Tape Programs on the TS Pico](../threads/t/tape-programs-on-the-ts-pico-8807.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/8807) | 2025-12-25 | Paul Anderson |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/6401) | 2024-04-11 | Ricardo Calcagno |
| ⭐ [TS Pico interface](../threads/t/ts-pico-interface-2304.md) | [16 💬](https://ts2068.groups.io/g/main/message/2304) | 2022-11-25 | Ricardo Calcagno |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-12 | Kevin |
| ⭐ [Issue with a TS 2068](../threads/t/issue-with-a-ts-2068-7969.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7969) | 2026-06-03 | David Laffineuse |
| ⭐ [Quick Reference for TS Pico](../threads/t/quick-reference-for-ts-pico-5181.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/5181) | 2023-12-11 | Floppy Days Podcast - Ra |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8334) | 2025-07-23 | Juan Noc |
| ⭐ [FuJinet](../threads/t/fujinet-7204.md) | [9 💬](https://ts2068.groups.io/g/main/message/7204) | 2024-10-15 | Floppy Days Podcast - Ra |
| ⭐ [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| ⭐ [New: How to use ZX Spectrum mode on your TS-Pico](../threads/t/new-how-to-use-zx-spectrum-mode-on-your-ts-pico-5444.md) | [8 💬](https://ts2068.groups.io/g/main/message/5444) | 2024-01-05 | David Anderson |
| ⭐ [TS PICO Mount, Save, Load](../threads/t/ts-pico-mount-save-load-7493.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7493) | 2025-01-22 | *** |
| ⭐ [Testing my new TSPico and VGA video cards](../threads/t/testing-my-new-tspico-and-vga-video-cards-6687.md) | [7 💬](https://ts2068.groups.io/g/main/message/6687) | 2024-06-26 | JEFFREY L BURRELL |
| ⭐ [To: Daniel Santos.](../threads/t/to-daniel-santos-8372.md) | [7 💬](https://ts2068.groups.io/g/main/message/8372) | 2025-08-03 | RichJ |
| ⭐ [TS Pico Script](../threads/t/ts-pico-script-7588.md) | [7 💬](https://ts2068.groups.io/g/main/message/7588) | 2025-01-24 | Jay Carlson |
| ⭐ [new T/S 2068 owner](../threads/t/new-t-s-2068-owner-3934.md) | [7 💬](https://ts2068.groups.io/g/main/message/3934) | 2023-06-30 | Floppy Days Podcast - Ra |
| ⭐ [Using the TS2068 as a terminal to telehack... (through ts-pico?)](../threads/t/using-the-ts2068-as-a-terminal-to-telehack-through-ts-pico-8999.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8999) | 2026-01-26 | David Anderson |
| ⭐ [ts2068 Pico saving basic programs from cassette to micro SD card](../threads/t/ts2068-pico-saving-basic-programs-from-cassette-to-micro-sd--6390.md) | [6 💬](https://ts2068.groups.io/g/main/message/6390) | 2024-03-26 | Ricardo Calcagno |
| ⭐ [Coming soon-ish: OpenSpand (ZXpand) for the ZX81/TS1000](../threads/t/coming-soon-ish-openspand-zxpand-for-the-zx81-ts1000-9427.md) | [5 💬](https://ts2068.groups.io/g/main/message/9427) | 2026-05-27 | David Anderson |
| ⭐ [2068 and pico info](../threads/t/2068-and-pico-info-5363.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5363) | 2024-01-15 | RichJ |
| ⭐ [tzxduino](../threads/t/tzxduino-3126.md) | [4 💬](https://ts2068.groups.io/g/main/message/3126) | 2023-04-15 | larry lorenson |
| ⭐ [Problems loading .tap on TSPico](../threads/t/problems-loading-tap-on-tspico-9011.md) | [4 💬](https://ts2068.groups.io/g/main/message/9011) | 2026-01-31 | ricardo@8bitdesk.com |
| ⭐ [TS-Pico Memory](../threads/t/ts-pico-memory-6213.md) | [4 💬](https://ts2068.groups.io/g/main/message/6213) | 2024-02-28 | Jeremiah Stoddard |
| ⭐ [TS Pico External Commands](../threads/t/ts-pico-external-commands-5255.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5255) | 2023-12-26 | Ricardo Calcagno |
| ⭐ [My first computer experience: Hangman (green screen terminal recreation with TS ](../threads/t/my-first-computer-experience-hangman-green-screen-terminal-r-9040.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9040) | 2026-02-24 | Jon |
| ⭐ [tsPico SD card follow up.](../threads/t/tspico-sd-card-follow-up-6484.md) | [3 💬](https://ts2068.groups.io/g/main/message/6484) | 2024-04-14 | RichJ |
| ⭐ [ZX-Wespi Nano Project - Replaces the RF Modulator and brings VGA Video and Netwo](../threads/t/zx-wespi-nano-project-replaces-the-rf-modulator-and-brings-v-8672.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8672) | 2025-10-24 | Carl Miles |
| ⭐ [SD Cart for the Timex 1000](../threads/t/sd-cart-for-the-timex-1000-1600.md) | [3 💬](https://ts2068.groups.io/g/main/message/1600) | 2022-06-16 | Adam Trionfo |
| ⭐ [Testing TS2068 Cartridge with PicoROM-28](../threads/t/testing-ts2068-cartridge-with-picorom-28-9198.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9198) | 2026-04-04 | Jon |
| ⭐ [TS-Pico helper](../threads/t/ts-pico-helper-6512.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6512) | 2024-04-29 | Ryan Gray |
| ⭐ [TS Pico and diagnostics ROM/DCK](../threads/t/ts-pico-and-diagnostics-rom-dck-5321.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5321) | 2023-12-26 | Ricardo Calcagno |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ [One more TS1000 Hi Res Game](../threads/t/one-more-ts1000-hi-res-game-9378.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9378) | 2026-05-15 | Don Crawford |
| ⭐ zx-wespi | [1 💬](https://ts2068.groups.io/g/main/message/2774) | 2023-01-31 | larry lorenson |
| ⭐ Using the divMMC to LOAD/SAVE a BASIC Program | [1 💬](https://ts2068.groups.io/g/main/message/675) | 2022-01-18 | Adam Trionfo |
| ⭐ Micropython versions and TS-Pico | [1 💬](https://ts2068.groups.io/g/main/message/7354) | 2024-11-29 | Ricardo Calcagno |
| ⭐ Sucessful replacement of AY-3-8912 with AY-3-8912A | [1 💬](https://ts2068.groups.io/g/main/message/3325) | 2023-04-26 | Ricardo Calcagno |
| [TS Pico Enclosure](../threads/t/ts-pico-enclosure-5213.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/5213) | 2023-12-23 | Jon |
| [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| [TS Pico documentation](../threads/t/ts-pico-documentation-4896.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4896) | 2023-11-20 | David Anderson |
| [VCF Southwest](../threads/t/vcf-southwest-9396.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9396) | 2026-05-24 | Don Crawford |
| [How to break out of VU-File to redirect to SDcard?](../threads/t/how-to-break-out-of-vu-file-to-redirect-to-sdcard-5095.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5095) | 2023-12-06 | Ryan Gray |
| [ts2068 - divMMC Future - Twister Board - 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) | [8 💬](https://ts2068.groups.io/g/main/message/334) | 2021-08-29 | Willie Jones |
| [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-05 | Scott Baker |
| [TS2068 FujiNet](../threads/t/ts2068-fujinet-1328.md) | [7 💬](https://ts2068.groups.io/g/main/message/1328) | 2022-04-30 | thatoldnerd@gmail.com |
| [menu program for TSPico](../threads/t/menu-program-for-tspico-6968.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6968) | 2024-08-26 | Floppy Days Podcast - Ra |
| [Pico SD card](../threads/t/pico-sd-card-6436.md) | [6 💬](https://ts2068.groups.io/g/main/message/6436) | 2024-04-05 | David Anderson |
| [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-05 | Ricardo Calcagno |
| [Found this on eBay](../threads/t/found-this-on-ebay-7307.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/7307) | 2024-11-20 | Greg Skuza |
| [Flashing the ESP for ZX Wespi](../threads/t/flashing-the-esp-for-zx-wespi-2813.md) | [5 💬](https://ts2068.groups.io/g/main/message/2813) | 2023-02-09 | larry lorenson |
| [tsPico vs. ts2068, and my thoughts](../threads/t/tspico-vs-ts2068-and-my-thoughts-6463.md) | [5 💬](https://ts2068.groups.io/g/main/message/6463) | 2024-04-11 | Ricardo Calcagno |
| [TS-Pico and 2040 printer?](../threads/t/ts-pico-and-2040-printer-6352.md) | [5 💬](https://ts2068.groups.io/g/main/message/6352) | 2024-03-15 | David Anderson |
| [Two-Person Timex User Group Meeting](../threads/t/two-person-timex-user-group-meeting-8689.md) | [5 💬](https://ts2068.groups.io/g/main/message/8689) | 2025-10-30 | Adam Trionfo |
| [.WAV files](../threads/t/wav-files-6472.md) | [4 💬](https://ts2068.groups.io/g/main/message/6472) | 2024-04-11 | RichJ |
| [SAVE and LOAD cheat sheets](../threads/t/save-and-load-cheat-sheets-6445.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6445) | 2024-04-06 | RichJ |
| [My progress using the Pico](../threads/t/my-progress-using-the-pico-6425.md) | [4 💬](https://ts2068.groups.io/g/main/message/6425) | 2024-04-03 | RichJ |
| [ZX Microdrive replicas](../threads/t/zx-microdrive-replicas-8522.md) | [4 💬](https://ts2068.groups.io/g/main/message/8522) | 2025-09-21 | David Anderson |
| [TS-Pico DIY Build Notes](../threads/t/ts-pico-diy-build-notes-5305.md) | [4 💬](https://ts2068.groups.io/g/main/message/5305) | 2023-12-22 | Ricardo Calcagno |
| [HDMI out with TS Pico](../threads/t/hdmi-out-with-ts-pico-5184.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5184) | 2023-12-10 | Floppy Days Podcast - Ra |
| [Pico Video Question, Issue Any thoughts?](../threads/t/pico-video-question-issue-any-thoughts-7897.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7897) | 2025-03-31 | Thomas Hynes |
| [Did something stupid with TS2068 Extender and Twister/ROM/HDMI card](../threads/t/did-something-stupid-with-ts2068-extender-and-twister-rom-hd-5959.md) | [3 💬](https://ts2068.groups.io/g/main/message/5959) | 2024-02-09 | Dennis.g.brown@gmail.com |
| [Post TS Pico Overviews and Reviews Here](../threads/t/post-ts-pico-overviews-and-reviews-here-5371.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5371) | 2023-12-31 | Adam Trionfo |
| [A reference and a question](../threads/t/a-reference-and-a-question-7528.md) | [3 💬](https://ts2068.groups.io/g/main/message/7528) | 2025-01-09 | Ricardo Calcagno |
| [A Few Questions](../threads/t/a-few-questions-7177.md) | [3 💬](https://ts2068.groups.io/g/main/message/7177) | 2024-10-09 | Thomas Hynes |
| [My TS/Pico Arrives and Adam Smiles](../threads/t/my-ts-pico-arrives-and-adam-smiles-6861.md) | [2 💬](https://ts2068.groups.io/g/main/message/6861) | 2024-07-30 | Adam Trionfo |
| ["AI," the T/S 2068 and the TSPico](../threads/t/ai-the-t-s-2068-and-the-tspico-9060.md) | [2 💬](https://ts2068.groups.io/g/main/message/9060) | 2026-03-04 | Adam Trionfo |
| [How are things coming with the ability to store data files on the TSPico?](../threads/t/how-are-things-coming-with-the-ability-to-store-data-files-o-9047.md) | [2 💬](https://ts2068.groups.io/g/main/message/9047) | 2026-02-28 | David Ellis |
| [Building a Raspberry Pi Pico Powered ZX Spectrum - YouTube Video](../threads/t/building-a-raspberry-pi-pico-powered-zx-spectrum-youtube-vid-5831.md) | [2 💬](https://ts2068.groups.io/g/main/message/5831) | 2024-02-02 | Carl Miles |
| [TJ Ferreira video about the TS-Pico](../threads/t/tj-ferreira-video-about-the-ts-pico-5719.md) | [2 💬](https://ts2068.groups.io/g/main/message/5719) | 2024-01-19 | David Anderson |
| [Pico loading error](../threads/t/pico-loading-error-8339.md) | [2 💬](https://ts2068.groups.io/g/main/message/8339) | 2025-07-21 | RichJ |
| [Digital storage options for the TS-2068](../threads/t/digital-storage-options-for-the-ts-2068-1543.md) | [2 💬](https://ts2068.groups.io/g/main/message/1543) | 2022-06-05 | qwertyfan2000 |
| [Ts pico first impression](../threads/t/ts-pico-first-impression-5044.md) | [2 💬](https://ts2068.groups.io/g/main/message/5044) | 2023-12-05 | qwertyfan2000 |
| [Paul DeMelto, TS1000 donations.](../threads/t/paul-demelto-ts1000-donations-4706.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4706) | 2023-11-03 | *** |
| [TS_Pico firmware](../threads/t/ts-pico-firmware-8010.md) | [2 💬](https://ts2068.groups.io/g/main/message/8010) | 2025-05-03 | Kurt Hildebrant |
| [YouTube recording of Monday, March 7 meeting](../threads/t/youtube-recording-of-monday-march-7-meeting-956.md) | [2 💬](https://ts2068.groups.io/g/main/message/956) | 2022-03-11 | David Anderson |
| [ESPectrum](../threads/t/espectrum-6948.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6948) | 2024-08-20 | David Anderson |
| [TSPico beta testing and ZX81+38 clone](../threads/t/tspico-beta-testing-and-zx81-38-clone-6639.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6639) | 2024-06-12 | RichJ |
| Call for TS-Pico Beta testers | [1 💬](https://ts2068.groups.io/g/main/message/6638) | 2024-06-12 | David Anderson |
| TS 2068 Personal Color Computer Video Interface | [1 💬](https://ts2068.groups.io/g/main/message/6501) | 2024-04-16 | Jay Carlson |
| [All my games--please see explanation email from other day](../threads/t/all-my-games-please-see-explanation-email-from-other-day-6455.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6455) | 2024-04-06 | RichJ |
| Raspberry Pi Pico RGB to VGA converter | [1 💬](https://ts2068.groups.io/g/main/message/8623) | 2025-10-20 | David Anderson |
| [BackBit MicroSD Cart on my Atari 8-Bit Computer](../threads/t/backbit-microsd-cart-on-my-atari-8-bit-computer-1932.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1932) | 2022-09-01 | Adam Trionfo |
| I got my BackBit Cart | [1 💬](https://ts2068.groups.io/g/main/message/1877) | 2022-08-20 | Adam Trionfo |
| Addendum-to Danial Santos re; 2068 to monitor | [1 💬](https://ts2068.groups.io/g/main/message/8376) | 2025-08-02 | RichJ |
| Sunday's Meeting April 13, 2025 - Revisit the TS 2060 | [1 💬](https://ts2068.groups.io/g/main/message/7941) | 2025-04-15 | Thomas Hynes |
| USB Keyboard Interface for ZX Spectrum in development! | [1 💬](https://ts2068.groups.io/g/main/message/3923) | 2023-06-28 | Carl Miles |
| tsPico cheat corrections | [1 💬](https://ts2068.groups.io/g/main/message/7498) | 2025-01-04 | RichJ |
| [TS1510 new system and info on the ZX81NU build PCB I sent to you.](../threads/t/ts1510-new-system-and-info-on-the-zx81nu-build-pcb-i-sent-to-7497.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7497) | 2025-01-03 | RichJ |
| JLO disk system review addendum | [1 💬](https://ts2068.groups.io/g/main/message/7243) | 2024-10-24 | RichJ |
| [To David Anderson and Carl Miles.](../threads/t/to-david-anderson-and-carl-miles-6989.md) | [4 💬](https://ts2068.groups.io/g/main/message/6989) | 2024-09-06 | RichJ |
| [Ordered tsPico video card](../threads/t/ordered-tspico-video-card-8472.md) | [3 💬](https://ts2068.groups.io/g/main/message/8472) | 2025-09-16 | RichJ |
| [Late update: Special guests at Zoom meeting today](../threads/t/late-update-special-guests-at-zoom-meeting-today-4888.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/4888) | 2023-11-20 | David Anderson |
| spectrum ROM | [1 💬](https://ts2068.groups.io/g/main/message/6646) | 2024-06-14 | RichJ |
| TS-Pico Enclosure | [1 💬](https://ts2068.groups.io/g/main/message/5226) | 2023-12-12 | Richard Burt |
| Mutual Timex Hobby; was: Re: [TS-Pico] Problem .dck files | [1 💬](https://ts2068.groups.io/g/main/message/7300) | 2024-11-11 | Adam Trionfo |
| The PICO unit(s) Have arrived | [1 💬](https://ts2068.groups.io/g/main/message/7180) | 2024-10-09 | Thomas Hynes |