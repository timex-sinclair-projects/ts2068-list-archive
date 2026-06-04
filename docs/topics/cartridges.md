# Cartridges, EPROM & dumping

*Command cartridges, EPROM/EEPROM dumping and programming, LROS/AROS and dock bank-switching.*

**130 threads · 1149 messages · 2020-10-27 → 2026-06-03**

The group's center of gravity on cartridges is the **dock bank-switching format** of the TS2068 and the practical mechanics of getting software onto real or emulated carts. The recurring technical question — "why do some `.dck` files work on a homemade cartridge and others don't?" — got a clear, repeated answer: it comes down to the **AROS vs LROS header bytes** at the start of the image. David Anderson explained the distinction well (an **LROS** cartridge "takes over" the machine, is machine code, maps low at $0, bypasses the OS — OS-64 and Q*Bert are examples; an **AROS** cartridge leverages the built-in OS, can be BASIC or machine code, and maps to $8000). The well-worn how-to for emulation is to add or strip the **9-byte `.dck` header**: FUSE/ZEsarUX want the header, while an EPROM burn wants it removed with a hex editor (HxD or Hex Fiend). Johnny Red's (Joao Encarnado's) tscart page and the k1.spdns.de cartridge archive are the standard references the group points newcomers to.

A second strong thread is **toolchain-building for BASIC-to-cartridge conversion**. Jeff Burrell wrote and iterated a DCK-creation utility (a PowerBASIC version then a cross-platform Python port, e.g. tapToCart), with Ryan Gray contributing bug fixes and adapting his own QuickFont program to detect when it runs as a cartridge — since AROS BASIC can't rely on pre-initialized variables, and PEEKs see RAM rather than the ROM image. The crew worked through the gritty edge cases: non-standard TAP CODE headers, machine code poked into a line-1 REM, and reserving room below high-memory fonts. Adam Trionfo ran a parallel "Cartridge Explorations" effort, disassembling released and prototype carts (Q*Bert, the 32K LROS prototype "Protector") byte-by-byte to learn both the format and the hardware. Kevin Steinhaus and others also mined an Argentine retrocomputacion.com forum for Spectrum-to-2068 cartridge conversions (Frogger, Zaxxon, Pacman-style games) that use the 2068 joystick ports.

On the **TS1000/TS1500 side**, what began as an eBay listing for a rare TS1510 Command Cartridge Player turned into **Carl Miles's TS1510 clone project** — the single most productive hardware effort in this topic. Carl built work-alike interface and cartridge PCBs (later a redesigned, easier-to-assemble version with beveled connectors and a 512K cartridge), Ryan Gray supplied a `p2ts1510` ROM-building utility, and Carl has since sold and donated batches at VCF and shipped them internationally. Users like John Lech and Kevin Steinhaus confirmed they work flawlessly on real TS1500/ZX81 hardware, and Don Crawford's hi-res ZX81 Robotron became a candidate to "ROMafy" onto a clone cart. The group also surfaced genuine Timex history here: Carl's **TS2068 Diagnostic Cartridge** (built with Art Colgate / S-TECH to test machines Timex offloaded), the in-store EPROM Store Demonstrator board, Dan Tandberg's MiniPeeker, and the AERCO Universal Cartridge / dock-extension boards that Mike Druckenmiller Sr. set about reverse-engineering and scanning.

**Open problems and forward-looking ideas:** there is still no good 3D-printed cartridge shell for the TS2068 — the awkward non-cuboid cavity makes it hard, though David ordered Joao's STL files to try fitting a redesigned PCB. The **TS-Pico** increasingly absorbs the cartridge use-case: Ricardo Calcagno detailed how it remaps DOCK/EX-ROM banks on each /MREQ and is adding "virtual DCK" mounting from SD card, plus swappable HOME/EX ROM images, which several see as the natural modern replacement for physical carts. A consensus wish emerged for a "next-gen" 2068 cartridge (wireless/Bluetooth image loading, original tiny form factor), but Jeff Burrell cautioned there simply isn't enough board real-estate in the thin cartridge bay for CPLD-plus-memory designs.

## Key threads

