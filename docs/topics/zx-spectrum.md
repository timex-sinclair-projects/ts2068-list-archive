# ZX Spectrum

*Sinclair ZX Spectrum (48K/128K), Spectrum Next, and Spectrum-specific hardware/software topics.*

**74 threads · 391 messages · 2021-05-21 → 2026-05-02**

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
| ⭐ [New proud TS2068 owner (and unable to load a program)](../threads/t/new-proud-ts2068-owner-and-unable-to-load-a-program-6328.md) | [15 💬](https://ts2068.groups.io/g/main/message/6328) | 2024-03-14 | Xundart |
| ⭐ [David's image converter and 'The Crown' remastered?](../threads/t/david-s-image-converter-and-the-crown-remastered-9275.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9275) | 2026-04-19 | David Anderson |
| ⭐ [BB-1 Control Module](../threads/t/bb-1-control-module-6143.md) [↳ #5678](https://ts2068.groups.io/g/main/message/5678) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6143) | 2024-02-22 | andy |
| ⭐ [A happy day!](../threads/t/a-happy-day-58.md) | [4 💬](https://ts2068.groups.io/g/main/message/58) | 2021-05-21 | exile_in_paradise |
| ⭐ ["Sinclair Survival" and ""Across the Pond" Timex Columns](../threads/t/sinclair-survival-and-across-the-pond-timex-columns-6024.md) | [3 💬](https://ts2068.groups.io/g/main/message/6024) | 2024-02-13 | Adam Trionfo |
| ⭐ Crystal Lair — The luxurious, definitely non-villainous resort! | [1 💬](https://ts2068.groups.io/g/main/message/8262) | 2025-06-26 | SuperMikeNJ |
| ⭐ potential topic for hardware folks to explore | [1 💬](https://ts2068.groups.io/g/main/message/6292) | 2024-03-10 | Paul Holmgren |
| ⭐ [First tape converted](../threads/t/first-tape-converted-6856.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6856) | 2024-07-28 | Joe VandeZande |
| ⭐ JLO disk system review addendum | [1 💬](https://ts2068.groups.io/g/main/message/7243) | 2024-10-24 | RichJ |
| ⭐ TS Online User Group Meeting Sunday October 20 | [1 💬](https://ts2068.groups.io/g/main/message/7223) | 2024-10-16 | David Anderson |
| ⭐ Now: Timex Sinclair User Group Meeting (Sunday afternoon) - Sunday, March 16, 20 | [1 💬](https://ts2068.groups.io/g/main/message/7836) | 2025-03-16 | Group Notification |
| ⭐ [ZX Spectrum machine language book available as download](../threads/t/zx-spectrum-machine-language-book-available-as-download-7832.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7832) | 2025-03-14 | David Anderson |
| [TS2068 Sound Issue](../threads/t/ts2068-sound-issue-5733.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5733) | 2024-01-26 | Carl Miles |
| ["Fun Golf" Cartridge for T/S 2068?](../threads/t/fun-golf-cartridge-for-t-s-2068-7697.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/7697) | 2025-02-10 | Adam Trionfo |
| [Timex Store Demonstrator for TS1000](../threads/t/timex-store-demonstrator-for-ts1000-854.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/854) | 2022-02-26 | Jimmy Ipock |
| [CP/M source available for the T/S2068?!](../threads/t/cp-m-source-available-for-the-t-s2068-3895.md) | [16 💬](https://ts2068.groups.io/g/main/message/3895) | 2023-06-29 | kevin.personal |
| [Starting from Zero...](../threads/t/starting-from-zero-1217.md) | [16 💬](https://ts2068.groups.io/g/main/message/1217) | 2022-04-22 | Adam Trionfo |
| [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| [T/S 1000 and T/S 2068 - How Compatible?](../threads/t/t-s-1000-and-t-s-2068-how-compatible-2707.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/2707) | 2023-01-29 | Adam Trionfo |
| [Audio sequencer](../threads/t/audio-sequencer-9302.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9302) | 2026-04-29 | *** |
| [Games to Learn By Inc. Catalog](../threads/t/games-to-learn-by-inc-catalog-7792.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7792) | 2025-03-03 | Jon |
| [TS 2068 Extended Video Display Option: I will only ask ONCE but I think I know t](../threads/t/ts-2068-extended-video-display-option-i-will-only-ask-once-b-8918.md) | [11 💬](https://ts2068.groups.io/g/main/message/8918) | 2026-01-08 | Thomas Hynes |
| [TS Pico documentation](../threads/t/ts-pico-documentation-4896.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4896) | 2023-11-21 | David Anderson |
| [p2ts150](../threads/t/p2ts150-7470.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7470) | 2024-12-28 | Ryan Gray |
| [Tricky Z80 Code](../threads/t/tricky-z80-code-8937.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8937) | 2026-01-12 | T2 |
| [The Sinclair QL and HiSoft BASIC for the Atari ST and Amiga](../threads/t/the-sinclair-ql-and-hisoft-basic-for-the-atari-st-and-amiga-8912.md) | [8 💬](https://ts2068.groups.io/g/main/message/8912) | 2026-01-07 | David Anderson |
| [Compatible low profille keyboard for TS1000 keycaps?](../threads/t/compatible-low-profille-keyboard-for-ts1000-keycaps-9308.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9308) | 2026-04-25 | Michael Hart |
| [To: Daniel Santos.](../threads/t/to-daniel-santos-8372.md) | [7 💬](https://ts2068.groups.io/g/main/message/8372) | 2025-08-03 | RichJ |
| [New FPGA Board](../threads/t/new-fpga-board-2362.md) | [6 💬](https://ts2068.groups.io/g/main/message/2362) | 2022-11-19 | JEFFREY L BURRELL |
| [Meeting Summary for TSU Meeting SUNDAY](../threads/t/meeting-summary-for-tsu-meeting-sunday-4335.md) | [6 💬](https://ts2068.groups.io/g/main/message/4335) | 2024-11-21 | David Anderson |
| [Feb 5 meeting call for topics](../threads/t/feb-5-meeting-call-for-topics-5725.md) | [6 💬](https://ts2068.groups.io/g/main/message/5725) | 2024-02-02 | Adam Trionfo |
| [Halley's Comet](../threads/t/halley-s-comet-4155.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4155) | 2023-08-25 | David Anderson |
| [Timex Name Tags](../threads/t/timex-name-tags-6373.md) | [5 💬](https://ts2068.groups.io/g/main/message/6373) | 2024-03-19 | Adam Trionfo |
| [TS Online User Group Meeting Monday January 5](../threads/t/ts-online-user-group-meeting-monday-january-5-8887.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8887) | 2026-01-07 | Josef Jelinek |
| [Lattice of Coincidence](../threads/t/lattice-of-coincidence-5847.md) | [5 💬](https://ts2068.groups.io/g/main/message/5847) | 2024-02-05 | David Anderson |
| [Sinclair BASIC question](../threads/t/sinclair-basic-question-5805.md) | [5 💬](https://ts2068.groups.io/g/main/message/5805) | 2024-01-29 | Ricardo Calcagno |
| [For loops of zero executions in AROS](../threads/t/for-loops-of-zero-executions-in-aros-6983.md) | [4 💬](https://ts2068.groups.io/g/main/message/6983) | 2024-08-30 | Ryan Gray |
| [Pinout of Oliger expansion board](../threads/t/pinout-of-oliger-expansion-board-583.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/583) | 2021-12-28 | David Anderson |
| [programmable joystick](../threads/t/programmable-joystick-8166.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8166) | 2025-06-03 | larry lorenson |
| [BBS Newsletters Archive Progress](../threads/t/bbs-newsletters-archive-progress-6027.md) | [4 💬](https://ts2068.groups.io/g/main/message/6027) | 2024-02-13 | David Anderson |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [A reference and a question](../threads/t/a-reference-and-a-question-7528.md) | [3 💬](https://ts2068.groups.io/g/main/message/7528) | 2025-01-09 | Ricardo Calcagno |
| [Bug fix for Timex/Sinclair 2068 States and Capitals cartridge](../threads/t/bug-fix-for-timex-sinclair-2068-states-and-capitals-cartridg-9135.md) | [3 💬](https://ts2068.groups.io/g/main/message/9135) | 2026-04-02 | qwertyfan2000 |
| [Ryan Thermal paper](../threads/t/ryan-thermal-paper-8530.md) | [3 💬](https://ts2068.groups.io/g/main/message/8530) | 2025-09-22 | SuperMikeNJ |
| [TS1000 Keyboard](../threads/t/ts1000-keyboard-936.md) | [3 💬](https://ts2068.groups.io/g/main/message/936) | 2022-03-12 | Jimmy Ipock |
| [TC2048 Hi-Resolution Graphics](../threads/t/tc2048-hi-resolution-graphics-9115.md) | [3 💬](https://ts2068.groups.io/g/main/message/9115) | 2026-03-24 | Gus Lahoski |
| [Anyone in Florida near Redington Beach (33708)](../threads/t/anyone-in-florida-near-redington-beach-33708-9091.md) | [3 💬](https://ts2068.groups.io/g/main/message/9091) | 2026-03-17 | David Anderson |
| [8 Bit Workshop](../threads/t/8-bit-workshop-1997.md) | [3 💬](https://ts2068.groups.io/g/main/message/1997) | 2022-09-14 | David Anderson |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-18 | qwertyfan2000 |
| [Next meeting is Sunday, April 26](../threads/t/next-meeting-is-sunday-april-26-9260.md) | [2 💬](https://ts2068.groups.io/g/main/message/9260) | 2026-04-16 | David Anderson |
| [Timex Sinclair talk from VCF Midwest](../threads/t/timex-sinclair-talk-from-vcf-midwest-8670.md) [↳ #8660](https://ts2068.groups.io/g/main/message/8660) | [2 💬](https://ts2068.groups.io/g/main/message/8670) | 2025-10-23 | Josef Jelinek |
| [Patching cartridges or ROM using bank switching - an additional resource](../threads/t/patching-cartridges-or-rom-using-bank-switching-an-additiona-9196.md) | [2 💬](https://ts2068.groups.io/g/main/message/9196) | 2026-04-04 | qwertyfan2000 |
| [A brief update](../threads/t/a-brief-update-2013.md) | [2 💬](https://ts2068.groups.io/g/main/message/2013) | 2022-09-22 | David Anderson |
| [zx81NU PCB](../threads/t/zx81nu-pcb-7270.md) | [2 💬](https://ts2068.groups.io/g/main/message/7270) | 2024-10-29 | RichJ |
| [Timex Sinclair Winter Catalog 1983](../threads/t/timex-sinclair-winter-catalog-1983-5674.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5674) | 2024-01-17 | andy |
| [I know a couple of folks were looking for TS2068 cases a little while ago..](../threads/t/i-know-a-couple-of-folks-were-looking-for-ts2068-cases-a-lit-910.md) | [2 💬](https://ts2068.groups.io/g/main/message/910) | 2022-03-03 | Scott Hardin |
| [Pico loading error](../threads/t/pico-loading-error-8339.md) | [2 💬](https://ts2068.groups.io/g/main/message/8339) | 2025-07-22 | RichJ |
| [Moon Unit calling Thin Muffin](../threads/t/moon-unit-calling-thin-muffin-3991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3991) | 2023-07-08 | David Anderson |
| [TS2068 target for ugBASIC?](../threads/t/ts2068-target-for-ugbasic-7627.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7627) | 2025-01-27 | exile_in_paradise |
| [24 Bit Addressing Concept Maybe](../threads/t/24-bit-addressing-concept-maybe-5040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/5040) | 2023-11-30 | Michael A. Druckenmiller |
| TS Online User Group Meeting Monday May 4 | [1 💬](https://ts2068.groups.io/g/main/message/9338) | 2026-05-02 | David Anderson |
| [1000 board for the Motherboard list.](../threads/t/1000-board-for-the-motherboard-list-8071.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/8071) | 2025-05-18 | Christian Mann |
| For the ZX81/TS1000 fans | [1 💬](https://ts2068.groups.io/g/main/message/8663) | 2025-10-22 | David Anderson |
| ZX Spectrum single-board computer with a built-in keyboard and display | [1 💬](https://ts2068.groups.io/g/main/message/7336) | 2024-11-21 | peyton.bratton |
| 10 print on the ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/8531) | 2025-09-21 | Tim H |
| [Bug in Lunar Lander](../threads/t/bug-in-lunar-lander-6648.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6648) | 2024-06-15 | David Anderson |
| Sinclaude | [1 💬](https://ts2068.groups.io/g/main/message/8391) | 2025-08-11 | David Anderson |
| TS2068 repair vs. symptoms | [1 💬](https://ts2068.groups.io/g/main/message/5364) | 2023-12-29 | RichJ |
| [ZX spectrum keycaps](../threads/t/zx-spectrum-keycaps-8141.md) | [6 💬](https://ts2068.groups.io/g/main/message/8141) | 2025-06-03 | Tim H |
| [1000 and 2068 Character Cheatsheet](../threads/t/1000-and-2068-character-cheatsheet-2771.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/2771) | 2023-02-08 | Ryan Gray |
| [TS Online User Group Meeting Sunday April 26th](../threads/t/ts-online-user-group-meeting-sunday-april-26th-9293.md) | [3 💬](https://ts2068.groups.io/g/main/message/9293) | 2026-05-02 | David Anderson |
| [A bit of emulated Microdrive fun](../threads/t/a-bit-of-emulated-microdrive-fun-3041.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3041) | 2023-03-26 | Ryan Gray |
| [Hacked/chopped 2068](../threads/t/hacked-chopped-2068-293.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/293) | 2021-08-08 | David Anderson |