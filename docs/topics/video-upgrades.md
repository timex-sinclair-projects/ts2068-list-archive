# Video upgrades (composite, RGB, HDMI)

*Video output and upgrades — composite, RGB, S-video, VGA, HDMI mods, monitors, PAL/NTSC issues.*

**152 threads · 1386 messages · 2002-08-05 → 2026-11-01**

The group's main finding about the 2068's video is that its poor picture comes mostly from the power supply, not the video circuit. In 2008 Adam Trionfo asked for help with a blurry composite picture. In 2009 Vsevolod (vbtinfo) found switching pulses from the internal 5V switching supply on the +5V line, and saw that the SCLD (U3) was very sensitive to them. His fix was a separate 7805 regulator feeding the SCLD at the pad near pin 43, and he uploaded it to the files area as the 2068 video mod. A related 5V supply mod followed later. That work became the guide on David Anderson's site and his YouTube video. In 2022 Frederic Freakazoid worked through the guide on four machines and asked which 7812 to use, where the R-78E5 switching regulator goes, and whether 4.82V on the 5V rail was in spec. David pointed out along the way that the hiss in the 2068 audio comes from the op amp sitting on the same power-supply chip. Eduardo Fuentes showed Adam how to adjust the color pots (a small turn changes the colors a lot). He also explained that BRIGHT darkens black on Timex machines but not on Spectrums, which is why Manic Miner sprites look boxed.

For modern displays, most members use RGB. David sells an RGB adapter that feeds a Sega Genesis HDMI cable, and Adam found it crystal clear compared with composite, using Eduardo's colortest program to compare them. Carl Miles confirmed that the RGB path drops BRIGHT, because the TS2068 SCLD exposes only RGB and not the intensity signal. Claudius explained that the Portuguese TC2068 puts out RGBI, and that a PAL TS2068 needs a 14.112MHz crystal to run at 60Hz. Paulo Leite converted a black TC2068 to NTSC by moving two jumpers and changing the crystal. To keep BRIGHT, Eduardo considered sampling the SCLD or decoding the YUV signal, and Richard Atkinson explained how the Spectrum and TS2068 luminance (Y) signals differ. David built a YUV-to-RGB prototype board from Pera Putnik's schematic, which Carl finished in 2024. It preserves BRIGHT, but it means soldering inside the machine at the LM1889.

Several replacement approaches came up. In 2021 Jeff Burrell proposed an FPGA board on the expansion bus that mirrors video RAM writes and outputs VGA. Members pointed him to ZX-VGA-JOY, ZX-HD, ULAplus and the RGB2HDMI Pi Zero. Adam later reported that the early FPGA video board shows only eight colors, but that OS-64 works great on it. The later PicoVideo board added audio out. In 2015 Luis Antoniosi built an S-video amplifier and was working on RGB through a GBS8200. In 2023 Álvaro Lopes at the Load ZX Museum recreated the TC2048/2068 SCLD in a CPLD as a drop-in replacement, which led David to ask whether analog video is still needed at all. On the TS1000, Adam's ZX8-CCB composite mod failed with very hot NAND gates, and John Mobley found his ZX80's RF on UHF channel 35 or so. Several threads ended up here by drifting from something else, among them Spectrum ROM swaps, Carl's ZX Spectrum repair (where Greg Skuza wondered about an NTSC crystal), a Christmas chiptune video and Charlie Day's ROM alpha with ULAPlus.

## Key threads

