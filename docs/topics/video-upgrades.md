# Video upgrades (composite, RGB, HDMI)

*Video output and upgrades — composite, RGB, S-video, VGA, HDMI mods, monitors, PAL/NTSC issues.*

**77 threads · 528 messages · 2021-07-19 → 2026-04-29**

Video output is one of the most-revisited topics in the group, because the stock Timex/Sinclair machines all look bad on modern displays. The recurring problems are well understood: the TS1000/ZX81/TS1500 only output RF (no composite by default), modern digital-only TVs can't tune the analog RF signal at all, and the TS2068's composite/RF is notoriously "jumpy/blotchy" out of the box. The first-line answers are equally settled. For the 1K/16K machines you add a composite mod (Ingo Schmied's well-known composite-mod page, Scott Gilson's eBay composite boards, or the ZX-Wespi/ZX-Wespi-Nano family Carl Miles works on); note the TS1500 needs the same mod as the TS1000 and comes in many board revisions (7+), so results vary by board and monitor. For the TS2068, the single most-repeated fix is power-supply surgery that also cleans up the video: replace the weak 78L12 with a 78M12 (or R-78E5/modern switching regulators like TRACO/RECOM for the 5V section), which markedly improves composite and RF. David Anderson's timexsinclair.com article and YouTube video document this.

