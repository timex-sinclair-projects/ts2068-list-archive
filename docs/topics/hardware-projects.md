# Hardware projects & new boards

*DIY hardware projects and newly-made boards — PCB/KiCad/Gerber, CPLD/FPGA/GAL, expansion and interface boards.*

**159 threads · 1049 messages · 2021-05-21 → 2026-06-02**

This is one of the most generative corners of the group: a steady stream of people designing, fabricating, and selling brand-new boards for 40-year-old machines, sharing schematics and KiCad/EasyEDA/Gerber files. The dominant workflow that emerged is cheap small-batch PCB fab (JLCPCB/PCBWay, roughly $4-7 for five boards) replacing the old hand-wired pad-per-hole approach — when Michael Druckenmiller Sr. quoted $30/board from Advanced Circuits for a TS2068 serial card, Carl Miles immediately pointed him at JLCPCB. Recurring hands-on know-how circulates freely: you order oversized 80/100-pin edge connectors and cut them down (a Harbor Freight rip/table saw is the standard tool), keyways can be 3D-printed (Sculpteo) and glued in, EasyEDA/KiCad projects get cloned and re-routed collaboratively, and 27C256 EPROMs were noted as 'unobtanium,' forcing redesigns around different ROMs. David Anderson repeatedly acts as the batching/distribution hub, ordering runs of boards and 3D-printed parts on behalf of the group.

The flagship success story is Carl Miles's TS1510 Command Cartridge Player clone, which began as David's eBay listing of an original (thread 645) and turned into a fully built, documented, redesigned, and sold product. The community reverse-engineered the obscure 1510, Carl spun fresh PCBs, Ryan Gray wrote the p2ts1510 utility to generate cartridge ROM files, and the redesign added beveled cartridge connectors and a 512K cartridge; boards now ship to buyers (even to France) and have appeared at VCF. That hardware momentum carried into Carl's TS1000-to-TS1500 conversion project (using genuine TS1500 ROMs so the 1510 carts auto-run as a real TS1500 would) and a TS2068 ZX Interface 1 / Microdrive clone that also rolls in Wes Brzozowski's 'Interface Zero' network/RS-232 circuitry and David's Spectrum-ROM switcher — though Jeff Burrell flagged that the IF1 ROM places system variables where they collide with TS2068 ones, likely requiring a reworked IF1 ROM.

