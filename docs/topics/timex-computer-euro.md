# Timex Computer (European: TC2048/3256)

*European Timex Computer models — TC2048, TC2068, TC3256, and Portuguese/Polish market machines.*

**58 threads · 516 messages · 2002-05-23 → 2026-08-15**

In the Yahoo era, knowledge of the European Timex Computer line came mainly from Portuguese and Polish members. In 2009's NTSC Spectrum thread (which drifted into NTSC Timex 2048?), Paulo Leite reported converting a black Portuguese TC2068 to NTSC/60Hz just by moving two jumpers and swapping the crystal, following schematics on Jarek Adamski's site. Jack Boatwright recalled that English Micro Connection and Zebra imported the silver TC2068 and FDD/FDD3000 systems from Portugal. In the 2009 Zebra Graphics Designer thread, zniedzwiedz translated a 1986 Bajtek interview about Poland's Central Scout Supply Depot importing 5,000 TC2048s. In 2017's Timex Portugal in 1986, Bruno Florindo shared Correio da Manhã newspaper photos of the factory, and Oscar Koepke noted the black UK2048/UK2068 variants sold in Poland. Andrew Owen's WoS Timex archive and Paulo Leite's 2068 Treasures site (in Best Exclusive TS 2068 Titles) are the main Yahoo-era references.

In the groups.io era (2020 onward), Portuguese members Joao Encarnado (Johnny Red), Joao Diogo Ramos of the LOAD ZX Museum and Hugo Pinto became regulars and answered most of the differences questions. The TC2048 is a TS/TC2068-class machine with the TC SCLD and an essentially Spectrum 48K ROM, plus a Kempston port. The TC2068 has a redesigned board, and Claudius explained that its RGBI and CSYNC signals all come out on the edge connector, so RGB needs only a few resistors and diodes, unlike the TS2068. Claudius also noted that TC machines generate /INT 15 T-states earlier than a Spectrum (14321 vs 14336), so a Spectrum-timed clone such as Don Dindang's Harlequin-style TC2048 board breaks border effects. The Zebra Spectrum emulator cartridge is really a TC2068 cartridge (taller, needs the ROMCS pin, start it with `OUT 244,3`). The Timmy demo by Tygrys targets TC machines and fails on a 60Hz TS2068 with its different ROM. Joao Diogo Ramos also clarified that there was no "TC1500": all TS1500s were assembled in Portugal, which took over design as TCC withdrew.

Recent history work includes the Timex Connection videos (David Anderson and Joao Diogo Ramos going through TS1500 development documents), Johnny Red's material on the unreleased TC3256 prototype from about 1987 (with Portuguese press reviews), and the LOAD ZX Museum's announcements. Alvaro Lopes reverse-engineered the TC2048/TC2068 SCLD into a CPLD drop-in replacement under an open licence, and in 2025 the RTP documentary on Timex Portugal was released with English subtitles. Bruno noted that the TC2048 sold well in 1980s Portugal while the silver TC2068 was rare.

Several threads only drifted in. Carl Miles's Argentine Czerweny CZ2000/CZ1500 teardowns and his TS2000 prototype replica are about Spectrum-derived licensees rather than Portuguese TCs. Other drift-ins include the Fun Golf box-art thread (a TC2068 sleeve), the rare-items estate-sale saga, the typeface/ZX81 board thread, Super2068 and WordTsar ROM/software projects, Zoom-meeting notices (the TC2068 RGB-to-HDMI test and the FDD 15-pin plug), and the Olá amigos social thread.

## Key threads

