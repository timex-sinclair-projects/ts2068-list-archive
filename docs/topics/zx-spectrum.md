# ZX Spectrum

*Sinclair ZX Spectrum (48K/128K), Spectrum Next, and Spectrum-specific hardware/software topics.*

**74 threads · 500 messages · 2021-05-15 → 2026-05-02**

For a Timex group, the ZX Spectrum surfaces constantly as the American machines' British cousin, and the discussion splits between hands-on hardware and a steady fascination with the wider Spectrum ecosystem. The most detailed hardware work came from Carl Miles, who repaired Ryan Gray's NTSC-converted 48K Spectrum from the Bill Miller collection (it boots to black-and-white stripes and hangs; the diagnosis touched a possibly-dead Z80, a capacitor table, and recapping for cleaner video) and who tore down Argentine CZ2000/CZ1500 machines (Issue 6A PCB, 6C001E-7 PAL ULA, SCLD chip, PAL-Nc 3.582MHz subcarrier crystal) on the way to building a faux TS2000 prototype. Practical takeaways recur across these: the 14.3181MHz crystal and NTSC-vs-PAL ULA behavior affect video and game compatibility; the ZX Interface 1 / Microdrive runs at a slightly faster clock that may break existing tape loads; and the Spectrum's lack of a native serial port is the central obstacle for serial/networking projects — Jon investigated the Interface 1 RS232 toward a possible 2068 Spectrum-mode serial board (a TSPico expansion), and ThatOldNerd built an FPGA *parallel*-interface FujiNet adapter precisely because the Spectrum has no serial port.

Modern Spectrum recreations dominated the newer threads. Carl championed Retro Games' "The Spectrum" (full-size rubber-keyed, 128K mode, HDMI, 720p 50/60Hz), tracked from rumor to release; because it wasn't sold in North America, members pre-ordered from the UK. The group's verdict: it's a software-emulated unit whose keyboard membrane differs from the original speccy (ribbons routed together for the USB decoder PCB, so it's not a clean keyboard donor) and which omits a 9-pin joystick port despite already carrying a decoder. The Spectrum Next 2.0 / N-Go / Xberry Pi platform was discussed repeatedly as the realistic route to "a Next": Adam Trionfo wanted one, members pointed to manuferhi's N-Go (~99 euro, fits Speccy cases), the specnext.com forum, and Fusion Retrobooks' print "Next Magazine." A recurring point from Josef Jelinek and David Anderson is that the Next can host an extended 2068 core and can be reconfigured as a Pentagon 128K, yet the group shows more excitement about the new C64 Ultimate than the Next despite the Next's fuller hardware/software compatibility.

Homebrew Spectrum-compatible builds came up as the cheaper, more nostalgic alternative: Don Dindang's (Superfo) Harlequin boards that recreate the ULA in discrete logic (bare PCBs from Don, full kits from Ben at ByteDelight), the Timex/Harlequin 2048, and PicoZX motherboards that drop into original cases. The reference work behind all of this is Chris Smith's book "The ZX Spectrum ULA: How to Design a Microcomputer" (GNU-licensed, available as PDF), surfaced via Randy Kindig's Floppy Days podcast interview with Smith, which several members then bought.

The softer threads document the group's cultural affection for the machine and frequently drift into this topic from off-topic starts. Eastern-bloc and Russian clones are a favorite rabbit hole (150+ variants, the ATM, Pentagon mode on the Next, Jaroslav Svelch's "Gaming the Iron Curtain," Brett Hallen's Soviet-computing YouTube channel, and Josef Jelinek's firsthand Czechoslovak Speccy-clone memories — including snipping palladium-rich Soviet KM capacitors). Other strands include AY-3-8910 sound tricks and demo-scene sample playback (Sample Tracker, Lyra 2 Megademo), Spectrum chiptune demos (a Kraftwerk cover that turned out to be a 128 demo), and Spectrum software distributed on vinyl records (the Thompson Twins adventure game, Pete Shelley's XL-1 album with an embedded Spectrum track). Even a C64-Ultimate thread and a TS calendar thread ended up centering on Spectrum tooling (Anders Tornblad's zx-spectrumizer image converter, hacked for monochrome 2040 printing).

