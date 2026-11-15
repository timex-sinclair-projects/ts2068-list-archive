# Cartridges, EPROM & dumping

*Command cartridges, EPROM/EEPROM dumping and programming, LROS/AROS and dock bank-switching.*

**202 threads · 1805 messages · 2003-11-07 → 2026-10-28**

The group's cartridge threads cover three things: cataloguing the original Timex command cartridges, dumping them, and making new ones. Yahoo-era threads (2004, 2011) built the TS2068 list from catalogue numbers and Timex's "Winter Issue" software booklet: Flight Simulator (07-3000), States & Capitals (07-3001), Pinball (07-4000), Androids (07-4001), Casino I (07-4004) and Crazy Bugs (07-4005). Penetrator (07-4002), The Budgeteer, Vu-Calc and Vu-File were disputed or thought to be prototypes, although one member said they owned two working Penetrators. Jack Boatwright rated the carts by rarity, rated the TS1510 player and its four TS1000 carts among the rarest Timex items, and owned a Pinball cart with its booklet. Andrew Owen pointed out that Timex often retitled licensed Spectrum games, which is why Pinball is ProPinball. For a cart that will not start, Jarek Adamski suggested typing OUT 244,3 to page the DOCK bank in by hand. Q*Bert was released only on cartridge; Adam Trionfo disassembled the ROM in 2022 and commented its UDGs.

Dumping needs no special tools. Don Dindang and Eduardo Fuentes explained that a simple adapter wiring the cartridge pins to a 2764 EPROM pinout lets any EPROM programmer read a TS1510 or TS2068 cart without damaging it, the same idea as the Spectrum Interface 2 method (2009, 2012). zxbruno published a TS1510 clone in 2009 and asked owners to lend carts for preservation; Rod H offered Supermath and three 2068 carts. In 2024 a thread about a TS1510 on eBay turned into Carl Miles building a modern TS1510 clone, with all four TS1000 cartridge ROMs in one 256K flash chip. A redesigned interface and cartridge followed (2024-2026), sold assembled at $40 and $25, plus a 512K cart, and Ryan Gray's p2ts1510 utility makes new cartridge images. John Lech and Kevin Steinhaus confirmed the clones work on real TS1500s.

On the TS2068 side, Al Hartman found leftover Zebra OS-64 EPROMs in 2015 and planned new OS-64 and Spectrum-emulator cartridge boards with Mark, who had made a similar board for the CoCo; the last OS-64 cart on eBay sold for $66. Don's Twister board, with a jumper choosing a Spectrum ROM or SE Basic, sold out quickly the same year. Jeff Burrell worked out the AROS header from the States & Capitals .dck file and released tapToCart (Python), which turns BASIC programs into DCK/AROS cartridges. Ryan used it to make QuickFont run from a cart and found that a cartridge program's PEEKs see RAM, not its own code. David Anderson's cartridge boards led to 3D-printed shells from Joao Encarnado's STL files, with Claudius offering OpenSCAD sources. Mike Druckenmiller asked which chips belong on a blank Aerco Universal Cartridge board, and Larken DOS, which shipped on a cartridge, could drive Larken, Oliger or AERCO disk systems.

Several threads drifted in from other subjects: UnoDos, Spectrum ROM patches, the relay board and the TS-Pico. Ricardo Calcagno explained how the TS-Pico maps /ROSCS, /EX-ROM and HOME ROM accesses onto a 64K flash/SRAM block, and the team was working on loading cartridge ROMs such as OS-64 into the DOCK bank. In 2026 Charlie Day's alpha-test replacement ROM raised a hardware question John Stroebel could not settle: FUSE mirrors the 8K EXROM into every bank selected through port F4, while EightyOne treats it as eight separate banks. Also still open: whether a cart can carry extra RAM, and whether Penetrator or Carl's 1980s S-TECH diagnostic cartridge can be found.

## Key threads

