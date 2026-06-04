# Video upgrades (composite, RGB, HDMI)

*Video output and upgrades — composite, RGB, S-video, VGA, HDMI mods, monitors, PAL/NTSC issues.*

**90 threads · 426 messages · 2021-07-20 → 2026-04-29**

The central problem this group keeps returning to is that the TS2068's stock video is genuinely bad: snowy RF, jumpy/bleeding composite, and an SCLD that mangles color (the "bright black" looks awful, and the US TS2000 SCLD never exposes the BRIGHT/intensity bit at all). The most popular practical fix is the path David Anderson sells and documents: tap the SCLD's RGB output and feed it through a cheap Sega Genesis-to-HDMI adapter, giving a rock-stable, emulator-clean picture (Adam Trionfo confirmed his looked "CRYSTAL clear" next to a shaky composite TV). The recurring caveat, established repeatedly, is that this RGB/HDMI route drops the BRIGHT colors — so several people deliberately keep composite or RF around alongside it. A companion, well-worn takeaway is the power-supply mod (replacing the noisy stock regulator region around U1 with an R-78E5 and feeding 12V to pin 5 of the 7812), which both cleans up the supply hiss and improves video; the long "Regarding Improving Stock Video" thread is essentially a hands-on clinic working through exactly where to cut traces and what voltages (15V stuck on pin 5, 4.82V on the 5V rail) are acceptable. David's timexsinclair.com article and YouTube video are the standard references newcomers get pointed to.

The group's real ambition is recovering the lost BRIGHT bit. Eduardo Fuentes kicked this off early by laying out the options (sample the YUV from the ULA, watch ULA video reads with a CPLD, or build a YUV-to-RGB adapter from MSX schematics), and the consensus that emerged is that the cleanest answer is YUV-to-RGB conversion, since the SCLD's component-style output still carries the intensity information. David built and Carl Miles finished a YUV-to-RGB prototype PCB (based on Pera Putnik / ELM Chan circuits) that preserves BRIGHT through the HDMI chain — its main drawback being that it requires opening the machine and soldering to LM1889 inputs, which most users won't do. The Portuguese TC2068/TC2048 are repeatedly cited as the machines that "did it right": their PAL SCLD drives BRIGHT directly and brings RGBI out on the edge connector. Claudius (timmy.fatla.eu) is the resident authority on the PAL-vs-NTSC SCLD pinout differences, and the TC clone scene feeds directly into this — a Load ZX Museum livestream thread surfaced Álvaro Lopes's drop-in CPLD recreation of the TC2068/2048 SCLD (Creative Commons licensed, on a tiny PLCC-carrier PCB).

A second, more ambitious track is replacing the video path entirely with an FPGA add-on board. Jeff Burrell pursued this for years: a board hanging off the expansion bus that mirrors writes to video RAM into FPGA memory and outputs clean analog VGA, with stretch goals of 80x25 text, enhanced/HiRes graphics modes, and ULAplus. His update threads show real working silicon (Efinix VHDL toolchain, multiple graphics modes tested), and the group treated his board — later joined by the PicoVideo — as the standard "better display" option, while pointing to existing Spectrum-world projects as references (ZX-VGA-JOY, ZX-HD/bytedelight, the Uno/Chloe cores). A practical limitation that surfaces: the early FPGA board outputs VGA only and shows just the eight base colors, not the half-bright ones, and OS-64's monochrome high-res mode works far better on it than on any composite display.

The smaller machines get their own video story, often arriving via drifted threads. For composite on the TS1000/TS1500 the advice converges on Stewart's ZX8-CCB board (for the ZX80/ZX81/TS1000) or Scott Gilson's eBay composite board, with the repeated warnings that the TS1500 needs the same mod as a TS1000, that pre-made boards give mediocre results when you can't tune the resistor values, and that a back-porch ULA plus a hand-built transistor circuit beats a generic board. Paul Farrow's Chroma80/Chroma81/Spectra SCART interfaces are the recommended color route for the ZX80/ZX81/Spectrum. The TMS-RGB board (for TI TMS9928-family chips, which share YUV output with the SCLD) is floated as a cheap (~$25) full-color option. Carl Miles's running ZX80-clone build thread became a practical log of getting composite video readable by adding pots to adjust the pixel clock, and basic RF/tuning troubleshooting recurs for newcomers — John Mark Mobley's stubborn ZX80 turned out to be nothing more than the TV's channel pointer being misaligned (US NTSC UHF ~ch 35). Recurring people across all of this: David Anderson (sells and documents the RGB/HDMI and power mods), Carl Miles (hands-on repair and clone builds), Eduardo Fuentes (BRIGHT-recovery theory), Jeff Burrell (FPGA video board), Claudius and Álvaro Lopes (PAL SCLD expertise), and Adam Trionfo, who needs higher refresh rates due to epilepsy — making stable HDMI output more than a cosmetic upgrade for him.

