# Timex Computer (European: TC2048/3256)

*European Timex Computer models — TC2048, TC2068, TC3256, and Portuguese/Polish market machines.*

**59 threads · 526 messages · 2002-05-23 → 2026-10-16**

The Portuguese side of Timex is the group's main source on the European machines. Joao Encarnado (Johnny Red), Joao Diogo Ramos of the LOAD ZX Museum and Bruno Florindo explained that after Timex USA left the market, Timex Portugal kept building computers for Europe and other markets. The TS2068 became the TC2068 on a reworked board with many fixes, and the TC2048 used the 2068 SCLD and video modes with a Spectrum-compatible ROM and a Kempston port. Bruno noted that the TC2048 sold well in Portugal around 1986 while the silver TC2068 was rare. Oscar Koepke added that black-cased units went to Poland as the UK2048 and UK2068, and Polish owners later added upgrades such as 128K compatibility. Joao Diogo Ramos also said all TS1500s were assembled in Portugal and that Timex Portugal probably handled the TS1000/TS1500 FCC work. Bruno's 1986 Correio da Manhã factory photos and the 2025 RTP documentary (with English subtitles at loadzx.com/timexdoc) document the operation. The unreleased TC3256, a Timex Portugal prototype from about 1987, came up through Johnny Red's timex.comboios.info pages and Portuguese press reviews.

On hardware differences, Claudius explained that the TC2068 SCLD differs from the TS2068 one. RGBI and CSYNC come out on the edge connector, so RGB output needs only a few resistors and diodes, while the US chip lacks the "I" signal. The TC2048/2068 /INT is also 15 T-states earlier than a Spectrum's (14321 versus 14336), which breaks top-border effects on Don Dindang's Harlequin-based TC2048 clone. Paulo Leite converted a black TC2068 to NTSC by moving two jumpers and changing the crystal, using Jarek Adamski's schematics. Alvaro Lopes at the LOAD ZX Museum reverse-engineered the TC2068/TC2048 SCLD into a drop-in CPLD replacement under an open license.

