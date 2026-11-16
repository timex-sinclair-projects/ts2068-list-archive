# Games

*Games — playing, finding, writing, and specific titles.*

**177 threads · 1457 messages · 2002-01-03 → 2026-10-17**

Games threads divide between playing and finding existing software, preserving or converting it, and studying it technically. Adam Trionfo drove most of the deep dives. He asked whether Q*Bert had a tape release (it did not; the cartridge ROM is the only source), then spent months doing a commented Z80 disassembly, mapping the four-UDG Q*Bert sprite and filing detailed notes in the thread. He typed Dan Tandberg's Starblasters from the Jan/Feb 1983 SYNC issue into a real TS1000 and saved it to TZX via EightyOne, and Ryan Gray posted a corrected .p file; Adam later picked up five more Calliope Software tapes directly from Tandberg at a garage sale and received a letter from him. Adam also disassembled Timeblasters with dz80 2.0 after Larry Lorenson found roughly 3,790 bytes of machine code, and John Coffey — author of the TS2068-original Boulder Dash-style game Diamond Mike — joined the group in February 2024, the thread being the place that connected him back to his own software.

Spectrum compatibility surfaces repeatedly. Adam never got Elite past the Lenslock copy-protection screen in Spectrum mode or via a divMMC snapshot until he found the Lenslock-free copy in Beau-Jolly's 1988 Supreme Challenge compilation; the thread closed on the procedural "Goat Soup" planet-name generator and Ian Bell's txtelite.c. Greg Skuza shared a batch of Z80/SNA and JLO-disk files modified to use the 2068's AY sound chip and joystick, most of which turned out to be Spectrum-ROM 2068 conversions from an old compilation DVD. Tim Swenson ported two Jonathan Cauldwell Spectrum games (Area51, Turbomania) to native 2068, adding AY hooks. David Anderson and Ryan Gray worked through ON ERR autorun, R Tape errors, and multi-part level files to convert The Crown into a Pico-loadable TAP. A new high-color mode game, Hi Color Hero, appeared in 2025, exploiting the TS2068's extended palette; a Pico ROM bug that broke the mode caused a brief back-and-forth before a fixed ROM was confirmed. In 2026 Don Crawford demoed a Robotron-style game for the ZX81/TS1000 that used WRX hi-res and 32 moving objects, and the group immediately discussed converting it to a cartridge for the TS1510.

New original work for the platform grew visibly over the archive's span. Ryan Gray recovered his own "Thief" platform-puzzler from old tapes, then fixed bugs — including an unwinnable level — based on live playtesting with Adam and his friend Chris. Jeremiah Stoddard announced a Dragon Warrior-style tile-mapped RPG being written from scratch in Z80 assembly with the Pasmo cross-assembler; the thread gave him book recommendations and saw the first on-CRT screenshot. Eduardo Fuentes translated and iteratively debugged a Core War implementation for the 2068, adding Redcode-94 compliance and a user guide, to David Anderson's delight. Greg Bennett's ZXWordle for the ZX81 (a Wordle clone with inverse-character feedback, trimmed to fit 1K) drifted in from the zmakebas toolchain thread. David Anderson later built a quick PT2/PT3 chiptune player after a question about an AY tracker opened a discussion about Fuxoft's fxmasm for 48K Spectrum as a near-trivial starting point for a 2068 port.