- [questions on TS2068 (and TS1500) carts](https://ts2068.groups.io/g/main/message/2262) ([#2262 on groups.io](https://ts2068.groups.io/g/main/message/2262)) — The 2004 baseline list of TS2068 and TS1510 cartridges with catalogue numbers and Jack Boatwright's rarity ratings.
- [Test for a non-working Cartridge?](../threads/t/reminder-monday-meeting-moved-to-july-11-1752.md) ([#1752 on groups.io](https://ts2068.groups.io/g/main/message/1752)) — The OUT 244,3 test for a dead cart, plus the 2011 inventory of which Timex titles really shipped and the Pinball/ProPinball naming question.
- [TS1510 clone](https://ts2068.groups.io/g/main/message/1853) ([#1853 on groups.io](https://ts2068.groups.io/g/main/message/1853)) — zxbruno's 2009 TS1510 clone and Don Dindang's 2764-pinout adapter for dumping carts with an ordinary EPROM programmer.
- [TS Cartridge Rarity](../threads/t/50-years-of-text-games-1698.md) ([#1698 on groups.io](https://ts2068.groups.io/g/main/message/1698)) — Eduardo Fuentes offers a ROM-to-EPROM reader so a member can dump and upload a TS2068 cart.
- [TS1510 on ebay](https://ts2068.groups.io/g/main/message/707) ([#707 on groups.io](https://ts2068.groups.io/g/main/message/707)) — An eBay listing turns into Carl Miles's working TS1510 clone with all four TS1000 cartridge ROMs in flash.
- [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase...](../threads/t/more-turtle-graphics-example-program-156.md) ([#156 on groups.io](https://ts2068.groups.io/g/main/message/156)) — The redesigned clone, its prices, the 512K cart and Ryan Gray's p2ts1510 tool.
- [BASIC to cartidge](https://ts2068.groups.io/g/main/message/1235) ([#1235 on groups.io](https://ts2068.groups.io/g/main/message/1235)) — Jeff Burrell decodes the AROS header and releases tapToCart; Ryan Gray gets QuickFont running from a cartridge.
- [Zebra OS-64 Cartridge on Ebay...](https://ts2068.groups.io/g/main/message/1620) ([#1620 on groups.io](https://ts2068.groups.io/g/main/message/1620)) — Al Hartman's plan to use leftover Zebra OS-64 EPROMs on new cartridge boards for OS-64 and Spectrum emulation.
- [cartridge cases for the TS2068](https://ts2068.groups.io/g/main/message/935) ([#935 on groups.io](https://ts2068.groups.io/g/main/message/935)) — How the group got 3D-printed cartridge shells from Joao's STL files and what that means for PCB design.
- [Question about TS-Pico](https://ts2068.groups.io/g/main/message/850) ([#850 on groups.io](https://ts2068.groups.io/g/main/message/850)) — Ricardo Calcagno explains the TS-Pico's ROM and DOCK mapping and the plan to load cartridge ROMs such as OS-64.
- [New TimexSinclair ROM - Alpha test](https://ts2068.groups.io/g/main/message/33) ([#33 on groups.io](https://ts2068.groups.io/g/main/message/33)) — Charlie Day's 2026 replacement ROM, and the unresolved question of how real hardware maps the EXROM across banks.

## All threads (202)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [TS1510 on ebay](../threads/t/ts1510-on-ebay-5854.md) 📎 | [81 💬](https://ts2068.groups.io/g/main/message/5854) | 2024-03-18 | Carl Miles |
| ⭐ [UnoDos and the TS2068](../threads/t/unodos-and-the-ts2068-874.md) | [79 💬](https://ts2068.groups.io/g/main/message/874) | 2022-08-25 | JEFFREY L BURRELL |
| ⭐ [ZX Spectrum ROM in TS2068](../threads/t/zx-spectrum-rom-in-ts2068-1001052.md) 📎 | [75 💬](https://archive.org/details/ts2068messages) | 2006-12-13 | Timex |
| ⭐ [Zebra OS-64 Cartridge on Ebay...](../threads/t/zebra-os-64-cartridge-on-ebay-1003676.md) 📎 | [59 💬](https://archive.org/details/ts2068messages) | 2015-10-07 | Mark J. Blair |
| ⭐ [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) 📎 | [55 💬](https://ts2068.groups.io/g/main/message/2138) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [2068 relay board](../threads/t/2068-relay-board-1589.md) 📎 | [43 💬](https://ts2068.groups.io/g/main/message/1589) | 2022-07-06 | Tim H |
| ⭐ [Test for a non-working Cartridge?](../threads/t/test-for-a-non-working-cartridge-1002938.md) | [41 💬](https://archive.org/details/ts2068messages) | 2011-08-11 | Jack Boatwright |
| ⭐ [Q*Bert on tape?](../threads/t/q-bert-on-tape-2011.md) 📎 | [41 💬](https://ts2068.groups.io/g/main/message/2011) | 2022-10-26 | Adam Trionfo |
| ⭐ [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase...](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/7339) | 2026-03-09 | Carl Miles |
| ⭐ [Using Larkin Disks on the T/S 2068](../threads/t/using-larkin-disks-on-the-t-s-2068-3672.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/3672) | 2023-06-07 | Adam Trionfo |
| ⭐ [TS Cartridge Rarity](../threads/t/ts-cartridge-rarity-1003252.md) | [27 💬](https://archive.org/details/ts2068messages) | 2012-07-17 | Eduardo Fuentes |
| ⭐ [Larken System Software](../threads/t/larken-system-software-450.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/450) | 2022-01-16 | David Anderson |
| ⭐ [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| ⭐ [New Mexico Timex Companies; was: ROM code calls in the 2068](../threads/t/new-mexico-timex-companies-was-rom-code-calls-in-the-2068-2770.md) [↳ #3581](https://ts2068.groups.io/g/main/message/3581) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/2770) | 2023-05-19 | Adam Trionfo |
| ⭐ [New TimexSinclair ROM - Alpha test](../threads/t/new-timexsinclair-rom-alpha-test-9721.md) [↳ #9734](https://ts2068.groups.io/g/main/message/9734) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/9721) | 2026-08-27 | Charlie Day |
| ⭐ [TS1510 clone](../threads/t/ts1510-clone-1002322.md) 📎 | [21 💬](https://archive.org/details/ts2068messages) | 2009-07-22 | Luis Alberto D'Ardis |
| ⭐ [Twister w/ ROM](../threads/t/twister-w-rom-1003604.md) | [19 💬](https://archive.org/details/ts2068messages) | 2015-04-06 | david |
| ⭐ [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/6401) | 2024-04-11 | Ricardo Calcagno |
| ⭐ [TS2068 SCLD-aware video codec](../threads/t/ts2068-scld-aware-video-codec-9652.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/9652) | 2026-08-18 | Jon |
| ⭐ [Mystery Interface- Unable to Identify](../threads/t/mystery-interface-unable-to-identify-379.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/379) | 2022-11-05 | David Anderson |
| ⭐ [Timex Store Demonstrator for TS1000](../threads/t/timex-store-demonstrator-for-ts1000-854.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/854) | 2022-02-26 | Jimmy Ipock |
| ⭐ [Help with Androids 2764 and EPROM cart; was Convert Dock File to BIN File?](../threads/t/help-with-androids-2764-and-eprom-cart-was-convert-dock-file-593.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/593) | 2022-01-03 | Adam Trionfo |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6591) | 2026-10-25 | Carl Miles |
| ⭐ [2068 ROM Sources](../threads/t/2068-rom-sources-1000358.md) | [16 💬](https://archive.org/details/ts2068messages) | 2004-08-03 | aralbrec |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-12 | Kevin |
| ⭐ [Spectrum Emulator Cart Emulates...](../threads/t/spectrum-emulator-cart-emulates-1003472.md) | [15 💬](https://archive.org/details/ts2068messages) | 2013-11-10 | Adam Trionfo |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| ⭐ [TS2068 Cartridge based CP/M](../threads/t/ts2068-cartridge-based-cp-m-9732.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/9732) | 2026-10-23 | Ricardo Calcagno |
| ⭐ [Z80 TS2068 Emulator Overflow & Half Carry Flags](../threads/t/z80-ts2068-emulator-overflow-half-carry-flags-2881.md) [↳ #3500](https://ts2068.groups.io/g/main/message/3500) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2881) | 2023-05-13 | John Mobley |
| ⭐ [Zebra OS-64 Cartridge](../threads/t/zebra-os-64-cartridge-1003807.md) 📎 | [14 💬](https://archive.org/details/ts2068messages) | 2015-11-14 | Al Hartman |
| ⭐ [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-15 | qwertyfan2000 |
| ⭐ [TS 2068 ROM Disassembly book](../threads/t/ts-2068-rom-disassembly-book-1422.md) | [13 💬](https://ts2068.groups.io/g/main/message/1422) | 2022-07-17 | David Anderson |
| ⭐ [Those New Mexico Timex Fans](../threads/t/those-new-mexico-timex-fans-3585.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3585) | 2023-05-22 | Carl Miles |
| ⭐ [Working TS2068 VU-3D Cartridge .dck file](../threads/t/working-ts2068-vu-3d-cartridge-dck-file-9609.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9609) | 2026-08-25 | Jon |
| ⭐ [Does anyone know where I can find a  Spectrum  Emulator Cartridge](../threads/t/does-anyone-know-where-i-can-find-a-spectrum-emulator-cartri-1003650.md) | [12 💬](https://archive.org/details/ts2068messages) | 2015-06-25 | Pete Rittwage |
| ⭐ [Robotron for ZX81/TS1000](../threads/t/robotron-for-zx81-ts1000-9171.md) [↳ #9175](https://ts2068.groups.io/g/main/message/9175) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9171) | 2026-04-03 | Don Crawford |
| ⭐ [TS-Pico Expansion Board](../threads/t/ts-pico-expansion-board-4956.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/4956) | 2023-11-22 | Carl Miles |
| ⭐ [The Timex/Sinclair 1000 Merchandising Display](../threads/t/the-timex-sinclair-1000-merchandising-display-7942.md) [↳ #7952](https://ts2068.groups.io/g/main/message/7952) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7942) | 2025-04-18 | Adam Trionfo |
| ⭐ [Need help identifying some eproms](../threads/t/need-help-identifying-some-eproms-1001360.md) | [12 💬](https://archive.org/details/ts2068messages) | 2007-09-12 | Luis Alberto D'Ardis |
| ⭐ [NVRAM PCB made by Tom Woods](../threads/t/nvram-pcb-made-by-tom-woods-6910.md) | [11 💬](https://ts2068.groups.io/g/main/message/6910) | 2024-08-11 | RichJ |
| ⭐ [T/S 2068 "Bounty Bob Strikes Back!" Translation](../threads/t/t-s-2068-bounty-bob-strikes-back-translation-1003461.md) | [11 💬](https://archive.org/details/ts2068messages) | 2013-10-29 | Adam Trionfo |
| ⭐ [TS 2068 Extended Video Display Option: I will only ask ONCE but I think I know t](../threads/t/ts-2068-extended-video-display-option-i-will-only-ask-once-b-8918.md) | [11 💬](https://ts2068.groups.io/g/main/message/8918) | 2026-01-08 | Thomas Hynes |
| ⭐ [missing carts recreated](../threads/t/missing-carts-recreated-1002987.md) | [11 💬](https://archive.org/details/ts2068messages) | 2011-08-15 | cheveron |
| ⭐ [512kB cartridge](../threads/t/512kb-cartridge-1001060.md) | [10 💬](https://archive.org/details/ts2068messages) | 2006-12-13 | Jarek Adamski |
| ⭐ [Timex 2068 cartridges... home made ones too](../threads/t/timex-2068-cartridges-home-made-ones-too-1000944.md) | [10 💬](https://archive.org/details/ts2068messages) | 2006-05-15 | M. Emrah Oral |
| ⭐ [To Carl re: TS1510 games](../threads/t/to-carl-re-ts1510-games-6987.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6987) | 2024-09-26 | Ryan Gray |
| ⭐ [p2ts150](../threads/t/p2ts150-7470.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/7470) | 2024-12-27 | Ryan Gray |
| ⭐ [Elite TS2068: A Spectrum to TS2068 Cartridge Conversion](../threads/t/elite-ts2068-a-spectrum-to-ts2068-cartridge-conversion-9633.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9633) | 2026-08-11 | Adam Trionfo |
| ⭐ [TS2068 ROMS](../threads/t/ts2068-roms-9381.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9381) | 2026-05-20 | Joe VandeZande |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [Help with Packman Cart for T/S 2068?](../threads/t/help-with-packman-cart-for-t-s-2068-629.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/629) | 2022-02-19 | Adam Trionfo |
| ⭐ [Timex goodies](../threads/t/timex-goodies-223.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/223) | 2021-07-08 | David Anderson |
| ⭐ [Timex Sinclair PROM Burner](../threads/t/timex-sinclair-prom-burner-6089.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/6089) | 2024-02-21 | andy |
| ⭐ [A Bluetooth Multicart... for the Astrocade?](../threads/t/a-bluetooth-multicart-for-the-astrocade-8675.md) [↳ #8676](https://ts2068.groups.io/g/main/message/8676) | [8 💬](https://ts2068.groups.io/g/main/message/8675) | 2025-10-26 | Adam Trionfo |
| ⭐ [Why Use "Out" for Spectrum Cartridge?](../threads/t/why-use-out-for-spectrum-cartridge-1001794.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-03-29 | Glen Goodwin |
| ⭐ [Battery powering a TS2068?](../threads/t/battery-powering-a-ts2068-3467.md) [↳ #3499](https://ts2068.groups.io/g/main/message/3499) | [7 💬](https://ts2068.groups.io/g/main/message/3467) | 2023-05-12 | Michael A. Druckenmiller |
| ⭐ [TCC cartridge and DivIDE 57c](../threads/t/tcc-cartridge-and-divide-57c-6925.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6925) | 2024-08-14 | RichJ |
| ⭐ [T/S 2068 Cartridge Explorations](../threads/t/t-s-2068-cartridge-explorations-2096.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2096) | 2022-10-09 | Adam Trionfo |
| ⭐ [Spectrum Cart Conversions to T/S 2068?](../threads/t/spectrum-cart-conversions-to-t-s-2068-622.md) | [7 💬](https://ts2068.groups.io/g/main/message/622) | 2022-01-06 | Kevin Steinhaus |
| ⭐ [redesigned ts1510 clone](../threads/t/redesigned-ts1510-clone-7353.md) | [7 💬](https://ts2068.groups.io/g/main/message/7353) | 2024-12-15 | larry lorenson |
| ⭐ [TS2068 Cartridge Boards - Somethings Wrong](../threads/t/ts2068-cartridge-boards-somethings-wrong-3111.md) [↳ #3507](https://ts2068.groups.io/g/main/message/3507) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3111) | 2023-05-15 | David Anderson |
| ⭐ [Hybrid 2068/spectrum 48k rom mod](../threads/t/hybrid-2068-spectrum-48k-rom-mod-1003549.md) | [6 💬](https://archive.org/details/ts2068messages) | 2014-03-31 | quantam2001 |
| ⭐ [TS2068 switchable ROM Method](../threads/t/ts2068-switchable-rom-method-1003516.md) | [6 💬](https://archive.org/details/ts2068messages) | 2014-01-07 | Chris Raynak |
| ⭐ [TS-Pico](../threads/t/ts-pico-5476.md) | [6 💬](https://ts2068.groups.io/g/main/message/5476) | 2024-01-05 | Ricardo Calcagno |
| ⭐ [Lack of cartridge port on updated 2068](../threads/t/lack-of-cartridge-port-on-updated-2068-4337.md) | [6 💬](https://ts2068.groups.io/g/main/message/4337) | 2023-09-21 | David Anderson |
| ⭐ [Redesigned TS1510 Clone Cartridge & Interface PCBs have arrived...](../threads/t/redesigned-ts1510-clone-cartridge-interface-pcbs-have-arrive-7278.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7278) | 2024-11-11 | Carl Miles |
| ⭐ [TS2068 Diagnostic Lab cartridge](../threads/t/ts2068-diagnostic-lab-cartridge-9958.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9958) | 2026-10-14 | Jon |
| ⭐ [Leap V2 Web IDE - Project Overview](../threads/t/leap-v2-web-ide-project-overview-10053.md) | [5 💬](https://ts2068.groups.io/g/main/message/10053) | 2026-10-25 | Charlie Day |
| ⭐ [Using the TS2068 Command Cartridge V2 for two different AROS Programs](../threads/t/using-the-ts2068-command-cartridge-v2-for-two-different-aros-1090.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1090) | 2022-03-23 | Carl Miles |
| ⭐ [Sinistar arcade game cartridge port for the TS2068](../threads/t/sinistar-arcade-game-cartridge-port-for-the-ts2068-9934.md) | [4 💬](https://ts2068.groups.io/g/main/message/9934) | 2026-10-13 | David Anderson |
| ⭐ [TSWriter](../threads/t/tswriter-9901.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/9901) | 2026-10-02 | Jon |
| ⭐ [For loops of zero executions in AROS](../threads/t/for-loops-of-zero-executions-in-aros-6983.md) | [4 💬](https://ts2068.groups.io/g/main/message/6983) | 2024-08-30 | Ryan Gray |
| ⭐ [ROM Cartridge Address Decoding](../threads/t/rom-cartridge-address-decoding-1003730.md) | [4 💬](https://archive.org/details/ts2068messages) | 2015-08-28 | Mark J. Blair |
| ⭐ [Twister board schematic](../threads/t/twister-board-schematic-1003489.md) 📎 | [4 💬](https://archive.org/details/ts2068messages) | 2013-11-11 | Phoebus Dokos |
| ⭐ [Ariel Ranieri’s EPROM cartridges](../threads/t/ariel-ranieri-s-eprom-cartridges-2355.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2355) | 2022-11-19 | David Anderson |
| ⭐ [Diagnostic Cartridge for T/S 2068](../threads/t/diagnostic-cartridge-for-t-s-2068-2088.md) | [4 💬](https://ts2068.groups.io/g/main/message/2088) | 2022-10-14 | Adam Trionfo |
| ⭐ [Jupiter Ace emulation cartridge for real T/S 2068](../threads/t/jupiter-ace-emulation-cartridge-for-real-t-s-2068-8236.md) | [4 💬](https://ts2068.groups.io/g/main/message/8236) | 2025-06-23 | qwertyfan2000 |
| ⭐ [ts1510 cartridge](../threads/t/ts1510-cartridge-7741.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7741) | 2025-02-18 | larry lorenson |
| ⭐ [ZX81/TS1000/TS1500 System ROM Replacement Cartridge and Interface PCB running SP](../threads/t/zx81-ts1000-ts1500-system-rom-replacement-cartridge-and-inte-7465.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7465) | 2024-12-21 | Carl Miles |
| ⭐ ['The Crown' Remastered- cartridge release](../threads/t/the-crown-remastered-cartridge-release-9989.md) | [3 💬](https://ts2068.groups.io/g/main/message/9989) | 2026-10-15 | Jon |
| ⭐ [Sponzy](../threads/t/sponzy-9207.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9207) | 2026-04-08 | larry lorenson |
| ⭐ [Bug fix for Timex/Sinclair 2068 States and Capitals cartridge](../threads/t/bug-fix-for-timex-sinclair-2068-states-and-capitals-cartridg-9135.md) | [3 💬](https://ts2068.groups.io/g/main/message/9135) | 2026-04-02 | qwertyfan2000 |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [Cartridge door (3D model)](../threads/t/cartridge-door-3d-model-829.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/829) | 2022-02-21 | Claudius |
| ⭐ [Cartridge Board with Zif Socket](../threads/t/cartridge-board-with-zif-socket-769.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/769) | 2022-02-15 | Willie Jones |
| ⭐ [New Developments for the Timex Sinclair 2068: Leap V2.1, Leap-C, and Leap-IDE!](../threads/t/new-developments-for-the-timex-sinclair-2068-leap-v2-1-leap--10074.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/10074) | 2026-10-28 | Charlie Day |
| ⭐ [64kB Dock cartridge with EPROM reading option](../threads/t/64kb-dock-cartridge-with-eprom-reading-option-1001064.md) | [2 💬](https://archive.org/details/ts2068messages) | 2006-11-15 | Jarek Adamski |
| ⭐ [RAM to DOCK](../threads/t/ram-to-dock-9247.md) | [2 💬](https://ts2068.groups.io/g/main/message/9247) | 2026-04-12 | Gus Lahoski |
| ⭐ [Testing TS2068 Cartridge with PicoROM-28](../threads/t/testing-ts2068-cartridge-with-picorom-28-9198.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/9198) | 2026-04-04 | Jon |
| ⭐ [Patching cartridges or ROM using bank switching - an additional resource](../threads/t/patching-cartridges-or-rom-using-bank-switching-an-additiona-9196.md) | [2 💬](https://ts2068.groups.io/g/main/message/9196) | 2026-04-04 | qwertyfan2000 |
| ⭐ [TS2068 expansion port and cartridge port pinout diagrams?](../threads/t/ts2068-expansion-port-and-cartridge-port-pinout-diagrams-1003450.md) | [2 💬](https://archive.org/details/ts2068messages) | 2013-04-27 | unbonnevie |
| ⭐ [EPROM copier](../threads/t/eprom-copier-6429.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6429) | 2024-04-02 | RichJ |
| ⭐ [Some TS1510 resources](../threads/t/some-ts1510-resources-5895.md) | [2 💬](https://ts2068.groups.io/g/main/message/5895) | 2024-02-07 | David Anderson |
| ⭐ [TS2068 Joystick Compatibility](../threads/t/ts2068-joystick-compatibility-1120.md) | [2 💬](https://ts2068.groups.io/g/main/message/1120) | 2022-03-26 | Adam Trionfo |
| ⭐ [Writing to Cartridge; was: Software prices‏](../threads/t/writing-to-cartridge-was-software-prices-1001517.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| ⭐ [Maximum TS 2068 Cartridge Size?](../threads/t/maximum-ts-2068-cartridge-size-1001495.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| ⭐ [Documentation for creating and testing T/S 2068 DCK files with DOSBox](../threads/t/documentation-for-creating-and-testing-t-s-2068-dck-files-wi-7551.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7551) | 2025-01-30 | qwertyfan2000 |
| ⭐ [PicoCartridge2068](../threads/t/picocartridge2068-9659.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9659) | 2026-08-13 | Jon |
| ⭐ A new(er) TAP to Cart conversion tool | [1 💬](https://ts2068.groups.io/g/main/message/9494) | 2026-06-13 | David Anderson |
| ⭐ Proposal for AU (Golden) commands | [1 💬](https://ts2068.groups.io/g/main/message/6975) | 2024-08-25 | Ricardo Calcagno |
| ⭐ New batch of RESDESIGNED TS1510 CLONE External Eprom | [1 💬](https://ts2068.groups.io/g/main/message/9074) | 2026-03-12 | larry lorenson |
| ⭐ [SNA to LROS cartridge converter](../threads/t/sna-to-lros-cartridge-converter-1002994.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-08-11 | cheveron |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-30 | David Anderson |
| [Zebra Systems Videos Posted](../threads/t/zebra-systems-videos-posted-1001981.md) | [28 💬](https://archive.org/details/ts2068messages) | 2008-12-13 | Timex |
| [cartridge cases for the TS2068](../threads/t/cartridge-cases-for-the-ts2068-4144.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/4144) | 2023-08-25 | David Anderson |
| [TS 2068 GAMES](../threads/t/ts-2068-games-5990.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5990) | 2024-02-19 | Greg Skuza |
| [questions on TS2068 (and TS1500) carts](../threads/t/questions-on-ts2068-and-ts1500-carts-1000332.md) | [18 💬](https://archive.org/details/ts2068messages) | 2004-06-29 | Jack Boatwright |
| ["Fun Golf" Cartridge for T/S 2068?](../threads/t/fun-golf-cartridge-for-t-s-2068-7697.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/7697) | 2025-02-10 | Adam Trionfo |
| [Spectrum Emulator](../threads/t/spectrum-emulator-1001063.md) | [17 💬](https://archive.org/details/ts2068messages) | 2006-11-29 | Jarek Adamski |
| [What Game Should I Try First With Spectrum Cartridge?](../threads/t/what-game-should-i-try-first-with-spectrum-cartridge-1001785.md) | [16 💬](https://archive.org/details/ts2068messages) | 2009-07-12 | Adam Trionfo |
| [Random hardware](../threads/t/random-hardware-3274.md) [↳ #3287](https://ts2068.groups.io/g/main/message/3287) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/3274) | 2023-05-10 | Michael A. Druckenmiller |
| [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| [TS Online User Group Meeting Sunday July 21](../threads/t/ts-online-user-group-meeting-sunday-july-21-6786.md) [↳ #6820](https://ts2068.groups.io/g/main/message/6820) | [12 💬](https://ts2068.groups.io/g/main/message/6786) | 2024-07-27 | Adam Trionfo |
| [Winky II board](../threads/t/winky-ii-board-1002087.md) | [11 💬](https://archive.org/details/ts2068messages) | 2009-03-03 | consocius |
| [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd |
| [VCFSW - Timex/Sinclair documentation and hardware](../threads/t/vcfsw-timex-sinclair-documentation-and-hardware-9441.md) | [10 💬](https://ts2068.groups.io/g/main/message/9441) | 2026-06-02 | David Anderson |
| [Spectrum emulation cartridge](../threads/t/spectrum-emulation-cartridge-11.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/11) | 2021-12-15 | David Anderson |
| [Does anyone know where I can find a Spectrum Emulator Cartridge?](../threads/t/does-anyone-know-where-i-can-find-a-spectrum-emulator-cartri-1003643.md) | [9 💬](https://archive.org/details/ts2068messages) | 2015-06-23 | jhiggins327 |
| [2K RAM Version of Donkey Kong for Timex 1000?](../threads/t/2k-ram-version-of-donkey-kong-for-timex-1000-6181.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/6181) | 2024-02-25 | Adam Trionfo |
| [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| [Looking for TS2068 Twister Board](../threads/t/looking-for-ts2068-twister-board-1003585.md) | [7 💬](https://archive.org/details/ts2068messages) | 2014-07-03 | juanjosevelez |
| [spectrum EPROM](../threads/t/spectrum-eprom-6533.md) | [7 💬](https://ts2068.groups.io/g/main/message/6533) | 2024-05-08 | David Anderson |
| [Timex/Sinclair 2068 Quick Facts Sheet](../threads/t/timex-sinclair-2068-quick-facts-sheet-9243.md) | [6 💬](https://ts2068.groups.io/g/main/message/9243) | 2026-04-12 | Joao Encarnado |
| [16k ROM on a Zeddy](../threads/t/16k-rom-on-a-zeddy-6677.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/6677) | 2024-06-24 | Ryan Gray |
| [Spectrum emulator cartridges?](../threads/t/spectrum-emulator-cartridges-1000598.md) | [6 💬](https://archive.org/details/ts2068messages) | 2005-03-08 | Fredrick Meunier |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [A mystery from the Bill Miller collection](../threads/t/a-mystery-from-the-bill-miller-collection-4654.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4654) | 2023-11-01 | David Anderson |
| [ZX Spectrum Cartridges](../threads/t/zx-spectrum-cartridges-6676.md) | [5 💬](https://ts2068.groups.io/g/main/message/6676) | 2024-07-22 | Jack Boatwright |
| [ROM Compatibility](../threads/t/rom-compatibility-1000261.md) | [5 💬](https://archive.org/details/ts2068messages) | 2003-11-07 | Alvin |
| [Best Address in 16MB to decode EXROM, DOCK and Main into](../threads/t/best-address-in-16mb-to-decode-exrom-dock-and-main-into-4975.md) | [5 💬](https://ts2068.groups.io/g/main/message/4975) | 2023-11-24 | Michael A. Druckenmiller |
| [Universal Memory Cartridge Board](../threads/t/universal-memory-cartridge-board-1000968.md) | [4 💬](https://archive.org/details/ts2068messages) | 2006-07-19 | Jarek Adamski |
| [TS2068 ZX Emulator Cartridge](../threads/t/ts2068-zx-emulator-cartridge-1003756.md) | [4 💬](https://archive.org/details/ts2068messages) | 2015-09-27 | Rich M |
| [Zebra OS-64](../threads/t/zebra-os-64-455.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/455) | 2022-09-24 | Adam Trionfo |
| ["Ant Attack" Played at Timex](../threads/t/ant-attack-played-at-timex-1069.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1069) | 2022-03-31 | Adam Trionfo |
| [Unknown cartridge](../threads/t/unknown-cartridge-475.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/475) | 2021-11-17 | Paulo Leite |
| [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| [Lots](../threads/t/lots-6860.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/6860) | 2024-08-09 | RichJ |
| [update regarding the TS1510 cartridge adapters, to Carl](../threads/t/update-regarding-the-ts1510-cartridge-adapters-to-carl-6759.md) | [3 💬](https://ts2068.groups.io/g/main/message/6759) | 2024-07-11 | RichJ |
| [using ts1000 ROM in the mahjong zx81 +38 kit](../threads/t/using-ts1000-rom-in-the-mahjong-zx81-38-kit-6603.md) | [3 💬](https://ts2068.groups.io/g/main/message/6603) | 2024-05-28 | RichJ |
| [07-9003 Chess](../threads/t/07-9003-chess-1003014.md) | [3 💬](https://archive.org/details/ts2068messages) | 2011-08-21 | George Orr |
| [Great Plain BASIC Games?](../threads/t/great-plain-basic-games-2187.md) | [3 💬](https://ts2068.groups.io/g/main/message/2187) | 2022-10-20 | Adam Trionfo |
| [for Carl Miles](../threads/t/for-carl-miles-8411.md) | [3 💬](https://ts2068.groups.io/g/main/message/8411) | 2025-08-27 | RichJ |
| [ANN: New LROS carts](../threads/t/ann-new-lros-carts-1002084.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-02-11 | cheveron |
| [Zebra Systems Spectrum ROM 'cart'](../threads/t/zebra-systems-spectrum-rom-cart-1001780.md) | [3 💬](https://archive.org/details/ts2068messages) | 2008-03-21 | Louis Florit |
| [TS2068 multi-cart](../threads/t/ts2068-multi-cart-4266.md) | [3 💬](https://ts2068.groups.io/g/main/message/4266) | 2023-09-12 | Floppy Days Podcast - Ra |
| [LIST user group newsletters?](../threads/t/list-user-group-newsletters-469.md) | [3 💬](https://ts2068.groups.io/g/main/message/469) | 2021-11-11 | David Anderson |
| [A Spanish website about the TS2068 cartridges](../threads/t/a-spanish-website-about-the-ts2068-cartridges-1001330.md) | [3 💬](https://archive.org/details/ts2068messages) | 2007-08-04 | zxbruno |
| [TS1510 cartridges.](../threads/t/ts1510-cartridges-7131.md) | [2 💬](https://ts2068.groups.io/g/main/message/7131) | 2024-10-26 | RichJ |
| [Questions about ts2068cart](../threads/t/questions-about-ts2068cart-1003980.md) | [2 💬](https://archive.org/details/ts2068messages) | 2017-12-12 | shanedownes |
| [2068-Leap V2 - Cartridge Builder](../threads/t/2068-leap-v2-cartridge-builder-10047.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/10047) | 2026-10-25 | Charlie Day |
| [OS-62, Westridge 2050 Mode, TS2068 on ebay Ending around Dec. 18, 2005](../threads/t/os-62-westridge-2050-mode-ts2068-on-ebay-ending-around-dec-1-1000866.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-12-15 | Stewart Newfeld |
| [More about States & Caps](../threads/t/more-about-states-caps-9191.md) | [2 💬](https://ts2068.groups.io/g/main/message/9191) | 2026-04-03 | Gus Lahoski |
| [2068 home brew cartridges](../threads/t/2068-home-brew-cartridges-6679.md) | [2 💬](https://ts2068.groups.io/g/main/message/6679) | 2024-06-24 | Jay M |
| [Digital storage options for the TS-2068](../threads/t/digital-storage-options-for-the-ts-2068-1543.md) | [2 💬](https://ts2068.groups.io/g/main/message/1543) | 2022-06-05 | qwertyfan2000 |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-17 | qwertyfan2000 |
| [Dumped Cartridges; was: Software prices‏](../threads/t/dumped-cartridges-was-software-prices-1001537.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| [Manic Miner 64K Cart](../threads/t/manic-miner-64k-cart-630.md) | [2 💬](https://ts2068.groups.io/g/main/message/630) | 2022-01-06 | Adam Trionfo |
| [Could these kind of cartridges be developped for the TS2068?](../threads/t/could-these-kind-of-cartridges-be-developped-for-the-ts2068-1001333.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-08-05 | zxbruno |
| I need a ZX Spectrum Emulator ROM | [1 💬](https://ts2068.groups.io/g/main/message/12) | 2020-10-27 | aelfstangard |
| [TS2068 Cartridge Board](../threads/t/ts2068-cartridge-board-1004001.md) | [1 💬](https://archive.org/details/ts2068messages) | 2018-07-06 | alhartman6 |
| [Another option of Timex cartridge](../threads/t/another-option-of-timex-cartridge-1000952.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-04-25 | Jarek Adamski |
| Manual for Ray Kingsley’s Hot-Z 2068 | [1 💬](https://ts2068.groups.io/g/main/message/3319) | 2023-04-25 | David Anderson |
| [TS-2068 Cartridge Boards...](../threads/t/ts-2068-cartridge-boards-1003797.md) | [1 💬](https://archive.org/details/ts2068messages) | 2015-11-10 | alhartman6 |
| [TS2068 ZX Emulator + Kempston Cartridge](../threads/t/ts2068-zx-emulator-kempston-cartridge-1003755.md) | [1 💬](https://archive.org/details/ts2068messages) | 2015-09-26 | rolandjuno |
| [ABQ Timex Meetup - August 3, 2024](../threads/t/abq-timex-meetup-august-3-2024-6892.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6892) | 2024-08-04 | Adam Trionfo |
| TS1510 Clone cartridges | [1 💬](https://ts2068.groups.io/g/main/message/6731) | 2024-07-05 | RichJ |
| Spectrum ROM TCC | [1 💬](https://ts2068.groups.io/g/main/message/6535) | 2024-05-07 | RichJ |
| [To Jarek:  2068 cartridges](../threads/t/to-jarek-2068-cartridges-1000612.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-03-02 | oldmantime1946 |
| Timex Sinclair Pinball Cassette 06-4000? | [1 💬](https://ts2068.groups.io/g/main/message/6386) | 2024-03-22 | Luis D'Ardis. |
| [Command Cartridges](../threads/t/command-cartridges-1003023.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-08-24 | pxx1_2000_32724 |
| [Budgeter Cartridge](../threads/t/budgeter-cartridge-1003017.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-08-22 | Rick |
| [TS2068 EPROM Images](../threads/t/ts2068-eprom-images-1002933.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-07-14 | Rich M |
| Stepping Z80 ML Code in T/S 2068 Emulator | [1 💬](https://ts2068.groups.io/g/main/message/2117) | 2022-10-09 | Adam Trionfo |
| OS-64 Archived Programs? | [1 💬](https://ts2068.groups.io/g/main/message/2043) | 2022-09-29 | Adam Trionfo |
| [Crazy Bugs Cart EPROM](../threads/t/crazy-bugs-cart-eprom-2040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2040) | 2022-09-29 | Adam Trionfo |
| I got my BackBit Cart | [1 💬](https://ts2068.groups.io/g/main/message/1877) | 2022-08-20 | Adam Trionfo |
| Question for Carl Miles | [1 💬](https://ts2068.groups.io/g/main/message/8283) | 2025-07-03 | RichJ |
| [Zebra Systems ZX Spectrum emulator cartridge](../threads/t/zebra-systems-zx-spectrum-emulator-cartridge-1002049.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-12-19 | zxbruno |
| Timex Sinclair 2068 + Command Cart for Sale | [1 💬](https://ts2068.groups.io/g/main/message/1169) | 2022-04-02 | Jimmy Ipock |
| The right Time for Looking into the Timex 1000 Game Changer Interface to the Ata | [1 💬](https://ts2068.groups.io/g/main/message/4464) | 2023-10-18 | kevin.personal |
| [byte back module](../threads/t/byte-back-module-1001758.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-03-11 | Paul and Debbie Anderson |
| 3D printed cases | [1 💬](https://ts2068.groups.io/g/main/message/4119) | 2023-08-13 | Floppy Days Podcast - Ra |
| Recording of Jan 3 meeting | [1 💬](https://ts2068.groups.io/g/main/message/618) | 2022-01-05 | David Anderson |
| [Custom cartridge](../threads/t/custom-cartridge-1001382.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-10-12 | zxbruno |
| TS1500 cartridge systems | [1 💬](https://ts2068.groups.io/g/main/message/7463) | 2024-12-19 | RichJ |
| [New Aquisition](../threads/t/new-aquisition-9355.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/9355) | 2026-05-12 | Floppy Days Podcast - Ra |
| [Timex Meeting Agenda (Mon., Oct. 3, 2022)?](../threads/t/timex-meeting-agenda-mon-oct-3-2022-2063.md) | [5 💬](https://ts2068.groups.io/g/main/message/2063) | 2022-10-02 | qwertyfan2000 |
| [Trade](../threads/t/trade-457.md) | [3 💬](https://ts2068.groups.io/g/main/message/457) | 2021-11-11 | Bobby Avi |
| [Trade](../threads/t/trade-449.md) | [3 💬](https://ts2068.groups.io/g/main/message/449) | 2021-11-10 | Bobby Avi |
| [Wanted:  T/S 2068 States and Capitals cartridge, 2068 pwr supply, educational sw](../threads/t/wanted-t-s-2068-states-and-capitals-cartridge-2068-pwr-suppl-1003160.md) | [2 💬](https://archive.org/details/ts2068messages) | 2012-01-09 | jon0x0 |
| [Need: TS1510 cartridge/s](../threads/t/need-ts1510-cartridge-s-1002105.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | zxbruno |
| [Pinball cart for 2068](../threads/t/pinball-cart-for-2068-4714.md) | [2 💬](https://ts2068.groups.io/g/main/message/4714) | 2023-11-04 | David Anderson |
| Mutual Timex Hobby; was: Re: [TS-Pico] Problem .dck files | [1 💬](https://ts2068.groups.io/g/main/message/7300) | 2024-11-11 | Adam Trionfo |
| New 2068. 1510 from Carl. | [1 💬](https://ts2068.groups.io/g/main/message/7298) | 2024-11-11 | RichJ |
| yet anutter 'Fore Sail' | [1 💬](https://ts2068.groups.io/g/main/message/7216) | 2024-10-14 | Paul Holmgren |
| Z88 accessory For Sale (too) | [1 💬](https://ts2068.groups.io/g/main/message/7184) | 2024-10-09 | Paul Holmgren |
| Willie Jones contact info | [1 💬](https://ts2068.groups.io/g/main/message/7047) | 2024-09-20 | RichJ |
| the NVRAM PCB blank by Tom Woods | [1 💬](https://ts2068.groups.io/g/main/message/6920) | 2024-08-11 | RichJ |
| [Wanted: TS2068 twister boards](../threads/t/wanted-ts2068-twister-boards-1003455.md) | [1 💬](https://archive.org/details/ts2068messages) | 2013-05-02 | rga24us |
| JLO Eprom Programmer | [1 💬](https://ts2068.groups.io/g/main/message/374) | 2021-09-18 | Willie Jones |
| TS1510 cartridges | [1 💬](https://ts2068.groups.io/g/main/message/7363) | 2024-11-30 | RichJ |