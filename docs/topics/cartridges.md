# Cartridges, EPROM & dumping

*Command cartridges, EPROM/EEPROM dumping and programming, LROS/AROS and dock bank-switching.*

**103 threads · 648 messages · 2020-10-27 → 2026-04-19**

The group has thoroughly worked out the practical mechanics of TS2068 command cartridges. The recurring beginner question is how to move between the `.dck` (DOCK) emulator format and a raw binary for burning to EPROM: the answer is that a DCK file is simply the ROM image with a 9-byte header prepended (the first byte flags machine-code vs BASIC, the next marks AROS, two bytes give the start address, and a byte of inverted chunk-usage flags shows which 8K banks to jumper). Strip those 9 bytes with any hex editor (Hex Fiend is recommended) to get the burnable image; add them back to run under FUSE/ZEsarUX. David Anderson, Kevin Steinhaus and Jeff Burrell repeatedly walk people through this, and Johnny Red's (Joao Encarnado's) cartridge reference page at timex.comboios.info/tscart.html is the standard guide for decoding the AROS/LROS header bytes. When DIY carts run some DCK files but not others, the cause is almost always those Timex-specific bytes (AROS vs LROS, which chunks are reserved) and the address decoding on the home-made board, not the chip size — Kevin notes you can write the same image to 27C128/256/512 chips without padding or changing bytes.

A distinct, well-developed thread is putting your own programs on a cartridge. Jeff Burrell reverse-engineered how a BASIC AROS cart is laid out (e.g. the 16K States and Capitals image) and discussed tooling to convert a BASIC TAP into a BIN/DCK; 'Another Jeff' (qwertyfan2000) built a .NET console tool and asked detailed questions about embedding relocatable Z80 machine code alongside the BASIC. The consensus for advanced work is to write a pure machine-code AROS (Jeff uses the zmac assembler) because it gives access to the ROM keyboard/display routines without BASIC overhead. Bill Jones' 'Extra Memory Programming' article (TS2068 Update, Jan 1988) is the cited primer, though it assumes a RAM cartridge in the DOCK bank.

There is active modern hardware here. Carl Miles produces a redesigned TS1510 clone interface and cartridge PCBs for the ZX81/TS1000/1500 (a standard cart holds four programs; a 512K cart in development holds 32 — the ABQ group demonstrated 32 TS1000 programs on one). David Anderson makes dual-ROM 2068 cartridges (Spectrum ROM, OS-64, Twister) and offered to redesign the cart board to fit a 3D-printed shell, which Johnny Red has a printable model for. The TS-Pico (Ricardo Calcagno, David Anderson) is positioned as the flexible modern replacement: it can map ROM or DOCK to Flash or SRAM, load DCK images into a SRAM slot, page chunks in/out via OUT 244,n, modify a 'ROM' live, and save modified chunks back — covering use cases that older boards like Tom Woods' battery-backed NVRAM cartridge once served.