- [NTSC Spectrum](https://ts2068.groups.io/g/main/message/1844) ([#1844 on groups.io](https://ts2068.groups.io/g/main/message/1844)) — Covers TC2068 NTSC conversion by jumpers and crystal, and how Zebra and EMC imported Portuguese Timex machines.
- [Timex Computer 3256 Prototype](https://ts2068.groups.io/g/main/message/819) ([#819 on groups.io](https://ts2068.groups.io/g/main/message/819)) — Johnny Red's documentation and Portuguese press coverage of the unreleased TC3256.
- [Interesting announcements from last night’s Load ZX Museum livestream](https://ts2068.groups.io/g/main/message/869) ([#869 on groups.io](https://ts2068.groups.io/g/main/message/869)) — The CPLD recreation of the TC SCLD, and Claudius's breakdown of how TC and TS SCLD, RGB and crystal differ.
- [Help with Timmy Demo for 2068](https://ts2068.groups.io/g/main/message/1502) ([#1502 on groups.io](https://ts2068.groups.io/g/main/message/1502)) — Explains the TC2048 vs TS2068 split (ROM, RAMTOP, 50/60Hz), with input from the demo's author.
- [Sadness for Timex Computer Corp.](../threads/t/timex-sinclair-online-user-group-meeting-4-24-22-comments-1339.md) ([#1339 on groups.io](https://ts2068.groups.io/g/main/message/1339)) — Compares US Timex's failure with Timex Portugal's TC2048 success, plus Andrew Owen's American Cousins article.
- [Timex Portugal in 1986 (pictures)](https://ts2068.groups.io/g/main/message/1579) ([#1579 on groups.io](https://ts2068.groups.io/g/main/message/1579)) — Factory photos from Portuguese press and the Polish UK2048/UK2068 variants.
- [Any TS 2068 main PCB updates?](../threads/t/larken-256k-ramdisk-576.md) ([#576 on groups.io](https://ts2068.groups.io/g/main/message/576)) — The TC2068's redesigned board, Polish 128K mods, and the TC /INT timing offset in a TC2048 clone.
- [Finally found an emulator](../threads/t/elite-876.md) ([#876 on groups.io](https://ts2068.groups.io/g/main/message/876)) — Identifies the Zebra Spectrum emulator cart as a sanded TC2068 cartridge that needs ROMCS or OUT 244,3.
- [Online User Group Meeting Feb 7 9pm EST](https://ts2068.groups.io/g/main/message/1446) ([#1446 on groups.io](https://ts2068.groups.io/g/main/message/1446)) — Testing TC2068 RGB output, where all RGBI and CSYNC signals are on the edge connector.
- [Timex Portugal documentary now with English subtitles](https://ts2068.groups.io/g/main/message/424) ([#424 on groups.io](https://ts2068.groups.io/g/main/message/424)) — The RTP documentary on Timex Portugal's production for Europe and beyond.

## All threads (58)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [NTSC Spectrum](../threads/t/ntsc-spectrum-1002185.md) [↳](../threads/t/ntsc-spectrum-1002185.md) 📎 | [50 💬](https://archive.org/details/ts2068messages) | 2009-06-10 | zxbruno |
| ⭐ [Timex Computer 3256 Prototype](../threads/t/timex-computer-3256-prototype-4317.md) 📎 | [47 💬](https://ts2068.groups.io/g/main/message/4317) | 2023-12-09 | Adam Trionfo |
| ⭐ [Best Exclusive TS 2068 Titlesþ](../threads/t/best-exclusive-ts-2068-titles-1001429.md) [↳](../threads/t/best-exclusive-ts-2068-titles-1001429.md) | [27 💬](https://archive.org/details/ts2068messages) | 2009-06-13 | Mark Scheck |
| ⭐ [ZX81 / TS1000 Motherboard](../threads/t/zx81-ts1000-motherboard-6907.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6907) | 2025-04-01 | Ryan Gray |
| ⭐ [Any TS 2068 main PCB updates?](../threads/t/any-ts-2068-main-pcb-updates-6932.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/6932) | 2024-08-25 | josef.jelinek |
| ⭐ [Interesting announcements from last night’s Load ZX Museum livestream](../threads/t/interesting-announcements-from-last-night-s-load-zx-museum-l-4623.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4623) | 2023-11-03 | David Anderson |
| ⭐ [Picked these up recently from Argentina...](../threads/t/picked-these-up-recently-from-argentina-6736.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6736) | 2024-07-09 | Carl Miles |
| ⭐ [CZ2000 to TS2000 Prototype Conversion Project](../threads/t/cz2000-to-ts2000-prototype-conversion-project-6840.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6840) | 2024-07-27 | Carl Miles |
| ⭐ [Timex Portugal in 1986 (pictures)](../threads/t/timex-portugal-in-1986-pictures-1003941.md) 📎 | [11 💬](https://archive.org/details/ts2068messages) | 2017-04-24 | Bruno Florindo |
| ⭐ [Introducing Super2068](../threads/t/introducing-super2068-9656.md) [↳ #9658](https://ts2068.groups.io/g/main/message/9658) | [10 💬](https://ts2068.groups.io/g/main/message/9656) | 2026-08-15 | Charlie Day |
| ⭐ [Timex Connection video](../threads/t/timex-connection-video-3880.md) | [8 💬](https://ts2068.groups.io/g/main/message/3880) | 2023-06-23 | David Anderson |
| ⭐ [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| ⭐ [Kio's Sinclair ZX Computers Archive](../threads/t/kio-s-sinclair-zx-computers-archive-4620.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4620) | 2023-11-01 | Ryan Gray |
| ⭐ [TC2048 Hi-Resolution Graphics](../threads/t/tc2048-hi-resolution-graphics-9115.md) | [3 💬](https://ts2068.groups.io/g/main/message/9115) | 2026-03-24 | Gus Lahoski |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [TIMEX TC2048 Schematics](../threads/t/timex-tc2048-schematics-1000621.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-03-09 | displayhelp |
| [RARE 2068 ITEMS...SUPPOSED TO HAVE BEEN SOLD](../threads/t/rare-2068-items-supposed-to-have-been-sold-1002130.md) [↳](../threads/t/rare-2068-items-supposed-to-have-been-sold-1002130.md) | [46 💬](https://archive.org/details/ts2068messages) | 2009-05-23 | bowling00001 |
| ["Fun Golf" Cartridge for T/S 2068?](../threads/t/fun-golf-cartridge-for-t-s-2068-7697.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/7697) | 2025-02-10 | Adam Trionfo |
| [Timex Sinclair key thing](../threads/t/timex-sinclair-key-thing-8542.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/8542) | 2025-10-30 | Joao Diogo Ramos |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday Dec 4](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-dec-5082.md) [↳ #5091](https://ts2068.groups.io/g/main/message/5091) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/5082) | 2023-12-06 | Adam Trionfo |
| [Sadness for Timex Computer Corp.](../threads/t/sadness-for-timex-computer-corp-1472.md) | [11 💬](https://ts2068.groups.io/g/main/message/1472) | 2022-05-23 | Adam Trionfo |
| [Help with Timmy Demo for 2068](../threads/t/help-with-timmy-demo-for-2068-188.md) | [11 💬](https://ts2068.groups.io/g/main/message/188) | 2021-10-27 | Adam Trionfo |
| [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd |
| [Online User Group Meeting Feb 7 9pm EST](../threads/t/online-user-group-meeting-feb-7-9pm-est-705.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/705) | 2022-02-08 | David Anderson |
| [Timex Portugal documentary now with English subtitles](../threads/t/timex-portugal-documentary-now-with-english-subtitles-7702.md) | [8 💬](https://ts2068.groups.io/g/main/message/7702) | 2025-02-11 | David Anderson |
| [A little something I'm working on](../threads/t/a-little-something-i-m-working-on-9508.md) [↳ #9513](https://ts2068.groups.io/g/main/message/9513) | [8 💬](https://ts2068.groups.io/g/main/message/9508) | 2026-06-29 | Luis Alberto D'Ardis |
| [Some digital music for pure Timex 2048.](../threads/t/some-digital-music-for-pure-timex-2048-1002116.md) | [6 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Fghbdh Dfudytbutyubyt |
| [Timex/Sinclair Online User Group Meeting: Sunday, March 19](../threads/t/timex-sinclair-online-user-group-meeting-sunday-march-19-2996.md) | [6 💬](https://ts2068.groups.io/g/main/message/2996) | 2023-03-20 | David Anderson |
| [TS2068 Description](../threads/t/ts2068-description-1000036.md) | [5 💬](https://archive.org/details/ts2068messages) | 2002-05-23 | Jack Boatwright |
| [Timex of Portugal ex-employees VI Meeting](../threads/t/timex-of-portugal-ex-employees-vi-meeting-8188.md) | [5 💬](https://ts2068.groups.io/g/main/message/8188) | 2025-06-05 | Joao Encarnado |
| [My visit to Portugal](../threads/t/my-visit-to-portugal-9097.md) | [4 💬](https://ts2068.groups.io/g/main/message/9097) | 2026-03-20 | Gus Lahoski |
| [The TS2068 In Britain](../threads/t/the-ts2068-in-britain-1002511.md) | [4 💬](https://archive.org/details/ts2068messages) | 2010-01-10 | Bill Loguidice |
| [Hi group](../threads/t/hi-group-8326.md) | [4 💬](https://ts2068.groups.io/g/main/message/8326) | 2025-07-20 | Daniel Santos |
| [Unipolbrit 2086...](../threads/t/unipolbrit-2086-1000204.md) | [4 💬](https://archive.org/details/ts2068messages) | 2003-03-24 | João Encarnado |
| [Call for topics and questions: Sunday, Mar 19 meeting](../threads/t/call-for-topics-and-questions-sunday-mar-19-meeting-2989.md) | [4 💬](https://ts2068.groups.io/g/main/message/2989) | 2023-03-16 | David Anderson |
| [Portuguese Sinclair User](../threads/t/portuguese-sinclair-user-1000335.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-03-03 | Bruno Florindo |
| [A couple new links (the actual email)](../threads/t/a-couple-new-links-the-actual-email-2004.md) | [4 💬](https://ts2068.groups.io/g/main/message/2004) | 2022-09-14 | David Anderson |
| [Looking for Johnny Red's TC2048 page...](../threads/t/looking-for-johnny-red-s-tc2048-page-1001229.md) | [4 💬](https://archive.org/details/ts2068messages) | 2007-02-18 | jboatno4 |
| [Timex Computer 2068 Spectrum emulator](../threads/t/timex-computer-2068-spectrum-emulator-1001181.md) | [4 💬](https://archive.org/details/ts2068messages) | 2007-01-19 | Richard Atkinson |
| [Timex 1500 for Sale in Portugal?](../threads/t/timex-1500-for-sale-in-portugal-3501.md) | [3 💬](https://ts2068.groups.io/g/main/message/3501) | 2023-05-22 | Adam Trionfo |
| [TIMEX COMPUTER WORLD WEBSITE AVAILABLE](../threads/t/timex-computer-world-website-available-5507.md) | [3 💬](https://ts2068.groups.io/g/main/message/5507) | 2024-01-07 | Joao Diogo Ramos |
| [found if anyone is collecting units - CZERWENY CZ2000](../threads/t/found-if-anyone-is-collecting-units-czerweny-cz2000-7124.md) | [3 💬](https://ts2068.groups.io/g/main/message/7124) | 2024-10-04 | Thomas Hynes |
| [TC2048 rescued from old storage place](../threads/t/tc2048-rescued-from-old-storage-place-1002119.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | zxbruno |
| [A history of Timex in Portugal](../threads/t/a-history-of-timex-in-portugal-2804.md) | [3 💬](https://ts2068.groups.io/g/main/message/2804) | 2023-02-07 | Ryan Gray |
| [Unipolbrit 2068...](../threads/t/unipolbrit-2068-1000202.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-03-21 | Louis Florit |
| [Timex Computer World - Website Announcement - YouTube Video...](../threads/t/timex-computer-world-website-announcement-youtube-video-5515.md) | [2 💬](https://ts2068.groups.io/g/main/message/5515) | 2024-01-07 | Carl Miles |
| [Nice article about the Load ZX Spectrum Museum](../threads/t/nice-article-about-the-load-zx-spectrum-museum-987.md) | [2 💬](https://ts2068.groups.io/g/main/message/987) | 2022-03-11 | David Anderson |
| [(2) Some digital music for pure Timex 2048.](../threads/t/2-some-digital-music-for-pure-timex-2048-1002152.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-04-01 | Fghbdh Dfudytbutyubyt |
| [(3) Some digital music for pure Timex 2048.](../threads/t/3-some-digital-music-for-pure-timex-2048-1002153.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Fghbdh Dfudytbutyubyt |
| [Hello from the UK](../threads/t/hello-from-the-uk-411.md) | [2 💬](https://ts2068.groups.io/g/main/message/411) | 2021-10-28 | Claudius |
| [Restoration of a TC-2048](../threads/t/restoration-of-a-tc-2048-240.md) | [2 💬](https://ts2068.groups.io/g/main/message/240) | 2021-07-13 | David Anderson |
| [The TENET network](../threads/t/the-tenet-network-7269.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7269) | 2024-10-29 | David Anderson |
| Reminder: Live stream from the Load ZX Spectrum Museum Sunday Oct 27 4pm Easter | [1 💬](https://ts2068.groups.io/g/main/message/7251) | 2024-10-24 | David Anderson |
| [TS 2000 image](../threads/t/ts-2000-image-5431.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/5431) | 2024-01-02 | David Anderson |
| [Doc about Timex Portugal](../threads/t/doc-about-timex-portugal-7661.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7661) | 2025-01-30 | David Anderson |
| [(4) Some digital music for pure Timex 2048 (the TAP file)](../threads/t/4-some-digital-music-for-pure-timex-2048-the-tap-file-1002155.md) | [1 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Fghbdh Dfudytbutyubyt |
| [Olá amigos em Portugal!](../threads/t/ol-amigos-em-portugal-5154.md) | [11 💬](https://ts2068.groups.io/g/main/message/5154) | 2023-12-10 | Adam Trionfo |
| [New Portuguese hi5 group for Timex/Spectrum users](../threads/t/new-portuguese-hi5-group-for-timex-spectrum-users-1002050.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-12-20 | zxbruno |