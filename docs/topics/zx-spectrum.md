# ZX Spectrum

*Sinclair ZX Spectrum (48K/128K), Spectrum Next, and Spectrum-specific hardware/software topics.*

**157 threads · 1018 messages · 2001-11-12 → 2026-10-29**

Most Spectrum discussion here is about how close the 2068 can get to a real Spectrum, and the usual answer is a ROM swap. Early users relied on emulator cartridges. In 2008 Adam Trionfo got Jarek Adamski's cartridge into Spectrum mode with OUT 244,3, and M. Emrah Oral's quick test was that the startup screen shows only the 1982 Sinclair copyright. In 2013 Richard Atkinson documented a switchable mod that burns Spectrum and Timex images to EPROMs and uses the channel 2/3 switch to pick between them, and he offered to do it as a service. Pete Rittwage reported that a doubled-up TS2048 ROM in the home socket works with no trace cuts. Don Dindang's Twister board, around $28 in 2017 with a jumper for Spectrum ROM or SE Basic, became the common option. In the 2007 128K-versus-2068 debate, Paolo Ferraris said to pick the 128K for compatibility and an expanded 2068 for capability. Philip Kendall and Fred explained the timing limits: LDIR is slow and slowed further by memory contention, and the 2068 at 60Hz has about 58k T-states per frame.

The NTSC Spectrum keeps coming back. Al Hartman owned one labeled Sinclair. Jack Boatwright recalled English Micro Connection in Connecticut advertising Spectrums, and Peter Lakatos noted that the TS1000 board can switch between PAL and NTSC. In 2026 the Ferranti Files video (Happy Little Diodes) turned up a TS1000 ULA spec, a Timex Dundee issue 3 schematic and the Spectrum 128 ULA design, along with an NTSC Spectrum lined with silver shielding. David Anderson thought it was the model made for Chile, and Joao Diogo Ramos said NTSC ULAs had been found with former Timex Portugal staff, and that Timex Portugal likely handled the TS1000/1500 FCC work. Carl Miles opened an Argentine CZ2000, which turned out to be a Spectrum Issue 6A board with a PAL ULA and a 3.582056MHz PAL-Nc crystal, and began turning it into a replica TS2000 prototype.

Carl also repaired a Spectrum 48K that Ryan Gray got from the Bill Miller collection. It started as a dead machine showing a pattern of rectangles and ended up working with a vDrive ZX Microdrive emulator. Carl noted that the ZX Printer, Interface 1 and Microdrives draw from the 9V line. Jon studied the ZX Interface 1 RS232 port as a model for a Spectrum-mode serial board for the TS-Pico. David said he lost interest in his Interface 1bis because it is not 2068-compatible. Modern hardware is a frequent side topic. Greg Bennett, Jeff Burrell and Greg Skuza received their Next 2.0 Kickstarter units in 2024, and Adam asked how to get a Next in 2025, with N-Go and Next Magazine suggested. Retro Games' The Spectrum arrived without North American sales, and Josef Jelinek confirmed its keyboard membrane will not fit an original. Several threads ended up here by drifting from something else. A C64 Ultimate thread turned into a comparison with the Next, XBerry Pi and N-Go. Charlie Day's Super2068 ROM, inspired by QL SuperBASIC, came from his time on the Next. Spectrum replacement ROMs such as SE Basic were offered as an answer to the keyword keyboard.

## Key threads