Software compatibility is a recurring stumbling block. TC2068 Spectrum emulator cartridges are taller than TS2068 ones, Zebra sanded them down to fit, and they need OUT 244,3 because the TS2068 uses the ROMSC pin for refresh (Ariel Ranieri). Tygrys, author of the Timmy demo, explained that it targets TC2048/TC2068 at 50Hz and fails on the NTSC TS2068's ROM and RAMTOP. Carl Miles's Argentine Czerweny CZ2000 and CZ1500 purchases led to a TS2000-prototype replica project. Several threads only drifted into the topic: the 2009 NTSC Spectrum and Zebra/EMC import discussion, the rare-items estate thread, the Fun Golf box-art thread (Johnny Red's TC2068 sleeve), the Ferranti files (NTSC ULAs found with former Timex Portugal staff), meeting reminders, and Super2068.

## Key threads

- [Any TS 2068 main PCB updates?](https://ts2068.groups.io/g/main/message/581) ([#581 on groups.io](https://ts2068.groups.io/g/main/message/581)) — Johnny Red on the TC2068 board fixes and Polish upgrades, Don Dindang's TC2048 clone, and Claudius on the /INT timing difference.
- [Interesting announcements from last night's Load ZX Museum livestream](../threads/t/unodos-and-the-ts2068-874.md) ([#874 on groups.io](https://ts2068.groups.io/g/main/message/874)) — Alvaro Lopes's CPLD recreation of the TC2068/TC2048 SCLD, and Claudius on TC versus TS SCLD differences (RGBI, 50/60Hz).
- [Timex Computer 3256 Prototype](https://ts2068.groups.io/g/main/message/824) ([#824 on groups.io](https://ts2068.groups.io/g/main/message/824)) — The unreleased Timex Portugal TC3256, with Johnny Red's photos and Portuguese press coverage.
- [NTSC Spectrum](../threads/t/library-disks-for-list-user-group-1849.md) ([#1849 on groups.io](https://ts2068.groups.io/g/main/message/1849)) — How TC2068/TC2048 machines reached the US through Zebra and EMC, and Paulo Leite's jumper-and-crystal NTSC conversion.
- [Help with Timmy Demo for 2068](https://ts2068.groups.io/g/main/message/1507) ([#1507 on groups.io](https://ts2068.groups.io/g/main/message/1507)) — Explains the TC2048 (2068 SCLD, Spectrum ROM, Kempston), and the demo's author on why TC software fails on the TS2068.
- [Finally found an emulator](https://ts2068.groups.io/g/main/message/881) ([#881 on groups.io](https://ts2068.groups.io/g/main/message/881)) — TC2068 Spectrum emulator cartridges: sanded down by Zebra, and they need OUT 244,3 because of the ROMSC/refresh pin.
- [Online User Group Meeting Feb 7 9pm EST](https://ts2068.groups.io/g/main/message/1451) ([#1451 on groups.io](https://ts2068.groups.io/g/main/message/1451)) — Testing David's RGB-to-HDMI adapter on the TC2068, and Claudius on its simpler edge-connector RGB.
- [Timex Portugal in 1986 (pictures)](https://ts2068.groups.io/g/main/message/1584) ([#1584 on groups.io](https://ts2068.groups.io/g/main/message/1584)) — Factory photos from Correio da Manhã, and the UK2048/UK2068 machines sold in Poland.
- [Timex Portugal documentary now with English subtitles](https://ts2068.groups.io/g/main/message/429) ([#429 on groups.io](https://ts2068.groups.io/g/main/message/429)) — The 2025 RTP documentary on Timex Portugal's Spectrum and Timex Computer production.
- [Sadness for Timex Computer Corp.](https://ts2068.groups.io/g/main/message/1344) ([#1344 on groups.io](https://ts2068.groups.io/g/main/message/1344)) — Why the US machine failed while the TC2048 succeeded in Portugal, and the Bruno Florindo/Andrew Owen "American Cousins" article.

## All threads (59)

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
| ⭐ [Ferranti jackpot](../threads/t/ferranti-jackpot-9987.md) [↳ #10011](https://ts2068.groups.io/g/main/message/10011) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9987) | 2026-10-16 | Adam Trionfo |
| ⭐ [Timex Connection video](../threads/t/timex-connection-video-3880.md) | [8 💬](https://ts2068.groups.io/g/main/message/3880) | 2023-06-23 | David Anderson |
| ⭐ [new CPLD working (only with z80 nmos cpu)](../threads/t/new-cpld-working-only-with-z80-nmos-cpu-9251.md) | [4 💬](https://ts2068.groups.io/g/main/message/9251) | 2026-04-29 | antonio vitor |
| ⭐ [Kio's Sinclair ZX Computers Archive](../threads/t/kio-s-sinclair-zx-computers-archive-4620.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4620) | 2023-11-01 | Ryan Gray |
| ⭐ [TC2048 Hi-Resolution Graphics](../threads/t/tc2048-hi-resolution-graphics-9115.md) | [3 💬](https://ts2068.groups.io/g/main/message/9115) | 2026-03-24 | Gus Lahoski |
| ⭐ [TC 2068 no bright black mod](../threads/t/tc-2068-no-bright-black-mod-6721.md) | [3 💬](https://ts2068.groups.io/g/main/message/6721) | 2024-07-03 | Carl Miles |
| ⭐ [TIMEX TC2048 Schematics](../threads/t/timex-tc2048-schematics-1000621.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-03-09 | displayhelp |
| [RARE 2068 ITEMS...SUPPOSED TO HAVE BEEN SOLD](../threads/t/rare-2068-items-supposed-to-have-been-sold-1002130.md) [↳](../threads/t/rare-2068-items-supposed-to-have-been-sold-1002130.md) | [46 💬](https://archive.org/details/ts2068messages) | 2009-05-23 | bowling00001 |
| ["Fun Golf" Cartridge for T/S 2068?](../threads/t/fun-golf-cartridge-for-t-s-2068-7697.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/7697) | 2025-02-10 | Adam Trionfo |
| [Timex Sinclair key thing](../threads/t/timex-sinclair-key-thing-8542.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/8542) | 2025-10-30 | Joao Diogo Ramos |
| [Finally found an emulator](../threads/t/finally-found-an-emulator-4502.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/4502) | 2023-10-27 | thatoldnerd |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday Dec 4](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-dec-5082.md) [↳ #5091](https://ts2068.groups.io/g/main/message/5091) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/5082) | 2023-12-06 | Adam Trionfo |
| [Sadness for Timex Computer Corp.](../threads/t/sadness-for-timex-computer-corp-1472.md) | [11 💬](https://ts2068.groups.io/g/main/message/1472) | 2022-05-23 | Adam Trionfo |
| [Help with Timmy Demo for 2068](../threads/t/help-with-timmy-demo-for-2068-188.md) | [11 💬](https://ts2068.groups.io/g/main/message/188) | 2021-10-27 | Adam Trionfo |
| [Online User Group Meeting Feb 7 9pm EST](../threads/t/online-user-group-meeting-feb-7-9pm-est-705.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/705) | 2022-02-08 | David Anderson |
| [A little something I'm working on](../threads/t/a-little-something-i-m-working-on-9508.md) [↳ #9513](https://ts2068.groups.io/g/main/message/9513) | [8 💬](https://ts2068.groups.io/g/main/message/9508) | 2026-06-29 | Luis Alberto D'Ardis |
| [Timex Portugal documentary now with English subtitles](../threads/t/timex-portugal-documentary-now-with-english-subtitles-7702.md) | [8 💬](https://ts2068.groups.io/g/main/message/7702) | 2025-02-11 | David Anderson |
| [Some digital music for pure Timex 2048.](../threads/t/some-digital-music-for-pure-timex-2048-1002116.md) | [6 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Fghbdh Dfudytbutyubyt |
| [Timex/Sinclair Online User Group Meeting: Sunday, March 19](../threads/t/timex-sinclair-online-user-group-meeting-sunday-march-19-2996.md) | [6 💬](https://ts2068.groups.io/g/main/message/2996) | 2023-03-20 | David Anderson |
| [TS2068 Description](../threads/t/ts2068-description-1000036.md) | [5 💬](https://archive.org/details/ts2068messages) | 2002-05-23 | Jack Boatwright |
| [Timex of Portugal ex-employees VI Meeting](../threads/t/timex-of-portugal-ex-employees-vi-meeting-8188.md) | [5 💬](https://ts2068.groups.io/g/main/message/8188) | 2025-06-05 | Joao Encarnado |
| [A couple new links (the actual email)](../threads/t/a-couple-new-links-the-actual-email-2004.md) | [4 💬](https://ts2068.groups.io/g/main/message/2004) | 2022-09-14 | David Anderson |
| [Looking for Johnny Red's TC2048 page...](../threads/t/looking-for-johnny-red-s-tc2048-page-1001229.md) | [4 💬](https://archive.org/details/ts2068messages) | 2007-02-18 | jboatno4 |
| [Timex Computer 2068 Spectrum emulator](../threads/t/timex-computer-2068-spectrum-emulator-1001181.md) | [4 💬](https://archive.org/details/ts2068messages) | 2007-01-19 | Richard Atkinson |
| [My visit to Portugal](../threads/t/my-visit-to-portugal-9097.md) | [4 💬](https://ts2068.groups.io/g/main/message/9097) | 2026-03-20 | Gus Lahoski |
| [Unipolbrit 2086...](../threads/t/unipolbrit-2086-1000204.md) | [4 💬](https://archive.org/details/ts2068messages) | 2003-03-24 | João Encarnado |
| [The TS2068 In Britain](../threads/t/the-ts2068-in-britain-1002511.md) | [4 💬](https://archive.org/details/ts2068messages) | 2010-01-10 | Bill Loguidice |
| [Hi group](../threads/t/hi-group-8326.md) | [4 💬](https://ts2068.groups.io/g/main/message/8326) | 2025-07-20 | Daniel Santos |
| [Call for topics and questions: Sunday, Mar 19 meeting](../threads/t/call-for-topics-and-questions-sunday-mar-19-meeting-2989.md) | [4 💬](https://ts2068.groups.io/g/main/message/2989) | 2023-03-16 | David Anderson |
| [Portuguese Sinclair User](../threads/t/portuguese-sinclair-user-1000335.md) | [4 💬](https://archive.org/details/ts2068messages) | 2004-03-03 | Bruno Florindo |
| [A history of Timex in Portugal](../threads/t/a-history-of-timex-in-portugal-2804.md) | [3 💬](https://ts2068.groups.io/g/main/message/2804) | 2023-02-07 | Ryan Gray |
| [Timex 1500 for Sale in Portugal?](../threads/t/timex-1500-for-sale-in-portugal-3501.md) | [3 💬](https://ts2068.groups.io/g/main/message/3501) | 2023-05-22 | Adam Trionfo |
| [TIMEX COMPUTER WORLD WEBSITE AVAILABLE](../threads/t/timex-computer-world-website-available-5507.md) | [3 💬](https://ts2068.groups.io/g/main/message/5507) | 2024-01-07 | Joao Diogo Ramos |
| [found if anyone is collecting units - CZERWENY CZ2000](../threads/t/found-if-anyone-is-collecting-units-czerweny-cz2000-7124.md) | [3 💬](https://ts2068.groups.io/g/main/message/7124) | 2024-10-04 | Thomas Hynes |
| [TC2048 rescued from old storage place](../threads/t/tc2048-rescued-from-old-storage-place-1002119.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | zxbruno |
| [Restoration of a TC-2048](../threads/t/restoration-of-a-tc-2048-240.md) | [2 💬](https://ts2068.groups.io/g/main/message/240) | 2021-07-13 | David Anderson |
| [Nice article about the Load ZX Spectrum Museum](../threads/t/nice-article-about-the-load-zx-spectrum-museum-987.md) | [2 💬](https://ts2068.groups.io/g/main/message/987) | 2022-03-11 | David Anderson |
| [The TENET network](../threads/t/the-tenet-network-7269.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7269) | 2024-10-29 | David Anderson |
| [Unipolbrit 2068...](../threads/t/unipolbrit-2068-1000202.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-03-21 | Louis Florit |
| [Timex Computer World - Website Announcement - YouTube Video...](../threads/t/timex-computer-world-website-announcement-youtube-video-5515.md) | [2 💬](https://ts2068.groups.io/g/main/message/5515) | 2024-01-07 | Carl Miles |
| [(2) Some digital music for pure Timex 2048.](../threads/t/2-some-digital-music-for-pure-timex-2048-1002152.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-04-01 | Fghbdh Dfudytbutyubyt |
| [(3) Some digital music for pure Timex 2048.](../threads/t/3-some-digital-music-for-pure-timex-2048-1002153.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Fghbdh Dfudytbutyubyt |
| [Hello from the UK](../threads/t/hello-from-the-uk-411.md) | [2 💬](https://ts2068.groups.io/g/main/message/411) | 2021-10-28 | Claudius |
| Reminder: Live stream from the Load ZX Spectrum Museum Sunday Oct 27 4pm Easter | [1 💬](https://ts2068.groups.io/g/main/message/7251) | 2024-10-24 | David Anderson |
| [TS 2000 image](../threads/t/ts-2000-image-5431.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/5431) | 2024-01-02 | David Anderson |
| [Doc about Timex Portugal](../threads/t/doc-about-timex-portugal-7661.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/7661) | 2025-01-30 | David Anderson |
| [(4) Some digital music for pure Timex 2048 (the TAP file)](../threads/t/4-some-digital-music-for-pure-timex-2048-the-tap-file-1002155.md) | [1 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Fghbdh Dfudytbutyubyt |
| [Olá amigos em Portugal!](../threads/t/ol-amigos-em-portugal-5154.md) | [11 💬](https://ts2068.groups.io/g/main/message/5154) | 2023-12-10 | Adam Trionfo |
| [New Portuguese hi5 group for Timex/Spectrum users](../threads/t/new-portuguese-hi5-group-for-timex-spectrum-users-1002050.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-12-20 | zxbruno |