- [Video Blurry; was: TS 2068 - Sound/Hissing Problem](https://ts2068.groups.io/g/main/message/1841) ([#1841 on groups.io](https://ts2068.groups.io/g/main/message/1841)) — Vsevolod's diagnosis that 5V switching noise reaches the SCLD, and the fix of giving U3 its own 7805, which most later video mods build on.
- [Regarding Improving Stock Video](https://ts2068.groups.io/g/main/message/1178) ([#1178 on groups.io](https://ts2068.groups.io/g/main/message/1178)) — A hands-on run through the published video and power mod, including regulator choice, pin 5 voltage, 5V rail tolerance, and why the audio hisses.
- [My New 2068 Toys/RGB Monitor Adapter Works - Hooray!](https://ts2068.groups.io/g/main/message/661) ([#661 on groups.io](https://ts2068.groups.io/g/main/message/661)) — The RGB adapter plus Genesis HDMI cable compared against composite with a color test program, and later notes on monitors.
- [A sad day...](https://ts2068.groups.io/g/main/message/1513) ([#1513 on groups.io](https://ts2068.groups.io/g/main/message/1513)) — Carl confirms the HDMI/RGB converter gives a rock-steady picture but loses BRIGHT colors.
- [YUV to RGB conversion PCB from David...](https://ts2068.groups.io/g/main/message/786) ([#786 on groups.io](https://ts2068.groups.io/g/main/message/786)) — A prototype that keeps BRIGHT by deriving RGB from the YUV signals, with notes on its source schematic and the soldering it requires.
- [Topics for Next Timex Sinclair Zoom Meeting (End-of-July?)](https://ts2068.groups.io/g/main/message/1539) ([#1539 on groups.io](https://ts2068.groups.io/g/main/message/1539)) — Eduardo's options for adding BRIGHT to RGB, and Richard Atkinson's explanation of how the Spectrum and TS2068 Y signals differ.
- [Interesting announcements from last night’s Load ZX Museum livestream](https://ts2068.groups.io/g/main/message/884) ([#884 on groups.io](https://ts2068.groups.io/g/main/message/884)) — Álvaro Lopes' drop-in CPLD replacement for the SCLD, and Claudius on TC2068 RGBI versus TS2068 RGB.
- [Video Upgrade Board for TS2068](https://ts2068.groups.io/g/main/message/1355) ([#1355 on groups.io](https://ts2068.groups.io/g/main/message/1355)) — Jeff Burrell's FPGA VGA board proposal, with pointers to ZX-VGA-JOY, ZX-HD and ULAplus.
- [Inspired to Play the 2068](https://ts2068.groups.io/g/main/message/1595) ([#1595 on groups.io](https://ts2068.groups.io/g/main/message/1595)) — Adjusting the color pots, and why BRIGHT black differs between Timex and Spectrum machines.
- [NTSC Spectrum](https://ts2068.groups.io/g/main/message/1859) ([#1859 on groups.io](https://ts2068.groups.io/g/main/message/1859)) — The search for NTSC Spectrums, and how to convert a TC2068 to 60Hz with jumpers and a new crystal.
- [Twister w/ ROM](https://ts2068.groups.io/g/main/message/1640) ([#1640 on groups.io](https://ts2068.groups.io/g/main/message/1640)) — Luis Antoniosi's S-video amplifier and his RGB/GBS8200 experiments.
- [ABQ User Group "Meeting" - Sat. Feb. 25, 2023](https://ts2068.groups.io/g/main/message/1053) ([#1053 on groups.io](https://ts2068.groups.io/g/main/message/1053)) — Drifts into the failure of a ZX8-CCB composite mod in a TS1000.

## All threads (152)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum ROM in TS2068](../threads/t/zx-spectrum-rom-in-ts2068-1001052.md) 📎 | [75 💬](https://archive.org/details/ts2068messages) | 2006-12-13 | Timex |
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [NTSC Spectrum](../threads/t/ntsc-spectrum-1002185.md) 📎 | [50 💬](https://archive.org/details/ts2068messages) | 2009-06-10 | zxbruno |
| ⭐ ["64 Column Mode Support" from T/S BASIC; was: New Timex documents uploaded](../threads/t/64-column-mode-support-from-t-s-basic-was-new-timex-document-4481.md) [↳ #5048](https://ts2068.groups.io/g/main/message/5048) 📎 | [49 💬](https://ts2068.groups.io/g/main/message/4481) | 2023-11-30 | Adam Trionfo |
| ⭐ [ABQ User Group "Meeting" - Sat. Feb. 25, 2023](../threads/t/abq-user-group-meeting-sat-feb-25-2023-2936.md) [↳ #2992](https://ts2068.groups.io/g/main/message/2992) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/2936) | 2023-05-16 | Adam Trionfo |
| ⭐ [Video Upgrade Board for TS2068](../threads/t/video-upgrade-board-for-ts2068-306.md) 📎 | [36 💬](https://ts2068.groups.io/g/main/message/306) | 2022-05-23 | JEFFREY L BURRELL |
| ⭐ [Regarding Improving Stock Video](../threads/t/regarding-improving-stock-video-1953.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/1953) | 2023-01-15 | Frederic Freakazoid |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) [↳ #6145](https://ts2068.groups.io/g/main/message/6145) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [Timex hi-resolution modes - CP/M](../threads/t/timex-hi-resolution-modes-cp-m-1001820.md) | [27 💬](https://archive.org/details/ts2068messages) | 2008-05-19 | M. Emrah Oral |
| ⭐ [Switchable Timex Sinclair 2068 ROM modification](../threads/t/switchable-timex-sinclair-2068-rom-modification-1003483.md) [↳](../threads/t/switchable-timex-sinclair-2068-rom-modification-1003483.md) 📎 | [26 💬](https://archive.org/details/ts2068messages) | 2019-06-23 | Richard Atkinson |
| ⭐ [My New 2068 Toys/RGB Monitor Adapter Works - Hooray!](../threads/t/my-new-2068-toys-rgb-monitor-adapter-works-hooray-530.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/530) | 2024-05-17 | Adam Trionfo |
| ⭐ [Video Blurry; was: TS 2068 - Sound/Hissing Problem](../threads/t/video-blurry-was-ts-2068-sound-hissing-problem-1001405.md) | [24 💬](https://archive.org/details/ts2068messages) | 2009-09-16 | Richard Atkinson |
| ⭐ [New TimexSinclair ROM - Alpha test](../threads/t/new-timexsinclair-rom-alpha-test-9721.md) [↳ #9757](https://ts2068.groups.io/g/main/message/9757) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/9721) | 2026-08-27 | Charlie Day |
| ⭐ [Topics for Next Timex Sinclair Zoom Meeting (End-of-July?)](../threads/t/topics-for-next-timex-sinclair-zoom-meeting-end-of-july-242.md) [↳ #243](https://ts2068.groups.io/g/main/message/243) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/242) | 2021-07-20 | Eduardo Fuentes |
| ⭐ [Inspired to Play the 2068](../threads/t/inspired-to-play-the-2068-1003902.md) [↳](../threads/t/inspired-to-play-the-2068-1003902.md) 📎 | [20 💬](https://archive.org/details/ts2068messages) | 2017-04-14 | Adam Trionfo |
| ⭐ [Twister w/ ROM](../threads/t/twister-w-rom-1003604.md) [↳](../threads/t/twister-w-rom-1003604.md) | [19 💬](https://archive.org/details/ts2068messages) | 2015-04-06 | david |
| ⭐ [Interesting announcements from last night’s Load ZX Museum livestream](../threads/t/interesting-announcements-from-last-night-s-load-zx-museum-l-4623.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4623) | 2023-11-03 | David Anderson |
| ⭐ [YUV to RGB conversion PCB from David...](../threads/t/yuv-to-rgb-conversion-pcb-from-david-5594.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/5594) | 2024-01-14 | Carl Miles |
| ⭐ [Video Board Update](../threads/t/video-board-update-3253.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/3253) | 2023-05-16 | JEFFREY L BURRELL |
| ⭐ [Potential full color video solution](../threads/t/potential-full-color-video-solution-386.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/386) | 2021-10-27 | David Anderson |
| ⭐ [TS 2068 Video Problem](../threads/t/ts-2068-video-problem-1003422.md) | [15 💬](https://archive.org/details/ts2068messages) | 2013-04-28 | mark_ull |
| ⭐ [Sinclair ZX80 and the Chroma80](../threads/t/sinclair-zx80-and-the-chroma80-6152.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/6152) | 2024-03-30 | Carl Miles |
| ⭐ [A glorious day!](../threads/t/a-glorious-day-66.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/66) | 2022-03-31 | Adam Trionfo |
| ⭐ [TS2068 RGB](../threads/t/ts2068-rgb-1003849.md) 📎 | [14 💬](https://archive.org/details/ts2068messages) | 2016-10-08 | Eduardo Fuentes |
| ⭐ [2068 Video (color) problem...](../threads/t/2068-video-color-problem-1000826.md) | [14 💬](https://archive.org/details/ts2068messages) | 2005-12-12 | Φοίβος Ρ. Ντόκος |
| ⭐ [Hello and S-video mod for TS2068](../threads/t/hello-and-s-video-mod-for-ts2068-1004008.md) 📎 | [13 💬](https://archive.org/details/ts2068messages) | 2018-10-08 | rowokii |
| ⭐ [RGB Video](../threads/t/rgb-video-1001705.md) | [13 💬](https://archive.org/details/ts2068messages) | 2008-02-29 | Adam Trionfo |
| ⭐ [Terminator 1000 - batery powered Timex 1000](../threads/t/terminator-1000-batery-powered-timex-1000-6703.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6703) | 2024-07-01 | Greg Skuza |
| ⭐ [Composite TVs and Monitors](../threads/t/composite-tvs-and-monitors-5508.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/5508) | 2024-01-17 | andy |
| ⭐ [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| ⭐ [TS 2068 on a modern cable ready TV](../threads/t/ts-2068-on-a-modern-cable-ready-tv-1001252.md) | [11 💬](https://archive.org/details/ts2068messages) | 2007-03-29 | Ronald H. Provost |
| ⭐ [TS1500 refirb](../threads/t/ts1500-refirb-9883.md) | [11 💬](https://ts2068.groups.io/g/main/message/9883) | 2026-09-29 | Joe VandeZande |
| ⭐ [RGB Adapter for T/S 2068](../threads/t/rgb-adapter-for-t-s-2068-1003205.md) 📎 | [11 💬](https://archive.org/details/ts2068messages) | 2012-03-10 | Rod H |
| ⭐ [TS 2068 Extended Video Display Option: I will only ask ONCE but I think I know t](../threads/t/ts-2068-extended-video-display-option-i-will-only-ask-once-b-8918.md) | [11 💬](https://ts2068.groups.io/g/main/message/8918) | 2026-01-08 | Thomas Hynes |
| ⭐ [T/S Video Board/Monitor Questions](../threads/t/t-s-video-board-monitor-questions-8706.md) | [11 💬](https://ts2068.groups.io/g/main/message/8706) | 2025-10-31 | Adam Trionfo |
| ⭐ [TS 2068 - VGA](../threads/t/ts-2068-vga-1002761.md) | [11 💬](https://archive.org/details/ts2068messages) | 2011-01-01 | mauricio_impallari |
| ⭐ [Hardware help?](../threads/t/hardware-help-2852.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/2852) | 2023-02-25 | David Anderson |
| ⭐ [Timex/Sinclair 1000 RF out to TV](../threads/t/timex-sinclair-1000-rf-out-to-tv-2470.md) [↳ #2479](https://ts2068.groups.io/g/main/message/2479) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/2470) | 2022-12-22 | Ryan Gray |
| ⭐ [Wide video modes](../threads/t/wide-video-modes-8416.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8416) | 2025-08-28 | David Anderson |
| ⭐ [More on CGA](../threads/t/more-on-cga-1001721.md) | [10 💬](https://archive.org/details/ts2068messages) | 2008-03-03 | Fred |
| ⭐ [RGB Video Upgrade/Adapter for T/S 2068](../threads/t/rgb-video-upgrade-adapter-for-t-s-2068-504.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/504) | 2021-12-03 | Adam Trionfo |
| ⭐ [TS2068: R69 value in composite video output circuit?](../threads/t/ts2068-r69-value-in-composite-video-output-circuit-4013.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/4013) | 2023-08-24 | Brett Hallen |
| ⭐ [TS 2068 Edge Connector Source / Advice for RGB Connection](../threads/t/ts-2068-edge-connector-source-advice-for-rgb-connection-1001437.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-01-07 | Adam Trionfo |
| ⭐ [T/S 2068 Composite to HDMI Problems](../threads/t/t-s-2068-composite-to-hdmi-problems-2020.md) | [7 💬](https://ts2068.groups.io/g/main/message/2020) | 2022-09-23 | Adam Trionfo |
| ⭐ [GBS-8220 GBS8220 CGA EGA YPbPr to 2VGA and TS-2068](../threads/t/gbs-8220-gbs8220-cga-ega-ypbpr-to-2vga-and-ts-2068-1003003.md) | [6 💬](https://archive.org/details/ts2068messages) | 2011-08-12 | fuentesea |
| ⭐ [ZX Sectrum in VGA monitor? Anyone made it?](../threads/t/zx-sectrum-in-vga-monitor-anyone-made-it-1001684.md) | [6 💬](https://archive.org/details/ts2068messages) | 2008-02-25 | Adam Trionfo |
| ⭐ [S-Video / Composite Video Color Fix..](../threads/t/s-video-composite-video-color-fix-1004023.md) 📎 | [5 💬](https://archive.org/details/ts2068messages) | 2019-04-18 | rowokii |
| ⭐ [Yet another attempt at getting decent video](../threads/t/yet-another-attempt-at-getting-decent-video-2033.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2033) | 2022-11-06 | David Anderson |
| ⭐ [Connect TS2068 to monitor](../threads/t/connect-ts2068-to-monitor-8365.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8365) | 2025-08-01 | Daniel Santos |
| ⭐ [TS2068 -to- Sony TV](../threads/t/ts2068-to-sony-tv-1000100.md) | [5 💬](https://archive.org/details/ts2068messages) | 2002-09-23 | Jody Farr |
| ⭐ [ZX Sectrum in VGA monitor? Anyone made it?‏](../threads/t/zx-sectrum-in-vga-monitor-anyone-made-it-1001691.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-02-25 | Adam Trionfo |
| ⭐ ["12-Volt Modification" [To Get a Clean Composite Picture]](../threads/t/12-volt-modification-to-get-a-clean-composite-picture-1001452.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-01-07 | Adam Trionfo |
| ⭐ [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| ⭐ [Hi-Res Upgrade](../threads/t/hi-res-upgrade-7815.md) | [4 💬](https://ts2068.groups.io/g/main/message/7815) | 2025-03-09 | larry lorenson |
| ⭐ [TS2068 on VGA finally](../threads/t/ts2068-on-vga-finally-1003803.md) | [3 💬](https://archive.org/details/ts2068messages) | 2015-11-13 | CoCo Demus |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [TC2048 Hi-Resolution Graphics](../threads/t/tc2048-hi-resolution-graphics-9115.md) | [3 💬](https://ts2068.groups.io/g/main/message/9115) | 2026-03-24 | Gus Lahoski |
| ⭐ [ZX-Wespi Nano Project - Replaces the RF Modulator and brings VGA Video and Netwo](../threads/t/zx-wespi-nano-project-replaces-the-rf-modulator-and-brings-v-8672.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8672) | 2025-10-24 | Carl Miles |
| ⭐ [RGB adapter audio](../threads/t/rgb-adapter-audio-7758.md) | [3 💬](https://ts2068.groups.io/g/main/message/7758) | 2025-02-12 | Ryan Gray |
| ⭐ [Timex 2068 RGB to SONY TV - PErfect picture.](../threads/t/timex-2068-rgb-to-sony-tv-perfect-picture-1001447.md) 📎 | [3 💬](https://archive.org/details/ts2068messages) | 2008-01-06 | M. Emrah Oral |
| ⭐ [No video output on my 2068.](../threads/t/no-video-output-on-my-2068-7557.md) | [3 💬](https://ts2068.groups.io/g/main/message/7557) | 2025-01-20 | Christian Mann |
| ⭐ [Getting the BRIGHT signal](../threads/t/getting-the-bright-signal-331.md) | [2 💬](https://ts2068.groups.io/g/main/message/331) | 2021-08-24 | David Anderson |
| ⭐ [TS1500 composite video output](../threads/t/ts1500-composite-video-output-3012.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3012) | 2023-03-20 | Claudius |
| ⭐ [Oliger Board/RGB Output](../threads/t/oliger-board-rgb-output-1000785.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-09-23 | Paulo Leite |
| ⭐ [ZX81 video including pseudo hires, true hires (wrx), and rampack mod](../threads/t/zx81-video-including-pseudo-hires-true-hires-wrx-and-rampack-2671.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2671) | 2023-01-17 | Tim H |
| ⭐ [Digital ZX81/TS1000 back porch mod for 2C184 or earlier ULA](../threads/t/digital-zx81-ts1000-back-porch-mod-for-2c184-or-earlier-ula-9061.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9061) | 2026-03-04 | RichJ |
| ⭐ [TS 2068 - RGR - Digital or Analog?](../threads/t/ts-2068-rgr-digital-or-analog-1001436.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-04 | Adam Trionfo |
| ⭐ Old TS1000 and ZX81 digital back porch generator | [1 💬](https://ts2068.groups.io/g/main/message/9942) | 2026-10-09 | RichJ |
| ⭐ Z88DK Compiler Switches For Display Modes | [1 💬](https://ts2068.groups.io/g/main/message/3729) | 2023-06-05 | JEFFREY L BURRELL |
| [A sad day...](../threads/t/a-sad-day-23.md) [↳ #40](https://ts2068.groups.io/g/main/message/40) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/23) | 2021-11-03 | Adam Trionfo |
| [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) [↳ #2919](https://ts2068.groups.io/g/main/message/2919) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| [Found a Timex Sinclair 2068](../threads/t/found-a-timex-sinclair-2068-7073.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/7073) | 2024-10-02 | Thomas Hynes |
| [Christmas tunes played on the TS 2608](../threads/t/christmas-tunes-played-on-the-ts-2608-7378.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/7378) | 2024-12-05 | Adam Trionfo |
| [Question about ntsc video output](../threads/t/question-about-ntsc-video-output-1000603.md) | [12 💬](https://archive.org/details/ts2068messages) | 2005-03-06 | Peter Z Lakatos |
| [Timex Sinclair display at VCFMW](../threads/t/timex-sinclair-display-at-vcfmw-4257.md) [↳ #4262](https://ts2068.groups.io/g/main/message/4262) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4257) | 2023-11-04 | Floppy Days Podcast - Ra |
| [Arrived: Timex Sinclair 2068 - with an issue](../threads/t/arrived-timex-sinclair-2068-with-an-issue-7114.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7114) | 2024-10-05 | Thomas Hynes |
| [TS 2068 --> CGA monitor. No BRIGHT ?](../threads/t/ts-2068-cga-monitor-no-bright-1001809.md) | [10 💬](https://archive.org/details/ts2068messages) | 2008-04-18 | M. Emrah Oral |
| [2068 video problem](../threads/t/2068-video-problem-1003623.md) 📎 | [9 💬](https://archive.org/details/ts2068messages) | 2015-04-27 | Bob Aviles |
| [This is just turning into a comedy of errors](../threads/t/this-is-just-turning-into-a-comedy-of-errors-7153.md) | [8 💬](https://ts2068.groups.io/g/main/message/7153) | 2024-10-07 | Thomas Hynes |
| [TS2068 video quality](../threads/t/ts2068-video-quality-1000717.md) | [8 💬](https://archive.org/details/ts2068messages) | 2005-07-07 | Ralph E. Dodd |
| [Composite to VGA adapter?](../threads/t/composite-to-vga-adapter-1003057.md) | [8 💬](https://archive.org/details/ts2068messages) | 2011-11-07 | David |
| [Chroma81](../threads/t/chroma81-8285.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/8285) | 2025-07-29 | Floppy Days Podcast - Ra |
| [Solder pad problem](../threads/t/solder-pad-problem-1001614.md) [↳](../threads/t/solder-pad-problem-1001614.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-01-11 | Adam Trionfo |
| [Online User Group Meeting Feb 7 9pm EST](../threads/t/online-user-group-meeting-feb-7-9pm-est-705.md) [↳ #715](https://ts2068.groups.io/g/main/message/715) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/705) | 2022-02-08 | David Anderson |
| [Sat. May 13, 2023: ABQ User Group Meeting](../threads/t/sat-may-13-2023-abq-user-group-meeting-3563.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/3563) | 2023-05-23 | Adam Trionfo |
| [Testing my new TSPico and VGA video cards](../threads/t/testing-my-new-tspico-and-vga-video-cards-6687.md) | [7 💬](https://ts2068.groups.io/g/main/message/6687) | 2024-06-26 | JEFFREY L BURRELL |
| [Hi-Color Frogger?](../threads/t/hi-color-frogger-8789.md) | [7 💬](https://ts2068.groups.io/g/main/message/8789) | 2025-11-30 | Joao Encarnado |
| [retro TV/Monitor](../threads/t/retro-tv-monitor-6108.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6108) | 2024-02-22 | Paul Holmgren |
| [To: Daniel Santos.](../threads/t/to-daniel-santos-8372.md) | [7 💬](https://ts2068.groups.io/g/main/message/8372) | 2025-08-03 | RichJ |
| [TS-1500 unknown port](../threads/t/ts-1500-unknown-port-4861.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4861) | 2023-11-18 | François Lanciault |
| [new T/S 2068 owner](../threads/t/new-t-s-2068-owner-3934.md) | [7 💬](https://ts2068.groups.io/g/main/message/3934) | 2023-06-30 | Floppy Days Podcast - Ra |
| [TS1000 Composite mod](../threads/t/ts1000-composite-mod-279.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/279) | 2021-08-04 | Jonathan Toy |
| [Video inverter for TS1000](../threads/t/video-inverter-for-ts1000-6640.md) | [6 💬](https://ts2068.groups.io/g/main/message/6640) | 2024-06-14 | Greg Skuza |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [RGB / HDMI for 1000 / 1500](../threads/t/rgb-hdmi-for-1000-1500-1944.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1944) | 2022-09-05 | Carl Miles |
| [TS2068 Video](../threads/t/ts2068-video-9946.md) | [5 💬](https://ts2068.groups.io/g/main/message/9946) | 2026-10-10 | David Green |
| [VGA slot in Timex?](../threads/t/vga-slot-in-timex-1001004.md) | [5 💬](https://archive.org/details/ts2068messages) | 2006-07-29 | Jarek Adamski |
| [presentation and other stuff](../threads/t/presentation-and-other-stuff-1000549.md) [↳](../threads/t/presentation-and-other-stuff-1000549.md) | [5 💬](https://archive.org/details/ts2068messages) | 2004-12-06 | Paolo Ferraris |
| [TS 2068 Video Questions](../threads/t/ts-2068-video-questions-1000423.md) | [5 💬](https://archive.org/details/ts2068messages) | 2004-10-10 | bryankvines |
| [TS 2068 Colors not displaying correctly](../threads/t/ts-2068-colors-not-displaying-correctly-1003042.md) | [5 💬](https://archive.org/details/ts2068messages) | 2011-11-08 | beanz991 |
| [Two-Person Timex User Group Meeting](../threads/t/two-person-timex-user-group-meeting-8689.md) | [5 💬](https://ts2068.groups.io/g/main/message/8689) | 2025-10-30 | Adam Trionfo |
| [TS Pico and Video Interface](../threads/t/ts-pico-and-video-interface-10002.md) | [4 💬](https://ts2068.groups.io/g/main/message/10002) | 2026-10-15 | Jeremiah Stoddard |
| [terribly fuzzy and black and white video..](../threads/t/terribly-fuzzy-and-black-and-white-video-1000893.md) | [4 💬](https://archive.org/details/ts2068messages) | 2006-02-23 | Stephen Wenzler |
| [Composite Video with and without reverse video on a ZX81](../threads/t/composite-video-with-and-without-reverse-video-on-a-zx81-3209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3209) | 2023-04-20 | John Mobley |
| [TS1000 Display Question](../threads/t/ts1000-display-question-6911.md) | [4 💬](https://ts2068.groups.io/g/main/message/6911) | 2024-08-23 | Carlos M. Nunez, M.D. |
| [TV Brands or RF to Composite Converter](../threads/t/tv-brands-or-rf-to-composite-converter-2787.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2787) | 2023-02-03 | John Mobley |
| [RF to Composite converter](../threads/t/rf-to-composite-converter-2682.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2682) | 2023-01-18 | David Anderson |
| [QL picture on television](../threads/t/ql-picture-on-television-1003320.md) | [4 💬](https://archive.org/details/ts2068messages) | 2012-07-24 | Mark Scheck |
| [Romantic Robot Videoface](../threads/t/romantic-robot-videoface-2014.md) | [4 💬](https://ts2068.groups.io/g/main/message/2014) | 2022-09-22 | David Anderson |
| [HDMI out with TS Pico](../threads/t/hdmi-out-with-ts-pico-5184.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5184) | 2023-12-10 | Floppy Days Podcast - Ra |
| [Pico Video Question, Issue Any thoughts?](../threads/t/pico-video-question-issue-any-thoughts-7897.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7897) | 2025-03-31 | Thomas Hynes |
| [Multiple video monitor output](../threads/t/multiple-video-monitor-output-7423.md) | [4 💬](https://ts2068.groups.io/g/main/message/7423) | 2024-12-10 | qwertyfan2000 |
| [Hi-Res on T/S 1500](../threads/t/hi-res-on-t-s-1500-3558.md) | [3 💬](https://ts2068.groups.io/g/main/message/3558) | 2023-05-19 | Adam Trionfo |
| [Hi-res program follow-up](../threads/t/hi-res-program-follow-up-9118.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9118) | 2026-03-25 | Gus Lahoski |
| [Did something stupid with TS2068 Extender and Twister/ROM/HDMI card](../threads/t/did-something-stupid-with-ts2068-extender-and-twister-rom-hd-5959.md) | [3 💬](https://ts2068.groups.io/g/main/message/5959) | 2024-02-09 | Dennis.g.brown |
| [Display help!](../threads/t/display-help-1002681.md) | [3 💬](https://archive.org/details/ts2068messages) | 2010-05-12 | mwilliwood |
| [Timex sinclair RF switch](../threads/t/timex-sinclair-rf-switch-1000071.md) | [3 💬](https://archive.org/details/ts2068messages) | 2002-08-05 | James Coles |
| [zx wespi board](../threads/t/zx-wespi-board-7791.md) | [3 💬](https://ts2068.groups.io/g/main/message/7791) | 2025-03-11 | larry lorenson |
| [T/S 2068 Color Palette Comparison](../threads/t/t-s-2068-color-palette-comparison-617.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/617) | 2022-01-05 | Adam Trionfo |
| [ZX-VGA-JOY Compatibility with TS2068](../threads/t/zx-vga-joy-compatibility-with-ts2068-7351.md) | [2 💬](https://ts2068.groups.io/g/main/message/7351) | 2024-11-28 | Patrick Leclerc |
| [512K video playback test on TSPico](../threads/t/512k-video-playback-test-on-tspico-10093.md) | [2 💬](https://ts2068.groups.io/g/main/message/10093) | 2026-11-01 | Jon |
| [SPECTRUM NTSC?](../threads/t/spectrum-ntsc-1001242.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-02-24 | John Von Draugr |
| [Hello and S-video mod for the TS2068](../threads/t/hello-and-s-video-mod-for-the-ts2068-1004006.md) | [2 💬](https://archive.org/details/ts2068messages) | 2018-09-17 | Rob Kim |
| [Sound Via TV Output for 2068?](../threads/t/sound-via-tv-output-for-2068-1003921.md) | [2 💬](https://archive.org/details/ts2068messages) | 2017-04-06 | Adam Trionfo |
| [Just got a TS2068 -- but no video/TV output?](../threads/t/just-got-a-ts2068-but-no-video-tv-output-1003447.md) | [2 💬](https://archive.org/details/ts2068messages) | 2013-04-28 | unbonnevie |
| [SCREEN$ to DEFB](../threads/t/screen-to-defb-9131.md) | [2 💬](https://ts2068.groups.io/g/main/message/9131) | 2026-03-26 | Gus Lahoski |
| [Paul DeMelto, TS1000 donations.](../threads/t/paul-demelto-ts1000-donations-4706.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4706) | 2023-11-03 | *** |
| [PAL Software on my T/S 2068](../threads/t/pal-software-on-my-t-s-2068-676.md) | [2 💬](https://ts2068.groups.io/g/main/message/676) | 2022-01-22 | Adam Trionfo |
| [Strange Colors with my TS 2068](../threads/t/strange-colors-with-my-ts-2068-1001418.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-03 | Adam Trionfo |
| [2068 Power supply mod - Dave's U-Tube video](../threads/t/2068-power-supply-mod-dave-s-u-tube-video-3842.md) | [2 💬](https://ts2068.groups.io/g/main/message/3842) | 2023-06-20 | Willie Jones |
| [Reminder: Zoom TS User Group Meeting 9pm EST](../threads/t/reminder-zoom-ts-user-group-meeting-9pm-est-431.md) | [2 💬](https://ts2068.groups.io/g/main/message/431) | 2021-11-01 | David Anderson |
| A tape/video solution for the ZX81 that may apply to the 2068 | [1 💬](https://ts2068.groups.io/g/main/message/258) | 2021-07-19 | David Anderson |
| [NTSC. sinclair](../threads/t/ntsc-sinclair-1001225.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-01-26 | Demetrius |
| Timex Monitor Model number? | [1 💬](https://ts2068.groups.io/g/main/message/10071) | 2026-10-27 | Michael Hart |
| TS2068 pico and video cards | [1 💬](https://ts2068.groups.io/g/main/message/9985) | 2026-10-14 | RichJ |
| [bugg(er)ed code for 80x24 display driver needs fixing](../threads/t/bugg-er-ed-code-for-80x24-display-driver-needs-fixing-1000931.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-03-16 | Andrew Owen |
| [NTSC beta tester wanted](../threads/t/ntsc-beta-tester-wanted-1000928.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-03-11 | Andrew Owen |
| issues with HDMI | [1 💬](https://ts2068.groups.io/g/main/message/6951) | 2024-08-21 | Floppy Days Podcast - Ra |
| [Ts2068 rgb output to lcd panel](../threads/t/ts2068-rgb-output-to-lcd-panel-1003558.md) | [1 💬](https://archive.org/details/ts2068messages) | 2014-02-09 | quantam2001 |
| TS 2068 Personal Color Computer Video Interface | [1 💬](https://ts2068.groups.io/g/main/message/6501) | 2024-04-16 | Jay Carlson |
| Raspberry Pi Pico RGB to VGA converter | [1 💬](https://ts2068.groups.io/g/main/message/8623) | 2025-10-20 | David Anderson |
| [Sound via TV/Monitor](../threads/t/sound-via-tv-monitor-1000088.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-09-13 | dunkel_piky |
| RGB - Solid Display for Programming! | [1 💬](https://ts2068.groups.io/g/main/message/1486) | 2022-05-19 | Adam Trionfo |
| [Moire Patterns Program](../threads/t/moire-patterns-program-1388.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1388) | 2022-05-03 | Adam Trionfo |
| [Strange Colors with my TS 2068‏](../threads/t/strange-colors-with-my-ts-2068-1001427.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-01-04 | Adam Trionfo |
| RGB adapter | [1 💬](https://ts2068.groups.io/g/main/message/543) | 2021-12-11 | Willie Jones |
| [3 screenshots](../threads/t/3-screenshots-9120.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9120) | 2026-03-24 | Gus Lahoski |
| TS2068 Pico video | [1 💬](https://ts2068.groups.io/g/main/message/9959) | 2026-10-12 | RichJ |
| spectrum ROM | [1 💬](https://ts2068.groups.io/g/main/message/6646) | 2024-06-14 | RichJ |
| [Screenshot](../threads/t/screenshot-9124.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9124) | 2026-03-24 | Gus Lahoski |
| [Screenshots of hi-res programs](../threads/t/screenshots-of-hi-res-programs-9123.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9123) | 2026-03-24 | Gus Lahoski |
| [Multi-system video converter for sale](../threads/t/multi-system-video-converter-for-sale-1001313.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-07-30 | zxbruno |