Several threads arrived in this topic from elsewhere. The Modems and VoIP thread ended when Jon discovered Infocom text games on the Magnum BBS and Adam surveyed the full Infocom catalog (thread 720, drifted in at message #6320). The Monitor and Disassembler question became a home for François Lanciault's Tetris port and saving ML with BASIC loaders (thread 1136, drifted in around message #1285). The 1983 Sears Christmas Wish Book thread traced 25 advertised TS2068 software titles — 22 of them downloadable, three never released (Space Robbers, Swordfight, Time Teacher II). Jon scanned and uploaded a Games to Learn By catalog that documented Frogger as a formally licensed TS2068 release and preserved early retailer commentary on Deathchase.

## Key threads

- [Q*Bert on tape? / Disassembling Q*Bert](https://ts2068.groups.io/g/main/message/2161) ([#2161 on groups.io](https://ts2068.groups.io/g/main/message/2161)) — Confirms Q*Bert was cartridge-only, then follows Adam's multi-month commented Z80 disassembly of the cartridge ROM including the four-UDG sprite.
- ["Diamond Mike" for T/S 2068 Archived](../threads/t/diamond-mike-for-t-s-2068-archived-3368.md) ([#3368 on groups.io](https://ts2068.groups.io/g/main/message/3368)) — A 2068-exclusive Boulder Dash clone archived and playtested; author John Coffey joins the group, closing a loop from 1986.
- [Archived "Starblasters" by Dan Tandberg](https://ts2068.groups.io/g/main/message/3549) ([#3549 on groups.io](https://ts2068.groups.io/g/main/message/3549)) — First SYNC type-in archived to TZX, corrected by Ryan Gray; Tandberg provides five more Calliope tapes and a written account of his software business.
- [Elite?](https://ts2068.groups.io/g/main/message/2745) ([#2745 on groups.io](https://ts2068.groups.io/g/main/message/2745)) — Lenslock blocks Elite in Spectrum mode; the Beau-Jolly Supreme Challenge compilation provides a protection-free route, and the thread closes on procedural generation.
- [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) ([#5436 on groups.io](https://ts2068.groups.io/g/main/message/5436)) — Step-by-step conversion of a commercial game to Pico-loadable TAP/TZX, working through ON ERR, R Tape errors, and repeated level tapes.
- [That "Dragon Warrier-Looking" Game](https://ts2068.groups.io/g/main/message/6246) ([#6246 on groups.io](https://ts2068.groups.io/g/main/message/6246)) — Jeremiah Stoddard introduces a live Z80 RPG project inspired by Dragon Warrior, with tile rendering and character animation in progress.
- [RPGs on T/S 2068?](../threads/t/rpgs-on-t-s-2068-4733.md) ([#4733 on groups.io](https://ts2068.groups.io/g/main/message/4733)) — Survey of role-playing games for native 2068 mode, Spectrum BASIC type-in sources, z88dk for a potential NetHack port, and personal RPG nostalgia.
- [Core War](https://ts2068.groups.io/g/main/message/4028) ([#4028 on groups.io](https://ts2068.groups.io/g/main/message/4028)) — Eduardo Fuentes translates a Spanish Core War to Redcode-94 compliance with a user guide, making it the most complete implementation on the platform.

## All threads (177)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Modems and Voice-Over-IP Lines](../threads/t/modems-and-voice-over-ip-lines-5281.md) [↳ #6320](https://ts2068.groups.io/g/main/message/6320) 📎 | [84 💬](https://ts2068.groups.io/g/main/message/5281) | 2024-03-12 | Adam Trionfo |
| ⭐ [Tetris for TS2068; was: Monitor And Dissembler TS2068?](../threads/t/tetris-for-ts2068-was-monitor-and-dissembler-ts2068-1189.md) [↳ #1252](https://ts2068.groups.io/g/main/message/1252) 📎 | [54 💬](https://ts2068.groups.io/g/main/message/1189) | 2023-02-26 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Q*Bert on tape?](../threads/t/q-bert-on-tape-2011.md) 📎 | [41 💬](https://ts2068.groups.io/g/main/message/2011) | 2022-10-26 | Adam Trionfo |
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-01-31 | Adam Trionfo |
| ⭐ [Archiving "Timeblasters" by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) 📎 | [37 💬](https://ts2068.groups.io/g/main/message/3129) | 2023-05-05 | Adam Trionfo |
| ⭐ [Archived "Starblasters" by Dan Tandberg](../threads/t/archived-starblasters-by-dan-tandberg-3061.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/3061) | 2023-05-16 | Adam Trionfo |
| ⭐ [Best Exclusive TS 2068 Titlesþ](../threads/t/best-exclusive-ts-2068-titles-1001429.md) | [27 💬](https://archive.org/details/ts2068messages) | 2009-06-13 | Mark Scheck |
| ⭐ [Elite?](../threads/t/elite-876.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/876) | 2023-10-26 | Adam Trionfo |
| ⭐ [That Guide to Games book and a new fun toy](../threads/t/that-guide-to-games-book-and-a-new-fun-toy-9261.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/9261) | 2026-04-29 | David Anderson |
| ⭐ [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) [↳ #941](https://ts2068.groups.io/g/main/message/941) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/736) | 2022-03-07 | Adam Trionfo |
| ⭐ [Inspired to Play the 2068](../threads/t/inspired-to-play-the-2068-1003902.md) 📎 | [20 💬](https://archive.org/details/ts2068messages) | 2017-04-14 | Adam Trionfo |
| ⭐ [Core War](../threads/t/core-war-3900.md) [↳ #4036](https://ts2068.groups.io/g/main/message/4036) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/3900) | 2023-07-29 | David Anderson |
| ⭐ [Twister w/ ROM](../threads/t/twister-w-rom-1003604.md) | [19 💬](https://archive.org/details/ts2068messages) | 2015-04-06 | david |
| ⭐ [Obstacle Run](../threads/t/obstacle-run-788.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/788) | 2022-02-18 | Adam Trionfo |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-04 | David Anderson |
| ⭐ [From Eric Johnson, by way of Jack Boatwright](../threads/t/from-eric-johnson-by-way-of-jack-boatwright-6541.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/6541) | 2024-05-16 | David Anderson |
| ⭐ [Tilez [from Ryan's old tapes]](../threads/t/tilez-from-ryan-s-old-tapes-2627.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2627) | 2023-03-20 | Ryan Gray |
| ⭐ [Timex Archive uploaded](../threads/t/timex-archive-uploaded-1002737.md) | [14 💬](https://archive.org/details/ts2068messages) | 2011-04-07 | cheveron |
| ⭐ [That "Dragon Warrier-Looking" Game](../threads/t/that-dragon-warrier-looking-game-6243.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6243) | 2024-03-13 | Adam Trionfo |
| ⭐ [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| ⭐ [Typed in a 1K "Galaxian" game for fun tonight](../threads/t/typed-in-a-1k-galaxian-game-for-fun-tonight-7020.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7020) | 2024-09-16 | andy |
| ⭐ [Robotron for ZX81/TS1000](../threads/t/robotron-for-zx81-ts1000-9171.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9171) | 2026-04-03 | Don Crawford |
| ⭐ [Playing "Thief" by Ryan Gray](../threads/t/playing-thief-by-ryan-gray-2454.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2454) | 2022-12-18 | Adam Trionfo |
| ⭐ [zmakebas and BASIC Backslash?](../threads/t/zmakebas-and-basic-backslash-752.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/752) | 2022-02-14 | David Anderson |
| ⭐ [T/S 2068 "Bounty Bob Strikes Back!" Translation](../threads/t/t-s-2068-bounty-bob-strikes-back-translation-1003461.md) | [11 💬](https://archive.org/details/ts2068messages) | 2013-10-29 | Adam Trionfo |
| ⭐ [To Carl re: TS1510 games](../threads/t/to-carl-re-ts1510-games-6987.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6987) | 2024-09-26 | Ryan Gray |
| ⭐ [David's image converter and 'The Crown' remastered?](../threads/t/david-s-image-converter-and-the-crown-remastered-9275.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9275) | 2026-04-19 | David Anderson |
| ⭐ [Elite without Lens Lock Tech?](../threads/t/elite-without-lens-lock-tech-798.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/798) | 2022-02-22 | Adam Trionfo |
| ⭐ [Elite TS2068: A Spectrum to TS2068 Cartridge Conversion](../threads/t/elite-ts2068-a-spectrum-to-ts2068-cartridge-conversion-9633.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9633) | 2026-08-11 | Adam Trionfo |
| ⭐ [Do T/S 2068-Exclusive Type-In Games Exist? ;was: "Sorting TimexSinclair.com Prog](../threads/t/do-t-s-2068-exclusive-type-in-games-exist-was-sorting-timexs-7072.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7072) | 2024-09-27 | Adam Trionfo |
| ⭐ ["Cavern Quest:" Greg's Ported Astrocade Maze Game?](../threads/t/cavern-quest-greg-s-ported-astrocade-maze-game-952.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/952) | 2022-12-03 | Adam Trionfo |
| ⭐ [New: How to use ZX Spectrum mode on your TS-Pico](../threads/t/new-how-to-use-zx-spectrum-mode-on-your-ts-pico-5444.md) | [8 💬](https://ts2068.groups.io/g/main/message/5444) | 2024-01-05 | David Anderson |
| ⭐ [Creating Arcade Games on Your TS 2068 Book???](../threads/t/creating-arcade-games-on-your-ts-2068-book-1001558.md) | [8 💬](https://archive.org/details/ts2068messages) | 2008-01-09 | M. Emrah Oral |
| ⭐ [I give you Space War and Star Trek](../threads/t/i-give-you-space-war-and-star-trek-2239.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2239) | 2022-10-27 | David Anderson |
| ⭐ [Rescuing 'The Crown'](../threads/t/rescuing-the-crown-4932.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4932) | 2023-11-22 | Jon |
| ⭐ [Software you can download for the 2068](../threads/t/software-you-can-download-for-the-2068-1081.md) | [5 💬](https://ts2068.groups.io/g/main/message/1081) | 2022-03-31 | Adam Trionfo |
| ⭐ [Sinistar arcade game cartridge port for the TS2068](../threads/t/sinistar-arcade-game-cartridge-port-for-the-ts2068-9934.md) | [4 💬](https://ts2068.groups.io/g/main/message/9934) | 2026-10-13 | David Anderson |
| ⭐ [Lunar Jetman and Jet Set Willy on the TS2068](../threads/t/lunar-jetman-and-jet-set-willy-on-the-ts2068-6204.md) | [4 💬](https://ts2068.groups.io/g/main/message/6204) | 2024-02-27 | Adam Trionfo |
| ⭐ [Program Preservation: was; Re: Awesome TS 2068 Music!‏](../threads/t/program-preservation-was-re-awesome-ts-2068-music-1001432.md) [↳](../threads/t/program-preservation-was-re-awesome-ts-2068-music-1001432.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-01-07 | Luis Alberto D'Ardis |
| ⭐ ['The Crown' Remastered- cartridge release](../threads/t/the-crown-remastered-cartridge-release-9989.md) | [3 💬](https://ts2068.groups.io/g/main/message/9989) | 2026-10-15 | Jon |
| ⭐ [Bug fix for Timex/Sinclair 2068 States and Capitals cartridge](../threads/t/bug-fix-for-timex-sinclair-2068-states-and-capitals-cartridg-9135.md) | [3 💬](https://ts2068.groups.io/g/main/message/9135) | 2026-04-02 | qwertyfan2000 |
| ⭐ [My first computer experience: Hangman (green screen terminal recreation with TS ](../threads/t/my-first-computer-experience-hangman-green-screen-terminal-r-9040.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9040) | 2026-02-24 | Jon |
| ⭐ [Prototype RPG - "Ten Minute Adventure"](../threads/t/prototype-rpg-ten-minute-adventure-7212.md) | [2 💬](https://ts2068.groups.io/g/main/message/7212) | 2024-10-13 | Jeremiah Stoddard |
| ⭐ [New Timex-native AY demo - now with the TS2068 unique MULTICOLOR videomode](../threads/t/new-timex-native-ay-demo-now-with-the-ts2068-unique-multicol-1211.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1211) | 2022-04-14 | Stano Hrda |
| ⭐ [Thief game in color](../threads/t/thief-game-in-color-8068.md) | [2 💬](https://ts2068.groups.io/g/main/message/8068) | 2025-05-18 | Ryan Gray |
| ⭐ Speech2ay / TS2068 Audio Lab demo: AY Speech / sound effects tools for the TS206 | [1 💬](https://ts2068.groups.io/g/main/message/9819) | 2026-09-04 | Jon |
| ⭐ [One more TS1000 Hi Res Game](../threads/t/one-more-ts1000-hi-res-game-9378.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9378) | 2026-05-15 | Don Crawford |
| [Spectrum and Times Christmas Demos](../threads/t/spectrum-and-times-christmas-demos-5237.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/5237) | 2023-12-24 | Adam Trionfo |
| [Hello, new user here with some questions...](../threads/t/hello-new-user-here-with-some-questions-1003767.md) | [29 💬](https://archive.org/details/ts2068messages) | 2015-10-23 | Al Hartman |
| ["Diamond Mike" for T/S 2068 Archived](../threads/t/diamond-mike-for-t-s-2068-archived-3368.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/3368) | 2024-02-03 | Adam Trionfo |
| [RPGs on T/S 2068?](../threads/t/rpgs-on-t-s-2068-4733.md) | [25 💬](https://ts2068.groups.io/g/main/message/4733) | 2023-11-12 | Adam Trionfo |
| [New Text Adventure Game Book?](../threads/t/new-text-adventure-game-book-3966.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/3966) | 2023-07-12 | Adam Trionfo |
| [TS 2068 GAMES](../threads/t/ts-2068-games-5990.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5990) | 2024-02-19 | Greg Skuza |
| [Does Anyone Own "Creative Games for the Timex Sinclair 2068?"](../threads/t/does-anyone-own-creative-games-for-the-timex-sinclair-2068-1441.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/1441) | 2022-05-17 | Adam Trionfo |
| [A new book](../threads/t/a-new-book-9217.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/9217) | 2026-04-12 | David Anderson |
| ["Fun Golf" Cartridge for T/S 2068?](../threads/t/fun-golf-cartridge-for-t-s-2068-7697.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/7697) | 2025-02-10 | Adam Trionfo |
| [To Christian Mann RE: TS2040 INK](../threads/t/to-christian-mann-re-ts2040-ink-7642.md) [↳ #7659](https://ts2068.groups.io/g/main/message/7659) | [18 💬](https://ts2068.groups.io/g/main/message/7642) | 2025-02-02 | Adam Trionfo |
| [What Game Should I Try First With Spectrum Cartridge?](../threads/t/what-game-should-i-try-first-with-spectrum-cartridge-1001785.md) | [16 💬](https://archive.org/details/ts2068messages) | 2009-07-12 | Adam Trionfo |
| [Albuquerque Timex User Group Meeting (Monday, June 24, 2024)](../threads/t/albuquerque-timex-user-group-meeting-monday-june-24-2024-6694.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/6694) | 2024-07-07 | Adam Trionfo |
| ["The Plotter" Newsletter Available](../threads/t/the-plotter-newsletter-available-1000362.md) [↳](../threads/t/the-plotter-newsletter-available-1000362.md) | [13 💬](https://archive.org/details/ts2068messages) | 2004-06-20 | Jack Boatwright |
| [Audio sequencer](../threads/t/audio-sequencer-9302.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9302) | 2026-04-29 | *** |
| [Games to Learn By Inc. Catalog](../threads/t/games-to-learn-by-inc-catalog-7792.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7792) | 2025-03-03 | Jon |
| [ts2068 compilation of programs run without emulator](../threads/t/ts2068-compilation-of-programs-run-without-emulator-1003534.md) 📎 | [11 💬](https://archive.org/details/ts2068messages) | 2014-01-26 | Chris Raynak |
| [ZXzine #12](../threads/t/zxzine-12-8271.md) [↳ #8320](https://ts2068.groups.io/g/main/message/8320) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/8271) | 2025-07-18 | David Anderson |
| [A new game](../threads/t/a-new-game-4303.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/4303) | 2023-09-22 | David Anderson |
| [Timex/Sinclair Yule Log](../threads/t/timex-sinclair-yule-log-7371.md) | [10 💬](https://ts2068.groups.io/g/main/message/7371) | 2024-12-04 | David Anderson |
| [New game. Help needed](../threads/t/new-game-help-needed-1000837.md) | [9 💬](https://archive.org/details/ts2068messages) | 2005-12-11 | Φοίβος Ρ. Ντόκος |
| [Loading video games from vinyl records \| ZX Spectrum Thompson Twins Adventure G](../threads/t/loading-video-games-from-vinyl-records-zx-spectrum-thompson--6549.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6549) | 2024-05-20 | Adam Trionfo |
| [Looking for 2068 Escape (game)](../threads/t/looking-for-2068-escape-game-28.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/28) | 2021-05-11 | mr.ratwell |
| [Archiving "Mazeball" by Calliope Software](../threads/t/archiving-mazeball-by-calliope-software-3155.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3155) | 2023-04-19 | Adam Trionfo |
| [Hi-res in ZX81 Basic](../threads/t/hi-res-in-zx81-basic-2596.md) [↳ #2614](https://ts2068.groups.io/g/main/message/2614) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2596) | 2023-01-05 | Greg Bennett |
| [Composite to VGA adapter?](../threads/t/composite-to-vga-adapter-1003057.md) [↳](../threads/t/composite-to-vga-adapter-1003057.md) | [8 💬](https://archive.org/details/ts2068messages) | 2011-11-07 | David |
| [2K RAM Version of Donkey Kong for Timex 1000?](../threads/t/2k-ram-version-of-donkey-kong-for-timex-1000-6181.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/6181) | 2024-02-25 | Adam Trionfo |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday Jan 1](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-jan-5378.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5378) | 2024-01-01 | David Anderson |
| [New Timex-native AY demo - now with famouns FX soundtrack](../threads/t/new-timex-native-ay-demo-now-with-famouns-fx-soundtrack-1184.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1184) | 2022-06-08 | Adam Trionfo |
| [Link with 81 hires games](../threads/t/link-with-81-hires-games-6854.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6854) | 2024-08-09 | Adam Trionfo |
| [TS1510 Clone from Carl](../threads/t/ts1510-clone-from-carl-6724.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6724) | 2024-07-05 | andy |
| [Hi-Color Frogger?](../threads/t/hi-color-frogger-8789.md) | [7 💬](https://ts2068.groups.io/g/main/message/8789) | 2025-11-30 | Joao Encarnado |
| [Clobber Castle, and old type-in](../threads/t/clobber-castle-and-old-type-in-3110.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3110) | 2023-04-14 | Ryan Gray |
| [Game Title from zoom meeting](../threads/t/game-title-from-zoom-meeting-8233.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8233) | 2025-06-23 | Paul Anderson |
| [Lost Safari Introduction for Timex 1000](../threads/t/lost-safari-introduction-for-timex-1000-3647.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3647) | 2023-05-27 | Adam Trionfo |
| [TS2068 Video](../threads/t/ts2068-video-9946.md) | [5 💬](https://ts2068.groups.io/g/main/message/9946) | 2026-10-10 | David Green |
| [ARCTAN VS COS](../threads/t/arctan-vs-cos-9220.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9220) | 2026-04-12 | Jungle Jim |
| ["Dungeons of Ymir" Program Analysis](../threads/t/dungeons-of-ymir-program-analysis-9231.md) | [5 💬](https://ts2068.groups.io/g/main/message/9231) | 2026-04-11 | Adam Trionfo |
| [Played Pitfall II on Sinclair Spectrum Today](../threads/t/played-pitfall-ii-on-sinclair-spectrum-today-2648.md) | [5 💬](https://ts2068.groups.io/g/main/message/2648) | 2023-01-27 | Adam Trionfo |
| [Passing this along from the 8bitnews email](../threads/t/passing-this-along-from-the-8bitnews-email-2564.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2564) | 2022-12-30 | David Anderson |
| [T/S 1000 Turkey Holiday Program](../threads/t/t-s-1000-turkey-holiday-program-8724.md) | [5 💬](https://ts2068.groups.io/g/main/message/8724) | 2025-11-06 | Adam Trionfo |
| [zx030af6.com.....](../threads/t/zx030af6-com-1000298.md) [↳](../threads/t/zx030af6-com-1000298.md) | [5 💬](https://archive.org/details/ts2068messages) | 2003-11-23 | Stephen Wenzler |
| [Assembler Code](../threads/t/assembler-code-8602.md) | [5 💬](https://ts2068.groups.io/g/main/message/8602) | 2025-10-12 | Peter BetBasoo |
| [ZX-81 music video](../threads/t/zx-81-music-video-5410.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5410) | 2024-01-02 | Greg Bennett |
| [Kids making Spectrum games](../threads/t/kids-making-spectrum-games-5050.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5050) | 2023-12-03 | Ryan Gray |
| [2048 Game for Timex Computers?](../threads/t/2048-game-for-timex-computers-3784.md) | [5 💬](https://ts2068.groups.io/g/main/message/3784) | 2023-06-14 | Adam Trionfo |
| [TS 2068 AI conversions](../threads/t/ts-2068-ai-conversions-9904.md) | [4 💬](https://ts2068.groups.io/g/main/message/9904) | 2026-10-02 | Josef Jelinek |
| [50 Years of Text Games](../threads/t/50-years-of-text-games-1698.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1698) | 2022-06-30 | David Anderson |
| [Notorious RPG](../threads/t/notorious-rpg-4920.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4920) | 2023-11-20 | David Anderson |
| ["Ant Attack" Played at Timex](../threads/t/ant-attack-played-at-timex-1069.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1069) | 2022-03-31 | Adam Trionfo |
| [Another ZX81 game you may want to check out](../threads/t/another-zx81-game-you-may-want-to-check-out-1149.md) | [4 💬](https://ts2068.groups.io/g/main/message/1149) | 2022-03-30 | Adam Trionfo |
| [2068 7 Game Cartridge](../threads/t/2068-7-game-cartridge-3527.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3527) | 2023-05-16 | Willie Jones |
| [Gobbleman needs fixing](../threads/t/gobbleman-needs-fixing-3266.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3266) | 2023-04-22 | larry lorenson |
| [FORTRESS OF ZORLAC](../threads/t/fortress-of-zorlac-1000797.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-11-14 | museonet |
| [Sudoku](../threads/t/sudoku-1000763.md) | [3 💬](https://archive.org/details/ts2068messages) | 2005-09-11 | rafael_mnrq |
| [A Star Wars TI-59 Calculator Game](../threads/t/a-star-wars-ti-59-calculator-game-6798.md) | [3 💬](https://ts2068.groups.io/g/main/message/6798) | 2024-07-20 | Adam Trionfo |
| [Skirmish](../threads/t/skirmish-9036.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9036) | 2026-02-17 | David Anderson |
| [T/S 2068 Software for Newbie?](../threads/t/t-s-2068-software-for-newbie-2399.md) | [3 💬](https://ts2068.groups.io/g/main/message/2399) | 2022-12-27 | Adam Trionfo |
| [T/S 2068 / Spectrum Software List; was: "Re: hello I'm using the google translat](../threads/t/t-s-2068-spectrum-software-list-was-re-hello-i-m-using-the-g-1003181.md) | [3 💬](https://archive.org/details/ts2068messages) | 2012-02-09 | Adam Trionfo |
| [Bob Smith's ZX81 and ZX Spectrum Games](../threads/t/bob-smith-s-zx81-and-zx-spectrum-games-6377.md) | [3 💬](https://ts2068.groups.io/g/main/message/6377) | 2024-03-18 | Adam Trionfo |
| ["Pyramid" Q*Bert Clone for Sinclair BASIC](../threads/t/pyramid-q-bert-clone-for-sinclair-basic-2393.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2393) | 2022-12-04 | Adam Trionfo |
| [Vintage Computing Christmas Challenge 2025](../threads/t/vintage-computing-christmas-challenge-2025-8802.md) | [3 💬](https://ts2068.groups.io/g/main/message/8802) | 2025-12-10 | qwertyfan2000 |
| [07-9003 Chess](../threads/t/07-9003-chess-1003014.md) | [3 💬](https://archive.org/details/ts2068messages) | 2011-08-21 | George Orr |
| [Great Plain BASIC Games?](../threads/t/great-plain-basic-games-2187.md) | [3 💬](https://ts2068.groups.io/g/main/message/2187) | 2022-10-20 | Adam Trionfo |
| [Timex Computer Holiday Programs](../threads/t/timex-computer-holiday-programs-8624.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8624) | 2025-10-20 | Adam Trionfo |
| [The fireplace program](../threads/t/the-fireplace-program-5317.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/5317) | 2023-12-24 | David Anderson |
| [30 Games for the Timex/Sinclair Computer Book](../threads/t/30-games-for-the-timex-sinclair-computer-book-3628.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3628) | 2023-05-27 | Adam Trionfo |
| ["BOMB" the ZX81...](../threads/t/bomb-the-zx81-1000974.md) | [2 💬](https://archive.org/details/ts2068messages) | 2006-06-08 | zx81ab |
| [Metagraphics and Timeblasters](../threads/t/metagraphics-and-timeblasters-3142.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3142) | 2023-04-16 | David Anderson |
| [2068 home brew cartridges](../threads/t/2068-home-brew-cartridges-6679.md) | [2 💬](https://ts2068.groups.io/g/main/message/6679) | 2024-06-24 | Jay M |
| [My Games](../threads/t/my-games-6449.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6449) | 2024-04-06 | RichJ |
| [ZX81 Games](../threads/t/zx81-games-6221.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6221) | 2024-03-01 | David Anderson |
| [Derby (horse race)](../threads/t/derby-horse-race-1949.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1949) | 2022-09-05 | David Anderson |
| [Games with AY music for the TS2068](../threads/t/games-with-ay-music-for-the-ts2068-1002646.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-04-20 | zxbruno |
| ["VU-3D" for the Timex/Sinclair 2068](../threads/t/vu-3d-for-the-timex-sinclair-2068-1846.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1846) | 2022-08-08 | Adam Trionfo |
| ["Thief" in ABQ and any Other Local Sinclair Get Togethers?](../threads/t/thief-in-abq-and-any-other-local-sinclair-get-togethers-8029.md) | [2 💬](https://ts2068.groups.io/g/main/message/8029) | 2025-05-14 | Adam Trionfo |
| [Bob Smith, ZX81/Spectrum coder](../threads/t/bob-smith-zx81-spectrum-coder-1133.md) | [2 💬](https://ts2068.groups.io/g/main/message/1133) | 2022-03-29 | David Anderson |
| [Tantalizing Games for the T/S 2000 Series](../threads/t/tantalizing-games-for-the-t-s-2000-series-1001695.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-02-24 | Adam Trionfo |
| [Can You Recommend Good BASIC Games for the TS2068?](../threads/t/can-you-recommend-good-basic-games-for-the-ts2068-1001656.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-02-14 | Adam Trionfo |
| [PAL Software on my T/S 2068](../threads/t/pal-software-on-my-t-s-2068-676.md) | [2 💬](https://ts2068.groups.io/g/main/message/676) | 2022-01-22 | Adam Trionfo |
| [Creating Arcade Games on Your TS 2068 Book](../threads/t/creating-arcade-games-on-your-ts-2068-book-1001532.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| [Manic Miner 64K Cart](../threads/t/manic-miner-64k-cart-630.md) | [2 💬](https://ts2068.groups.io/g/main/message/630) | 2022-01-06 | Adam Trionfo |
| [Exploring T/S 2068 Games in Publication Order...?](../threads/t/exploring-t-s-2068-games-in-publication-order-490.md) | [2 💬](https://ts2068.groups.io/g/main/message/490) | 2021-11-30 | Adam Trionfo |
| [Vintage Computing Christmas Challenge 2024](../threads/t/vintage-computing-christmas-challenge-2024-7424.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7424) | 2024-12-09 | qwertyfan2000 |
| [BASIC Program: The Sound of Breaking Glass](../threads/t/basic-program-the-sound-of-breaking-glass-200.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/200) | 2021-07-02 | Adam Trionfo |
| My new website is finally online! | [1 💬](https://ts2068.groups.io/g/main/message/10015) | 2026-10-17 | Adam Trionfo |
| City Bomber | [1 💬](https://ts2068.groups.io/g/main/message/9752) | 2026-08-25 | David Anderson |
| [MLT format in ZXVGS](../threads/t/mlt-format-in-zxvgs-1000977.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-06-14 | Jarek Adamski |
| [Horace Games on the T/S 2068](../threads/t/horace-games-on-the-t-s-2068-1003938.md) | [1 💬](https://archive.org/details/ts2068messages) | 2017-04-14 | Adam Trionfo |
| [Hi-Colour Games](../threads/t/hi-colour-games-1000888.md) | [1 💬](https://archive.org/details/ts2068messages) | 2006-02-05 | Andrew Owen |
| Calliope Software/Dan Tandberg Copyrighted Material | [1 💬](https://ts2068.groups.io/g/main/message/3161) | 2023-04-18 | Adam Trionfo |
| [ZX81: THE DECEMBER 2005 PROGRAM(S)](../threads/t/zx81-the-december-2005-program-s-1000819.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-12-07 | zx81ab |
| [FORTRESS OF ZORLAC (COMING SOON!)](../threads/t/fortress-of-zorlac-coming-soon-1000805.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-11-15 | museonet |
| [ANOTHER NEW ZX81 PROGRAM!](../threads/t/another-new-zx81-program-1000792.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-10-31 | zx81ab |
| ["OODUNNIT" for ZX81 and TIMEX 1000](../threads/t/oodunnit-for-zx81-and-timex-1000-1000789.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-10-14 | zx81ab |
| ["IZXOLA",  THE NEW ZX81 GAME...](../threads/t/izxola-the-new-zx81-game-1000788.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-10-03 | zx81ab |
| [ABQ Timex Meetup - August 3, 2024](../threads/t/abq-timex-meetup-august-3-2024-6892.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6892) | 2024-08-04 | Adam Trionfo |
| [more games for sinclairs!](../threads/t/more-games-for-sinclairs-1000778.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-09-15 | mataron_a_kevin |
| [tested up games](../threads/t/tested-up-games-1003545.md) | [1 💬](https://archive.org/details/ts2068messages) | 2014-01-25 | nikighost |
| ["MARSLANDER" for ZX81 and TIMEX 1000](../threads/t/marslander-for-zx81-and-timex-1000-1000693.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-05-31 | zx81ab |
| [Bug in Lunar Lander](../threads/t/bug-in-lunar-lander-6648.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6648) | 2024-06-15 | David Anderson |
| Grimm’s airy Trails with TS 1500 | [1 💬](https://ts2068.groups.io/g/main/message/2766) | 2023-01-30 | David Anderson |
| [Looking for Conquest by Lloyd Dreger](../threads/t/looking-for-conquest-by-lloyd-dreger-9073.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9073) | 2026-03-12 | David Anderson |
| [All my games--please see explanation email from other day](../threads/t/all-my-games-please-see-explanation-email-from-other-day-6455.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6455) | 2024-04-06 | RichJ |
| Timex Sinclair Pinball Cassette 06-4000? | [1 💬](https://ts2068.groups.io/g/main/message/6386) | 2024-03-22 | Luis D'Ardis. |
| ["Tenebra" - New Rogue-Like Game for T/S 2068](../threads/t/tenebra-new-rogue-like-game-for-t-s-2068-6374.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6374) | 2024-03-18 | Adam Trionfo |
| [Crazy Bugs Cart EPROM](../threads/t/crazy-bugs-cart-eprom-2040.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2040) | 2022-09-29 | Adam Trionfo |
| [Frogger game for TS2068](../threads/t/frogger-game-for-ts2068-1000225.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-05-27 | Gustavo Celentano |
| [Roulette](../threads/t/roulette-1000173.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-02-17 | grey_six |
| Atari Game Ports to T/S 2068 and/or ZX Spectrum | [1 💬](https://ts2068.groups.io/g/main/message/1807) | 2022-07-22 | Adam Trionfo |
| Space Robbers for T/S 2068 | [1 💬](https://ts2068.groups.io/g/main/message/5161) | 2023-12-08 | Adam Trionfo |
| [looking for game](../threads/t/looking-for-game-1000012.md) | [1 💬](https://archive.org/details/ts2068messages) | 2002-01-03 | Luke Perry |
| [Invitation to CSSCGC 2008](../threads/t/invitation-to-csscgc-2008-1001661.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-02-07 | digitalprawn |
| [Munchers: The Ultimate Timex/Sincalir Games Book](../threads/t/munchers-the-ultimate-timex-sincalir-games-book-1001659.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-02-07 | Adam Trionfo |
| [Legal for use in states where gambling not banned on Sunday](../threads/t/legal-for-use-in-states-where-gambling-not-banned-on-sunday-763.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/763) | 2022-02-13 | David Anderson |
| [Rogue-like for the Spectrum](../threads/t/rogue-like-for-the-spectrum-3990.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3990) | 2023-07-08 | David Anderson |
| [Frogger for the T/S 1000; was: T/S Website Updates - 6-23-2023](../threads/t/frogger-for-the-t-s-1000-was-t-s-website-updates-6-23-2023-3904.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3904) | 2023-06-24 | Adam Trionfo |
| ["Freeway Frog" and ML Monitor (from Spectrum ML for Absolute  Beginner)](../threads/t/freeway-frog-and-ml-monitor-from-spectrum-ml-for-absolute-be-1001399.md) | [1 💬](https://archive.org/details/ts2068messages) | 2007-12-03 | Adam Trionfo |
| [Christmas wish lists](../threads/t/christmas-wish-lists-5136.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/5136) | 2023-12-11 | Adam Trionfo |
| [Spectrum demo/Kraftwerk cover](../threads/t/spectrum-demo-kraftwerk-cover-3030.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/3030) | 2023-03-25 | David Anderson |
| [Not really related to Timex or Sinclair, but this is a documentary about the cre](../threads/t/not-really-related-to-timex-or-sinclair-but-this-is-a-docume-3798.md) | [7 💬](https://ts2068.groups.io/g/main/message/3798) | 2023-06-16 | Adam Trionfo |
| [Living room gaming](../threads/t/living-room-gaming-5407.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/5407) | 2024-01-02 | Adam Trionfo |
| [Video for Game of the Year 2023](../threads/t/video-for-game-of-the-year-2023-6209.md) | [3 💬](https://ts2068.groups.io/g/main/message/6209) | 2024-02-27 | Adam Trionfo |
| [Pinball cart for 2068](../threads/t/pinball-cart-for-2068-4714.md) | [2 💬](https://ts2068.groups.io/g/main/message/4714) | 2023-11-04 | David Anderson |
| [Old West Shootout Introduction for Timex 1000](../threads/t/old-west-shootout-introduction-for-timex-1000-3649.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3649) | 2023-05-27 | Adam Trionfo |
| [The Black Pearl Introduction for Timex 1000](../threads/t/the-black-pearl-introduction-for-timex-1000-3646.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3646) | 2023-05-27 | Adam Trionfo |
| [Saturn Death Introduction for Timex 1000](../threads/t/saturn-death-introduction-for-timex-1000-3645.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3645) | 2023-05-27 | Adam Trionfo |
| YARD IMPROVEMENT PLANNER..... MIA OR.... NEVER RELEASED? | [1 💬](https://ts2068.groups.io/g/main/message/22) | 2020-12-30 | Luis Alberto D'Ardis |
| Text adventure and virtual escape rooms | [1 💬](https://ts2068.groups.io/g/main/message/2339) | 2022-11-18 | John Mobley |
| The Adventures of Indiana Jones in Wenceslas Square | [1 💬](https://ts2068.groups.io/g/main/message/1816) | 2022-07-26 | David Anderson |