- [Switchable Timex Sinclair 2068 ROM modification](https://ts2068.groups.io/g/main/message/1577) ([#1577 on groups.io](https://ts2068.groups.io/g/main/message/1577)) — Richard Atkinson's EPROM mod that switches between Spectrum and Timex ROMs with the channel 2/3 switch, and where to find emulator ROMs.
- [What Game Should I Try First With Spectrum Cartridge?](https://ts2068.groups.io/g/main/message/1855) ([#1855 on groups.io](https://ts2068.groups.io/g/main/message/1855)) — Using Jarek Adamski's emulator cartridge: OUT 244,3, a quick test for Spectrum mode, and starter games.
- [NTSC Spectrum](https://ts2068.groups.io/g/main/message/1859) ([#1859 on groups.io](https://ts2068.groups.io/g/main/message/1859)) — The long-running mystery of NTSC Spectrums in the US and how the TC2068 converts to 60Hz.
- [Ferranti jackpot](https://ts2068.groups.io/g/main/message/14) ([#14 on groups.io](https://ts2068.groups.io/g/main/message/14)) — Ferranti documents including Timex ULA specs and the Spectrum 128 ULA, and new evidence about where NTSC Spectrums came from.
- [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Miller Collection...](https://ts2068.groups.io/g/main/message/751) ([#751 on groups.io](https://ts2068.groups.io/g/main/message/751)) — A full Spectrum 48K repair, plus a vDrive ZX Microdrive demonstration and notes on the 9V line.
- [CZ2000 to TS2000 Prototype Conversion Project](https://ts2068.groups.io/g/main/message/614) ([#614 on groups.io](https://ts2068.groups.io/g/main/message/614)) — Inside the Argentine CZ2000 (Issue 6A board, PAL-Nc crystal), and Carl's replica TS2000.
- [ZX Spectrum 128K vs TS2068](https://ts2068.groups.io/g/main/message/2056) ([#2056 on groups.io](https://ts2068.groups.io/g/main/message/2056)) — The compatibility-versus-capability tradeoff between the 128K and an expanded 2068.
- [TS-260 vs ZX Spectrum 128K](https://ts2068.groups.io/g/main/message/1967) ([#1967 on groups.io](https://ts2068.groups.io/g/main/message/1967)) — Philip Kendall and Fred on LDIR speed, memory contention and the 2068's 60Hz frame budget.
- [Investigating the Spectrum's RS232 Interface (ZX Interface 1), for a potential 2068 serial interface spectrum mode compatibility](https://ts2068.groups.io/g/main/message/712) ([#712 on groups.io](https://ts2068.groups.io/g/main/message/712)) — Jon's research toward a Spectrum-mode-compatible serial board for the TS-Pico.
- [Spectrum Next 2.0](https://ts2068.groups.io/g/main/message/754) ([#754 on groups.io](https://ts2068.groups.io/g/main/message/754)) — Members receiving their Next 2.0 Kickstarter units, with first impressions.
- [The Spectrum from Retro Games is now available...just not in North America - But I had already pre-ordered one months ago and it's on the way to me!](../threads/t/thoughts-on-a-magazine-493.md) ([#493 on groups.io](https://ts2068.groups.io/g/main/message/493)) — The Retro Games recreation, including its North American availability and the keyboard membrane that does not fit an original.
- [Other Sinclairs](https://ts2068.groups.io/g/main/message/2035) ([#2035 on groups.io](https://ts2068.groups.io/g/main/message/2035)) — Which Sinclair machines ever had NTSC output, and how to run imported machines in the US.

## All threads (157)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ZX Spectrum 48K Repair - Jan 2024 - Ryan got a ZX Spectrum 48K from the Bill Mil](../threads/t/zx-spectrum-48k-repair-jan-2024-ryan-got-a-zx-spectrum-48k-f-5525.md) 📎 | [65 💬](https://ts2068.groups.io/g/main/message/5525) | 2024-02-13 | Carl Miles |
| ⭐ [NTSC Spectrum](../threads/t/ntsc-spectrum-1002185.md) 📎 | [50 💬](https://archive.org/details/ts2068messages) | 2009-06-10 | zxbruno |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) [↳ #5678](https://ts2068.groups.io/g/main/message/5678) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [Switchable Timex Sinclair 2068 ROM modification](../threads/t/switchable-timex-sinclair-2068-rom-modification-1003483.md) [↳](../threads/t/switchable-timex-sinclair-2068-rom-modification-1003483.md) 📎 | [26 💬](https://archive.org/details/ts2068messages) | 2019-06-23 | Richard Atkinson |
| ⭐ [ZX Spectrum 128K vs TS2068](../threads/t/zx-spectrum-128k-vs-ts2068-1001186.md) | [18 💬](https://archive.org/details/ts2068messages) | 2007-01-24 | M. Emrah Oral |
| ⭐ [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| ⭐ [Investigating the Spectrum's RS232 Interface (ZX Interface 1), for a potential 2](../threads/t/investigating-the-spectrum-s-rs232-interface-zx-interface-1--6293.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/6293) | 2024-03-14 | Jon |
| ⭐ [Ferranti jackpot](../threads/t/ferranti-jackpot-9987.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9987) | 2026-10-16 | Adam Trionfo |
| ⭐ [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7205) | 2024-10-23 | Ricardo Calcagno |
| ⭐ [Introducing Super2068](../threads/t/introducing-super2068-9656.md) [↳ #9661](https://ts2068.groups.io/g/main/message/9661) | [10 💬](https://ts2068.groups.io/g/main/message/9656) | 2026-08-15 | Charlie Day |
| ⭐ [Retro-pixel-converter updates](../threads/t/retro-pixel-converter-updates-9498.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9498) | 2026-06-28 | Josef Jelinek |
| ⭐ [FuJinet](../threads/t/fujinet-7204.md) | [9 💬](https://ts2068.groups.io/g/main/message/7204) | 2024-10-15 | Floppy Days Podcast - Ra |
| ⭐ [Elite TS2068: A Spectrum to TS2068 Cartridge Conversion](../threads/t/elite-ts2068-a-spectrum-to-ts2068-cartridge-conversion-9633.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9633) | 2026-08-11 | Adam Trionfo |
| ⭐ [Convert TS2068 into ZX Spectrum 128K](../threads/t/convert-ts2068-into-zx-spectrum-128k-1001909.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-07-03 | zxbruno |
| ⭐ [Proposal for FPGA based advanced 2068](../threads/t/proposal-for-fpga-based-advanced-2068-51.md) | [7 💬](https://ts2068.groups.io/g/main/message/51) | 2021-05-15 | jburrell7 |
| ⭐ [Hybrid 2068/spectrum 48k rom mod](../threads/t/hybrid-2068-spectrum-48k-rom-mod-1003549.md) | [6 💬](https://archive.org/details/ts2068messages) | 2014-03-31 | quantam2001 |
| ⭐ [TS2068 switchable ROM Method](../threads/t/ts2068-switchable-rom-method-1003516.md) | [6 💬](https://archive.org/details/ts2068messages) | 2014-01-07 | Chris Raynak |
| ⭐ [multicolour mode....](../threads/t/multicolour-mode-1003438.md) | [6 💬](https://archive.org/details/ts2068messages) | 2013-04-19 | Luis Alberto D'Ardis |
| ⭐ [Using  a ZX Interface 1 with TS2068](../threads/t/using-a-zx-interface-1-with-ts2068-1002706.md) | [6 💬](https://archive.org/details/ts2068messages) | 2010-06-28 | Rich Mellor |
| ⭐ [ZX Sectrum in VGA monitor? Anyone made it?](../threads/t/zx-sectrum-in-vga-monitor-anyone-made-it-1001684.md) | [6 💬](https://archive.org/details/ts2068messages) | 2008-02-25 | Adam Trionfo |
| ⭐ [TSPico personalities proposal and TSPico-Spectrum128 and TSPico-Spectrum128-SD m](../threads/t/tspico-personalities-proposal-and-tspico-spectrum128-and-tsp-10072.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/10072) | 2026-10-28 | Jon |
| ⭐ [ZX Sectrum in VGA monitor? Anyone made it?‏](../threads/t/zx-sectrum-in-vga-monitor-anyone-made-it-1001691.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-02-25 | Adam Trionfo |
| ⭐ [Dead Spider mod](../threads/t/dead-spider-mod-9277.md) | [3 💬](https://ts2068.groups.io/g/main/message/9277) | 2026-04-17 | Gus Lahoski |
| ⭐ [Unfinished Spectrum ROM](../threads/t/unfinished-spectrum-rom-8259.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8259) | 2025-06-25 | Ryan Gray |
| ⭐ [Questions about Spectrum Compatibility and 97% Figure](../threads/t/questions-about-spectrum-compatibility-and-97-figure-1000790.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-10-28 | Bill Loguidice |
| ⭐ [Spider Mod for ZX Spectrum 48 Series 2 PCB](../threads/t/spider-mod-for-zx-spectrum-48-series-2-pcb-6283.md) | [2 💬](https://ts2068.groups.io/g/main/message/6283) | 2024-03-09 | John Lech |
| ⭐ [ZX-Basicus](../threads/t/zx-basicus-7820.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7820) | 2025-03-12 | Ryan Gray |
| ⭐ Expanded memory usage: 2068 AISkill updates and a look at the Spectrum 128 and C | [1 💬](https://ts2068.groups.io/g/main/message/10079) | 2026-10-29 | Jon |
| ⭐ [ZX Spectrum machine language book available as download](../threads/t/zx-spectrum-machine-language-book-available-as-download-7832.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7832) | 2025-03-14 | David Anderson |
| [The Spectrum from Retro Games is now available...just not in North America - But](../threads/t/the-spectrum-from-retro-games-is-now-available-just-not-in-n-7340.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/7340) | 2024-12-23 | Adam Trionfo |
| [How active are TS2068 users?](../threads/t/how-active-are-ts2068-users-1003894.md) [↳](../threads/t/how-active-are-ts2068-users-1003894.md) | [33 💬](https://archive.org/details/ts2068messages) | 2017-05-20 | Bill Loguidice |
| [C64](../threads/t/c64-8636.md) [↳ #8660](https://ts2068.groups.io/g/main/message/8660) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/8636) | 2025-10-22 | Adam Trionfo |
| [Spectrum Next Availability?](../threads/t/spectrum-next-availability-8764.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/8764) | 2026-01-11 | Adam Trionfo |
| [What if Timex stayed in the market](../threads/t/what-if-timex-stayed-in-the-market-1003316.md) | [21 💬](https://archive.org/details/ts2068messages) | 2012-08-22 | Marvio Santos |
| [Spectrum Next 2.0](../threads/t/spectrum-next-2-0-5764.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5764) | 2024-02-12 | Greg Skuza |
| [Blast From the Past](../threads/t/blast-from-the-past-1003203.md) | [18 💬](https://archive.org/details/ts2068messages) | 2013-05-13 | lvnmgk |
| [Old newsletters to give away](../threads/t/old-newsletters-to-give-away-1001879.md) | [17 💬](https://archive.org/details/ts2068messages) | 2008-08-13 | Don Dindang |
| [TS-260 vs ZX Spectrum 128K](../threads/t/ts-260-vs-zx-spectrum-128k-1001564.md) | [17 💬](https://archive.org/details/ts2068messages) | 2008-01-11 | M. Emrah Oral |
| [Other Sinclairs](../threads/t/other-sinclairs-1001208.md) | [17 💬](https://archive.org/details/ts2068messages) | 2007-06-16 | Al Hartman |
| [What Game Should I Try First With Spectrum Cartridge?](../threads/t/what-game-should-i-try-first-with-spectrum-cartridge-1001785.md) | [16 💬](https://archive.org/details/ts2068messages) | 2009-07-12 | Adam Trionfo |
| ["Gaming the Iron Curtain Book" and Eastern Bloc Spectrum Clones](../threads/t/gaming-the-iron-curtain-book-and-eastern-bloc-spectrum-clone-8888.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8888) | 2026-01-04 | Brett Hallen |
| [Anyone seen my Timex Sinclair 2065 Microdrive?](../threads/t/anyone-seen-my-timex-sinclair-2065-microdrive-5779.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/5779) | 2024-01-28 | Carl Miles |
| [Loading video games from vinyl records \| ZX Spectrum Thompson Twins Adventure G](../threads/t/loading-video-games-from-vinyl-records-zx-spectrum-thompson--6549.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6549) | 2024-05-20 | Adam Trionfo |
| [Old Spectrum Newbie TS2068](../threads/t/old-spectrum-newbie-ts2068-1000105.md) | [9 💬](https://archive.org/details/ts2068messages) | 2002-09-26 | William McBrine |
| [TS2068 / spectrum](../threads/t/ts2068-spectrum-1000081.md) 📎 | [9 💬](https://archive.org/details/ts2068messages) | 2002-09-14 | William McBrine |
| [I "met" the author of a ZX program, decades after the fact!](../threads/t/i-met-the-author-of-a-zx-program-decades-after-the-fact-1001963.md) | [9 💬](https://archive.org/details/ts2068messages) | 2008-11-28 | Adam Trionfo |
| [AY-3 Sound Chip Article](../threads/t/ay-3-sound-chip-article-7325.md) | [8 💬](https://ts2068.groups.io/g/main/message/7325) | 2024-11-20 | josef.jelinek |
| [[SpecDrum] - Information](../threads/t/specdrum-information-1001173.md) | [8 💬](https://archive.org/details/ts2068messages) | 2006-12-14 | [CVN].Gitann0 |
| [The Sinclair QL and HiSoft BASIC for the Atari ST and Amiga](../threads/t/the-sinclair-ql-and-hisoft-basic-for-the-atari-st-and-amiga-8912.md) | [8 💬](https://ts2068.groups.io/g/main/message/8912) | 2026-01-07 | David Anderson |
| [Those Russian Sinclair Computers](../threads/t/those-russian-sinclair-computers-838.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/838) | 2022-02-23 | Adam Trionfo |
| [Wireless ZX Spectrum :)](../threads/t/wireless-zx-spectrum-1001560.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-01-09 | Adam Trionfo |
| [SymbOS for Timex?](../threads/t/symbos-for-timex-1001344.md) | [8 💬](https://archive.org/details/ts2068messages) | 2007-08-23 | Jarek Adamski |
| [Interview with Chris Smith, Author of ZX Spectrum ULA Book](../threads/t/interview-with-chris-smith-author-of-zx-spectrum-ula-book-2286.md) | [7 💬](https://ts2068.groups.io/g/main/message/2286) | 2022-11-19 | Adam Trionfo |
| [A future project.](../threads/t/a-future-project-7518.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/7518) | 2025-01-08 | Christian Mann |
| [Technical Help Needed](../threads/t/technical-help-needed-1001247.md) | [7 💬](https://archive.org/details/ts2068messages) | 2007-05-17 | Paulo Leite |
| [Looks like Retro Games is coming out with a new "The Spectrum" computer later th](../threads/t/looks-like-retro-games-is-coming-out-with-a-new-the-spectrum-6977.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6977) | 2024-08-27 | Carl Miles |
| [ZX Spectrum 30 anniversary](../threads/t/zx-spectrum-30-anniversary-1003236.md) 📎 | [6 💬](https://archive.org/details/ts2068messages) | 2012-05-03 | fuentesea |
| [Lemon Soft Spectrum emulator](../threads/t/lemon-soft-spectrum-emulator-1003128.md) | [6 💬](https://archive.org/details/ts2068messages) | 2012-02-19 | patohd |
| [2026 TS Calendar](../threads/t/2026-ts-calendar-8907.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8907) | 2026-01-07 | Ryan Gray |
| [Didatik Gamma](../threads/t/didatik-gamma-1001890.md) | [6 💬](https://archive.org/details/ts2068messages) | 2010-01-09 | Mark Scheck |
| [The Spectrum in the US](../threads/t/the-spectrum-in-the-us-5020.md) | [6 💬](https://ts2068.groups.io/g/main/message/5020) | 2023-11-29 | Ryan Gray |
| [ZX spectrum keycaps](../threads/t/zx-spectrum-keycaps-8141.md) | [6 💬](https://ts2068.groups.io/g/main/message/8141) | 2025-06-03 | Tim H |
| [Any ZX Spectrum boards?](../threads/t/any-zx-spectrum-boards-8060.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8060) | 2025-05-18 | Christian Mann |
| [DivIDE interface‏](../threads/t/divide-interface-1001513.md) | [6 💬](https://archive.org/details/ts2068messages) | 2008-01-09 | Timex |
| [ZX Spectrum Cartridges](../threads/t/zx-spectrum-cartridges-6676.md) | [5 💬](https://ts2068.groups.io/g/main/message/6676) | 2024-07-22 | Jack Boatwright |
| [Played Pitfall II on Sinclair Spectrum Today](../threads/t/played-pitfall-ii-on-sinclair-spectrum-today-2648.md) | [5 💬](https://ts2068.groups.io/g/main/message/2648) | 2023-01-27 | Adam Trionfo |
| [zx030af6.com.....](../threads/t/zx030af6-com-1000298.md) | [5 💬](https://archive.org/details/ts2068messages) | 2003-11-23 | Stephen Wenzler |
| [Kids making Spectrum games](../threads/t/kids-making-spectrum-games-5050.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5050) | 2023-12-03 | Ryan Gray |
| [My experiences with the Bill Miller collection](../threads/t/my-experiences-with-the-bill-miller-collection-4901.md) | [5 💬](https://ts2068.groups.io/g/main/message/4901) | 2023-11-20 | Floppy Days Podcast - Ra |
| [TS2068 FPGA implementation](../threads/t/ts2068-fpga-implementation-4166.md) | [5 💬](https://ts2068.groups.io/g/main/message/4166) | 2023-08-25 | Phoebus R. Dokos |
| [Interface 1](../threads/t/interface-1-1000844.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-02-10 | Jack Boatwright |
| [New labels for my DK'Tronics keyboard.](../threads/t/new-labels-for-my-dk-tronics-keyboard-7807.md) | [5 💬](https://ts2068.groups.io/g/main/message/7807) | 2025-03-02 | Christian Mann |
| [ugBASIC](../threads/t/ugbasic-7621.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7621) | 2025-01-27 | David Anderson |
| [ZX Spectrum Question](../threads/t/zx-spectrum-question-6635.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6635) | 2024-06-15 | Claudius |
| [My visit to Portugal](../threads/t/my-visit-to-portugal-9097.md) | [4 💬](https://ts2068.groups.io/g/main/message/9097) | 2026-03-20 | Gus Lahoski |
| [Spectrum 30 event - pictures and video clips](../threads/t/spectrum-30-event-pictures-and-video-clips-1003352.md) 📎 | [4 💬](https://archive.org/details/ts2068messages) | 2012-09-12 | zxspectrum128 |
| [VCFSW](../threads/t/vcfsw-9078.md) | [4 💬](https://ts2068.groups.io/g/main/message/9078) | 2026-03-15 | qwertyfan2000 |
| [ZX  mirco drive interface to ts 2060](../threads/t/zx-mirco-drive-interface-to-ts-2060-1000414.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-07-10 | Jack Boatwright |
| [Beta Disk Interface - Need System Disk](../threads/t/beta-disk-interface-need-system-disk-1002822.md) | [4 💬](https://archive.org/details/ts2068messages) | 2011-03-16 | jboatno41 |
| [ANN: SE Basic 2.21](../threads/t/ann-se-basic-2-21-1002776.md) | [4 💬](https://archive.org/details/ts2068messages) | 2010-12-26 | cheveron |
| [Romantic Robot Videoface](../threads/t/romantic-robot-videoface-2014.md) | [4 💬](https://ts2068.groups.io/g/main/message/2014) | 2022-09-22 | David Anderson |
| [A couple new links (the actual email)](../threads/t/a-couple-new-links-the-actual-email-2004.md) | [4 💬](https://ts2068.groups.io/g/main/message/2004) | 2022-09-14 | David Anderson |
| [ZX Microdrive replicas](../threads/t/zx-microdrive-replicas-8522.md) | [4 💬](https://ts2068.groups.io/g/main/message/8522) | 2025-09-21 | David Anderson |
| [Timex related mention in article](../threads/t/timex-related-mention-in-article-5641.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5641) | 2024-01-16 | Charlie Day |
| [Looks like folks are getting their ZX Spectrum Next (KS2) Kickstarter rewards...](../threads/t/looks-like-folks-are-getting-their-zx-spectrum-next-ks2-kick-5341.md) | [4 💬](https://ts2068.groups.io/g/main/message/5341) | 2023-12-29 | Carl Miles |
| [ZX-Spectrum 48k Clone](../threads/t/zx-spectrum-48k-clone-1003569.md) | [3 💬](https://archive.org/details/ts2068messages) | 2014-05-10 | alhartman6 |
| [interface 1 and](../threads/t/interface-1-and-1000591.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-01-18 | Demetrius |
| [T/S 2068 / Spectrum Software List; was: "Re: hello I'm using the google translat](../threads/t/t-s-2068-spectrum-software-list-was-re-hello-i-m-using-the-g-1003181.md) | [3 💬](https://archive.org/details/ts2068messages) | 2012-02-09 | Adam Trionfo |
| [Bob Smith's ZX81 and ZX Spectrum Games](../threads/t/bob-smith-s-zx81-and-zx-spectrum-games-6377.md) | [3 💬](https://ts2068.groups.io/g/main/message/6377) | 2024-03-18 | Adam Trionfo |
| [For the PASCAL afflicted](../threads/t/for-the-pascal-afflicted-8628.md) | [3 💬](https://ts2068.groups.io/g/main/message/8628) | 2025-10-21 | David Anderson |
| [ZX Spectrum ray tracing](../threads/t/zx-spectrum-ray-tracing-5758.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5758) | 2024-01-25 | David Anderson |
| [ZX Spectrum Next and Timex](../threads/t/zx-spectrum-next-and-timex-8382.md) | [3 💬](https://ts2068.groups.io/g/main/message/8382) | 2025-08-09 | Josef Jelinek |
| [Update: Official World of Spectrum Timex Archive](../threads/t/update-official-world-of-spectrum-timex-archive-1002256.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-04-22 | cheveron |
| [Familiar loading noise and font in Netflix's "Choose or Die"](../threads/t/familiar-loading-noise-and-font-in-netflix-s-choose-or-die-1281.md) | [3 💬](https://ts2068.groups.io/g/main/message/1281) | 2022-04-19 | zxspectrum128 |
| [TIMEX SINCLAIR IN THE U.K.](../threads/t/timex-sinclair-in-the-u-k-1001955.md) | [3 💬](https://archive.org/details/ts2068messages) | 2008-07-22 | Alan Giles |
| [Zebra Systems Spectrum ROM 'cart'](../threads/t/zebra-systems-spectrum-rom-cart-1001780.md) | [3 💬](https://archive.org/details/ts2068messages) | 2008-03-21 | Louis Florit |
| [Wireless ZX Spectrum :)‏](../threads/t/wireless-zx-spectrum-1001587.md) | [3 💬](https://archive.org/details/ts2068messages) | 2008-02-14 | Adam Trionfo |
| [Just arrived in the mail: DVD copy of "The Rubber Keyed Wonder" - 40 Years of th](../threads/t/just-arrived-in-the-mail-dvd-copy-of-the-rubber-keyed-wonder-7602.md) | [3 💬](https://ts2068.groups.io/g/main/message/7602) | 2025-02-09 | Carl Miles |
| [SPECTRUM NTSC?](../threads/t/spectrum-ntsc-1001242.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-02-24 | John Von Draugr |
| [The TENET network](../threads/t/the-tenet-network-7269.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7269) | 2024-10-29 | David Anderson |
| [AI recreations of ZX Spectrum loading screens](../threads/t/ai-recreations-of-zx-spectrum-loading-screens-9322.md) | [2 💬](https://ts2068.groups.io/g/main/message/9322) | 2026-04-28 | Josef Jelinek |
| [ZX Spectrum Recreated...](../threads/t/zx-spectrum-recreated-1003635.md) | [2 💬](https://archive.org/details/ts2068messages) | 2015-06-07 | alhartman6 |
| [Another ZX Spectrum image tool](../threads/t/another-zx-spectrum-image-tool-9306.md) | [2 💬](https://ts2068.groups.io/g/main/message/9306) | 2026-04-24 | David Anderson |
| [Spectrum board testing](../threads/t/spectrum-board-testing-9159.md) | [2 💬](https://ts2068.groups.io/g/main/message/9159) | 2026-04-02 | Gus Lahoski |
| [Warajevo Emulator & DOSBox](../threads/t/warajevo-emulator-dosbox-1003350.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-09-10 | hatulzabad |
| [ZX hardware](../threads/t/zx-hardware-1000402.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-07-01 | Demetrius |
| [Building a Raspberry Pi Pico Powered ZX Spectrum - YouTube Video](../threads/t/building-a-raspberry-pi-pico-powered-zx-spectrum-youtube-vid-5831.md) | [2 💬](https://ts2068.groups.io/g/main/message/5831) | 2024-02-02 | Carl Miles |
| [New bus interface for ZX Spectrum!](../threads/t/new-bus-interface-for-zx-spectrum-1000235.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-07-19 | Jarek Adamski |
| [ANN: SE Basic RC1 / AY tables](../threads/t/ann-se-basic-rc1-ay-tables-1002521.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-02-21 | cheveron |
| [Spectrenstein Mk I](../threads/t/spectrenstein-mk-i-8332.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8332) | 2025-07-21 | Christian Mann |
| [Spectrum 128+ Computer](../threads/t/spectrum-128-computer-1000005.md) | [2 💬](https://archive.org/details/ts2068messages) | 2001-11-12 | Dane Stegman |
| [Quicksilva Software](../threads/t/quicksilva-software-1001952.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-07-15 | Adam Trionfo |
| [Nice article about the Load ZX Spectrum Museum](../threads/t/nice-article-about-the-load-zx-spectrum-museum-987.md) | [2 💬](https://ts2068.groups.io/g/main/message/987) | 2022-03-11 | David Anderson |
| [Somewhat related to Adam’s lite exploration](../threads/t/somewhat-related-to-adam-s-lite-exploration-890.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/890) | 2022-02-28 | David Anderson |
| ZX Spectrum single-board computer with a built-in keyboard and display | [1 💬](https://ts2068.groups.io/g/main/message/7336) | 2024-11-21 | peyton.bratton |
| [NTSC. sinclair](../threads/t/ntsc-sinclair-1001225.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-01-26 | Demetrius |
| [ANN: Spectrum SE 0.39/128 Basic for Spectrum SE](../threads/t/ann-spectrum-se-0-39-128-basic-for-spectrum-se-1000939.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-04-05 | Andrew Owen |
| [Hi-Colour Games](../threads/t/hi-colour-games-1000888.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-02-05 | Andrew Owen |
| Spectrum Handheld by hypermegatech | [1 💬](https://ts2068.groups.io/g/main/message/9336) | 2026-04-30 | Adam Trionfo |
| Spectrum screen editor | [1 💬](https://ts2068.groups.io/g/main/message/9259) | 2026-04-12 | David Anderson |
| A Monumental Breakthrough | [1 💬](https://ts2068.groups.io/g/main/message/9193) | 2026-04-03 | Gus Lahoski |
| [ZX Spectrum Laptop](../threads/t/zx-spectrum-laptop-1003344.md) | [1 💬](https://archive.org/details/ts2068messages) | 2012-08-20 | pxx1_2000_32724 |
| [AYLand - AY music in internet radio](../threads/t/ayland-ay-music-in-internet-radio-1000586.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-12-20 | Jarek Adamski |
| [Spectrum and Clones Computer Show, Norwich, England](../threads/t/spectrum-and-clones-computer-show-norwich-england-1000536.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-10-23 | indygolunaria |
| [Need ZX Spectrum Emulator ROM](../threads/t/need-zx-spectrum-emulator-rom-1000516.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-09-15 | hatulzabad |
| [ZX mirco drive interface to ts 2060](../threads/t/zx-mirco-drive-interface-to-ts-2060-1000428.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-07-08 | David Solly |
| [World of Spectrum now has a Timex Archive](../threads/t/world-of-spectrum-now-has-a-timex-archive-1002769.md) | [1 💬](https://archive.org/details/ts2068messages) | 2010-11-30 | cheveron |
| ZX Spectrum Raytracer | [1 💬](https://ts2068.groups.io/g/main/message/5857) | 2024-02-03 | Charlie Day |
| 10 print on the ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/8531) | 2025-09-21 | Tim H |
| [ROM for Timex Interfaace with ZX+3 compatibility](../threads/t/rom-for-timex-interfaace-with-zx-3-compatibility-1000185.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-03-02 | Jarek Adamski |
| [TS2068 created because the UK Spectrum wouldn't have passed FCC regs?](../threads/t/ts2068-created-because-the-uk-spectrum-wouldn-t-have-passed--1000180.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-02-28 | indygolunaria |
| Addendum-to Danial Santos re; 2068 to monitor | [1 💬](https://ts2068.groups.io/g/main/message/8376) | 2025-08-02 | RichJ |
| ZX-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8215) | 2025-06-16 | Ryan Gray |
| [Sir Clive Sinclair Presentation](../threads/t/sir-clive-sinclair-presentation-1001772.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-03-18 | Adam Trionfo |
| [T/S 2000-- was is Just Meant to be a Spectrum?](../threads/t/t-s-2000-was-is-just-meant-to-be-a-spectrum-1001706.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-02-27 | Adam Trionfo |
| [Invitation to CSSCGC 2008](../threads/t/invitation-to-csscgc-2008-1001661.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-02-07 | digitalprawn |
| [Rogue-like for the Spectrum](../threads/t/rogue-like-for-the-spectrum-3990.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3990) | 2023-07-08 | David Anderson |
| Recording of 12/20 meeting now available! | [1 💬](https://ts2068.groups.io/g/main/message/582) | 2021-12-22 | David Anderson |
| USB Keyboard Interface for ZX Spectrum in development! | [1 💬](https://ts2068.groups.io/g/main/message/3923) | 2023-06-28 | Carl Miles |
| [Timex 2068 In America Using Spectrum Software](../threads/t/timex-2068-in-america-using-spectrum-software-1001384.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-11-19 | Adam Trionfo |
| [ZX Interface 1 for sale](../threads/t/zx-interface-1-for-sale-1001971.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-11-28 | zxbruno |
| [Spectrum demo/Kraftwerk cover](../threads/t/spectrum-demo-kraftwerk-cover-3030.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/3030) | 2023-03-25 | David Anderson |
| [Finally selling the Didaktik Gama](../threads/t/finally-selling-the-didaktik-gama-1002749.md) | [7 💬](https://archive.org/details/ts2068messages) | 2010-12-12 | Mark Scheck |
| [At Least the Shipping is Free.....](../threads/t/at-least-the-shipping-is-free-1002072.md) [↳](../threads/t/at-least-the-shipping-is-free-1002072.md) | [6 💬](https://archive.org/details/ts2068messages) | 2009-01-27 | backwoods_bob |
| [Timex 2068 Twister board](../threads/t/timex-2068-twister-board-287.md) | [5 💬](https://ts2068.groups.io/g/main/message/287) | 2021-08-05 | Willie Jones |
| ["ZX Spectrum... never heard of it"](../threads/t/zx-spectrum-never-heard-of-it-1002699.md) | [4 💬](https://archive.org/details/ts2068messages) | 2010-05-15 | Bill Loguidice |
| [Spectrum inspired music video](../threads/t/spectrum-inspired-music-video-1003575.md) | [2 💬](https://archive.org/details/ts2068messages) | 2014-06-10 | mauricio_impallari |
| [Spectrum ZX-LPrint III printer interface listed on eBay](../threads/t/spectrum-zx-lprint-iii-printer-interface-listed-on-ebay-1002415.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-08-12 | Rod H |
| TS Online User Group Meeting Monday May 4 | [1 💬](https://ts2068.groups.io/g/main/message/9338) | 2026-05-02 | David Anderson |
| [ZX Spectrum Astrocade Collection](../threads/t/zx-spectrum-astrocade-collection-2810.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2810) | 2023-02-08 | Adam Trionfo |
| Project Update #66: ZX Spectrum Next by Henrique Olifiers | [1 💬](https://ts2068.groups.io/g/main/message/8164) | 2025-06-02 | David Anderson |
| [Modified ZX Spectrum 128K +2A for sale](../threads/t/modified-zx-spectrum-128k-2a-for-sale-1002061.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-12-21 | zxbruno |
| [ZX Spectrum 128K +2 and more for sale](../threads/t/zx-spectrum-128k-2-and-more-for-sale-1001980.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-12-02 | zxbruno |
| [[Fwd: New site as a gift for ZX Spectrum birthday: MySpeccy.com]](../threads/t/fwd-new-site-as-a-gift-for-zx-spectrum-birthday-myspeccy-com-1001819.md) 📎 | [1 💬](https://archive.org/details/ts2068messages) | 2008-04-22 | Jack Boatwright |
| [TS-260 vs ZX Spectrum 128K‏](../threads/t/ts-260-vs-zx-spectrum-128k-1001584.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-01-09 | Adam Trionfo |
| [Sinclair ZX Spectrum 48K for sale](../threads/t/sinclair-zx-spectrum-48k-for-sale-1001311.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-07-28 | zxbruno |
| [Sinclair ZX Spectrum 128k](../threads/t/sinclair-zx-spectrum-128k-1001278.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-05-27 | Demetrius |