## Key threads

- [ZX Spectrum 48K Repair - Jan 2024 (Bill Miller Collection)](https://ts2068.groups.io/g/main/message/5980) ([#5980 on groups.io](https://ts2068.groups.io/g/main/message/5980)) — Carl Miles's deepest hands-on Spectrum repair/recap work, plus vDrive/Microdrive testing and PAL/NTSC ULA video discussion.
- [The Spectrum from Retro Games is now available...just not in North America](https://ts2068.groups.io/g/main/message/7469) ([#7469 on groups.io](https://ts2068.groups.io/g/main/message/7469)) — The group's verdict on the modern Retro Games recreation: keyboard membrane differs from the original, no 9-pin joystick port despite the USB decoder.
- [Spectrum Next Availability?](https://ts2068.groups.io/g/main/message/8774) ([#8774 on groups.io](https://ts2068.groups.io/g/main/message/8774)) — Practical answers on how to actually get a Next or clone today: N-Go board, specnext forum, Next Magazine.
- [CZ2000 to TS2000 Prototype Conversion Project](https://ts2068.groups.io/g/main/message/6851) ([#6851 on groups.io](https://ts2068.groups.io/g/main/message/6851)) — Detailed teardown of the Argentine Spectrum-based CZ2000: Issue 6A PCB, 6C001E-7 PAL ULA, PAL-Nc crystal, RF modulator differences.
- [Investigating the Spectrum's RS232 Interface (ZX Interface 1)](https://ts2068.groups.io/g/main/message/6306) ([#6306 on groups.io](https://ts2068.groups.io/g/main/message/6306)) — Jon's investigation toward a Spectrum-compatible serial interface for the 2068 — the recurring 'no native serial port' problem.
- [Interview with Chris Smith, Author of ZX Spectrum ULA Book](https://ts2068.groups.io/g/main/message/2288) ([#2288 on groups.io](https://ts2068.groups.io/g/main/message/2288)) — Surfaces the key ULA reference book and the Harlequin discrete-logic Spectrum recreations (Superfo PCBs, ByteDelight kits).
- [Those Russian Sinclair Computers](https://ts2068.groups.io/g/main/message/844) ([#844 on groups.io](https://ts2068.groups.io/g/main/message/844)) — The group's fascination with 150+ Eastern-bloc Spectrum clones and their compatibility and collectibility.
- [AY-3 Sound Chip Article](https://ts2068.groups.io/g/main/message/7334) ([#7334 on groups.io](https://ts2068.groups.io/g/main/message/7334)) — AY-3-8910 sample-playback tricks, demo-scene tracker programs, and why the Spectrum never moved to the AY8930.

## All threads (74)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) [↳ #5678](https://ts2068.groups.io/g/main/message/5678) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| ⭐ [Investigating the Spectrum's RS232 Interface (ZX Interface 1), for a potential 2](../threads/t/investigating-the-spectrum-s-rs232-interface-zx-interface-1--6293.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6293) | 2024-03-14 | Jon |
| ⭐ [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7205) | 2024-10-23 | Ricardo Calcagno |
| ⭐ [FuJinet](../threads/t/fujinet-7204.md) | [9 💬](https://ts2068.groups.io/g/main/message/7204) | 2024-10-15 | Floppy Days Podcast - Ra |
| ⭐ [Proposal for FPGA based advanced 2068](../threads/t/proposal-for-fpga-based-advanced-2068-51.md) | [7 💬](https://ts2068.groups.io/g/main/message/51) | 2021-05-15 | jburrell7 |
| ⭐ [Unfinished Spectrum ROM](../threads/t/unfinished-spectrum-rom-8259.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8259) | 2025-06-25 | Ryan Gray |
| ⭐ [Dead Spider mod](../threads/t/dead-spider-mod-9277.md) | [3 💬](https://ts2068.groups.io/g/main/message/9277) | 2026-04-17 | Gus Lahoski |
| ⭐ [Spider Mod for ZX Spectrum 48 Series 2 PCB](../threads/t/spider-mod-for-zx-spectrum-48-series-2-pcb-6283.md) | [2 💬](https://ts2068.groups.io/g/main/message/6283) | 2024-03-09 | John Lech |
| ⭐ [ZX-Basicus](../threads/t/zx-basicus-7820.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7820) | 2025-03-12 | Ryan Gray |
| ⭐ [ZX Spectrum machine language book available as download](../threads/t/zx-spectrum-machine-language-book-available-as-download-7832.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7832) | 2025-03-14 | David Anderson |
| [The Spectrum from Retro Games is now available...just not in North America - But](../threads/t/the-spectrum-from-retro-games-is-now-available-just-not-in-n-7340.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/7340) | 2024-12-23 | Adam Trionfo |
| [C64](../threads/t/c64-8636.md) [↳ #8660](https://ts2068.groups.io/g/main/message/8660) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/8636) | 2025-10-22 | Adam Trionfo |
| [Spectrum Next Availability?](../threads/t/spectrum-next-availability-8764.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/8764) | 2026-01-11 | Adam Trionfo |
| [Spectrum Next 2.0](../threads/t/spectrum-next-2-0-5764.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5764) | 2024-02-12 | Greg Skuza |
| ["Gaming the Iron Curtain Book" and Eastern Bloc Spectrum Clones](../threads/t/gaming-the-iron-curtain-book-and-eastern-bloc-spectrum-clone-8888.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8888) | 2026-01-04 | Brett Hallen |
| [Anyone seen my Timex Sinclair 2065 Microdrive?](../threads/t/anyone-seen-my-timex-sinclair-2065-microdrive-5779.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/5779) | 2024-01-28 | Carl Miles |
| [Loading video games from vinyl records \| ZX Spectrum Thompson Twins Adventure G](../threads/t/loading-video-games-from-vinyl-records-zx-spectrum-thompson--6549.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6549) | 2024-05-20 | Adam Trionfo |
| [The Sinclair QL and HiSoft BASIC for the Atari ST and Amiga](../threads/t/the-sinclair-ql-and-hisoft-basic-for-the-atari-st-and-amiga-8912.md) | [8 💬](https://ts2068.groups.io/g/main/message/8912) | 2026-01-07 | David Anderson |
| [AY-3 Sound Chip Article](../threads/t/ay-3-sound-chip-article-7325.md) | [8 💬](https://ts2068.groups.io/g/main/message/7325) | 2024-11-20 | josef.jelinek |
| [Those Russian Sinclair Computers](../threads/t/those-russian-sinclair-computers-838.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/838) | 2022-02-23 | Adam Trionfo |
| [Interview with Chris Smith, Author of ZX Spectrum ULA Book](../threads/t/interview-with-chris-smith-author-of-zx-spectrum-ula-book-2286.md) | [7 💬](https://ts2068.groups.io/g/main/message/2286) | 2022-11-19 | Adam Trionfo |
| [A future project.](../threads/t/a-future-project-7518.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/7518) | 2025-01-08 | Christian Mann |
| [2026 TS Calendar](../threads/t/2026-ts-calendar-8907.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8907) | 2026-01-07 | Ryan Gray |
| [Looks like Retro Games is coming out with a new "The Spectrum" computer later th](../threads/t/looks-like-retro-games-is-coming-out-with-a-new-the-spectrum-6977.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6977) | 2024-08-27 | Carl Miles |
| [The Spectrum in the US](../threads/t/the-spectrum-in-the-us-5020.md) | [6 💬](https://ts2068.groups.io/g/main/message/5020) | 2023-11-29 | Ryan Gray |
| [ZX spectrum keycaps](../threads/t/zx-spectrum-keycaps-8141.md) | [6 💬](https://ts2068.groups.io/g/main/message/8141) | 2025-06-03 | Tim H |
| [Any ZX Spectrum boards?](../threads/t/any-zx-spectrum-boards-8060.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8060) | 2025-05-18 | Christian Mann |
| [Kids making Spectrum games](../threads/t/kids-making-spectrum-games-5050.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5050) | 2023-12-03 | Ryan Gray |
| [ugBASIC](../threads/t/ugbasic-7621.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7621) | 2025-01-27 | David Anderson |
| [My experiences with the Bill Miller collection](../threads/t/my-experiences-with-the-bill-miller-collection-4901.md) | [5 💬](https://ts2068.groups.io/g/main/message/4901) | 2023-11-20 | Floppy Days Podcast - Ra |
| [ZX Spectrum Cartridges](../threads/t/zx-spectrum-cartridges-6676.md) | [5 💬](https://ts2068.groups.io/g/main/message/6676) | 2024-07-22 | Jack Boatwright |
| [Played Pitfall II on Sinclair Spectrum Today](../threads/t/played-pitfall-ii-on-sinclair-spectrum-today-2648.md) | [5 💬](https://ts2068.groups.io/g/main/message/2648) | 2023-01-27 | Adam Trionfo |
| [TS2068 FPGA implementation](../threads/t/ts2068-fpga-implementation-4166.md) | [5 💬](https://ts2068.groups.io/g/main/message/4166) | 2023-08-25 | Phoebus R. Dokos |
| [New labels for my DK'Tronics keyboard.](../threads/t/new-labels-for-my-dk-tronics-keyboard-7807.md) | [5 💬](https://ts2068.groups.io/g/main/message/7807) | 2025-03-02 | Christian Mann |
| [Romantic Robot Videoface](../threads/t/romantic-robot-videoface-2014.md) | [4 💬](https://ts2068.groups.io/g/main/message/2014) | 2022-09-22 | David Anderson |
| [ZX Microdrive replicas](../threads/t/zx-microdrive-replicas-8522.md) | [4 💬](https://ts2068.groups.io/g/main/message/8522) | 2025-09-21 | David Anderson |
| [ZX Spectrum Question](../threads/t/zx-spectrum-question-6635.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6635) | 2024-06-15 | Claudius |
| [My visit to Portugal](../threads/t/my-visit-to-portugal-9097.md) | [4 💬](https://ts2068.groups.io/g/main/message/9097) | 2026-03-20 | Gus Lahoski |
| [Timex related mention in article](../threads/t/timex-related-mention-in-article-5641.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5641) | 2024-01-16 | Charlie Day |
| [VCFSW](../threads/t/vcfsw-9078.md) | [4 💬](https://ts2068.groups.io/g/main/message/9078) | 2026-03-15 | qwertyfan2000 |
| [A couple new links (the actual email)](../threads/t/a-couple-new-links-the-actual-email-2004.md) | [4 💬](https://ts2068.groups.io/g/main/message/2004) | 2022-09-14 | David Anderson |
| [Looks like folks are getting their ZX Spectrum Next (KS2) Kickstarter rewards...](../threads/t/looks-like-folks-are-getting-their-zx-spectrum-next-ks2-kick-5341.md) | [4 💬](https://ts2068.groups.io/g/main/message/5341) | 2023-12-29 | Carl Miles |
| [Bob Smith's ZX81 and ZX Spectrum Games](../threads/t/bob-smith-s-zx81-and-zx-spectrum-games-6377.md) | [3 💬](https://ts2068.groups.io/g/main/message/6377) | 2024-03-18 | Adam Trionfo |
| [Familiar loading noise and font in Netflix's "Choose or Die"](../threads/t/familiar-loading-noise-and-font-in-netflix-s-choose-or-die-1281.md) | [3 💬](https://ts2068.groups.io/g/main/message/1281) | 2022-04-19 | zxspectrum128 |
| [For the PASCAL afflicted](../threads/t/for-the-pascal-afflicted-8628.md) | [3 💬](https://ts2068.groups.io/g/main/message/8628) | 2025-10-21 | David Anderson |
| [ZX Spectrum ray tracing](../threads/t/zx-spectrum-ray-tracing-5758.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5758) | 2024-01-25 | David Anderson |
| [ZX Spectrum Next and Timex](../threads/t/zx-spectrum-next-and-timex-8382.md) | [3 💬](https://ts2068.groups.io/g/main/message/8382) | 2025-08-09 | Josef Jelinek |
| [Just arrived in the mail: DVD copy of "The Rubber Keyed Wonder" - 40 Years of th](../threads/t/just-arrived-in-the-mail-dvd-copy-of-the-rubber-keyed-wonder-7602.md) | [3 💬](https://ts2068.groups.io/g/main/message/7602) | 2025-02-09 | Carl Miles |
| [AI recreations of ZX Spectrum loading screens](../threads/t/ai-recreations-of-zx-spectrum-loading-screens-9322.md) | [2 💬](https://ts2068.groups.io/g/main/message/9322) | 2026-04-28 | Josef Jelinek |
| [Another ZX Spectrum image tool](../threads/t/another-zx-spectrum-image-tool-9306.md) | [2 💬](https://ts2068.groups.io/g/main/message/9306) | 2026-04-24 | David Anderson |
| [Building a Raspberry Pi Pico Powered ZX Spectrum - YouTube Video](../threads/t/building-a-raspberry-pi-pico-powered-zx-spectrum-youtube-vid-5831.md) | [2 💬](https://ts2068.groups.io/g/main/message/5831) | 2024-02-02 | Carl Miles |
| [Spectrum board testing](../threads/t/spectrum-board-testing-9159.md) | [2 💬](https://ts2068.groups.io/g/main/message/9159) | 2026-04-02 | Gus Lahoski |
| [The TENET network](../threads/t/the-tenet-network-7269.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7269) | 2024-10-29 | David Anderson |
| [Nice article about the Load ZX Spectrum Museum](../threads/t/nice-article-about-the-load-zx-spectrum-museum-987.md) | [2 💬](https://ts2068.groups.io/g/main/message/987) | 2022-03-11 | David Anderson |
| [Somewhat related to Adam’s lite exploration](../threads/t/somewhat-related-to-adam-s-lite-exploration-890.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/890) | 2022-02-28 | David Anderson |
| [Spectrenstein Mk I](../threads/t/spectrenstein-mk-i-8332.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8332) | 2025-07-21 | Christian Mann |
| [Rogue-like for the Spectrum](../threads/t/rogue-like-for-the-spectrum-3990.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3990) | 2023-07-08 | David Anderson |
| ZX-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8215) | 2025-06-16 | Ryan Gray |
| Recording of 12/20 meeting now available! | [1 💬](https://ts2068.groups.io/g/main/message/582) | 2021-12-22 | David Anderson |
| USB Keyboard Interface for ZX Spectrum in development! | [1 💬](https://ts2068.groups.io/g/main/message/3923) | 2023-06-28 | Carl Miles |
| Spectrum Handheld by hypermegatech | [1 💬](https://ts2068.groups.io/g/main/message/9336) | 2026-04-30 | Adam Trionfo |
| Spectrum screen editor | [1 💬](https://ts2068.groups.io/g/main/message/9259) | 2026-04-12 | David Anderson |
| ZX Spectrum Raytracer | [1 💬](https://ts2068.groups.io/g/main/message/5857) | 2024-02-03 | Charlie Day |
| A Monumental Breakthrough | [1 💬](https://ts2068.groups.io/g/main/message/9193) | 2026-04-03 | Gus Lahoski |
| ZX Spectrum single-board computer with a built-in keyboard and display | [1 💬](https://ts2068.groups.io/g/main/message/7336) | 2024-11-21 | peyton.bratton |
| 10 print on the ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/8531) | 2025-09-21 | Tim H |
| Addendum-to Danial Santos re; 2068 to monitor | [1 💬](https://ts2068.groups.io/g/main/message/8376) | 2025-08-02 | RichJ |
| [Spectrum demo/Kraftwerk cover](../threads/t/spectrum-demo-kraftwerk-cover-3030.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/3030) | 2023-03-25 | David Anderson |
| [Timex 2068 Twister board](../threads/t/timex-2068-twister-board-287.md) | [5 💬](https://ts2068.groups.io/g/main/message/287) | 2021-08-05 | Willie Jones |
| Project Update #66: ZX Spectrum Next by Henrique Olifiers | [1 💬](https://ts2068.groups.io/g/main/message/8164) | 2025-06-02 | David Anderson |
| TS Online User Group Meeting Monday May 4 | [1 💬](https://ts2068.groups.io/g/main/message/9338) | 2026-05-02 | David Anderson |
| [ZX Spectrum Astrocade Collection](../threads/t/zx-spectrum-astrocade-collection-2810.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2810) | 2023-02-08 | Adam Trionfo |