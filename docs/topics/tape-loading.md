# Tape, cassette & loading

*Cassette tape storage, loading/saving programs, load errors, audio levels and tape decks.*

**94 threads · 866 messages · 2002-01-30 → 2026-08-20**

The group's tape-loading discussions split into two related practices: getting programs from physical cassettes to load on real hardware, and building a digitization pipeline to convert degraded tapes into the TAP/TZX formats used by emulators and modern SD-card interfaces.

For loading from real tapes, audio level calibration emerged as the central variable. Jon's advice in thread 715 became the community's condensed loading FAQ: start at three-quarters volume, adjust by watching border colours during data blocks (equal white and black stripes in the border indicate the right level), and use a mono cable to avoid amplitude loss caused by stereo output jacks. Thread 1173 confirmed the same principles apply when loading via a smartphone running PlayZX, and thread 1386 explained the electrical reason — a mono plug inserted into a stereo jack grounds one channel, which some amplifiers detect and use to attenuate output.

The WAV-to-TZX archiving pipeline was refined across threads 85, 1183, 945, 1082, and 1067. The standard workflow was: record raw WAV at high resolution, attempt decoding with tzxtools `tzxwav`, then fall back to opening the WAV in FUSE (which tolerates marginal signals better than command-line tools) and using its "Save As" to extract a clean TAP. For badly degraded recordings, Ryan Gray described opening each block individually in FUSE while running a parallel FUSE instance with a header-reader program to capture load addresses and lengths. Audacity was used for manual waveform repair when signal edges were too soft for automatic detection. When tzxtools `tzxplay` could not regenerate audio from a TZX file, the separate tool `tape2wav` was found to handle those cases. For ZX81/TS1000 tapes the mvindahl `zx81-dat-tape-reader` was identified, since ZX81 format uses frequency detection rather than amplitude thresholding.