## Key threads

- [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) ([#306 on groups.io](https://ts2068.groups.io/g/main/message/306)) — Jeff Burrell's foundational pitch for an FPGA expansion board that mirrors video RAM and outputs clean VGA, with the group weighing resolution, LROS/AROS compatibility, and existing ZX-VGA-JOY / ZX-HD options.
- [YUV to RGB conversion PCB from David...](../threads/t/yuv-to-rgb-conversion-pcb-from-david-5594.md) ([#5594 on groups.io](https://ts2068.groups.io/g/main/message/5594)) — The clearest statement of the BRIGHT-preservation solution: a YUV-to-RGB board (Pera Putnik / ELM Chan) that keeps the SCLD's bright colors through HDMI, with schematics and the soldering-to-LM1889 tradeoff.
- [Regarding Improving Stock Video](https://ts2068.groups.io/g/main/message/1992) ([#1992 on groups.io](https://ts2068.groups.io/g/main/message/1992)) — A hands-on clinic on the power-supply / R-78E5 mod — where to cut traces, real measured voltages (15V on pin 5, 4.82V rail), and why the stock switch-mode regulator adds hiss.
- [Topics for Next Timex Sinclair Zoom Meeting (drifted into BRIGHT/RGB)](https://ts2068.groups.io/g/main/message/248) ([#248 on groups.io](https://ts2068.groups.io/g/main/message/248)) — Eduardo Fuentes and David Anderson dig into the core BRIGHT-recovery problem, comparing Spectrum vs TS2068 Y-signal levels and CPLD/YUV approaches to restoring intensity on RGB.
- [Load ZX Museum livestream announcements (Alvaro Lopes SCLD clone)](https://ts2068.groups.io/g/main/message/4669) ([#4669 on groups.io](https://ts2068.groups.io/g/main/message/4669)) — Surfaces the CPLD recreation of the TC2068/TC2048 SCLD plus Claudius's authoritative rundown of PAL vs NTSC SCLD pinouts and why the Portuguese machines expose RGBI/BRIGHT.
- [Potential full color video solution](https://ts2068.groups.io/g/main/message/391) ([#391 on groups.io](https://ts2068.groups.io/g/main/message/391)) — David's TMS-RGB (~$25 YUV-to-RGB) lead, the TC2048 clone (Timmy / Altera Max), and a schematic showing where BRIGHT exits the PAL SCLD — a compact map of the full-color options.
- [A sad day... (drifted into HDMI upgrade comparison)](https://ts2068.groups.io/g/main/message/43) ([#43 on groups.io](https://ts2068.groups.io/g/main/message/43)) — Carl Miles's side-by-side of HDMI vs composite vs RF output, establishing the recurring finding that RGB/HDMI looks rock-stable but loses the BRIGHT colors.
- [Composite TVs and Monitors](https://ts2068.groups.io/g/main/message/5522) ([#5522 on groups.io](https://ts2068.groups.io/g/main/message/5522)) — Practical buyer's guidance: TS1500 needs the same composite mod as TS1000, Scott Gilson's eBay board vs a hand-built back-porch transistor circuit, and which monitors actually work.

## All threads (90)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [That Guide to Games book and a new fun toy](../threads/t/that-guide-to-games-book-and-a-new-fun-toy-9261.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/9261) | 2026-04-29 | David Anderson |
| ⭐ [Timex/Sinclair 2050 Modem with actual TS2050 Label](../threads/t/timex-sinclair-2050-modem-with-actual-ts2050-label-5054.md) [↳ #5048](https://ts2068.groups.io/g/main/message/5048) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/5054) | 2023-12-03 | David Anderson |
| ⭐ [It Arrives!!! Cry for Joy! Ring the Bells!](../threads/t/it-arrives-cry-for-joy-ring-the-bells-7537.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7537) | 2025-01-21 | Floppy Days Podcast - Ra |
| ⭐ [Sadness for Timex Computer Corp.](../threads/t/sadness-for-timex-computer-corp-1472.md) | [11 💬](https://ts2068.groups.io/g/main/message/1472) | 2022-05-23 | Adam Trionfo |
| ⭐ [Help with Timmy Demo for 2068](../threads/t/help-with-timmy-demo-for-2068-188.md) | [11 💬](https://ts2068.groups.io/g/main/message/188) | 2021-10-27 | Adam Trionfo |
| ⭐ [Intel 8080 / Zilog Z80 Assembly Language](../threads/t/intel-8080-zilog-z80-assembly-language-8432.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8432) | 2025-09-07 | Adam Trionfo |
| ⭐ [ABQ User Group Meeting - Sat. Feb. 1, 2025](../threads/t/abq-user-group-meeting-sat-feb-1-2025-7673.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7673) | 2025-02-13 | Adam Trionfo |
| ⭐ [Loading video games from vinyl records \| ZX Spectrum Thompson Twins Adventure G](../threads/t/loading-video-games-from-vinyl-records-zx-spectrum-thompson--6549.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6549) | 2024-05-20 | Adam Trionfo |
| ⭐ [A Bluetooth Multicart... for the Astrocade?](../threads/t/a-bluetooth-multicart-for-the-astrocade-8675.md) | [8 💬](https://ts2068.groups.io/g/main/message/8675) | 2025-10-26 | Adam Trionfo |
| ⭐ [ts2068 - divMMC Future - Twister Board - 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) | [8 💬](https://ts2068.groups.io/g/main/message/334) | 2021-08-29 | Willie Jones |
| ⭐ [TS1510 Clone from Carl](../threads/t/ts1510-clone-from-carl-6724.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6724) | 2024-07-05 | andy |
| ⭐ [Timex/Sinclair Online User Group Meeting: Sunday, March 19](../threads/t/timex-sinclair-online-user-group-meeting-sunday-march-19-2996.md) | [6 💬](https://ts2068.groups.io/g/main/message/2996) | 2023-03-20 | David Anderson |
| ⭐ [Prices on Ebay](../threads/t/prices-on-ebay-2536.md) [↳ #2479](https://ts2068.groups.io/g/main/message/2479) | [6 💬](https://ts2068.groups.io/g/main/message/2536) | 2022-12-24 | Mark Scheck |
| ⭐ [BB-1 Control Module](../threads/t/bb-1-control-module-6143.md) [↳ #6145](https://ts2068.groups.io/g/main/message/6145) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6143) | 2024-02-22 | andy |
| ⭐ [TS 2068 RS-232 output from joystick port details](../threads/t/ts-2068-rs-232-output-from-joystick-port-details-5677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5677) | 2024-01-17 | qwertyfan2000 |
| ⭐ [2068 and pico info](../threads/t/2068-and-pico-info-5363.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5363) | 2024-01-15 | RichJ |
| ⭐ [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| ⭐ [RF to Composite converter](../threads/t/rf-to-composite-converter-2682.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2682) | 2023-01-18 | David Anderson |
| ⭐ [Zebra OS-64](../threads/t/zebra-os-64-455.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/455) | 2022-09-24 | Adam Trionfo |
| ⭐ [Interesting stuff on ftp.nvg.ntnu.no](../threads/t/interesting-stuff-on-ftp-nvg-ntnu-no-3554.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3554) | 2023-05-19 | David Anderson |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [3 screenshots](../threads/t/3-screenshots-9120.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9120) | 2026-03-24 | Gus Lahoski |
| ⭐ [Carl Miles](../threads/t/carl-miles-9068.md) | [3 💬](https://ts2068.groups.io/g/main/message/9068) | 2026-03-09 | RichJ |
| ⭐ [WOOHOO! A first-class GOTO statement!!](../threads/t/woohoo-a-first-class-goto-statement-2303.md) | [3 💬](https://ts2068.groups.io/g/main/message/2303) | 2022-11-11 | tbaaron |
| ⭐ [T/S 2068, 1500, and 1000 ML Programming and Interfacing Book](../threads/t/t-s-2068-1500-and-1000-ml-programming-and-interfacing-book-8719.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8719) | 2025-11-04 | Adam Trionfo |
| ⭐ ["Sinclair Survival" and ""Across the Pond" Timex Columns](../threads/t/sinclair-survival-and-across-the-pond-timex-columns-6024.md) | [3 💬](https://ts2068.groups.io/g/main/message/6024) | 2024-02-13 | Adam Trionfo |
| ⭐ [Zoom mtg Monday Dec 6 9pm EST](../threads/t/zoom-mtg-monday-dec-6-9pm-est-516.md) | [3 💬](https://ts2068.groups.io/g/main/message/516) | 2021-12-07 | David Anderson |
| ⭐ [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) [↳ #2992](https://ts2068.groups.io/g/main/message/2992) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| ⭐ [Retro computer fairs-Timex Sinclair presence](../threads/t/retro-computer-fairs-timex-sinclair-presence-2912.md) | [2 💬](https://ts2068.groups.io/g/main/message/2912) | 2023-02-26 | qwertyfan2000 |
| ⭐ [Timex Data-Link Watch](../threads/t/timex-data-link-watch-8939.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8939) | 2026-01-09 | Adam Trionfo |
| ⭐ [Paul DeMelto, TS1000 donations.](../threads/t/paul-demelto-ts1000-donations-4706.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4706) | 2023-11-04 | *** |
| ⭐ [A program modified by Willie](../threads/t/a-program-modified-by-willie-1163.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1163) | 2022-04-01 | David Anderson |
| ⭐ [What's new at TimexSinclair.com](../threads/t/what-s-new-at-timexsinclair-com-250.md) [↳ #243](https://ts2068.groups.io/g/main/message/243) | [2 💬](https://ts2068.groups.io/g/main/message/250) | 2021-07-21 | David Anderson |
| ⭐ Tape Archiving Ideas? | [1 💬](https://ts2068.groups.io/g/main/message/2659) | 2023-01-16 | Adam Trionfo |
| ⭐ Reminder: Timex/Sinclair Online User Group Meeting Monday Apr 1 | [1 💬](https://ts2068.groups.io/g/main/message/6414) | 2024-03-31 | David Anderson |
| ⭐ Addendum-to Danial Santos re; 2068 to monitor | [1 💬](https://ts2068.groups.io/g/main/message/8376) | 2025-08-02 | RichJ |
| ⭐ Event: Timex Sinclair User Group Meeting (Sunday afternoon) - Sunday, March 16,  | [1 💬](https://ts2068.groups.io/g/main/message/7819) | 2025-03-09 | Group Notification |
| ⭐ System Software Question STRMS & CHANS | [1 💬](https://ts2068.groups.io/g/main/message/4211) | 2023-08-25 | Michael A. Druckenmiller |
| ⭐ Andertone email list | [1 💬](https://ts2068.groups.io/g/main/message/3730) | 2023-06-06 | David Anderson |
| [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6932) | 2024-08-25 | josef.jelinek |
| [A sad day...](../threads/t/a-sad-day-23.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/23) | 2021-11-03 | Adam Trionfo |
| [Topics for Next Timex Sinclair Zoom Meeting (End-of-July?)](../threads/t/topics-for-next-timex-sinclair-zoom-meeting-end-of-july-242.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/242) | 2021-07-20 | Eduardo Fuentes |
| [Timex Sinclair key thing](../threads/t/timex-sinclair-key-thing-8542.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/8542) | 2025-10-30 | Joao Diogo Ramos |
| [New Member](../threads/t/new-member-267.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/267) | 2021-08-04 | willie46151 |
| [A Difficult Way to Load a BASIC Program](../threads/t/a-difficult-way-to-load-a-basic-program-9106.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9106) | 2026-03-26 | Adam Trionfo |
| [Timex Computer Club card!](../threads/t/timex-computer-club-card-5187.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/5187) | 2023-12-11 | David Anderson |
| [Spectrum Cart Conversions to T/S 2068?](../threads/t/spectrum-cart-conversions-to-t-s-2068-622.md) | [7 💬](https://ts2068.groups.io/g/main/message/622) | 2022-01-06 | Kevin Steinhaus |
| [A breakthrough!](../threads/t/a-breakthrough-3936.md) | [6 💬](https://ts2068.groups.io/g/main/message/3936) | 2023-06-30 | David Anderson |
| [Video of last night’s roup meeting](../threads/t/video-of-last-night-s-roup-meeting-434.md) [↳ #40](https://ts2068.groups.io/g/main/message/40) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/434) | 2021-11-04 | Bobby Avi |
| [books listed on the site](../threads/t/books-listed-on-the-site-3614.md) | [6 💬](https://ts2068.groups.io/g/main/message/3614) | 2023-05-25 | David Anderson |
| [TS1000 Display Question](../threads/t/ts1000-display-question-6911.md) | [4 💬](https://ts2068.groups.io/g/main/message/6911) | 2024-08-23 | Carlos M. Nunez, M.D. |
| [2026 Vintage Computer Fest attendance and coordination](../threads/t/2026-vintage-computer-fest-attendance-and-coordination-8798.md) | [4 💬](https://ts2068.groups.io/g/main/message/8798) | 2025-12-01 | David Anderson |
| [Oy, anutter strange Old piece](../threads/t/oy-anutter-strange-old-piece-6169.md) | [4 💬](https://ts2068.groups.io/g/main/message/6169) | 2024-02-24 | Paul Holmgren |
| [Missing Pages from T/S 2068 Personal Color Tech. Ref. Manual](../threads/t/missing-pages-from-t-s-2068-personal-color-tech-ref-manual-1457.md) | [4 💬](https://ts2068.groups.io/g/main/message/1457) | 2022-05-22 | Adam Trionfo |
| [When should you say battery and when should you say cell?](../threads/t/when-should-you-say-battery-and-when-should-you-say-cell-4889.md) | [4 💬](https://ts2068.groups.io/g/main/message/4889) | 2023-11-20 | John Mobley |
| [TS Online User Group Meeting Monday October 7](../threads/t/ts-online-user-group-meeting-monday-october-7-7139.md) | [4 💬](https://ts2068.groups.io/g/main/message/7139) | 2024-10-08 | David Anderson |
| [Westride 2050 modem](../threads/t/westride-2050-modem-3238.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3238) | 2023-04-22 | John Mobley |
| [ZX81 utilities](../threads/t/zx81-utilities-2800.md) | [3 💬](https://ts2068.groups.io/g/main/message/2800) | 2023-02-07 | Ryan Gray |
| [Timex Computer Holiday Programs](../threads/t/timex-computer-holiday-programs-8624.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8624) | 2025-10-20 | Adam Trionfo |
| [Bouncing Ball](../threads/t/bouncing-ball-1943.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1943) | 2022-09-06 | Adam Trionfo |
| [Thank You Paul and John](../threads/t/thank-you-paul-and-john-3577.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3577) | 2023-05-19 | David Anderson |
| [ZX81NU ZX81 clone](../threads/t/zx81nu-zx81-clone-7118.md) | [3 💬](https://ts2068.groups.io/g/main/message/7118) | 2024-10-02 | RichJ |
| [Sinclair ZX80/ZX81 Memory Map for ROM and ROM Checksum Calculator](../threads/t/sinclair-zx80-zx81-memory-map-for-rom-and-rom-checksum-calcu-2935.md) [↳ #2919](https://ts2068.groups.io/g/main/message/2919) | [2 💬](https://ts2068.groups.io/g/main/message/2935) | 2023-02-28 | John Mobley |
| [Mark your calendar: Danny Ross, Sunday Feb 19 2pm](../threads/t/mark-your-calendar-danny-ross-sunday-feb-19-2pm-2687.md) | [2 💬](https://ts2068.groups.io/g/main/message/2687) | 2023-01-18 | David Anderson |
| [Some TS1510 resources](../threads/t/some-ts1510-resources-5895.md) | [2 💬](https://ts2068.groups.io/g/main/message/5895) | 2024-02-07 | David Anderson |
| [A brief update](../threads/t/a-brief-update-2013.md) | [2 💬](https://ts2068.groups.io/g/main/message/2013) | 2022-09-22 | David Anderson |
| [Unbelievable facts](../threads/t/unbelievable-facts-8380.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8380) | 2025-08-07 | Ryan Gray |
| [Pinball cart for 2068](../threads/t/pinball-cart-for-2068-4714.md) [↳ #4262](https://ts2068.groups.io/g/main/message/4262) | [2 💬](https://ts2068.groups.io/g/main/message/4714) | 2023-11-04 | David Anderson |
| [Zoom meeting with Jeri Ellsworth](../threads/t/zoom-meeting-with-jeri-ellsworth-4708.md) | [2 💬](https://ts2068.groups.io/g/main/message/4708) | 2023-11-04 | David Anderson |
| [Instead of the WHAT IF how about WHAT IT DID and the Magic of Timex Sinclair Com](../threads/t/instead-of-the-what-if-how-about-what-it-did-and-the-magic-o-7901.md) | [2 💬](https://ts2068.groups.io/g/main/message/7901) | 2025-03-31 | Thomas Hynes |
| [.SNA Files with Spin Spectrum emulator](../threads/t/sna-files-with-spin-spectrum-emulator-3844.md) | [2 💬](https://ts2068.groups.io/g/main/message/3844) | 2023-06-20 | Adam Trionfo |
| [Okay 3rd time is a Power Supply](../threads/t/okay-3rd-time-is-a-power-supply-7154.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7154) | 2024-10-06 | Thomas Hynes |
| Reminder: User Group Meeting Monday July 1 | [1 💬](https://ts2068.groups.io/g/main/message/6719) | 2024-06-30 | David Anderson |
| spectrum ROM | [1 💬](https://ts2068.groups.io/g/main/message/6646) | 2024-06-15 | RichJ |
| [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-26 | Ryan Gray |
| [Blue Screen of Life](../threads/t/blue-screen-of-life-6502.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6502) | 2024-04-17 | Jay Carlson |
| PCB repair soldering/unsoldering techniques | [1 💬](https://ts2068.groups.io/g/main/message/5998) | 2024-02-11 | RichJ |
| TS Online User Group Meeting Monday August 4 | [1 💬](https://ts2068.groups.io/g/main/message/8358) | 2025-07-30 | David Anderson |
| 15 volt PS for TS2068 | [1 💬](https://ts2068.groups.io/g/main/message/1389) | 2022-05-04 | David Anderson |
| TS Online User Group Meeting Sunday March 16 | [1 💬](https://ts2068.groups.io/g/main/message/7826) | 2025-03-12 | David Anderson |
| Zebra Systems on TV in 1988 [↳ #715](https://ts2068.groups.io/g/main/message/715) | [1 💬](https://ts2068.groups.io/g/main/message/724) | 2022-02-08 | Adam Trionfo |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-27 | JEFFREY L BURRELL |
| Zoom mtg Monday Dec 20 | [1 💬](https://ts2068.groups.io/g/main/message/548) | 2021-12-12 | David Anderson |
| File Notifications #file-notice | [1 💬](https://ts2068.groups.io/g/main/message/7443) | 2024-12-13 | Group Notification |
| TS Online User Group Meeting Sunday December 15 | [1 💬](https://ts2068.groups.io/g/main/message/7420) | 2024-12-08 | David Anderson |
| Micropython versions and TS-Pico | [1 💬](https://ts2068.groups.io/g/main/message/7354) | 2024-11-29 | Ricardo Calcagno |
| [ZX Spectrum Question](../threads/t/zx-spectrum-question-6635.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6635) | 2024-06-15 | Claudius |
| [Hi-res program follow-up](../threads/t/hi-res-program-follow-up-9118.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9118) | 2026-03-25 | Gus Lahoski |
| [Screenshot](../threads/t/screenshot-9124.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9124) | 2026-03-24 | Gus Lahoski |
| [Screenshots of hi-res programs](../threads/t/screenshots-of-hi-res-programs-9123.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9123) | 2026-03-24 | Gus Lahoski |