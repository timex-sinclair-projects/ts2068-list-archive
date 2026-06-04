# Tape, cassette & loading

*Cassette tape storage, loading/saving programs, load errors, audio levels and tape decks.*

**72 threads · 614 messages · 2020-08-08 → 2026-06-01**

Tape and cassette loading is one of the most common pain points for newcomers, and the group has settled on a clear set of fixes. The TS2068 is notoriously **sensitive to audio level**: line-level signals from a phone or PC sound card are usually too weak, so the consensus advice (best stated by Jon) is to use **mono cables**, push volume to roughly 3/4 and up to maximum, adjust in ~5% steps, and use the **border-color stripes as feedback** — aim for equal-width black and white bands during data blocks. Many members found that cheap new cassette recorders simply can't drive the 2068, and instead use vintage decks (Radio Shack Minisette-9, GE 'Silver Signature' clones of the TS2020) or a digital recorder/old iPhone for save and load. The recurring practical takeaway: if tape keeps fighting you, get a **TS-Pico** (ts-pico.com) or a divMMC/BackBit-style solution — several people say that's what finally got them using the machine regularly.

For preservation, the group has worked out a reliable **digitize-to-file pipeline**: record both tape sides to WAV, then convert to TZX/TAP using tools like MAKETZX, WinTZX, tzxwav, and tapeconv (from fuse-utils); FUSE has been the most dependable for producing loadable TZX, which can then be turned into TAP. David Anderson has archived large numbers of TS2068 programs (CATS library tapes, Zebra/Quicksilver titles, Tech-Draw, Sprites 2068) and stores them on archive.org in TOSEC-named ZIPs that bundle the WAV, a media scan, and TZX/TAP where conversion succeeds. Adam Trionfo, who loads files on real iron, is the group's tester and pushed for the TOSEC naming convention. For ZX81/TS1000 tapes there's `mvindahl/zx81-dat-tape-reader` (frequency-based rather than amplitude-based) and tape2p, though members report the last-mile of writing a clean TZX/.p sometimes still errors out.

The other big recurring problem is **'R Tape loading error' and multi-program tape images**. Answers that surfaced repeatedly: a leading machine-code REM line will stop a LIST, so use `LIST 2` (or higher) to see the rest; many tapes hold several named programs, so you must LOAD the right name (and a non-autorun loader may be missing variables — load the autorun copy instead, as Ryan Gray explained for Banner Designer). When loading TAP/TZX through audio (e.g. PlayZX on a phone), use one inverted channel, square wave, and high volume; converting the file to WAV first and verifying it loads on real hardware is the standard sanity check. On the TS-Pico, an 'R Tape loading error' after `LOAD ""` often traces to how the program was saved or to the mount/filename step (autorun vs. non-autorun), and the TS-Pico team will debug specific TAPs if you post them.