Hardware choices proved decisive. The Timex TS2020 recorder and its look-alike relatives — Radio Shack Minisette-9, GE Silver Signature 3-5361 — were the preferred decks. Thread 1082 demonstrated directly that switching from a cheap Walmart recorder to the TS2020 resolved a tape that had defeated all frequency-shifting and amplitude tweaks in Audacity. Thread 666 (originally about Jack Boatwright's donated Eric Johnson material) drifted into tape-loading once members began testing recovered files on real hardware. Threads 847 and 208 arrived from the Pico/modern-interface angle but produced tape-loading findings: some .tap files built from old tapes contain custom loader code that the Pico's standard block reader cannot handle, requiring deeper recovery or conversion before the files are truly portable.

## Key threads

- [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) ([#2347 on groups.io](https://ts2068.groups.io/g/main/message/2347)) — Anchor thread for end-to-end WAV recording, TZX conversion, and community recovery of an original TS club library tape over 64 messages.
- [Help me fix a file in The Crown?](https://ts2068.groups.io/g/main/message/5477) ([#5477 on groups.io](https://ts2068.groups.io/g/main/message/5477)) — Ryan's description of the FUSE+Audacity per-block recovery pipeline; best account of how experts handle a stubborn tape with custom loaders.
- [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) ([#2668 on groups.io](https://ts2068.groups.io/g/main/message/2668)) — Canonical troubleshooting thread for loading via phone/PlayZX: stereo/mono cable issue, volume calibration, and signal feedback technique.
- [New proud TS2068 owner (and unable to load a program)](https://ts2068.groups.io/g/main/message/6329) ([#6329 on groups.io](https://ts2068.groups.io/g/main/message/6329)) — Jon's border-colour calibration advice; the clearest distillation of practical loading technique for newcomers.
- [A couple tapes for you to play around with](https://ts2068.groups.io/g/main/message/2636) ([#2636 on groups.io](https://ts2068.groups.io/g/main/message/2636)) — David's MAKETZX/WinTZX workflow for CATS library tapes, confirming the round-trip from raw WAV to load on real hardware.
- [Help with a wav file?](https://ts2068.groups.io/g/main/message/3352) ([#3352 on groups.io](https://ts2068.groups.io/g/main/message/3352)) — Demonstrates tape-deck quality as a decisive factor; resolution came only by switching to the TS2020 recorder after Audacity pitch-shifting failed.
- [Timex/Sinclair 2020 Cassette Recorder clones](../threads/t/timex-sinclair-2020-cassette-recorder-clones-6247.md) ([#6247 on groups.io](https://ts2068.groups.io/g/main/message/6247)) — Community inventory of recommended cassette decks — TS2020, Minisette-9, GE Silver Signature — and their modern equivalents.

## All threads (94)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-22 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Archiving "Metagraphics" by Calliope Software](../threads/t/archiving-metagraphics-by-calliope-software-3128.md) 📎 | [35 💬](https://ts2068.groups.io/g/main/message/3128) | 2023-08-18 | Adam Trionfo |
| ⭐ [Tape Programs on the TS Pico](../threads/t/tape-programs-on-the-ts-pico-8807.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/8807) | 2025-12-25 | Paul Anderson |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-09 | Adam Trionfo |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/2784) | 2024-07-18 | larry lorenson |
| ⭐ [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) [↳ #979](https://ts2068.groups.io/g/main/message/979) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-14 | Adam Trionfo |
| ⭐ [tsPico sd card saves](../threads/t/tspico-sd-card-saves-6401.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/6401) | 2024-04-11 | Ricardo Calcagno |
| ⭐ [Emulators](../threads/t/emulators-3299.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/3299) | 2026-08-20 | John Stroebel via groups |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [A couple tapes for you to play around with](../threads/t/a-couple-tapes-for-you-to-play-around-with-2628.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2628) | 2023-01-09 | David Anderson |
| ⭐ [From Eric Johnson, by way of Jack Boatwright](../threads/t/from-eric-johnson-by-way-of-jack-boatwright-6541.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/6541) | 2024-05-16 | David Anderson |
| ⭐ [Tilez [from Ryan's old tapes]](../threads/t/tilez-from-ryan-s-old-tapes-2627.md) [↳ #3004](https://ts2068.groups.io/g/main/message/3004) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2627) | 2023-03-20 | Ryan Gray |
| ⭐ [Help with a wav file?](../threads/t/help-with-a-wav-file-3340.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/3340) | 2023-04-30 | Michael A. Druckenmiller |
| ⭐ [Pico up and running, sort of](../threads/t/pico-up-and-running-sort-of-5039.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/5039) | 2023-12-04 | David Ellis |
| ⭐ [Playing "Thief" by Ryan Gray](../threads/t/playing-thief-by-ryan-gray-2454.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2454) | 2022-12-18 | Adam Trionfo |
| ⭐ [ZX-Wespi-Nano project](../threads/t/zx-wespi-nano-project-8677.md) | [9 💬](https://ts2068.groups.io/g/main/message/8677) | 2025-11-18 | larry lorenson |
| ⭐ [How to break out of VU-File to redirect to SDcard?](../threads/t/how-to-break-out-of-vu-file-to-redirect-to-sdcard-5095.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5095) | 2023-12-06 | Ryan Gray |
| ⭐ [Example of using Audacity](../threads/t/example-of-using-audacity-2548.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2548) | 2023-01-19 | Richard Burt |
| ⭐ [tape2tap utility and Warajevo tape to tap utility -- help needed](../threads/t/tape2tap-utility-and-warajevo-tape-to-tap-utility-help-neede-1003187.md) | [5 💬](https://archive.org/details/ts2068messages) | 2012-03-13 | hatulzabad |
| ⭐ [Sinclair BASIC question](../threads/t/sinclair-basic-question-5805.md) | [5 💬](https://ts2068.groups.io/g/main/message/5805) | 2024-01-29 | Ricardo Calcagno |
| ⭐ [Rescuing 'The Crown'](../threads/t/rescuing-the-crown-4932.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4932) | 2023-11-22 | Jon |
| ⭐ [WAV to TAP](../threads/t/wav-to-tap-1031.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1031) | 2022-03-21 | David Anderson |
| ⭐ [ZX81 tape conversion walkthrough](../threads/t/zx81-tape-conversion-walkthrough-7294.md) | [4 💬](https://ts2068.groups.io/g/main/message/7294) | 2024-11-13 | Tim H |
| ⭐ [tzxduino](../threads/t/tzxduino-3126.md) | [4 💬](https://ts2068.groups.io/g/main/message/3126) | 2023-04-15 | larry lorenson |
| ⭐ [Problems loading .tap on TSPico](../threads/t/problems-loading-tap-on-tspico-9011.md) | [4 💬](https://ts2068.groups.io/g/main/message/9011) | 2026-01-31 | ricardo |
| ⭐ [Lunar Jetman and Jet Set Willy on the TS2068](../threads/t/lunar-jetman-and-jet-set-willy-on-the-ts2068-6204.md) | [4 💬](https://ts2068.groups.io/g/main/message/6204) | 2024-02-27 | Adam Trionfo |
| ⭐ [Sponzy](../threads/t/sponzy-9207.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9207) | 2026-04-08 | larry lorenson |
| ⭐ [Loading a tap on to the TS2068](../threads/t/loading-a-tap-on-to-the-ts2068-8418.md) | [2 💬](https://ts2068.groups.io/g/main/message/8418) | 2025-08-27 | Daniel Santos |
| ⭐ ZX81/TS1000 tape archive | [1 💬](https://ts2068.groups.io/g/main/message/3269) | 2023-04-22 | David Anderson |
| ⭐ List of CATS tapes | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-01-31 | David Anderson |
| ⭐ zx-wespi | [1 💬](https://ts2068.groups.io/g/main/message/2774) | 2023-01-31 | larry lorenson |
| ⭐ [Saving ML Programs to Tape](../threads/t/saving-ml-programs-to-tape-1256.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1256) | 2022-04-16 | Adam Trionfo |
| [Hello, new user here with some questions...](../threads/t/hello-new-user-here-with-some-questions-1003767.md) | [29 💬](https://archive.org/details/ts2068messages) | 2015-10-23 | Al Hartman |
| [MCF Midwest 2025](../threads/t/mcf-midwest-2025-8477.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/8477) | 2025-09-21 | Adam Trionfo |
| [Found a Timex Sinclair 2068](../threads/t/found-a-timex-sinclair-2068-7073.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/7073) | 2024-10-02 | Thomas Hynes |
| [Timex/Sinclair 2020 Cassette Recorder clones](../threads/t/timex-sinclair-2020-cassette-recorder-clones-6247.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6247) | 2024-03-07 | Adam Trionfo |
| [Starting from Zero...](../threads/t/starting-from-zero-1217.md) | [16 💬](https://ts2068.groups.io/g/main/message/1217) | 2022-04-22 | Adam Trionfo |
| [New proud TS2068 owner (and unable to load a program)](../threads/t/new-proud-ts2068-owner-and-unable-to-load-a-program-6328.md) | [15 💬](https://ts2068.groups.io/g/main/message/6328) | 2024-03-14 | Xundart |
| [Timex 1500 LOAD"" issue](../threads/t/timex-1500-load-issue-4167.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/4167) | 2023-08-18 | chapas |
| [Those who have the cassette that came with the TS2050](../threads/t/those-who-have-the-cassette-that-came-with-the-ts2050-1002172.md) | [14 💬](https://archive.org/details/ts2068messages) | 2009-04-09 | zxbruno |
| ["Reel to Reel" cassette player in big iron style.](../threads/t/reel-to-reel-cassette-player-in-big-iron-style-9397.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/9397) | 2026-06-01 | Michael Hart |
| ["The Plotter" Newsletter Available](../threads/t/the-plotter-newsletter-available-1000362.md) [↳](../threads/t/the-plotter-newsletter-available-1000362.md) | [13 💬](https://archive.org/details/ts2068messages) | 2004-06-20 | Jack Boatwright |
| [Timex Sinclair 2040 Prinert](../threads/t/timex-sinclair-2040-prinert-3236.md) | [12 💬](https://ts2068.groups.io/g/main/message/3236) | 2023-04-22 | John Mobley |
| [Time Machine 2068](../threads/t/time-machine-2068-3735.md) [↳ #3748](https://ts2068.groups.io/g/main/message/3748) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3735) | 2023-06-07 | David Anderson |
| ["Baud Day" Celebration on 3/12/24](../threads/t/baud-day-celebration-on-3-12-24-6223.md) [↳ #6299](https://ts2068.groups.io/g/main/message/6299) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6223) | 2024-04-01 | Adam Trionfo |
| [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6092) | 2024-02-21 | Ryan Gray |
| [A Difficult Way to Load a BASIC Program](../threads/t/a-difficult-way-to-load-a-basic-program-9106.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9106) | 2026-03-26 | Adam Trionfo |
| [Loading video games from vinyl records \| ZX Spectrum Thompson Twins Adventure G](../threads/t/loading-video-games-from-vinyl-records-zx-spectrum-thompson--6549.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6549) | 2024-05-20 | Adam Trionfo |
| [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8334) | 2025-07-23 | Juan Noc |
| [New Timex-native AY demo - now with famouns FX soundtrack](../threads/t/new-timex-native-ay-demo-now-with-famouns-fx-soundtrack-1184.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1184) | 2022-06-08 | Adam Trionfo |
| [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-05 | Scott Baker |
| [Twister Boards - good news](../threads/t/twister-boards-good-news-1003021.md) [↳](../threads/t/twister-boards-good-news-1003021.md) | [7 💬](https://archive.org/details/ts2068messages) | 2011-08-26 | zxspectrum128 |
| [Timex 1000 BASIC Type-In Help](../threads/t/timex-1000-basic-type-in-help-3053.md) | [6 💬](https://ts2068.groups.io/g/main/message/3053) | 2023-04-04 | Adam Trionfo |
| [ts2068 Pico saving basic programs from cassette to micro SD card](../threads/t/ts2068-pico-saving-basic-programs-from-cassette-to-micro-sd--6390.md) | [6 💬](https://ts2068.groups.io/g/main/message/6390) | 2024-03-26 | Ricardo Calcagno |
| [A&J Microdrive](../threads/t/a-j-microdrive-821.md) | [6 💬](https://ts2068.groups.io/g/main/message/821) | 2022-02-22 | Jimmy Ipock |
| [Loading programs into Fuse and Eightyone](../threads/t/loading-programs-into-fuse-and-eightyone-3337.md) | [5 💬](https://ts2068.groups.io/g/main/message/3337) | 2023-04-30 | larry lorenson |
| [TS 2068 Disassembly book archive.org link and saving programs without physical t](../threads/t/ts-2068-disassembly-book-archive-org-link-and-saving-program-2798.md) | [5 💬](https://ts2068.groups.io/g/main/message/2798) | 2023-02-07 | qwertyfan2000 |
| [ts1000/zx81 mic output](../threads/t/ts1000-zx81-mic-output-8981.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8981) | 2026-01-18 | larry lorenson |
| [TAP to MP3 or WAV](../threads/t/tap-to-mp3-or-wav-4120.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4120) | 2023-08-14 | Michael A. Druckenmiller |
| [How to load .tzx files to Timex 2068](../threads/t/how-to-load-tzx-files-to-timex-2068-561.md) | [5 💬](https://ts2068.groups.io/g/main/message/561) | 2021-12-15 | Willie Jones |
| [Recovering tape programs](../threads/t/recovering-tape-programs-7002.md) | [4 💬](https://ts2068.groups.io/g/main/message/7002) | 2024-09-12 | larry lorenson |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [.WAV files](../threads/t/wav-files-6472.md) | [4 💬](https://ts2068.groups.io/g/main/message/6472) | 2024-04-11 | RichJ |
| [My progress using the Pico](../threads/t/my-progress-using-the-pico-6425.md) | [4 💬](https://ts2068.groups.io/g/main/message/6425) | 2024-04-03 | RichJ |
| [CASBOARD software...](../threads/t/casboard-software-1000006.md) | [4 💬](https://archive.org/details/ts2068messages) | 2002-01-30 | hatulzabad |
| [Timex 2020 Cassette deck](../threads/t/timex-2020-cassette-deck-401.md) | [4 💬](https://ts2068.groups.io/g/main/message/401) | 2021-10-04 | Jonathan Toy |
| [Audio digitizing programs?](../threads/t/audio-digitizing-programs-8.md) | [3 💬](https://ts2068.groups.io/g/main/message/8) | 2020-08-08 | David Ellis |
| [Gobbleman needs fixing](../threads/t/gobbleman-needs-fixing-3266.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3266) | 2023-04-22 | larry lorenson |
| [Timex Sinclair 2020 replacement belts](../threads/t/timex-sinclair-2020-replacement-belts-6813.md) | [3 💬](https://ts2068.groups.io/g/main/message/6813) | 2024-07-21 | Patrick Leclerc |
| [Unknown tape format?](../threads/t/unknown-tape-format-8741.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8741) | 2025-11-12 | Jackson |
| [Using CDs for the TS computers.](../threads/t/using-cds-for-the-ts-computers-7908.md) | [3 💬](https://ts2068.groups.io/g/main/message/7908) | 2025-04-01 | Christian Mann |
| [More about States & Caps](../threads/t/more-about-states-caps-9191.md) | [2 💬](https://ts2068.groups.io/g/main/message/9191) | 2026-04-03 | Gus Lahoski |
| [Pico loading error](../threads/t/pico-loading-error-8339.md) | [2 💬](https://ts2068.groups.io/g/main/message/8339) | 2025-07-21 | RichJ |
| [Received 10 New Cassette Tapes and pulled-out Tape Recorder](../threads/t/received-10-new-cassette-tapes-and-pulled-out-tape-recorder-1040.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1040) | 2022-03-18 | Adam Trionfo |
| [Cassette Mic port for programming sound on TS1000](../threads/t/cassette-mic-port-for-programming-sound-on-ts1000-7932.md) | [2 💬](https://ts2068.groups.io/g/main/message/7932) | 2025-04-06 | Michael Hart |
| [Thermal paper - is this any good?](../threads/t/thermal-paper-is-this-any-good-4273.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4273) | 2023-09-13 | Senen Rački |
| [.SNA Files with Spin Spectrum emulator](../threads/t/sna-files-with-spin-spectrum-emulator-3844.md) | [2 💬](https://ts2068.groups.io/g/main/message/3844) | 2023-06-20 | Adam Trionfo |
| [I found this old TS2068 tape...](../threads/t/i-found-this-old-ts2068-tape-1001335.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-08-07 | zxbruno |
| [STARS - My First BASIC Graphics Test Program](../threads/t/stars-my-first-basic-graphics-test-program-177.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/177) | 2021-07-01 | Adam Trionfo |
| eightyone loading issue | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| convert p /tzx file to wav zx81 | [1 💬](https://ts2068.groups.io/g/main/message/3272) | 2023-04-23 | larry lorenson |
| [First tape converted](../threads/t/first-tape-converted-6856.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6856) | 2024-07-27 | Joe VandeZande |
| [Updating Lunter's Tape to PC Interface](../threads/t/updating-lunter-s-tape-to-pc-interface-1003599.md) | [1 💬](https://archive.org/details/ts2068messages) | 2014-12-12 | hatulzabad |
| [Tape advice...](../threads/t/tape-advice-1000694.md) | [1 💬](https://archive.org/details/ts2068messages) | 2005-06-18 | Louis Florit |
| Tape Archiving Ideas? | [1 💬](https://ts2068.groups.io/g/main/message/2659) | 2023-01-16 | Adam Trionfo |
| musing on tape problems | [1 💬](https://ts2068.groups.io/g/main/message/6392) | 2024-03-24 | Paul Holmgren |
| [Tape header read utility](../threads/t/tape-header-read-utility-6368.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6368) | 2024-03-17 | Ryan Gray |
| New User intro and question. | [1 💬](https://ts2068.groups.io/g/main/message/5612) | 2024-01-12 | RichJ |
| [Blank Cassette Tapes used by Jacob Bullock](../threads/t/blank-cassette-tapes-used-by-jacob-bullock-1014.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1014) | 2022-03-13 | Adam Trionfo |
| [Just for laughs.](../threads/t/just-for-laughs-7692.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7692) | 2025-02-07 | Christian Mann |
| [Narrating cassette tape contents](../threads/t/narrating-cassette-tape-contents-3484.md) | [2 💬](https://ts2068.groups.io/g/main/message/3484) | 2023-05-10 | qwertyfan2000 |
| [Giant Cassette Tape Recorder](../threads/t/giant-cassette-tape-recorder-1124.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1124) | 2022-03-29 | Adam Trionfo |