For the OS-64 / extended-display question (a perennial one), the settled answer is that the 2068's extended graphics modes live in the SCLD and need no cartridge at all — you just program them yourself (Frogger uses a hi-res mode); the OS-64 cartridge merely provides a transparent 64-column BASIC. Still somewhat open: a fully automated BASIC-to-cartridge build tool was a work in progress rather than a finished release, Ryan Gray's p2ts1510 converter has unresolved bugs in its Windows builds (assembly programs fill with 00, some ROMs won't run) while the Mac build works, and Clark's TS CP/M source was hoped-for but not confirmed open. Several historical curiosities were also pinned down: the in-store EPROM Store Demonstrator, the 'Fun Golf'/'States and Capitals' carts pictured on the box, and that the eBay 'Spectrum emulator cartridge' is a sanded-down Portuguese TC2068 board Zebra re-labelled.

## Key threads

- [BASIC to cartridge](../threads/t/tear-jerker-2000-cartridge-or-adam-s-away-image-1173.md) ([#1173 on groups.io](https://ts2068.groups.io/g/main/message/1173)) — Jeff Burrell's reverse-engineering of the AROS cart layout and the push toward an automated TAP-to-BIN/DCK conversion tool; the core 'how do I put my own program on a cart' thread.
- [Help with Androids 2764 and EPROM cart; was Convert Dock File to BIN File?](https://ts2068.groups.io/g/main/message/1421) ([#1421 on groups.io](https://ts2068.groups.io/g/main/message/1421)) — Definitive answer that a DCK file is the ROM image plus a 9-byte header you strip with a hex editor to burn an EPROM.
- [Help with Packman Cart for T/S 2068?](https://ts2068.groups.io/g/main/message/1387) ([#1387 on groups.io](https://ts2068.groups.io/g/main/message/1387)) — David Anderson decodes the first 8 cartridge header bytes (AROS flag, start address, inverted chunk-usage/jumper map) byte-by-byte.
- [TS2068 working / not working Cartridge dck files](https://ts2068.groups.io/g/main/message/944) ([#944 on groups.io](https://ts2068.groups.io/g/main/message/944)) — Explains why a DIY cart runs some DCK files but not others — the AROS/LROS bytes and board address decoding, not chip size.
- [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase](https://ts2068.groups.io/g/main/message/91) ([#91 on groups.io](https://ts2068.groups.io/g/main/message/91)) — Carl Miles' currently-available TS1510 clone carts (4 programs each, 512K/32-program version in development) — the main source for new cartridge hardware.
- [Question about TS-Pico](../threads/t/obstacle-run-788.md) ([#788 on groups.io](https://ts2068.groups.io/g/main/message/788)) — Lays out how the TS-Pico maps ROM/DOCK to Flash or SRAM and loads cartridge images, the modern flexible alternative to physical carts.
- [Five more detailed questions about creating a TS2068 AROS cartridge image](https://ts2068.groups.io/g/main/message/1214) ([#1214 on groups.io](https://ts2068.groups.io/g/main/message/1214)) — Deep practical Q&A on simulating an AROS cart in emulator RAM before burning, with the pure-machine-code-AROS approach and zmac toolchain.
- [TS 2068 Extended Video Display Option](https://ts2068.groups.io/g/main/message/127) ([#127 on groups.io](https://ts2068.groups.io/g/main/message/127)) — Settles the recurring myth: extended graphics modes are in the SCLD and need no cartridge; OS-64 just adds transparent 64-column BASIC.

## All threads (103)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) 📎 | [55 💬](https://ts2068.groups.io/g/main/message/2138) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase...](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/7339) | 2026-03-09 | Carl Miles |
| ⭐ [Larken System Software](../threads/t/larken-system-software-450.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/450) | 2022-01-16 | David Anderson |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ ["Fun Golf" Cartridge for T/S 2068?](../threads/t/fun-golf-cartridge-for-t-s-2068-7697.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/7697) | 2025-02-10 | Adam Trionfo |
| ⭐ [Timex Store Demonstrator for TS1000](../threads/t/timex-store-demonstrator-for-ts1000-854.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/854) | 2022-02-26 | Jimmy Ipock |
| ⭐ [Help with Androids 2764 and EPROM cart; was Convert Dock File to BIN File?](../threads/t/help-with-androids-2764-and-eprom-cart-was-convert-dock-file-593.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/593) | 2022-01-03 | Adam Trionfo |
| ⭐ [CP/M source available for the T/S2068?!](../threads/t/cp-m-source-available-for-the-t-s2068-3895.md) | [16 💬](https://ts2068.groups.io/g/main/message/3895) | 2023-06-29 | kevin.personal@aerialsea |
| ⭐ [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| ⭐ [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| ⭐ [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-15 | qwertyfan2000 |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| ⭐ [TS 2068 Extended Video Display Option: I will only ask ONCE but I think I know t](../threads/t/ts-2068-extended-video-display-option-i-will-only-ask-once-b-8918.md) | [11 💬](https://ts2068.groups.io/g/main/message/8918) | 2026-01-08 | Thomas Hynes |
| ⭐ [David's image converter and 'The Crown' remastered?](../threads/t/david-s-image-converter-and-the-crown-remastered-9275.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9275) | 2026-04-19 | David Anderson |
| ⭐ [ABQ User Group Meeting - Sat. Feb. 1, 2025](../threads/t/abq-user-group-meeting-sat-feb-1-2025-7673.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7673) | 2025-02-12 | Adam Trionfo |
| ⭐ [Help with Packman Cart for T/S 2068?](../threads/t/help-with-packman-cart-for-t-s-2068-629.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/629) | 2022-02-19 | Adam Trionfo |
| ⭐ [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| ⭐ [T/S 2068 Cartridge Explorations](../threads/t/t-s-2068-cartridge-explorations-2096.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2096) | 2022-10-09 | Adam Trionfo |
| ⭐ [Spectrum Cart Conversions to T/S 2068?](../threads/t/spectrum-cart-conversions-to-t-s-2068-622.md) | [7 💬](https://ts2068.groups.io/g/main/message/622) | 2022-01-06 | Kevin Steinhaus |
| ⭐ [Using the TS2068 Command Cartridge V2 for two different AROS Programs](../threads/t/using-the-ts2068-command-cartridge-v2-for-two-different-aros-1090.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1090) | 2022-03-23 | Carl Miles |
| ⭐ [Redesigned TS1510 Clone Cartridge & Interface PCBs have arrived...](../threads/t/redesigned-ts1510-clone-cartridge-interface-pcbs-have-arrive-7278.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7278) | 2024-11-11 | Carl Miles |
| ⭐ [For loops of zero executions in AROS](../threads/t/for-loops-of-zero-executions-in-aros-6983.md) | [4 💬](https://ts2068.groups.io/g/main/message/6983) | 2024-08-30 | Ryan Gray |
| ⭐ [Ariel Ranieri’s EPROM cartridges](../threads/t/ariel-ranieri-s-eprom-cartridges-2355.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2355) | 2022-11-19 | David Anderson |
| ⭐ [Diagnostic Cartridge for T/S 2068](../threads/t/diagnostic-cartridge-for-t-s-2068-2088.md) | [4 💬](https://ts2068.groups.io/g/main/message/2088) | 2022-10-14 | Adam Trionfo |
| ⭐ [Jupiter Ace emulation cartridge for real T/S 2068](../threads/t/jupiter-ace-emulation-cartridge-for-real-t-s-2068-8236.md) | [4 💬](https://ts2068.groups.io/g/main/message/8236) | 2025-06-23 | qwertyfan2000 |
| ⭐ [ts1510 cartridge](../threads/t/ts1510-cartridge-7741.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7741) | 2025-02-18 | larry lorenson |
| ⭐ [ZX81/TS1000/TS1500 System ROM Replacement Cartridge and Interface PCB running SP](../threads/t/zx81-ts1000-ts1500-system-rom-replacement-cartridge-and-inte-7465.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7465) | 2024-12-21 | Carl Miles |
| ⭐ [Sponzy](../threads/t/sponzy-9207.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9207) | 2026-04-08 | larry lorenson |
| ⭐ [Bug fix for Timex/Sinclair 2068 States and Capitals cartridge](../threads/t/bug-fix-for-timex-sinclair-2068-states-and-capitals-cartridg-9135.md) | [3 💬](https://ts2068.groups.io/g/main/message/9135) | 2026-04-02 | qwertyfan2000 |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [Cartridge door (3D model)](../threads/t/cartridge-door-3d-model-829.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/829) | 2022-02-21 | Claudius |
| ⭐ [Cartridge Board with Zif Socket](../threads/t/cartridge-board-with-zif-socket-769.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/769) | 2022-02-15 | Willie Jones |
| ⭐ [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| ⭐ [Testing TS2068 Cartridge with PicoROM-28](../threads/t/testing-ts2068-cartridge-with-picorom-28-9198.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9198) | 2026-04-04 | Jon |
| ⭐ [Patching cartridges or ROM using bank switching - an additional resource](../threads/t/patching-cartridges-or-rom-using-bank-switching-an-additiona-9196.md) | [2 💬](https://ts2068.groups.io/g/main/message/9196) | 2026-04-04 | qwertyfan2000 |
| ⭐ [EPROM copier](../threads/t/eprom-copier-6429.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6429) | 2024-04-02 | RichJ |
| ⭐ [Some TS1510 resources](../threads/t/some-ts1510-resources-5895.md) | [2 💬](https://ts2068.groups.io/g/main/message/5895) | 2024-02-07 | David Anderson |
| ⭐ [TS2068 Joystick Compatibility](../threads/t/ts2068-joystick-compatibility-1120.md) | [2 💬](https://ts2068.groups.io/g/main/message/1120) | 2022-03-26 | Adam Trionfo |
| ⭐ [Documentation for creating and testing T/S 2068 DCK files with DOSBox](../threads/t/documentation-for-creating-and-testing-t-s-2068-dck-files-wi-7551.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7551) | 2025-01-30 | qwertyfan2000 |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ New batch of RESDESIGNED TS1510 CLONE External Eprom | [1 💬](https://ts2068.groups.io/g/main/message/9074) | 2026-03-12 | larry lorenson |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-30 | David Anderson |
| [Q*Bert on tape?](../threads/t/q-bert-on-tape-2011.md) 📎 | [41 💬](https://ts2068.groups.io/g/main/message/2011) | 2022-10-26 | Adam Trionfo |
| [cartridge cases for the TS2068](../threads/t/cartridge-cases-for-the-ts2068-4144.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/4144) | 2023-08-25 | David Anderson |
| [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-11 | RichJ |
| [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd@gmail.com |
| [Spectrum emulation cartridge](../threads/t/spectrum-emulation-cartridge-11.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/11) | 2021-12-15 | David Anderson |
| [p2ts150](../threads/t/p2ts150-7470.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7470) | 2024-12-27 | Ryan Gray |
| [Timex Sinclair PROM Burner](../threads/t/timex-sinclair-prom-burner-6089.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/6089) | 2024-02-21 | andy@gilabroadband.com |
| [A Bluetooth Multicart... for the Astrocade?](../threads/t/a-bluetooth-multicart-for-the-astrocade-8675.md) | [8 💬](https://ts2068.groups.io/g/main/message/8675) | 2025-10-26 | Adam Trionfo |
| [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| [TS1510 Clone from Carl](../threads/t/ts1510-clone-from-carl-6724.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6724) | 2024-07-05 | andy@gilabroadband.com |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [Timex and States and Capitals](../threads/t/timex-and-states-and-capitals-9180.md) | [6 💬](https://ts2068.groups.io/g/main/message/9180) | 2026-04-03 | David Anderson |
| [Lack of cartridge port on updated 2068](../threads/t/lack-of-cartridge-port-on-updated-2068-4337.md) | [6 💬](https://ts2068.groups.io/g/main/message/4337) | 2023-09-21 | David Anderson |
| [TS2068 Cartridge Boards - Somethings Wrong](../threads/t/ts2068-cartridge-boards-somethings-wrong-3111.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3111) | 2023-05-15 | David Anderson |
| [ZX Spectrum Cartridges](../threads/t/zx-spectrum-cartridges-6676.md) | [5 💬](https://ts2068.groups.io/g/main/message/6676) | 2024-07-22 | Jack Boatwright |
| [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| [Zebra OS-64](../threads/t/zebra-os-64-455.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/455) | 2022-09-24 | Adam Trionfo |
| ["Ant Attack" Played at Timex](../threads/t/ant-attack-played-at-timex-1069.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1069) | 2022-03-31 | Adam Trionfo |
| [Unknown cartridge](../threads/t/unknown-cartridge-475.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/475) | 2021-11-17 | Paulo Leite |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [update regarding the TS1510 cartridge adapters, to Carl](../threads/t/update-regarding-the-ts1510-cartridge-adapters-to-carl-6759.md) | [3 💬](https://ts2068.groups.io/g/main/message/6759) | 2024-07-11 | RichJ |
| [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-28 | RichJ |
| [Great Plain BASIC Games?](../threads/t/great-plain-basic-games-2187.md) | [3 💬](https://ts2068.groups.io/g/main/message/2187) | 2022-10-20 | Adam Trionfo |
| [for Carl Miles](../threads/t/for-carl-miles-8411.md) | [3 💬](https://ts2068.groups.io/g/main/message/8411) | 2025-08-27 | RichJ |
| [TS2068 multi-cart](../threads/t/ts2068-multi-cart-4266.md) | [3 💬](https://ts2068.groups.io/g/main/message/4266) | 2023-09-12 | Floppy Days Podcast - Ra |
| [LIST user group newsletters?](../threads/t/list-user-group-newsletters-469.md) | [3 💬](https://ts2068.groups.io/g/main/message/469) | 2021-11-11 | David Anderson |
| [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| [More about States & Caps](../threads/t/more-about-states-caps-9191.md) | [2 💬](https://ts2068.groups.io/g/main/message/9191) | 2026-04-03 | Gus Lahoski |
| [2068 home brew cartridges](../threads/t/2068-home-brew-cartridges-6679.md) | [2 💬](https://ts2068.groups.io/g/main/message/6679) | 2024-06-24 | Jay M |
| [Digital storage options for the TS-2068](../threads/t/digital-storage-options-for-the-ts-2068-1543.md) | [2 💬](https://ts2068.groups.io/g/main/message/1543) | 2022-06-05 | qwertyfan2000 |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-17 | qwertyfan2000 |
| [Manic Miner 64K Cart](../threads/t/manic-miner-64k-cart-630.md) | [2 💬](https://ts2068.groups.io/g/main/message/630) | 2022-01-06 | Adam Trionfo |
| [TS1510 cartridges.](../threads/t/ts1510-cartridges-7131.md) | [2 💬](https://ts2068.groups.io/g/main/message/7131) | 2024-10-26 | RichJ |
| [ABQ Timex Meetup - August 3, 2024](../threads/t/abq-timex-meetup-august-3-2024-6892.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6892) | 2024-08-04 | Adam Trionfo |
| TS1510 Clone cartridges | [1 💬](https://ts2068.groups.io/g/main/message/6731) | 2024-07-05 | RichJ |
| Spectrum ROM TCC | [1 💬](https://ts2068.groups.io/g/main/message/6535) | 2024-05-07 | RichJ |
| Timex Sinclair Pinball Cassette 06-4000? | [1 💬](https://ts2068.groups.io/g/main/message/6386) | 2024-03-22 | Luis D'Ardis. |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| OS-64 Archived Programs? | [1 💬](https://ts2068.groups.io/g/main/message/2043) | 2022-09-29 | Adam Trionfo |
| [Crazy Bugs Cart EPROM](../threads/t/crazy-bugs-cart-eprom-2040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2040) | 2022-09-29 | Adam Trionfo |
| I got my BackBit Cart | [1 💬](https://ts2068.groups.io/g/main/message/1877) | 2022-08-20 | Adam Trionfo |
| Question for Carl Miles | [1 💬](https://ts2068.groups.io/g/main/message/8283) | 2025-07-03 | RichJ |
| Timex Sinclair 2068 + Command Cart for Sale | [1 💬](https://ts2068.groups.io/g/main/message/1169) | 2022-04-02 | Jimmy Ipock |
| The right Time for Looking into the Timex 1000 Game Changer Interface to the Ata | [1 💬](https://ts2068.groups.io/g/main/message/4464) | 2023-10-18 | kevin.personal@aerialsea |
| 3D printed cases | [1 💬](https://ts2068.groups.io/g/main/message/4119) | 2023-08-13 | Floppy Days Podcast - Ra |
| Recording of Jan 3 meeting | [1 💬](https://ts2068.groups.io/g/main/message/618) | 2022-01-05 | David Anderson |
| TS1500 cartridge systems | [1 💬](https://ts2068.groups.io/g/main/message/7463) | 2024-12-19 | RichJ |
| I need a ZX Spectrum Emulator ROM | [1 💬](https://ts2068.groups.io/g/main/message/12) | 2020-10-27 | aelfstangard@gmail.com |
| Manual for Ray Kingsley’s Hot-Z 2068 | [1 💬](https://ts2068.groups.io/g/main/message/3319) | 2023-04-25 | David Anderson |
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
| Z88 accessory For Sale (too) | [1 💬](https://ts2068.groups.io/g/main/message/7184) | 2024-10-09 | Paul Holmgren |