**Still open / fiddly:** ZEsarUX's tape save/load is poorly documented (the group circulated the author's instructions: Storage > Tape > Tape Output); some dodgy or low-amplitude WAVs (e.g. ~1200 Hz openers) refuse to load in any emulator; and fixing broken headers in problem files (David's 'The Crown') can require breaking into BASIC on a real 2068 via an Oliger/NMI and re-saving. Blank cassettes are still sold at Walmart/Target. There's also a recurring wish for nicer hardware — Carl Miles catalogued TS2020 clones, and Michael Hart floated a retro reel-to-reel-style loader.

## Key threads

- [New proud TS2068 owner (and unable to load a program)](../threads/t/new-proud-ts2068-owner-and-unable-to-load-a-program-6328.md) ([#6328 on groups.io](https://ts2068.groups.io/g/main/message/6328)) — The definitive newcomer Q&A on tape audio levels: mono cables, max volume, ~5% adjustments, and using border-color stripes as load feedback.
- [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) ([#2668 on groups.io](https://ts2068.groups.io/g/main/message/2668)) — Troubleshooting flaky TAP/TZX audio loads (PlayZX settings, inverted channel, convert-to-WAV-and-verify) and RAMTOP errors.
- [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) ([#6092 on groups.io](https://ts2068.groups.io/g/main/message/6092)) — Explains multi-program tape images: use LIST 2 past machine-code REMs, pick the right program name, and prefer the autorun copy for variables.
- [New software archive location](../threads/t/new-software-archive-location-3590.md) ([#3590 on groups.io](https://ts2068.groups.io/g/main/message/3590)) — Documents the archiving pipeline (FUSE -> TZX -> tapeconv -> TAP) and the TOSEC-named archive.org bundles of WAV + scan + TZX/TAP.
- [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) ([#8334 on groups.io](https://ts2068.groups.io/g/main/message/8334)) — Canonical 'R Tape loading error' case on the TS-Pico, with the team's debugging approach for self-saved TAPs.
- [Timex/Sinclair 2020 Cassette Recorder clones](../threads/t/timex-sinclair-2020-cassette-recorder-clones-6247.md) ([#6247 on groups.io](https://ts2068.groups.io/g/main/message/6247)) — Practical guidance on which vintage cassette decks actually drive the 2068 (Minisette-9, GE clones) when new recorders won't.
- [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) ([#2347 on groups.io](https://ts2068.groups.io/g/main/message/2347)) — The long-running flagship preservation thread: digitizing user-group library tapes to WAV and salvaging old programs.
- [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) ([#2784 on groups.io](https://ts2068.groups.io/g/main/message/2784)) — Covers ZX81/TS1000-specific recovery via frequency-based tools (zx81-dat-tape-reader) and the recurring TZX-write snag.

## All threads (72)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-22 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Tape Programs on the TS Pico](../threads/t/tape-programs-on-the-ts-pico-8807.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/8807) | 2025-12-25 | Paul Anderson |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-09 | Adam Trionfo |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/2784) | 2024-07-18 | larry lorenson |
| ⭐ [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-14 | Adam Trionfo |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [A couple tapes for you to play around with](../threads/t/a-couple-tapes-for-you-to-play-around-with-2628.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2628) | 2023-01-09 | David Anderson |
| ⭐ [New proud TS2068 owner (and unable to load a program)](../threads/t/new-proud-ts2068-owner-and-unable-to-load-a-program-6328.md) | [15 💬](https://ts2068.groups.io/g/main/message/6328) | 2024-03-14 | Xundart |
| ⭐ [Timex 1500 LOAD"" issue](../threads/t/timex-1500-load-issue-4167.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/4167) | 2023-08-18 | chapas |
| ⭐ [Emulators](../threads/t/emulators-3299.md) | [12 💬](https://ts2068.groups.io/g/main/message/3299) | 2025-06-24 | Timothy Swenson |
| ⭐ [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6092) | 2024-02-21 | Ryan Gray |
| ⭐ [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8334) | 2025-07-23 | Juan Noc |
| ⭐ [BackBit T/S 2068 Adapter; was: BackBit](../threads/t/backbit-t-s-2068-adapter-was-backbit-2058.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/2058) | 2022-10-20 | Adam Trionfo |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [Timex 1000 BASIC Type-In Help](../threads/t/timex-1000-basic-type-in-help-3053.md) | [6 💬](https://ts2068.groups.io/g/main/message/3053) | 2023-04-04 | Adam Trionfo |
| ⭐ [ts2068 Pico saving basic programs from cassette to micro SD card](../threads/t/ts2068-pico-saving-basic-programs-from-cassette-to-micro-sd--6390.md) | [6 💬](https://ts2068.groups.io/g/main/message/6390) | 2024-03-26 | Ricardo Calcagno |
| ⭐ [Rescuing 'The Crown'](../threads/t/rescuing-the-crown-4932.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4932) | 2023-11-22 | Jon |
| ⭐ [Sinclair BASIC question](../threads/t/sinclair-basic-question-5805.md) | [5 💬](https://ts2068.groups.io/g/main/message/5805) | 2024-01-29 | Ricardo Calcagno |
| ⭐ [WAV to TAP](../threads/t/wav-to-tap-1031.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1031) | 2022-03-21 | David Anderson |
| ⭐ [Example of using Audacity](../threads/t/example-of-using-audacity-2548.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2548) | 2023-01-19 | Richard Burt |
| ⭐ [tzxduino](../threads/t/tzxduino-3126.md) | [4 💬](https://ts2068.groups.io/g/main/message/3126) | 2023-04-15 | larry lorenson |
| ⭐ [Lunar Jetman and Jet Set Willy on the TS2068](../threads/t/lunar-jetman-and-jet-set-willy-on-the-ts2068-6204.md) | [4 💬](https://ts2068.groups.io/g/main/message/6204) | 2024-02-27 | Adam Trionfo |
| ⭐ [ZX81 tape conversion walkthrough](../threads/t/zx81-tape-conversion-walkthrough-7294.md) | [4 💬](https://ts2068.groups.io/g/main/message/7294) | 2024-11-13 | Tim H |
| ⭐ [Problems loading .tap on TSPico](../threads/t/problems-loading-tap-on-tspico-9011.md) | [4 💬](https://ts2068.groups.io/g/main/message/9011) | 2026-01-31 | ricardo@8bitdesk.com |
| ⭐ [Sponzy](../threads/t/sponzy-9207.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9207) | 2026-04-08 | larry lorenson |
| ⭐ [Loading a tap on to the TS2068](../threads/t/loading-a-tap-on-to-the-ts2068-8418.md) | [2 💬](https://ts2068.groups.io/g/main/message/8418) | 2025-08-27 | Daniel Santos |
| ⭐ ZX81/TS1000 tape archive | [1 💬](https://ts2068.groups.io/g/main/message/3269) | 2023-04-22 | David Anderson |
| ⭐ [Saving ML Programs to Tape](../threads/t/saving-ml-programs-to-tape-1256.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1256) | 2022-04-16 | Adam Trionfo |
| ⭐ List of CATS tapes | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-01-31 | David Anderson |
| ⭐ zx-wespi | [1 💬](https://ts2068.groups.io/g/main/message/2774) | 2023-01-31 | larry lorenson |
| [Q*Bert on tape?](../threads/t/q-bert-on-tape-2011.md) 📎 | [41 💬](https://ts2068.groups.io/g/main/message/2011) | 2022-10-26 | Adam Trionfo |
| [Found a Timex Sinclair 2068](../threads/t/found-a-timex-sinclair-2068-7073.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/7073) | 2024-10-02 | Thomas Hynes |
| [Timex/Sinclair 2020 Cassette Recorder clones](../threads/t/timex-sinclair-2020-cassette-recorder-clones-6247.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/6247) | 2024-03-07 | Adam Trionfo |
| ["Reel to Reel" cassette player in big iron style.](../threads/t/reel-to-reel-cassette-player-in-big-iron-style-9397.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/9397) | 2026-06-01 | Michael Hart |
| [Help with a wav file?](../threads/t/help-with-a-wav-file-3340.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/3340) | 2023-04-30 | Michael A. Druckenmiller |
| [A Difficult Way to Load a BASIC Program](../threads/t/a-difficult-way-to-load-a-basic-program-9106.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9106) | 2026-03-26 | Adam Trionfo |
| [tzxduino tape player emulator](../threads/t/tzxduino-tape-player-emulator-9105.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/9105) | 2026-04-05 | Scott Baker |
| [How to load .tzx files to Timex 2068](../threads/t/how-to-load-tzx-files-to-timex-2068-561.md) | [5 💬](https://ts2068.groups.io/g/main/message/561) | 2021-12-15 | Willie Jones |
| [TS 2068 Disassembly book archive.org link and saving programs without physical t](../threads/t/ts-2068-disassembly-book-archive-org-link-and-saving-program-2798.md) | [5 💬](https://ts2068.groups.io/g/main/message/2798) | 2023-02-07 | qwertyfan2000 |
| [TAP to MP3 or WAV](../threads/t/tap-to-mp3-or-wav-4120.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4120) | 2023-08-14 | Michael A. Druckenmiller |
| [Loading programs into Fuse and Eightyone](../threads/t/loading-programs-into-fuse-and-eightyone-3337.md) | [5 💬](https://ts2068.groups.io/g/main/message/3337) | 2023-04-30 | larry lorenson |
| [ts1000/zx81 mic output](../threads/t/ts1000-zx81-mic-output-8981.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/8981) | 2026-01-18 | larry lorenson |
| [Recovering tape programs](../threads/t/recovering-tape-programs-7002.md) | [4 💬](https://ts2068.groups.io/g/main/message/7002) | 2024-09-12 | larry lorenson |
| [Timex 2020 Cassette deck](../threads/t/timex-2020-cassette-deck-401.md) | [4 💬](https://ts2068.groups.io/g/main/message/401) | 2021-10-04 | Jonathan Toy |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [.WAV files](../threads/t/wav-files-6472.md) | [4 💬](https://ts2068.groups.io/g/main/message/6472) | 2024-04-11 | RichJ |
| [My progress using the Pico](../threads/t/my-progress-using-the-pico-6425.md) | [4 💬](https://ts2068.groups.io/g/main/message/6425) | 2024-04-03 | RichJ |
| [Gobbleman needs fixing](../threads/t/gobbleman-needs-fixing-3266.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3266) | 2023-04-22 | larry lorenson |
| [Unknown tape format?](../threads/t/unknown-tape-format-8741.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8741) | 2025-11-12 | Jackson |
| [Timex Sinclair 2020 replacement belts](../threads/t/timex-sinclair-2020-replacement-belts-6813.md) | [3 💬](https://ts2068.groups.io/g/main/message/6813) | 2024-07-21 | Patrick Leclerc |
| [Using CDs for the TS computers.](../threads/t/using-cds-for-the-ts-computers-7908.md) | [3 💬](https://ts2068.groups.io/g/main/message/7908) | 2025-04-01 | Christian Mann |
| [Audio digitizing programs?](../threads/t/audio-digitizing-programs-8.md) | [3 💬](https://ts2068.groups.io/g/main/message/8) | 2020-08-08 | David Ellis |
| [.SNA Files with Spin Spectrum emulator](../threads/t/sna-files-with-spin-spectrum-emulator-3844.md) | [2 💬](https://ts2068.groups.io/g/main/message/3844) | 2023-06-20 | Adam Trionfo |
| [More about States & Caps](../threads/t/more-about-states-caps-9191.md) | [2 💬](https://ts2068.groups.io/g/main/message/9191) | 2026-04-03 | Gus Lahoski |
| [Received 10 New Cassette Tapes and pulled-out Tape Recorder](../threads/t/received-10-new-cassette-tapes-and-pulled-out-tape-recorder-1040.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1040) | 2022-03-18 | Adam Trionfo |
| [Cassette Mic port for programming sound on TS1000](../threads/t/cassette-mic-port-for-programming-sound-on-ts1000-7932.md) | [2 💬](https://ts2068.groups.io/g/main/message/7932) | 2025-04-06 | Michael Hart |
| [Thermal paper - is this any good?](../threads/t/thermal-paper-is-this-any-good-4273.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/4273) | 2023-09-13 | Senen Rački |
| [Pico loading error](../threads/t/pico-loading-error-8339.md) | [2 💬](https://ts2068.groups.io/g/main/message/8339) | 2025-07-21 | RichJ |
| convert p /tzx file to wav zx81 | [1 💬](https://ts2068.groups.io/g/main/message/3272) | 2023-04-23 | larry lorenson |
| [Tape header read utility](../threads/t/tape-header-read-utility-6368.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6368) | 2024-03-17 | Ryan Gray |
| [First tape converted](../threads/t/first-tape-converted-6856.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6856) | 2024-07-27 | Joe VandeZande |
| [Blank Cassette Tapes used by Jacob Bullock](../threads/t/blank-cassette-tapes-used-by-jacob-bullock-1014.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1014) | 2022-03-13 | Adam Trionfo |
| [STARS - My First BASIC Graphics Test Program](../threads/t/stars-my-first-basic-graphics-test-program-177.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/177) | 2021-07-01 | Adam Trionfo |
| New User intro and question. | [1 💬](https://ts2068.groups.io/g/main/message/5612) | 2024-01-12 | RichJ |
| Tape Archiving Ideas? | [1 💬](https://ts2068.groups.io/g/main/message/2659) | 2023-01-16 | Adam Trionfo |
| eightyone loading issue | [1 💬](https://ts2068.groups.io/g/main/message/3401) | 2023-05-06 | larry lorenson |
| musing on tape problems | [1 💬](https://ts2068.groups.io/g/main/message/6392) | 2024-03-24 | Paul Holmgren |
| [Just for laughs.](../threads/t/just-for-laughs-7692.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/7692) | 2025-02-07 | Christian Mann |
| [Giant Cassette Tape Recorder](../threads/t/giant-cassette-tape-recorder-1124.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1124) | 2022-03-29 | Adam Trionfo |
| [Narrating cassette tape contents](../threads/t/narrating-cassette-tape-contents-3484.md) | [2 💬](https://ts2068.groups.io/g/main/message/3484) | 2023-05-10 | qwertyfan2000 |