- [TS2068 working / not working Cartridge dck files](https://ts2068.groups.io/g/main/message/944) ([#944 on groups.io](https://ts2068.groups.io/g/main/message/944)) — The clearest explanation in the archive of why DIY .dck cartridges fail — David Anderson's AROS vs LROS header breakdown.
- [TS1510 on ebay (becomes Carl Miles's TS1510 clone)](https://ts2068.groups.io/g/main/message/5950) ([#5950 on groups.io](https://ts2068.groups.io/g/main/message/5950)) — eBay listing that drifted into Carl Miles building a working TS1510 cartridge-player clone for the TS1000/1500.
- [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges](https://ts2068.groups.io/g/main/message/7631) ([#7631 on groups.io](https://ts2068.groups.io/g/main/message/7631)) — The redesigned, easy-to-assemble TS1510 clone carts and 512K cartridge reaching real users — the project's payoff.
- [BASIC to cartridge](../threads/t/basic-to-cartidge-2138.md) ([#2138 on groups.io](https://ts2068.groups.io/g/main/message/2138)) — Jeff Burrell's BASIC-to-DCK conversion utility and the group's deep dive into AROS BASIC quirks and machine-code helpers.
- [T/S 2068 Cartridge Explorations](https://ts2068.groups.io/g/main/message/2101) ([#2101 on groups.io](https://ts2068.groups.io/g/main/message/2101)) — Adam Trionfo decoding real cartridge headers byte-by-byte (e.g. the 32K LROS 'Protector' prototype) to map the format.
- [Convert Dock File to BIN File? (Androids EPROM cart)](https://ts2068.groups.io/g/main/message/598) ([#598 on groups.io](https://ts2068.groups.io/g/main/message/598)) — The practical 9-byte-header strip needed to burn a .dck image to a 2764 EPROM for a real command cartridge.
- [Question about TS-Pico](https://ts2068.groups.io/g/main/message/5023) ([#5023 on groups.io](https://ts2068.groups.io/g/main/message/5023)) — Ricardo Calcagno explains how the TS-Pico remaps DOCK/EX-ROM banks, positioning it as the modern cartridge replacement.
- [cartridge cases for the TS2068](https://ts2068.groups.io/g/main/message/4160) ([#4160 on groups.io](https://ts2068.groups.io/g/main/message/4160)) — The unsolved problem of a 3D-printed TS2068 cartridge shell and the effort to fit a redesigned PCB to printed cases.

## All threads (130)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [TS1510 on ebay](../threads/t/ts1510-on-ebay-5854.md) 📎 | [81 💬](https://ts2068.groups.io/g/main/message/5854) | 2024-03-18 | Carl Miles |
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-26 | JEFFREY L BURRELL |
| ⭐ [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) 📎 | [55 💬](https://ts2068.groups.io/g/main/message/2138) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [2068 relay board](../threads/t/2068-relay-board-1589.md) 📎 | [43 💬](https://ts2068.groups.io/g/main/message/1589) | 2022-07-06 | Tim H |
| ⭐ [Q*Bert on tape?](../threads/t/q-bert-on-tape-2011.md) 📎 | [41 💬](https://ts2068.groups.io/g/main/message/2011) | 2022-10-27 | Adam Trionfo |
| ⭐ [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase...](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/7339) | 2026-03-09 | Carl Miles |
| ⭐ [Using Larkin Disks on the T/S 2068](../threads/t/using-larkin-disks-on-the-t-s-2068-3672.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/3672) | 2023-06-07 | Adam Trionfo |
| ⭐ [Larken System Software](../threads/t/larken-system-software-450.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/450) | 2022-01-16 | David Anderson |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [New Mexico Timex Companies; was: ROM code calls in the 2068](../threads/t/new-mexico-timex-companies-was-rom-code-calls-in-the-2068-2770.md) [↳ #3581](https://ts2068.groups.io/g/main/message/3581) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/2770) | 2023-05-19 | Adam Trionfo |
| ⭐ [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/6401) | 2024-04-12 | Ricardo Calcagno |
| ⭐ [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| ⭐ [Timex Store Demonstrator for TS1000](../threads/t/timex-store-demonstrator-for-ts1000-854.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/854) | 2022-02-26 | Jimmy Ipock |
| ⭐ [Help with Androids 2764 and EPROM cart; was Convert Dock File to BIN File?](../threads/t/help-with-androids-2764-and-eprom-cart-was-convert-dock-file-593.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/593) | 2022-01-04 | Adam Trionfo |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-13 | Kevin |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) [↳ #3500](https://ts2068.groups.io/g/main/message/3500) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-16 | qwertyfan2000 |
| ⭐ [TS 2068 ROM Disassembly book](../threads/t/ts-2068-rom-disassembly-book-1422.md) | [13 💬](https://ts2068.groups.io/g/main/message/1422) | 2022-07-18 | David Anderson |
| ⭐ [Robotron for ZX81/TS1000](../threads/t/robotron-for-zx81-ts1000-9171.md) [↳ #9175](https://ts2068.groups.io/g/main/message/9175) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9171) | 2026-04-03 | Don Crawford |
| ⭐ [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| ⭐ [The Timex/Sinclair 1000 Merchandising Display](../threads/t/the-timex-sinclair-1000-merchandising-display-7942.md) [↳ #7952](https://ts2068.groups.io/g/main/message/7952) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7942) | 2025-04-18 | Adam Trionfo |
| ⭐ [Those New Mexico Timex Fans](../threads/t/those-new-mexico-timex-fans-3585.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3585) | 2023-05-22 | Carl Miles |
| ⭐ [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-12 | RichJ |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| ⭐ [TS 2068 Extended Video Display Option: I will only ask ONCE but I think I know t](../threads/t/ts-2068-extended-video-display-option-i-will-only-ask-once-b-8918.md) | [11 💬](https://ts2068.groups.io/g/main/message/8918) | 2026-01-08 | Thomas Hynes |
| ⭐ [p2ts150](../threads/t/p2ts150-7470.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7470) | 2024-12-28 | Ryan Gray |
| ⭐ [To Carl re: TS1510 games](../threads/t/to-carl-re-ts1510-games-6987.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6987) | 2024-09-27 | Ryan Gray |
| ⭐ [TS2068 ROMS](../threads/t/ts2068-roms-9381.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9381) | 2026-05-20 | Joe VandeZande |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [Help with Packman Cart for T/S 2068?](../threads/t/help-with-packman-cart-for-t-s-2068-629.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/629) | 2022-02-19 | Adam Trionfo |
| ⭐ [Timex Sinclair PROM Burner](../threads/t/timex-sinclair-prom-burner-6089.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/6089) | 2024-02-22 | andy |
| ⭐ [A Bluetooth Multicart... for the Astrocade?](../threads/t/a-bluetooth-multicart-for-the-astrocade-8675.md) [↳ #8676](https://ts2068.groups.io/g/main/message/8676) | [8 💬](https://ts2068.groups.io/g/main/message/8675) | 2025-10-26 | Adam Trionfo |
| ⭐ [Timex goodies](../threads/t/timex-goodies-223.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/223) | 2021-07-08 | David Anderson |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [T/S 2068 Cartridge Explorations](../threads/t/t-s-2068-cartridge-explorations-2096.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2096) | 2022-10-09 | Adam Trionfo |
| ⭐ [Spectrum Cart Conversions to T/S 2068?](../threads/t/spectrum-cart-conversions-to-t-s-2068-622.md) | [7 💬](https://ts2068.groups.io/g/main/message/622) | 2022-01-06 | Kevin Steinhaus |
| ⭐ [redesigned ts1510 clone](../threads/t/redesigned-ts1510-clone-7353.md) | [7 💬](https://ts2068.groups.io/g/main/message/7353) | 2024-12-15 | larry lorenson |
| ⭐ [Battery powering a TS2068?](../threads/t/battery-powering-a-ts2068-3467.md) [↳ #3499](https://ts2068.groups.io/g/main/message/3499) | [7 💬](https://ts2068.groups.io/g/main/message/3467) | 2023-05-12 | Michael A. Druckenmiller |
| ⭐ [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-06 | Ricardo Calcagno |
| ⭐ [Lack of cartridge port on updated 2068](../threads/t/lack-of-cartridge-port-on-updated-2068-4337.md) | [6 💬](https://ts2068.groups.io/g/main/message/4337) | 2023-09-21 | David Anderson |
| ⭐ [TS2068 Cartridge Boards - Somethings Wrong](../threads/t/ts2068-cartridge-boards-somethings-wrong-3111.md) [↳ #3507](https://ts2068.groups.io/g/main/message/3507) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3111) | 2023-05-15 | David Anderson |
| ⭐ [Using the TS2068 Command Cartridge V2 for two different AROS Programs](../threads/t/using-the-ts2068-command-cartridge-v2-for-two-different-aros-1090.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1090) | 2022-03-24 | Carl Miles |
| ⭐ [Redesigned TS1510 Clone Cartridge & Interface PCBs have arrived...](../threads/t/redesigned-ts1510-clone-cartridge-interface-pcbs-have-arrive-7278.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7278) | 2024-11-11 | Carl Miles |
| ⭐ [For loops of zero executions in AROS](../threads/t/for-loops-of-zero-executions-in-aros-6983.md) | [4 💬](https://ts2068.groups.io/g/main/message/6983) | 2024-08-30 | Ryan Gray |
| ⭐ [Ariel Ranieri’s EPROM cartridges](../threads/t/ariel-ranieri-s-eprom-cartridges-2355.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2355) | 2022-11-19 | David Anderson |
| ⭐ [Diagnostic Cartridge for T/S 2068](../threads/t/diagnostic-cartridge-for-t-s-2068-2088.md) | [4 💬](https://ts2068.groups.io/g/main/message/2088) | 2022-10-14 | Adam Trionfo |
| ⭐ [Jupiter Ace emulation cartridge for real T/S 2068](../threads/t/jupiter-ace-emulation-cartridge-for-real-t-s-2068-8236.md) | [4 💬](https://ts2068.groups.io/g/main/message/8236) | 2025-06-23 | qwertyfan2000 |
| ⭐ [ts1510 cartridge](../threads/t/ts1510-cartridge-7741.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7741) | 2025-02-18 | larry lorenson |
| ⭐ [ZX81/TS1000/TS1500 System ROM Replacement Cartridge and Interface PCB running SP](../threads/t/zx81-ts1000-ts1500-system-rom-replacement-cartridge-and-inte-7465.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7465) | 2024-12-22 | Carl Miles |
| ⭐ [Sponzy](../threads/t/sponzy-9207.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9207) | 2026-04-09 | larry lorenson |
| ⭐ [Bug fix for Timex/Sinclair 2068 States and Capitals cartridge](../threads/t/bug-fix-for-timex-sinclair-2068-states-and-capitals-cartridg-9135.md) | [3 💬](https://ts2068.groups.io/g/main/message/9135) | 2026-04-02 | qwertyfan2000 |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [Cartridge door (3D model)](../threads/t/cartridge-door-3d-model-829.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/829) | 2022-02-21 | Claudius |
| ⭐ [Cartridge Board with Zif Socket](../threads/t/cartridge-board-with-zif-socket-769.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/769) | 2022-02-16 | Willie Jones |
| ⭐ [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| ⭐ [Testing TS2068 Cartridge with PicoROM-28](../threads/t/testing-ts2068-cartridge-with-picorom-28-9198.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9198) | 2026-04-05 | Jon |
| ⭐ [Patching cartridges or ROM using bank switching - an additional resource](../threads/t/patching-cartridges-or-rom-using-bank-switching-an-additiona-9196.md) | [2 💬](https://ts2068.groups.io/g/main/message/9196) | 2026-04-04 | qwertyfan2000 |
| ⭐ [EPROM copier](../threads/t/eprom-copier-6429.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6429) | 2024-04-02 | RichJ |
| ⭐ [Some TS1510 resources](../threads/t/some-ts1510-resources-5895.md) | [2 💬](https://ts2068.groups.io/g/main/message/5895) | 2024-02-07 | David Anderson |
| ⭐ [TS2068 Joystick Compatibility](../threads/t/ts2068-joystick-compatibility-1120.md) | [2 💬](https://ts2068.groups.io/g/main/message/1120) | 2022-03-26 | Adam Trionfo |
| ⭐ [Documentation for creating and testing T/S 2068 DCK files with DOSBox](../threads/t/documentation-for-creating-and-testing-t-s-2068-dck-files-wi-7551.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7551) | 2025-01-30 | qwertyfan2000 |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ New batch of RESDESIGNED TS1510 CLONE External Eprom | [1 💬](https://ts2068.groups.io/g/main/message/9074) | 2026-03-12 | larry lorenson |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-31 | David Anderson |
| [cartridge cases for the TS2068](../threads/t/cartridge-cases-for-the-ts2068-4144.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/4144) | 2023-08-25 | David Anderson |
| [TS 2068 GAMES](../threads/t/ts-2068-games-5990.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5990) | 2024-02-20 | Greg Skuza |
| ["Fun Golf" Cartridge for T/S 2068?](../threads/t/fun-golf-cartridge-for-t-s-2068-7697.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/7697) | 2025-02-10 | Adam Trionfo |
| [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| [Random hardware](../threads/t/random-hardware-3274.md) [↳ #3287](https://ts2068.groups.io/g/main/message/3287) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/3274) | 2023-05-10 | Michael A. Druckenmiller |
| [TS Online User Group Meeting Sunday July 21](../threads/t/ts-online-user-group-meeting-sunday-july-21-6786.md) [↳ #6820](https://ts2068.groups.io/g/main/message/6820) | [12 💬](https://ts2068.groups.io/g/main/message/6786) | 2024-07-27 | Adam Trionfo |
| [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd |
| [VCFSW - Timex/Sinclair documentation and hardware](../threads/t/vcfsw-timex-sinclair-documentation-and-hardware-9441.md) | [10 💬](https://ts2068.groups.io/g/main/message/9441) | 2026-06-03 | David Anderson |
| [Spectrum emulation cartridge](../threads/t/spectrum-emulation-cartridge-11.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/11) | 2021-12-15 | David Anderson |
| [2K RAM Version of Donkey Kong for Timex 1000?](../threads/t/2k-ram-version-of-donkey-kong-for-timex-1000-6181.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/6181) | 2024-02-25 | Adam Trionfo |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [Timex/Sinclair 2068 Quick Facts Sheet](../threads/t/timex-sinclair-2068-quick-facts-sheet-9243.md) | [6 💬](https://ts2068.groups.io/g/main/message/9243) | 2026-04-12 | Joao Encarnado |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [A mystery from the Bill Miller collection](../threads/t/a-mystery-from-the-bill-miller-collection-4654.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4654) | 2023-11-01 | David Anderson |
| [ZX Spectrum Cartridges](../threads/t/zx-spectrum-cartridges-6676.md) | [5 💬](https://ts2068.groups.io/g/main/message/6676) | 2024-07-22 | Jack Boatwright |
| [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| [Zebra OS-64](../threads/t/zebra-os-64-455.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/455) | 2022-09-24 | Adam Trionfo |
| ["Ant Attack" Played at Timex](../threads/t/ant-attack-played-at-timex-1069.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1069) | 2022-03-31 | Adam Trionfo |
| [Unknown cartridge](../threads/t/unknown-cartridge-475.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/475) | 2021-11-18 | Paulo Leite |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [update regarding the TS1510 cartridge adapters, to Carl](../threads/t/update-regarding-the-ts1510-cartridge-adapters-to-carl-6759.md) | [3 💬](https://ts2068.groups.io/g/main/message/6759) | 2024-07-12 | RichJ |
| [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-29 | RichJ |
| [Great Plain BASIC Games?](../threads/t/great-plain-basic-games-2187.md) | [3 💬](https://ts2068.groups.io/g/main/message/2187) | 2022-10-20 | Adam Trionfo |
| [for Carl Miles](../threads/t/for-carl-miles-8411.md) | [3 💬](https://ts2068.groups.io/g/main/message/8411) | 2025-08-27 | RichJ |
| [TS2068 multi-cart](../threads/t/ts2068-multi-cart-4266.md) | [3 💬](https://ts2068.groups.io/g/main/message/4266) | 2023-09-13 | Floppy Days Podcast - Ra |
| [LIST user group newsletters?](../threads/t/list-user-group-newsletters-469.md) | [3 💬](https://ts2068.groups.io/g/main/message/469) | 2021-11-11 | David Anderson |
| [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| [More about States & Caps](../threads/t/more-about-states-caps-9191.md) | [2 💬](https://ts2068.groups.io/g/main/message/9191) | 2026-04-04 | Gus Lahoski |
| [2068 home brew cartridges](../threads/t/2068-home-brew-cartridges-6679.md) | [2 💬](https://ts2068.groups.io/g/main/message/6679) | 2024-06-24 | Jay M |
| [Digital storage options for the TS-2068](../threads/t/digital-storage-options-for-the-ts-2068-1543.md) | [2 💬](https://ts2068.groups.io/g/main/message/1543) | 2022-06-05 | qwertyfan2000 |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-18 | qwertyfan2000 |
| [Manic Miner 64K Cart](../threads/t/manic-miner-64k-cart-630.md) | [2 💬](https://ts2068.groups.io/g/main/message/630) | 2022-01-07 | Adam Trionfo |
| [TS1510 cartridges.](../threads/t/ts1510-cartridges-7131.md) | [2 💬](https://ts2068.groups.io/g/main/message/7131) | 2024-10-26 | RichJ |
| Manual for Ray Kingsley’s Hot-Z 2068 | [1 💬](https://ts2068.groups.io/g/main/message/3319) | 2023-04-25 | David Anderson |
| [ABQ Timex Meetup - August 3, 2024](../threads/t/abq-timex-meetup-august-3-2024-6892.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6892) | 2024-08-04 | Adam Trionfo |
| TS1510 Clone cartridges | [1 💬](https://ts2068.groups.io/g/main/message/6731) | 2024-07-06 | RichJ |
| Spectrum ROM TCC | [1 💬](https://ts2068.groups.io/g/main/message/6535) | 2024-05-08 | RichJ |
| Timex Sinclair Pinball Cassette 06-4000? | [1 💬](https://ts2068.groups.io/g/main/message/6386) | 2024-03-22 | Luis D'Ardis. |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| OS-64 Archived Programs? | [1 💬](https://ts2068.groups.io/g/main/message/2043) | 2022-09-30 | Adam Trionfo |
| [Crazy Bugs Cart EPROM](../threads/t/crazy-bugs-cart-eprom-2040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2040) | 2022-09-29 | Adam Trionfo |
| I got my BackBit Cart | [1 💬](https://ts2068.groups.io/g/main/message/1877) | 2022-08-21 | Adam Trionfo |
| Question for Carl Miles | [1 💬](https://ts2068.groups.io/g/main/message/8283) | 2025-07-03 | RichJ |
| Timex Sinclair 2068 + Command Cart for Sale | [1 💬](https://ts2068.groups.io/g/main/message/1169) | 2022-04-02 | Jimmy Ipock |
| The right Time for Looking into the Timex 1000 Game Changer Interface to the Ata | [1 💬](https://ts2068.groups.io/g/main/message/4464) | 2023-10-18 | kevin.personal |
| 3D printed cases | [1 💬](https://ts2068.groups.io/g/main/message/4119) | 2023-08-14 | Floppy Days Podcast - Ra |
| Recording of Jan 3 meeting | [1 💬](https://ts2068.groups.io/g/main/message/618) | 2022-01-05 | David Anderson |
| TS1500 cartridge systems | [1 💬](https://ts2068.groups.io/g/main/message/7463) | 2024-12-20 | RichJ |
| I need a ZX Spectrum Emulator ROM | [1 💬](https://ts2068.groups.io/g/main/message/12) | 2020-10-27 | aelfstangard |
| [New Aquisition](../threads/t/new-aquisition-9355.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/9355) | 2026-05-12 | Floppy Days Podcast - Ra |
| [Timex Meeting Agenda (Mon., Oct. 3, 2022)?](../threads/t/timex-meeting-agenda-mon-oct-3-2022-2063.md) | [5 💬](https://ts2068.groups.io/g/main/message/2063) | 2022-10-02 | qwertyfan2000 |
| [Trade](../threads/t/trade-457.md) | [3 💬](https://ts2068.groups.io/g/main/message/457) | 2021-11-11 | Bobby Avi |
| [Trade](../threads/t/trade-449.md) | [3 💬](https://ts2068.groups.io/g/main/message/449) | 2021-11-10 | Bobby Avi |
| [Pinball cart for 2068](../threads/t/pinball-cart-for-2068-4714.md) | [2 💬](https://ts2068.groups.io/g/main/message/4714) | 2023-11-04 | David Anderson |
| Willie Jones contact info | [1 💬](https://ts2068.groups.io/g/main/message/7047) | 2024-09-20 | RichJ |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |
| JLO Eprom Programmer | [1 💬](https://ts2068.groups.io/g/main/message/374) | 2021-09-18 | Willie Jones |
| TS1510 cartridges | [1 💬](https://ts2068.groups.io/g/main/message/7363) | 2024-11-30 | RichJ |
| Mutual Timex Hobby; was: Re: [TS-Pico] Problem .dck files | [1 💬](https://ts2068.groups.io/g/main/message/7300) | 2024-11-11 | Adam Trionfo |
| New 2068. 1510 from Carl. | [1 💬](https://ts2068.groups.io/g/main/message/7298) | 2024-11-11 | RichJ |
| yet anutter 'Fore Sail' | [1 💬](https://ts2068.groups.io/g/main/message/7216) | 2024-10-14 | Paul Holmgren |
| Z88 accessory For Sale (too) | [1 💬](https://ts2068.groups.io/g/main/message/7184) | 2024-10-10 | Paul Holmgren |