FPGA and CPLD work is the other major axis. Jeff Burrell's TS2068 FPGA emulator underpins both a proposed video-upgrade board (mirroring VRAM writes out to VGA, thread 1293, with room to add ULAplus) and his UnoDos/esxDOS SD-storage experiments (thread 1235), where the consensus design suggestion was to reuse the Interface 1 / Microdrive command syntax (François Lanciault's public-domain Interface1bis precedent). Several people independently tackled CP/M-capable memory boards: Eduardo Fuentes designed a Larken-RamDisk-inspired expansion that maps RAM across the full 0-64K in 8K chunks (the ULA always reads display from HOME RAM, sidestepping the video-RAM problem) with port-7 bank switching for up to ~560KB, pairing with Gustavo Pane's CP/M 2.2 implementation. Reproduction main boards were debated too — Don Dindang's Harlequin-2048-derived TC2048 clone supports home+ext ROM but not yet DOCK banking, and Claudius raised the sharp open question of whether a 'perfect' Timex clone should replicate the real TC2048/2068 /INT timing (shifted 15 T-states from the Spectrum's, which crashes top-border demos) or just match Spectrum timing.

Smaller projects round it out and show the group's range. Tim H restored a ZX Printer (3D-printed drive belt) and drove it from an Arduino Mega with a custom ZX edge-connector shield (thread 1195); a newsletter-scanning thread drifted into collaboratively routing a KiCad PCB for a Timex video digitizer, with Willie Jones learning board layout under Tim H's mentorship (thread 1254); Willie's request for a 2068 relay board produced two EasyEDA designs from David, with the Jim Stephens 'Powerful Projects with Your Timex/Sinclair' book cited as the standard (if error-prone) reference; Jon designed a resin-3D-printed TS Pico enclosure styled after the TS2068 case; and several GitHub-hosted projects (the timex-sinclair-projects org) include a corrected TS2068 typeface fixing the 1-pixel m/w width difference from Spectrum fonts. A persistent background concern across many projects is the TS2068's marginal 5V 1-amp regulator, which struggles once Twister boards, divMMCs, and other modern peripherals are hung off the expansion bus.

## Key threads

- [TS1510 on ebay (becomes Carl Miles's TS1510 clone)](https://ts2068.groups.io/g/main/message/5950) ([#5950 on groups.io](https://ts2068.groups.io/g/main/message/5950)) — An eBay listing turned into the group's flagship hardware project — Carl Miles's built-up, documented, redesigned-and-sold TS1510 cartridge-player clone with Ryan Gray's p2ts1510 utility.
- [First steps in getting Microdrives running on a TS2068](https://ts2068.groups.io/g/main/message/8617) ([#8617 on groups.io](https://ts2068.groups.io/g/main/message/8617)) — Carl's TS2068 ZX Interface 1 / Microdrive clone PCB plus Wes Brzozowski's Interface Zero circuitry, with Jeff Burrell's key warning about IF1/TS2068 system-variable conflicts.
- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/4100) ([#4100 on groups.io](https://ts2068.groups.io/g/main/message/4100)) — Eduardo Fuentes's Larken-inspired 0-64K bank-switched RAM board design plus Gustavo Pane's CP/M 2.2 implementation — the clearest worked-out new-board-for-CP/M effort.
- [Video Upgrade Board for TS2068](https://ts2068.groups.io/g/main/message/322) ([#322 on groups.io](https://ts2068.groups.io/g/main/message/322)) — Jeff Burrell's FPGA video-upgrade board mirroring VRAM to VGA, with LROS/AROS boot-ROM strategy and pointers to existing ZX-VGA-JOY / ZX-HD projects.
- [Serial Port Cards for TS2068 - 10 Ordered](https://ts2068.groups.io/g/main/message/3763) ([#3763 on groups.io](https://ts2068.groups.io/g/main/message/3763)) — Distills the group's PCB-fab playbook — JLCPCB vs Advanced Circuits pricing, cutting down oversized edge connectors, Sculpteo-printed keyways.
- [Any TS 2068 main PCB updates?](https://ts2068.groups.io/g/main/message/6971) ([#6971 on groups.io](https://ts2068.groups.io/g/main/message/6971)) — Reproduction main-board discussion: Don Dindang's Harlequin-2048-based TC2048 clone and Claudius's sharp open question about matching real Timex /INT timing vs Spectrum timing.
- [Timex Digitizer (drifted from newsletter scanning)](https://ts2068.groups.io/g/main/message/1799) ([#1799 on groups.io](https://ts2068.groups.io/g/main/message/1799)) — A newsletter-scanning thread that drifted into collaboratively routing a KiCad video-digitizer PCB, with Tim H mentoring Willie Jones in board layout.
- [Printing from Arduino to a ZX Printer](../threads/t/printing-from-arduino-to-a-zx-printer-1912.md) ([#1912 on groups.io](https://ts2068.groups.io/g/main/message/1912)) — Tim H's restoration of a ZX Printer (3D-printed belt) driven by an Arduino Mega via a custom ZX edge-connector shield — a neat self-contained DIY interface project.

## All threads (159)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ABQ User Group "Meeting" - Sat. Feb. 25, 2023](../threads/t/abq-user-group-meeting-sat-feb-25-2023-2936.md) [↳ #3507](https://ts2068.groups.io/g/main/message/3507) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/2936) | 2023-05-16 | Adam Trionfo |
| ⭐ [The Spectrum from Retro Games is now available...just not in North America - But](../threads/t/the-spectrum-from-retro-games-is-now-available-just-not-in-n-7340.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/7340) | 2024-12-23 | Adam Trionfo |
| ⭐ [TS1000 -> TS1500 Conversion Project](../threads/t/ts1000-ts1500-conversion-project-5664.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/5664) | 2024-02-22 | Carl Miles |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [That Guide to Games book and a new fun toy](../threads/t/that-guide-to-games-book-and-a-new-fun-toy-9261.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/9261) | 2026-04-29 | David Anderson |
| ⭐ [Help with Androids 2764 and EPROM cart; was Convert Dock File to BIN File?](../threads/t/help-with-androids-2764-and-eprom-cart-was-convert-dock-file-593.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/593) | 2022-01-04 | Adam Trionfo |
| ⭐ [New proud TS2068 owner (and unable to load a program)](../threads/t/new-proud-ts2068-owner-and-unable-to-load-a-program-6328.md) [↳ #6326](https://ts2068.groups.io/g/main/message/6326) | [15 💬](https://ts2068.groups.io/g/main/message/6328) | 2024-03-14 | Xundart |
| ⭐ [Storage reaching capacity](../threads/t/storage-reaching-capacity-3752.md) | [15 💬](https://ts2068.groups.io/g/main/message/3752) | 2023-06-22 | Michael A. Druckenmiller |
| ⭐ [Typed in a 1K "Galaxian" game for fun tonight](../threads/t/typed-in-a-1k-galaxian-game-for-fun-tonight-7020.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7020) | 2024-09-17 | andy |
| ⭐ [Tell us the story of getting your first (or 2nd or 3rd...) Timex Sinclair comput](../threads/t/tell-us-the-story-of-getting-your-first-or-2nd-or-3rd-timex--8183.md) | [12 💬](https://ts2068.groups.io/g/main/message/8183) | 2025-07-27 | David Anderson |
| ⭐ [Olá amigos em Portugal!](../threads/t/ol-amigos-em-portugal-5154.md) | [11 💬](https://ts2068.groups.io/g/main/message/5154) | 2023-12-10 | Adam Trionfo |
| ⭐ [Sadness for Timex Computer Corp.](../threads/t/sadness-for-timex-computer-corp-1472.md) | [11 💬](https://ts2068.groups.io/g/main/message/1472) | 2022-05-23 | Adam Trionfo |
| ⭐ [Help with Timmy Demo for 2068](../threads/t/help-with-timmy-demo-for-2068-188.md) | [11 💬](https://ts2068.groups.io/g/main/message/188) | 2021-10-27 | Adam Trionfo |
| ⭐ [WRX16 DEMO](../threads/t/wrx16-demo-3556.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3556) | 2023-05-21 | Adam Trionfo |
| ⭐ [A new game](../threads/t/a-new-game-4303.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4303) | 2023-09-22 | David Anderson |
| ⭐ [Timex Portugal documentary now with English subtitles](../threads/t/timex-portugal-documentary-now-with-english-subtitles-7702.md) | [8 💬](https://ts2068.groups.io/g/main/message/7702) | 2025-02-11 | David Anderson |
| ⭐ [Clark Calkins' CP/M-Like OS; was: UPDATED! Timex/Sinclair User Group Meeting Mon](../threads/t/clark-calkins-cp-m-like-os-was-updated-timex-sinclair-user-g-3949.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3949) | 2023-07-03 | Adam Trionfo |
| ⭐ [ts2068 - divMMC Future - Twister Board - 2040 Printer](../threads/t/ts2068-divmmc-future-twister-board-2040-printer-334.md) | [8 💬](https://ts2068.groups.io/g/main/message/334) | 2021-08-29 | Willie Jones |
| ⭐ [TS1510 Clone from Carl](../threads/t/ts1510-clone-from-carl-6724.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6724) | 2024-07-05 | andy |
| ⭐ [Testing my new TSPico and VGA video cards](../threads/t/testing-my-new-tspico-and-vga-video-cards-6687.md) | [7 💬](https://ts2068.groups.io/g/main/message/6687) | 2024-06-26 | JEFFREY L BURRELL |
| ⭐ [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| ⭐ [Romswitch - nice surprise](../threads/t/romswitch-nice-surprise-6752.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6752) | 2024-07-10 | John Lech |
| ⭐ [BB-1 Control Module](../threads/t/bb-1-control-module-6143.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6143) | 2024-02-22 | andy |
| ⭐ [T/S 2068 Review from](../threads/t/t-s-2068-review-from-965.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/965) | 2022-03-10 | Adam Trionfo |
| ⭐ [TS-1500 Schematic](../threads/t/ts-1500-schematic-966.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/966) | 2022-03-10 | Carl Miles |
| ⭐ [Timex Sinclair Online User Group Meeting Sunday, Sept 17](../threads/t/timex-sinclair-online-user-group-meeting-sunday-sept-17-4268.md) | [6 💬](https://ts2068.groups.io/g/main/message/4268) | 2023-09-16 | David Anderson |
| ⭐ [Landscape design software](../threads/t/landscape-design-software-3859.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3859) | 2023-06-21 | Mark Scheck |
| ⭐ [TS Tracker demo](../threads/t/ts-tracker-demo-9382.md) | [5 💬](https://ts2068.groups.io/g/main/message/9382) | 2026-05-20 | David Anderson |
| ⭐ [zx81 assemblers software ts2068 ie Berch, ZXAS, ZX assembler and disassembler](../threads/t/zx81-assemblers-software-ts2068-ie-berch-zxas-zx-assembler-a-8756.md) | [5 💬](https://ts2068.groups.io/g/main/message/8756) | 2025-11-21 | larry lorenson |
| ⭐ [2068 and pico info](../threads/t/2068-and-pico-info-5363.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5363) | 2024-01-15 | RichJ |
| ⭐ [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| ⭐ [Don Lancaster](../threads/t/don-lancaster-3929.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3929) | 2023-07-01 | David Anderson |
| ⭐ [Printer Advice](../threads/t/printer-advice-9030.md) [↳ #5493](https://ts2068.groups.io/g/main/message/5493) | [4 💬](https://ts2068.groups.io/g/main/message/9030) | 2026-02-11 | SuperMikeNJ |
| ⭐ [My progress using the Pico](../threads/t/my-progress-using-the-pico-6425.md) | [4 💬](https://ts2068.groups.io/g/main/message/6425) | 2024-04-03 | RichJ |
| ⭐ ["ABQ Timex Group Meeting," Nov. 17, 2022](../threads/t/abq-timex-group-meeting-nov-17-2022-2337.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2337) | 2022-11-19 | Adam Trionfo |
| ⭐ [Reminder: Monday meeting moved to July 11](../threads/t/reminder-monday-meeting-moved-to-july-11-1752.md) | [4 💬](https://ts2068.groups.io/g/main/message/1752) | 2022-07-08 | David Anderson |
| ⭐ [TS Pico External Commands](../threads/t/ts-pico-external-commands-5255.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5255) | 2023-12-27 | Ricardo Calcagno |
| ⭐ [50 Years of Text Games](../threads/t/50-years-of-text-games-1698.md) [↳ #1685](https://ts2068.groups.io/g/main/message/1685) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1698) | 2022-06-30 | David Anderson |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [Interesting stuff on ftp.nvg.ntnu.no](../threads/t/interesting-stuff-on-ftp-nvg-ntnu-no-3554.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/3554) | 2023-05-19 | David Anderson |
| ⭐ [A happy day!](../threads/t/a-happy-day-58.md) | [4 💬](https://ts2068.groups.io/g/main/message/58) | 2021-05-21 | exile_in_paradise |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [Carl Miles](../threads/t/carl-miles-9068.md) | [3 💬](https://ts2068.groups.io/g/main/message/9068) | 2026-03-09 | RichJ |
| ⭐ [Unknown tape format?](../threads/t/unknown-tape-format-8741.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8741) | 2025-11-12 | Jackson |
| ⭐ [TS1000/ZX81 books](../threads/t/ts1000-zx81-books-1881.md) | [3 💬](https://ts2068.groups.io/g/main/message/1881) | 2022-08-26 | Ryan Gray |
| ⭐ [Reminder: next meeting is Sunday, July 24](../threads/t/reminder-next-meeting-is-sunday-july-24-1795.md) [↳ #1693](https://ts2068.groups.io/g/main/message/1693) | [3 💬](https://ts2068.groups.io/g/main/message/1795) | 2022-07-20 | David Anderson |
| ⭐ [Assemble-able ROM Files](../threads/t/assemble-able-rom-files-1785.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1785) | 2022-07-17 | JEFFREY L BURRELL |
| ⭐ [Using CDs for the TS computers.](../threads/t/using-cds-for-the-ts-computers-7908.md) | [3 💬](https://ts2068.groups.io/g/main/message/7908) | 2025-04-02 | Christian Mann |
| ⭐ [Is this worth bidding on? Timex FDD3000, no Timex Interface module included...](../threads/t/is-this-worth-bidding-on-timex-fdd3000-no-timex-interface-mo-832.md) | [3 💬](https://ts2068.groups.io/g/main/message/832) | 2022-02-21 | Scott Hardin |
| ⭐ [Trade](../threads/t/trade-446.md) | [3 💬](https://ts2068.groups.io/g/main/message/446) | 2021-11-09 | Bobby Avi |
| ⭐ [A Few Questions](../threads/t/a-few-questions-7177.md) | [3 💬](https://ts2068.groups.io/g/main/message/7177) | 2024-10-09 | Thomas Hynes |
| ⭐ [found if anyone is collecting units - CZERWENY CZ2000](../threads/t/found-if-anyone-is-collecting-units-czerweny-cz2000-7124.md) | [3 💬](https://ts2068.groups.io/g/main/message/7124) | 2024-10-04 | Thomas Hynes |
| ⭐ [Retro computer fairs-Timex Sinclair presence](../threads/t/retro-computer-fairs-timex-sinclair-presence-2912.md) | [2 💬](https://ts2068.groups.io/g/main/message/2912) | 2023-02-26 | qwertyfan2000 |
| ⭐ [a bit of modem history](../threads/t/a-bit-of-modem-history-6371.md) [↳ #5962](https://ts2068.groups.io/g/main/message/5962) | [2 💬](https://ts2068.groups.io/g/main/message/6371) | 2024-03-18 | Paul Holmgren |
| ⭐ [TS2068 Version of 10 PRINT CHR$(205.5+RND(1)); : GOTO 10](../threads/t/ts2068-version-of-10-print-chr-205-5-rnd-1-goto-10-1379.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1379) | 2022-05-03 | Adam Trionfo |
| ⭐ [Mastering Machine Code on Your ZX81](../threads/t/mastering-machine-code-on-your-zx81-1361.md) | [2 💬](https://ts2068.groups.io/g/main/message/1361) | 2022-05-02 | Adam Trionfo |
| ⭐ [TS1500 features](../threads/t/ts1500-features-4869.md) [↳ #4871](https://ts2068.groups.io/g/main/message/4871) | [2 💬](https://ts2068.groups.io/g/main/message/4869) | 2023-11-18 | Ryan Gray |
| ⭐ [Paul DeMelto, TS1000 donations.](../threads/t/paul-demelto-ts1000-donations-4706.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4706) | 2023-11-04 | *** |
| ⭐ [A program modified by Willie](../threads/t/a-program-modified-by-willie-1163.md) [↳ #79](https://ts2068.groups.io/g/main/message/79) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1163) | 2022-04-01 | David Anderson |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ AZ80 assembler modification to output decimal data instead of hex data in LST fi | [1 💬](https://ts2068.groups.io/g/main/message/6894) | 2024-08-05 | qwertyfan2000 |
| ⭐ [First tape converted](../threads/t/first-tape-converted-6856.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6856) | 2024-07-28 | Joe VandeZande |
| ⭐ Timex hardware and books mentioned on | [1 💬](https://ts2068.groups.io/g/main/message/6773) | 2024-07-12 | qwertyfan2000 |
| ⭐ TS Online User Group Meeting Sunday March 15 | [1 💬](https://ts2068.groups.io/g/main/message/9076) | 2026-03-14 | David Anderson |
| ⭐ [Looking for Conquest by Lloyd Dreger](../threads/t/looking-for-conquest-by-lloyd-dreger-9073.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9073) | 2026-03-12 | David Anderson |
| ⭐ Reminder: Timex/Sinclair Online User Group Meeting Monday Apr 1 [↳ #6224](https://ts2068.groups.io/g/main/message/6224) | [1 💬](https://ts2068.groups.io/g/main/message/6414) | 2024-03-31 | David Anderson |
| ⭐ Pico | [1 💬](https://ts2068.groups.io/g/main/message/6402) | 2024-03-27 | RichJ |
| ⭐ Latest meetings are now YouTube | [1 💬](https://ts2068.groups.io/g/main/message/2390) | 2022-11-26 | David Anderson |
| ⭐ Some updates to TimexSinclair.com and other fun things | [1 💬](https://ts2068.groups.io/g/main/message/2373) | 2022-11-20 | David Anderson |
| ⭐ Event: Timex Sinclair User Group Meeting (First Monday) - Monday, November 3, 20 | [1 💬](https://ts2068.groups.io/g/main/message/8697) | 2025-10-28 | Group Notification |
| ⭐ Timex/Sinclair Online User Group Meeting: Sunday, Oct 16 | [1 💬](https://ts2068.groups.io/g/main/message/2123) | 2022-10-13 | David Anderson |
| ⭐ What's New at Andertone? [↳ #5771](https://ts2068.groups.io/g/main/message/5771) | [1 💬](https://ts2068.groups.io/g/main/message/5792) | 2024-01-27 | David Anderson |
| ⭐ Terminal Emulator Idea | [1 💬](https://ts2068.groups.io/g/main/message/4304) | 2023-09-18 | John Mobley |
| ⭐ [Cancelled Event: Timex Sinclair User Group Meeting (First Monday) - Monday, Apri](../threads/t/cancelled-event-timex-sinclair-user-group-meeting-first-mond-7855.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7855) | 2025-03-26 | Group Notification |
| ⭐ Event: Timex Sinclair User Group Meeting (Sunday afternoon) - Sunday, March 16,  | [1 💬](https://ts2068.groups.io/g/main/message/7819) | 2025-03-09 | Group Notification |
| ⭐ [Looking for: TS 1000 - User Manual Clarification and Corrections PDF](../threads/t/looking-for-ts-1000-user-manual-clarification-and-correction-781.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/781) | 2022-02-17 | David Anderson |
| ⭐ Reminder: Timex/Sinclair Online User Group Meeting Monday August 7 | [1 💬](https://ts2068.groups.io/g/main/message/4104) | 2023-08-06 | David Anderson |
| ⭐ My Efforts Page | [1 💬](https://ts2068.groups.io/g/main/message/4035) | 2023-07-19 | Michael A. Druckenmiller |
| ⭐ Now: Timex Sinclair User Group Meeting (Sunday afternoon) - Sunday, January 19,  | [1 💬](https://ts2068.groups.io/g/main/message/7547) | 2025-01-19 | Group Notification |
| ⭐ TS1500 cartridge systems | [1 💬](https://ts2068.groups.io/g/main/message/7463) | 2024-12-20 | RichJ |
| ⭐ Mutual Timex Hobby; was: Re: [TS-Pico] Problem .dck files | [1 💬](https://ts2068.groups.io/g/main/message/7300) | 2024-11-11 | Adam Trionfo |
| ⭐ JLO disk system review addendum | [1 💬](https://ts2068.groups.io/g/main/message/7243) | 2024-10-24 | RichJ |
| ⭐ TS Online User Group Meeting Sunday October 20 | [1 💬](https://ts2068.groups.io/g/main/message/7223) | 2024-10-16 | David Anderson |
| ⭐ eightyone loading issue [↳ #3365](https://ts2068.groups.io/g/main/message/3365) | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| [Modems and Voice-Over-IP Lines](../threads/t/modems-and-voice-over-ip-lines-5281.md) 📎 | [84 💬](https://ts2068.groups.io/g/main/message/5281) | 2024-03-12 | Adam Trionfo |
| ["64 Column Mode Support" from T/S BASIC; was: New Timex documents uploaded](../threads/t/64-column-mode-support-from-t-s-basic-was-new-timex-document-4481.md) 📎 | [49 💬](https://ts2068.groups.io/g/main/message/4481) | 2023-12-01 | Adam Trionfo |
| [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| [Good Morning and a strange question](../threads/t/good-morning-and-a-strange-question-4769.md) | [16 💬](https://ts2068.groups.io/g/main/message/4769) | 2023-11-11 | Adam Trionfo |
| [Albuquerque Timex User Group Meeting (Monday, June 24, 2024)](../threads/t/albuquerque-timex-user-group-meeting-monday-june-24-2024-6694.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/6694) | 2024-07-08 | Adam Trionfo |
| [JLO Disk Interface](../threads/t/jlo-disk-interface-384.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/384) | 2022-01-28 | Willie Jones |
| [Robotics and the Sinclair and Timex computers](../threads/t/robotics-and-the-sinclair-and-timex-computers-8584.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/8584) | 2025-10-09 | Richard Rowland |
| [Timex/Sinclair Online User Group meeting 4/24/22 Comments](../threads/t/timex-sinclair-online-user-group-meeting-4-24-22-comments-1339.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/1339) | 2022-05-06 | David Anderson |
| [Discord](../threads/t/discord-4145.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4145) | 2023-08-25 | Louis Florit |
| [COM210: Telephone Modem](../threads/t/com210-telephone-modem-4126.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4126) | 2023-08-14 | Senen Rački |
| [Wifi modem for TS-2068 via joystick port](../threads/t/wifi-modem-for-ts-2068-via-joystick-port-7205.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7205) | 2024-10-23 | Ricardo Calcagno |
| [To Carl re: TS1510 games](../threads/t/to-carl-re-ts1510-games-6987.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6987) | 2024-09-27 | Ryan Gray |
| [Tricky Z80 Code](../threads/t/tricky-z80-code-8937.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8937) | 2026-01-12 | T2 |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday May 6](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-may-6520.md) | [8 💬](https://ts2068.groups.io/g/main/message/6520) | 2024-05-29 | David Anderson |
| [AY-3 Sound Chip Article](../threads/t/ay-3-sound-chip-article-7325.md) | [8 💬](https://ts2068.groups.io/g/main/message/7325) | 2024-11-21 | josef.jelinek |
| [retro TV/Monitor](../threads/t/retro-tv-monitor-6108.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6108) | 2024-02-23 | Paul Holmgren |
| [Out of Curiosity - TS 2068 Peripheral](../threads/t/out-of-curiosity-ts-2068-peripheral-7109.md) | [7 💬](https://ts2068.groups.io/g/main/message/7109) | 2024-10-02 | Thomas Hynes |
| [Video inverter for TS1000](../threads/t/video-inverter-for-ts1000-6640.md) | [6 💬](https://ts2068.groups.io/g/main/message/6640) | 2024-06-14 | Greg Skuza |
| [Sinclair ZX81 Assembly Language](../threads/t/sinclair-zx81-assembly-language-8552.md) | [6 💬](https://ts2068.groups.io/g/main/message/8552) | 2025-10-10 | John Mobley |
| [New Theme Song for the Group - Oh yeah I couldn't help myself](../threads/t/new-theme-song-for-the-group-oh-yeah-i-couldn-t-help-myself-8018.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8018) | 2025-05-05 | Thomas Hynes |
| [New (and old) stuff for your TS computer(s)](../threads/t/new-and-old-stuff-for-your-ts-computer-s-4387.md) | [6 💬](https://ts2068.groups.io/g/main/message/4387) | 2023-09-29 | David Anderson |
| [Halley's Comet](../threads/t/halley-s-comet-4155.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4155) | 2023-08-25 | David Anderson |
| [TS2068 Internal Power Supply Replacement / Repair](../threads/t/ts2068-internal-power-supply-replacement-repair-295.md) [↳ #344](https://ts2068.groups.io/g/main/message/344) | [6 💬](https://ts2068.groups.io/g/main/message/295) | 2021-09-02 | Carl Miles |
| [Meeting Summary for TSU Meeting SUNDAY](../threads/t/meeting-summary-for-tsu-meeting-sunday-4335.md) | [6 💬](https://ts2068.groups.io/g/main/message/4335) | 2024-11-21 | David Anderson |
| [Reminder: Timex/Sinclair Online User Group 1st Monday Meeting Sept 5](../threads/t/reminder-timex-sinclair-online-user-group-1st-monday-meeting-1919.md) | [5 💬](https://ts2068.groups.io/g/main/message/1919) | 2022-08-31 | David Anderson |
| [Pro/File 2068 Database Online?](../threads/t/pro-file-2068-database-online-1557.md) | [5 💬](https://ts2068.groups.io/g/main/message/1557) | 2022-06-16 | Adam Trionfo |
| [TS2068 FPGA implementation](../threads/t/ts2068-fpga-implementation-4166.md) | [5 💬](https://ts2068.groups.io/g/main/message/4166) | 2023-08-25 | Phoebus R. Dokos |
| [programmable joystick](../threads/t/programmable-joystick-8166.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8166) | 2025-06-03 | larry lorenson |
| [BASIC Games; was: Re: Compute magazine](../threads/t/basic-games-was-re-compute-magazine-7954.md) [↳ #7959](https://ts2068.groups.io/g/main/message/7959) | [4 💬](https://ts2068.groups.io/g/main/message/7954) | 2025-04-20 | qwertyfan2000 |
| [Zx Zine Magazine](../threads/t/zx-zine-magazine-7586.md) | [4 💬](https://ts2068.groups.io/g/main/message/7586) | 2025-02-10 | SuperMikeNJ |
| [ZX81/TS1000/TS1500 System ROM Replacement Cartridge and Interface PCB running SP](../threads/t/zx81-ts1000-ts1500-system-rom-replacement-cartridge-and-inte-7465.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7465) | 2024-12-22 | Carl Miles |
| [FREE ZX81 & TS-1000 Cases](../threads/t/free-zx81-ts-1000-cases-7091.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7091) | 2024-10-04 | Code Surfer |
| [update regarding the TS1510 cartridge adapters, to Carl](../threads/t/update-regarding-the-ts1510-cartridge-adapters-to-carl-6759.md) | [3 💬](https://ts2068.groups.io/g/main/message/6759) | 2024-07-12 | RichJ |
| [Randomly scrolling](../threads/t/randomly-scrolling-6288.md) | [3 💬](https://ts2068.groups.io/g/main/message/6288) | 2024-03-18 | Mark Scheck |
| [QL birthday](../threads/t/ql-birthday-5685.md) | [3 💬](https://ts2068.groups.io/g/main/message/5685) | 2024-01-17 | Mark Scheck |
| [The fireplace program](../threads/t/the-fireplace-program-5317.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5317) | 2023-12-24 | David Anderson |
| [David,](../threads/t/david-7904.md) [↳ #7871](https://ts2068.groups.io/g/main/message/7871) | [3 💬](https://ts2068.groups.io/g/main/message/7904) | 2025-04-01 | RichJ |
| [2068 Key Board](../threads/t/2068-key-board-3916.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3916) | 2023-06-28 | Willie Jones |
| [A reference and a question](../threads/t/a-reference-and-a-question-7528.md) | [3 💬](https://ts2068.groups.io/g/main/message/7528) | 2025-01-09 | Ricardo Calcagno |
| [Bad 2068?!](../threads/t/bad-2068-9454.md) [↳ #9449](https://ts2068.groups.io/g/main/message/9449) | [2 💬](https://ts2068.groups.io/g/main/message/9454) | 2026-06-02 | RichJ |
| [Tim and Paul’s Rhode Island Road Trip](../threads/t/tim-and-paul-s-rhode-island-road-trip-3033.md) | [2 💬](https://ts2068.groups.io/g/main/message/3033) | 2023-03-25 | David Anderson |
| [BSOD](../threads/t/bsod-6792.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6792) | 2024-07-19 | David Anderson |
| [2068 home brew cartridges](../threads/t/2068-home-brew-cartridges-6679.md) | [2 💬](https://ts2068.groups.io/g/main/message/6679) | 2024-06-24 | Jay M |
| [Computer Shopper articles](../threads/t/computer-shopper-articles-8961.md) | [2 💬](https://ts2068.groups.io/g/main/message/8961) | 2026-01-21 | David Anderson |
| [Nov. Monday Meeting?](../threads/t/nov-monday-meeting-2222.md) | [2 💬](https://ts2068.groups.io/g/main/message/2222) | 2022-10-26 | Adam Trionfo |
| [Hackaday on the 1000 keyboard](../threads/t/hackaday-on-the-1000-keyboard-2230.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2230) | 2022-10-25 | David Anderson |
| [Pico loading error](../threads/t/pico-loading-error-8339.md) | [2 💬](https://ts2068.groups.io/g/main/message/8339) | 2025-07-22 | RichJ |
| [Meeting Summary for TSU Meeting MONDAY](../threads/t/meeting-summary-for-tsu-meeting-monday-8165.md) | [2 💬](https://ts2068.groups.io/g/main/message/8165) | 2025-06-03 | David Anderson |
| [2068 Power supply mod - Dave's U-Tube video](../threads/t/2068-power-supply-mod-dave-s-u-tube-video-3842.md) | [2 💬](https://ts2068.groups.io/g/main/message/3842) | 2023-06-20 | Willie Jones |
| [CP 400](../threads/t/cp-400-3668.md) [↳ #3634](https://ts2068.groups.io/g/main/message/3634) | [2 💬](https://ts2068.groups.io/g/main/message/3668) | 2023-05-31 | John Mobley |
| [JLO Hard drive interface (Oliger Disk Interface)](../threads/t/jlo-hard-drive-interface-oliger-disk-interface-308.md) | [2 💬](https://ts2068.groups.io/g/main/message/308) | 2021-08-17 | Willie Jones |
| [Narrating cassette tape contents](../threads/t/narrating-cassette-tape-contents-3484.md) | [2 💬](https://ts2068.groups.io/g/main/message/3484) | 2023-05-10 | qwertyfan2000 |
| TS Online User Group Meeting Monday June 1 | [1 💬](https://ts2068.groups.io/g/main/message/9440) | 2026-05-30 | David Anderson |
| [Sat. Mar. 11, 2023: ABQ User Group "Meeting"](../threads/t/sat-mar-11-2023-abq-user-group-meeting-3001.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3001) | 2023-03-17 | Adam Trionfo |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, May 4, 2026 #c | [1 💬](https://ts2068.groups.io/g/main/message/9320) | 2026-04-28 | Group Notification |
| Reminder: User Group Meeting Monday July 1 | [1 💬](https://ts2068.groups.io/g/main/message/6719) | 2024-06-30 | David Anderson |
| 32K WRX compatible RAM for ZX81/TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/6689) | 2024-06-25 | David Anderson |
| Not the Q*Bert Mini-Arcade, but the Dragon's Lair One | [1 💬](https://ts2068.groups.io/g/main/message/2036) | 2022-09-25 | Adam Trionfo |
| Robots at the job | [1 💬](https://ts2068.groups.io/g/main/message/8587) | 2025-10-08 | SuperMikeNJ |
| Timex Sinclair Online User Group Meeting Sunday, Jan 21 | [1 💬](https://ts2068.groups.io/g/main/message/5636) | 2024-01-15 | David Anderson |
| Computer parts for sale or trade. [↳ #8241](https://ts2068.groups.io/g/main/message/8241) | [1 💬](https://ts2068.groups.io/g/main/message/8251) | 2025-06-24 | Christian Mann |
| Only 21 ? [↳ #8151](https://ts2068.groups.io/g/main/message/8151) | [1 💬](https://ts2068.groups.io/g/main/message/8152) | 2025-05-31 | Paul Holmgren |
| TS Online User Group Meeting Sunday March 16 | [1 💬](https://ts2068.groups.io/g/main/message/7826) | 2025-03-12 | David Anderson |
| Recording of 12/20 meeting now available! | [1 💬](https://ts2068.groups.io/g/main/message/582) | 2021-12-22 | David Anderson |
| Horizontal bars display on power up | [1 💬](https://ts2068.groups.io/g/main/message/579) | 2021-12-20 | Ricardo Calcagno |
| tsPico cheat corrections | [1 💬](https://ts2068.groups.io/g/main/message/7498) | 2025-01-04 | RichJ |
| TS Online User Group Meeting Sunday December 15 [↳ #7387](https://ts2068.groups.io/g/main/message/7387) | [1 💬](https://ts2068.groups.io/g/main/message/7420) | 2024-12-08 | David Anderson |
| Amplifying the AY-3-8912 through jack | [1 💬](https://ts2068.groups.io/g/main/message/7239) | 2024-10-22 | Fabrizio |
| [TS2060 parallel and serial interfaces](../threads/t/ts2060-parallel-and-serial-interfaces-4519.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/4519) | 2023-10-25 | David Anderson |
| [1983 and naming](../threads/t/1983-and-naming-4791.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4791) | 2023-11-14 | Adam Trionfo |
| [ZX81 clone](../threads/t/zx81-clone-6618.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6618) | 2024-06-01 | David Anderson |
| Discord group | [1 💬](https://ts2068.groups.io/g/main/message/4657) | 2023-11-01 | Ryan Gray |
| ZX81/TIMEX-SINCLAIR 1000 Custom Mechanical Keyboard Prototype - Part 3 | [1 💬](https://ts2068.groups.io/g/main/message/3956) | 2023-07-03 | Adam Trionfo |
| TS Online User Group Meeting Monday November 4 | [1 💬](https://ts2068.groups.io/g/main/message/7273) | 2024-10-29 | David Anderson |