For going beyond composite to RGB/HDMI, the consensus path uses the SCLD's native digital RGB output. David Anderson sells an RGB-to-HDMI board (andertone.com) that, combined with a modified 9-pin DIN cable and a Sega Genesis-to-HDMI adapter, drives HDMI monitors or a Commodore 1084S directly; Adam Trionfo and others confirmed it works and looks "crystal clear." The key caveat, raised repeatedly, is that the 2068's RGB lines do NOT carry the BRIGHT/intensity bit (it isn't exposed on the expansion bus), so you lose the 8 half-bright colors going this route. The workaround is a YUV-to-RGB converter (the SCLD outputs YUV, like the TI TMS9928A), which preserves bright color; David/Carl built and shared Pera Putnik / piters.tripod.com YUV-to-RGB PCBs (LM1881-based) for testing. The tms-rgb.com board (designed for TI 99/4A) was also explored as a ~$25 internal mod that filters video noise but requires opening the case.

The most ambitious project is Jeff Burrell's FPGA/Pico video board (PicoVideo, sold via andertone.com). It snoops the expansion bus for writes to TS2068 video RAM, mirrors them into FPGA video memory, and outputs clean line-doubled 640x480 VGA. It supports standard and enhanced TS graphics modes, an 80x25 text mode, ULAplus, and HiRes modes. Note it outputs 60Hz VGA only (some VGA monitors won't sync higher rates, and monitors can't up-convert the refresh). Other notable hardware: Paul Farrow's Chroma80/Chroma81/Spectra SCART interfaces add per-character color (often sold out); Alvaro Lopes's reverse-engineered TC2068/TC2048 SCLD recreated on a Xilinx CPLD, released by the LOAD ZX Museum under Creative Commons.

Still-open / practical notes for newcomers: there's no single CRT or LCD that works well with every machine and mod, so monitor choice is trial-and-error; an LCD's high refresh rate doesn't help a 60Hz source. Adam Trionfo flagged a real accessibility concern (photosensitive epilepsy) with slow-refresh CRTs and 60Hz screens. On the 2068's extended/64-column video: the SCLD hardware modes are always present (no cartridge required), but BASIC won't drive them by default — you need software written for it (OS-64 cartridge for seamless 64-column BASIC, or Mscript/Tasword), and naively doing OUT 255,62 just shows garbage system RAM on screen.

## Key threads

- [A glorious day!](../threads/t/a-glorious-day-66.md) ([#66 on groups.io](https://ts2068.groups.io/g/main/message/66)) — Real-world confirmation that the RGB->S-video mod transforms 2068 output, plus David's canonical TS2068 power-supply video fix (78L12->78M12, 7805/TRACO/RECOM regulators).
- [RGB Video Upgrade/Adapter for T/S 2068](../threads/t/rgb-video-upgrade-adapter-for-t-s-2068-504.md) ([#504 on groups.io](https://ts2068.groups.io/g/main/message/504)) — The go-to recipe: David's andertone RGB-to-HDMI board + modified 9-pin DIN cable + Sega Genesis HDMI adapter, and how to wire it to a Commodore 1084S.
- [My New 2068 Toys/RGB Monitor Adapter Works - Hooray!](../threads/t/my-new-2068-toys-rgb-monitor-adapter-works-hooray-530.md) ([#530 on groups.io](https://ts2068.groups.io/g/main/message/530)) — Documents the RGB-to-HDMI adapter working great, and surfaces the key limitation that RGB drops the intensity/BRIGHT bit (not on the expansion bus).
- [YUV to RGB conversion PCB from David...](../threads/t/yuv-to-rgb-conversion-pcb-from-david-5594.md) ([#5594 on groups.io](https://ts2068.groups.io/g/main/message/5594)) — Explains why YUV-to-RGB (LM1881-based) is preferred over plain RGB: it preserves the TS2068 BRIGHT colors that RGB-to-HDMI boards lose.
- [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) ([#306 on groups.io](https://ts2068.groups.io/g/main/message/306)) — Origin of Jeff Burrell's FPGA bus-snooping video board (later the PicoVideo), generating clean line-doubled VGA without internal soldering.
- [Potential full color video solution](../threads/t/potential-full-color-video-solution-386.md) ([#386 on groups.io](https://ts2068.groups.io/g/main/message/386)) — Introduces the tms-rgb.com board (TMS9928A/SCLD YUV) as a ~$25 internal mod that filters video noise, with a clip-on no-solder install goal.
- [Composite TVs and Monitors](../threads/t/composite-tvs-and-monitors-5508.md) ([#5508 on groups.io](https://ts2068.groups.io/g/main/message/5508)) — Settles common 1K-machine questions: TS1500 needs the same composite mod as TS1000, board revisions vary widely, and no single monitor suits every mod.
- [Sinclair ZX80 and the Chroma80](../threads/t/sinclair-zx80-and-the-chroma80-6152.md) ([#6152 on groups.io](https://ts2068.groups.io/g/main/message/6152)) — Covers Paul Farrow's Chroma80/Chroma81/Spectra SCART color interfaces for the ZX80/ZX81/Spectrum family (with RAM and cartridge features).

## All threads (77)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) 📎 | [36 💬](https://ts2068.groups.io/g/main/message/306) | 2022-05-23 | JEFFREY L BURRELL |
| ⭐ [Regarding Improving Stock Video](../threads/t/regarding-improving-stock-video-1953.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/1953) | 2023-01-15 | Frederic Freakazoid |
| ⭐ [My New 2068 Toys/RGB Monitor Adapter Works - Hooray!](../threads/t/my-new-2068-toys-rgb-monitor-adapter-works-hooray-530.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/530) | 2024-05-17 | Adam Trionfo |
| ⭐ [Interesting announcements from last night’s Load ZX Museum livestream](../threads/t/interesting-announcements-from-last-night-s-load-zx-museum-l-4623.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4623) | 2023-11-03 | David Anderson |
| ⭐ [YUV to RGB conversion PCB from David...](../threads/t/yuv-to-rgb-conversion-pcb-from-david-5594.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/5594) | 2024-01-14 | Carl Miles |
| ⭐ [Potential full color video solution](../threads/t/potential-full-color-video-solution-386.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/386) | 2021-10-27 | David Anderson |
| ⭐ [Video Board Update](../threads/t/video-board-update-3253.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3253) | 2023-05-16 | JEFFREY L BURRELL |
| ⭐ [Sinclair ZX80 and the Chroma80](../threads/t/sinclair-zx80-and-the-chroma80-6152.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/6152) | 2024-03-30 | Carl Miles |
| ⭐ [A glorious day!](../threads/t/a-glorious-day-66.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/66) | 2022-03-31 | Adam Trionfo |
| ⭐ [Terminator 1000 - batery powered Timex 1000](../threads/t/terminator-1000-batery-powered-timex-1000-6703.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6703) | 2024-07-01 | Greg Skuza |
| ⭐ [Composite TVs and Monitors](../threads/t/composite-tvs-and-monitors-5508.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5508) | 2024-01-17 | andy@gilabroadband.com |
| ⭐ [TS 2068 Extended Video Display Option: I will only ask ONCE but I think I know t](../threads/t/ts-2068-extended-video-display-option-i-will-only-ask-once-b-8918.md) | [11 💬](https://ts2068.groups.io/g/main/message/8918) | 2026-01-08 | Thomas Hynes |
| ⭐ [T/S Video Board/Monitor Questions](../threads/t/t-s-video-board-monitor-questions-8706.md) | [11 💬](https://ts2068.groups.io/g/main/message/8706) | 2025-10-31 | Adam Trionfo |
| ⭐ [Hardware help?](../threads/t/hardware-help-2852.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/2852) | 2023-02-25 | David Anderson |
| ⭐ [Timex/Sinclair 1000 RF out to TV](../threads/t/timex-sinclair-1000-rf-out-to-tv-2470.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/2470) | 2022-12-22 | Ryan Gray |
| ⭐ [Wide video modes](../threads/t/wide-video-modes-8416.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8416) | 2025-08-28 | David Anderson |
| ⭐ [RGB Video Upgrade/Adapter for T/S 2068](../threads/t/rgb-video-upgrade-adapter-for-t-s-2068-504.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/504) | 2021-12-03 | Adam Trionfo |
| ⭐ [ZX-Wespi-Nano project](../threads/t/zx-wespi-nano-project-8677.md) | [9 💬](https://ts2068.groups.io/g/main/message/8677) | 2025-11-18 | larry lorenson |
| ⭐ [Chroma81](../threads/t/chroma81-8285.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/8285) | 2025-07-29 | Floppy Days Podcast - Ra |
| ⭐ [TS2068: R69 value in composite video output circuit?](../threads/t/ts2068-r69-value-in-composite-video-output-circuit-4013.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/4013) | 2023-08-24 | Brett Hallen |
| ⭐ [Testing my new TSPico and VGA video cards](../threads/t/testing-my-new-tspico-and-vga-video-cards-6687.md) | [7 💬](https://ts2068.groups.io/g/main/message/6687) | 2024-06-26 | JEFFREY L BURRELL |
| ⭐ [T/S 2068 Composite to HDMI Problems](../threads/t/t-s-2068-composite-to-hdmi-problems-2020.md) | [7 💬](https://ts2068.groups.io/g/main/message/2020) | 2022-09-23 | Adam Trionfo |
| ⭐ [To: Daniel Santos.](../threads/t/to-daniel-santos-8372.md) | [7 💬](https://ts2068.groups.io/g/main/message/8372) | 2025-08-03 | RichJ |
| ⭐ [Video inverter for TS1000](../threads/t/video-inverter-for-ts1000-6640.md) | [6 💬](https://ts2068.groups.io/g/main/message/6640) | 2024-06-14 | Greg Skuza |
| ⭐ [Yet another attempt at getting decent video](../threads/t/yet-another-attempt-at-getting-decent-video-2033.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2033) | 2022-11-06 | David Anderson |
| ⭐ [Connect TS2068 to monitor](../threads/t/connect-ts2068-to-monitor-8365.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8365) | 2025-08-01 | Daniel Santos |
| ⭐ [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| ⭐ [Hi-Res Upgrade](../threads/t/hi-res-upgrade-7815.md) | [4 💬](https://ts2068.groups.io/g/main/message/7815) | 2025-03-09 | larry lorenson |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [TC2048 Hi-Resolution Graphics](../threads/t/tc2048-hi-resolution-graphics-9115.md) | [3 💬](https://ts2068.groups.io/g/main/message/9115) | 2026-03-24 | Gus Lahoski |
| ⭐ [ZX-Wespi Nano Project - Replaces the RF Modulator and brings VGA Video and Netwo](../threads/t/zx-wespi-nano-project-replaces-the-rf-modulator-and-brings-v-8672.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8672) | 2025-10-24 | Carl Miles |
| ⭐ [RGB adapter audio](../threads/t/rgb-adapter-audio-7758.md) | [3 💬](https://ts2068.groups.io/g/main/message/7758) | 2025-02-12 | Ryan Gray |
| ⭐ [No video output on my 2068.](../threads/t/no-video-output-on-my-2068-7557.md) | [3 💬](https://ts2068.groups.io/g/main/message/7557) | 2025-01-20 | Christian Mann |
| ⭐ [TS1500 composite video output](../threads/t/ts1500-composite-video-output-3012.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3012) | 2023-03-20 | Claudius |
| ⭐ [ZX81 video including pseudo hires, true hires (wrx), and rampack mod](../threads/t/zx81-video-including-pseudo-hires-true-hires-wrx-and-rampack-2671.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2671) | 2023-01-17 | Tim H |
| ⭐ [Digital ZX81/TS1000 back porch mod for 2C184 or earlier ULA](../threads/t/digital-zx81-ts1000-back-porch-mod-for-2c184-or-earlier-ula-9061.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9061) | 2026-03-04 | RichJ |
| ⭐ [Getting the BRIGHT signal](../threads/t/getting-the-bright-signal-331.md) | [2 💬](https://ts2068.groups.io/g/main/message/331) | 2021-08-24 | David Anderson |
| ⭐ Z88DK Compiler Switches For Display Modes | [1 💬](https://ts2068.groups.io/g/main/message/3729) | 2023-06-05 | JEFFREY L BURRELL |
| [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| [Found a Timex Sinclair 2068](../threads/t/found-a-timex-sinclair-2068-7073.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/7073) | 2024-10-02 | Thomas Hynes |
| [ZX81 and TS1000 on Adrian’s Digital Basement](../threads/t/zx81-and-ts1000-on-adrian-s-digital-basement-7913.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7913) | 2025-04-07 | Timothy Swenson |
| [Hi-Color Frogger?](../threads/t/hi-color-frogger-8789.md) | [7 💬](https://ts2068.groups.io/g/main/message/8789) | 2025-11-30 | Joao Encarnado |
| [retro TV/Monitor](../threads/t/retro-tv-monitor-6108.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6108) | 2024-02-22 | Paul Holmgren |
| [RGB / HDMI for 1000 / 1500](../threads/t/rgb-hdmi-for-1000-1500-1944.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1944) | 2022-09-05 | Carl Miles |
| [My 2068 and MC-10](../threads/t/my-2068-and-mc-10-7977.md) | [6 💬](https://ts2068.groups.io/g/main/message/7977) | 2025-04-28 | Christian Mann |
| [TS1000 Composite mod](../threads/t/ts1000-composite-mod-279.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/279) | 2021-08-04 | Jonathan Toy |
| [Two-Person Timex User Group Meeting](../threads/t/two-person-timex-user-group-meeting-8689.md) | [5 💬](https://ts2068.groups.io/g/main/message/8689) | 2025-10-30 | Adam Trionfo |
| [Composite Video with and without reverse video on a ZX81](../threads/t/composite-video-with-and-without-reverse-video-on-a-zx81-3209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3209) | 2023-04-20 | John Mobley |
| [TS1000 Display Question](../threads/t/ts1000-display-question-6911.md) | [4 💬](https://ts2068.groups.io/g/main/message/6911) | 2024-08-23 | Carlos M. Nunez, M.D. |
| [TV Brands or RF to Composite Converter](../threads/t/tv-brands-or-rf-to-composite-converter-2787.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2787) | 2023-02-03 | John Mobley |
| [RF to Composite converter](../threads/t/rf-to-composite-converter-2682.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2682) | 2023-01-18 | David Anderson |
| [Romantic Robot Videoface](../threads/t/romantic-robot-videoface-2014.md) | [4 💬](https://ts2068.groups.io/g/main/message/2014) | 2022-09-22 | David Anderson |
| [HDMI out with TS Pico](../threads/t/hdmi-out-with-ts-pico-5184.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5184) | 2023-12-10 | Floppy Days Podcast - Ra |
| [Pico Video Question, Issue Any thoughts?](../threads/t/pico-video-question-issue-any-thoughts-7897.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7897) | 2025-03-31 | Thomas Hynes |
| [Multiple video monitor output](../threads/t/multiple-video-monitor-output-7423.md) | [4 💬](https://ts2068.groups.io/g/main/message/7423) | 2024-12-10 | qwertyfan2000 |
| [Hi-res program follow-up](../threads/t/hi-res-program-follow-up-9118.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9118) | 2026-03-25 | Gus Lahoski |
| [Did something stupid with TS2068 Extender and Twister/ROM/HDMI card](../threads/t/did-something-stupid-with-ts2068-extender-and-twister-rom-hd-5959.md) | [3 💬](https://ts2068.groups.io/g/main/message/5959) | 2024-02-09 | Dennis.g.brown@gmail.com |
| [zx wespi board](../threads/t/zx-wespi-board-7791.md) | [3 💬](https://ts2068.groups.io/g/main/message/7791) | 2025-03-11 | larry lorenson |
| [T/S 2068 Color Palette Comparison](../threads/t/t-s-2068-color-palette-comparison-617.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/617) | 2022-01-05 | Adam Trionfo |
| [Hi-Res on T/S 1500](../threads/t/hi-res-on-t-s-1500-3558.md) | [3 💬](https://ts2068.groups.io/g/main/message/3558) | 2023-05-19 | Adam Trionfo |
| [SCREEN$ to DEFB](../threads/t/screen-to-defb-9131.md) | [2 💬](https://ts2068.groups.io/g/main/message/9131) | 2026-03-26 | Gus Lahoski |
| [Paul DeMelto, TS1000 donations.](../threads/t/paul-demelto-ts1000-donations-4706.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4706) | 2023-11-03 | *** |
| [PAL Software on my T/S 2068](../threads/t/pal-software-on-my-t-s-2068-676.md) | [2 💬](https://ts2068.groups.io/g/main/message/676) | 2022-01-22 | Adam Trionfo |
| [2068 Power supply mod - Dave's U-Tube video](../threads/t/2068-power-supply-mod-dave-s-u-tube-video-3842.md) | [2 💬](https://ts2068.groups.io/g/main/message/3842) | 2023-06-20 | Willie Jones |
| [Reminder: Zoom TS User Group Meeting 9pm EST](../threads/t/reminder-zoom-ts-user-group-meeting-9pm-est-431.md) | [2 💬](https://ts2068.groups.io/g/main/message/431) | 2021-11-01 | David Anderson |
| [ZX-VGA-JOY Compatibility with TS2068](../threads/t/zx-vga-joy-compatibility-with-ts2068-7351.md) | [2 💬](https://ts2068.groups.io/g/main/message/7351) | 2024-11-28 | Patrick Leclerc |
| issues with HDMI | [1 💬](https://ts2068.groups.io/g/main/message/6951) | 2024-08-21 | Floppy Days Podcast - Ra |
| TS 2068 Personal Color Computer Video Interface | [1 💬](https://ts2068.groups.io/g/main/message/6501) | 2024-04-16 | Jay Carlson |
| Raspberry Pi Pico RGB to VGA converter | [1 💬](https://ts2068.groups.io/g/main/message/8623) | 2025-10-20 | David Anderson |
| RGB - Solid Display for Programming! | [1 💬](https://ts2068.groups.io/g/main/message/1486) | 2022-05-19 | Adam Trionfo |
| [Moire Patterns Program](../threads/t/moire-patterns-program-1388.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1388) | 2022-05-03 | Adam Trionfo |
| RGB adapter | [1 💬](https://ts2068.groups.io/g/main/message/543) | 2021-12-11 | Willie Jones |
| A tape/video solution for the ZX81 that may apply to the 2068 | [1 💬](https://ts2068.groups.io/g/main/message/258) | 2021-07-19 | David Anderson |
| [3 screenshots](../threads/t/3-screenshots-9120.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9120) | 2026-03-24 | Gus Lahoski |
| spectrum ROM | [1 💬](https://ts2068.groups.io/g/main/message/6646) | 2024-06-14 | RichJ |
| [Screenshot](../threads/t/screenshot-9124.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9124) | 2026-03-24 | Gus Lahoski |
| [Screenshots of hi-res programs](../threads/t/screenshots-of-hi-res-programs-9123.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9123) | 2026-03-24 | Gus Lahoski |