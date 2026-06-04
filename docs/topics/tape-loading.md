# Tape, cassette & loading

*Cassette tape storage, loading/saving programs, load errors, audio levels and tape decks.*

**85 threads · 607 messages · 2020-10-27 → 2026-06-02**

Most tape-loading discussion in the group splits between two practical problems: getting modern audio (phones, PCs, digital recorders) to actually load on real hardware, and recovering decades-old cassettes into archivable digital files. On the loading side, the consensus is that the TS2068 (and even more so the TS1000/1500) is "a bit deaf" and fussy about audio levels. The repeated advice: use a mono cable (the EAR input is mono and a stereo source with one channel grounded can collapse the signal), push volume near maximum, then fine-tune in ~5% steps, using the border color change as a loading meter — thin alternating stripes mean it's hearing the leader tone, while red/cyan flicker just means it hears *some* sound (even music) but not data. Jon's method of repeatedly saving and reloading at different levels to find the sweet spot, and Greg Skuza's mono-vs-stereo iPhone explanation, are the canonical answers newcomers (Brett/Xundart, Thomas Hynes) get pointed to.

On the recovery/archiving side, a small crew — Adam Trionfo, David Anderson, Ryan Gray, larry lorenson, Joe VandeZande and Michael Druckenmiller Sr — worked out a reasonably stable toolchain. The recurring lesson is that standalone WAV→TAP/TZX converters (tzxtools, MAKETZX, ZX81 Tape Converter) often choke on real-world tapes, so the practical fallback is to massage the audio in Audacity (adjusting frequency/speed in 1% increments, amplifying low recordings) and let an emulator's adaptive loader do the work — FUSE's "Save As" became David's last-resort rescue, and Eightyone's WAV viewer is the recommended tool for the harder ZX81/.P case that FUSE won't touch. Ryan documented running one FUSE instance to load each block while another reads tape headers to recover autostart lines and code addresses. For ZX81 specifically, the group converged on mvindahl's zx81-dat-tape-reader (Node.js, keys on 3.2 kHz frequency rather than amplitude), with larry walking Joe through getting it running; tape2wav is the go-to for converting .p files to loadable audio.

Hardware matters too. Carl Miles supplied the deep cassette-deck knowledge: the TS2020 recorder was chosen partly for its tone control, and for blank media you want Type I "Normal Position" tape (shoebox decks rarely handle CrO2/Metal bias). Recommended TS2020 substitutes include the Radio Shack Realistic Minisette-9 and certain GE "Silver Signature" decks; a tone control and a bulk eraser for reused tapes are the practical buys. Several members have moved past cassettes entirely to MAXduino or the TS-Pico, though even Pico users hit tape-related snags — .tap files that internally still wait for tape data (Tomahawk), and custom/multi-load loaders like The Crown's level files that need special handling.

A recurring theme is preservation of one-of-a-kind library tapes, and several threads drift into this from elsewhere: Adam's archiving of Ryan Gray's Fort Worth TS2068 club library tape, the CATS library tapes 8 and 9, Calliope's Metagraphics, and — notably — a thread mourning Jack Boatwright's garage fire that turns into David receiving boxes of rescued tapes, disks and Oliger hardware to digitize. A lighthearted thread about a "reel-to-reel" cassette mod (Michael Hart's WISTLE build for a homebrew TI-9900 machine) loops back to the library-tape recovery effort. Open problems noted: ZX81 WAV recovery remains the least reliable, some donated tapes have unrecoverable audio damage, and a few library programs are still unarchived.

## Key threads

- [New proud TS2068 owner (and unable to load a program)](https://ts2068.groups.io/g/main/message/6329) ([#6329 on groups.io](https://ts2068.groups.io/g/main/message/6329)) — Jon's and Ryan's step-by-step level-tuning and border-color-as-loading-meter advice — the clearest newcomer loading guide.
- [Help me fix a file in The Crown?](https://ts2068.groups.io/g/main/message/5477) ([#5477 on groups.io](https://ts2068.groups.io/g/main/message/5477)) — Ryan explains the FUSE-as-adaptive-loader workflow and tap-concatenation tricks for custom multi-load (level) files.
- [A plethora of programs](https://ts2068.groups.io/g/main/message/3475) ([#3475 on groups.io](https://ts2068.groups.io/g/main/message/3475)) — Establishes the WAV->TZX->TAP recovery toolchain (tape2wav, tzxtools, FUSE Save As) when standalone converters fail.
- [Blank Tape Recommendations? (was: Graphics One Liner)](https://ts2068.groups.io/g/main/message/1000) ([#1000 on groups.io](https://ts2068.groups.io/g/main/message/1000)) — Carl Miles's authoritative rundown on tape types, bias, tone control and the TS2020 recorder rationale.
- [zx81 tape recovery](https://ts2068.groups.io/g/main/message/6790) ([#6790 on groups.io](https://ts2068.groups.io/g/main/message/6790)) — The group settling on mvindahl's frequency-based zx81-dat-tape-reader and walking a user through getting it working.
- [T/S 2068 Library Tape Archiving Process](https://ts2068.groups.io/g/main/message/9415) ([#9415 on groups.io](https://ts2068.groups.io/g/main/message/9415)) — Long-running effort to recover Ryan Gray's Fort Worth club library tape, with WAV sharing and audio-damage notes.
- [From Eric Johnson, by way of Jack Boatwright](https://ts2068.groups.io/g/main/message/6555) ([#6555 on groups.io](https://ts2068.groups.io/g/main/message/6555)) — Boatwright garage-fire thread that becomes a major tape/disk preservation drop David begins digitizing.
- [Help with a wav file?](https://ts2068.groups.io/g/main/message/3349) ([#3349 on groups.io](https://ts2068.groups.io/g/main/message/3349)) — Concrete debugging of a dodgy cassette - frequency lowering in 1% steps in Audacity - ending in successful recovery via the TS2020 deck.

## All threads (85)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-02-01 | Adam Trionfo |
| ⭐ [Regarding Improving Stock Video](../threads/t/regarding-improving-stock-video-1953.md) 📎 | [31 💬](https://ts2068.groups.io/g/main/message/1953) | 2023-01-15 | Frederic Freakazoid |
| ⭐ [My New 2068 Toys/RGB Monitor Adapter Works - Hooray!](../threads/t/my-new-2068-toys-rgb-monitor-adapter-works-hooray-530.md) 📎 | [26 💬](https://ts2068.groups.io/g/main/message/530) | 2024-05-17 | Adam Trionfo |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) [↳ #979](https://ts2068.groups.io/g/main/message/979) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-17 | Adam Trionfo |
| ⭐ [Timex 1500 LOAD"" issue](../threads/t/timex-1500-load-issue-4167.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/4167) | 2023-08-18 | chapas |
| ⭐ [VCF Southwest](../threads/t/vcf-southwest-9396.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9396) | 2026-05-24 | Don Crawford |
| ⭐ [A seasonal advert or two](../threads/t/a-seasonal-advert-or-two-5131.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5131) | 2023-12-08 | David Anderson |
| ⭐ [High resolution scans of SYNC available](../threads/t/high-resolution-scans-of-sync-available-8858.md) | [7 💬](https://ts2068.groups.io/g/main/message/8858) | 2025-12-29 | David Anderson |
| ⭐ [Timex set up pic](../threads/t/timex-set-up-pic-8252.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8252) | 2025-06-25 | Paul Anderson |
| ⭐ [ZX81 clone saga continues](../threads/t/zx81-clone-saga-continues-6778.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/6778) | 2024-07-19 | RichJ |
| ⭐ [zx81 assemblers software ts2068 ie Berch, ZXAS, ZX assembler and disassembler](../threads/t/zx81-assemblers-software-ts2068-ie-berch-zxas-zx-assembler-a-8756.md) | [5 💬](https://ts2068.groups.io/g/main/message/8756) | 2025-11-21 | larry lorenson |
| ⭐ [Literature](../threads/t/literature-3404.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3404) | 2023-05-10 | Paul Anderson |
| ⭐ [Loading programs into Fuse and Eightyone](../threads/t/loading-programs-into-fuse-and-eightyone-3337.md) | [5 💬](https://ts2068.groups.io/g/main/message/3337) | 2023-04-30 | larry lorenson |
| ⭐ [Fuse, Zesarux, Eightyone emulators](../threads/t/fuse-zesarux-eightyone-emulators-9204.md) | [4 💬](https://ts2068.groups.io/g/main/message/9204) | 2026-04-09 | larry lorenson |
| ⭐ [Captain Midnight Decoder](../threads/t/captain-midnight-decoder-2694.md) | [4 💬](https://ts2068.groups.io/g/main/message/2694) | 2023-01-22 | John Mobley |
| ⭐ [.WAV files](../threads/t/wav-files-6472.md) | [4 💬](https://ts2068.groups.io/g/main/message/6472) | 2024-04-12 | RichJ |
| ⭐ [Benchmarks](../threads/t/benchmarks-5077.md) | [4 💬](https://ts2068.groups.io/g/main/message/5077) | 2023-12-04 | Mark Scheck |
| ⭐ [An external expansion to 128K RAM for TS/TC2068](../threads/t/an-external-expansion-to-128k-ram-for-ts-tc2068-700.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/700) | 2022-02-02 | Claudius |
| ⭐ [Video for Game of the Year 2023](../threads/t/video-for-game-of-the-year-2023-6209.md) | [3 💬](https://ts2068.groups.io/g/main/message/6209) | 2024-02-27 | Adam Trionfo |
| ⭐ [for Carl Miles](../threads/t/for-carl-miles-8411.md) | [3 💬](https://ts2068.groups.io/g/main/message/8411) | 2025-08-27 | RichJ |
| ⭐ [Next Timex Zoom Meeting?](../threads/t/next-timex-zoom-meeting-1254.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1254) | 2022-04-16 | Adam Trionfo |
| ⭐ [TS 1500 faceplate](../threads/t/ts-1500-faceplate-1066.md) | [3 💬](https://ts2068.groups.io/g/main/message/1066) | 2022-03-21 | David Anderson |
| ⭐ [The Price I Pay: A Picture of My New Doggy, Jake](../threads/t/the-price-i-pay-a-picture-of-my-new-doggy-jake-7303.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/7303) | 2024-11-14 | Adam Trionfo |
| ⭐ [Metagraphics and Timeblasters](../threads/t/metagraphics-and-timeblasters-3142.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3142) | 2023-04-16 | David Anderson |
| ⭐ [TS1500 composite video output](../threads/t/ts1500-composite-video-output-3012.md) [↳ #3004](https://ts2068.groups.io/g/main/message/3004) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3012) | 2023-03-20 | Claudius |
| ⭐ [ABQ User Group Meeting - Sat. Jan. 20, 2024](../threads/t/abq-user-group-meeting-sat-jan-20-2024-5724.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5724) | 2024-01-30 | Adam Trionfo |
| ⭐ [TS2068 board repair](../threads/t/ts2068-board-repair-4966.md) | [2 💬](https://ts2068.groups.io/g/main/message/4966) | 2023-11-22 | Ian Baronofsky |
| ⭐ convert p /tzx file to wav zx81 | [1 💬](https://ts2068.groups.io/g/main/message/3272) | 2023-04-23 | larry lorenson |
| ⭐ Great Timex Database | [1 💬](https://ts2068.groups.io/g/main/message/2789) | 2023-02-03 | Adam Trionfo |
| ⭐ New ZX81 ROM - Extended BASIC | [1 💬](https://ts2068.groups.io/g/main/message/9015) | 2026-02-02 | Josef Jelinek |
| ⭐ Zoom chat from today’s eeting | [1 💬](https://ts2068.groups.io/g/main/message/2521) | 2022-12-19 | David Anderson |
| ⭐ New User intro and question. | [1 💬](https://ts2068.groups.io/g/main/message/5612) | 2024-01-13 | RichJ |
| [TS1510 on ebay](../threads/t/ts1510-on-ebay-5854.md) 📎 | [81 💬](https://ts2068.groups.io/g/main/message/5854) | 2024-03-18 | Carl Miles |
| [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| [Serial Port Cards for TS2068 - 10 Ordered](../threads/t/serial-port-cards-for-ts2068-10-ordered-3762.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/3762) | 2023-06-20 | Michael A. Druckenmiller |
| [Toasted TS2068](../threads/t/toasted-ts2068-4275.md) 📎 | [18 💬](https://ts2068.groups.io/g/main/message/4275) | 2023-09-14 | Floppy Days Podcast - Ra |
| [Potential full color video solution](../threads/t/potential-full-color-video-solution-386.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/386) | 2021-10-27 | David Anderson |
| [TS2068 working / not working Catridge dck files](../threads/t/ts2068-working-not-working-catridge-dck-files-3708.md) [↳ #3748](https://ts2068.groups.io/g/main/message/3748) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/3708) | 2023-06-08 | Retronerd |
| [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| [R Tape loading error when loading after saving a basic program](../threads/t/r-tape-loading-error-when-loading-after-saving-a-basic-progr-8334.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/8334) | 2025-07-23 | Juan Noc |
| [Archiving: "More or Less" by Paul Bingham - Is it Archived?](../threads/t/archiving-more-or-less-by-paul-bingham-is-it-archived-931.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/931) | 2022-03-14 | Adam Trionfo |
| [3” disks to borrow?](../threads/t/3-disks-to-borrow-547.md) | [9 💬](https://ts2068.groups.io/g/main/message/547) | 2021-12-19 | Neil C. |
| [E-Z Key 60 on ebay](../threads/t/e-z-key-60-on-ebay-7912.md) | [8 💬](https://ts2068.groups.io/g/main/message/7912) | 2025-04-06 | andy |
| [Those Russian Sinclair Computers](../threads/t/those-russian-sinclair-computers-838.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/838) | 2022-02-24 | Adam Trionfo |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday Mar 4](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-mar-6175.md) | [7 💬](https://ts2068.groups.io/g/main/message/6175) | 2024-03-08 | David Anderson |
| [Timex/Sinclair Online User Group Meeting: Sunday, Jan 15](../threads/t/timex-sinclair-online-user-group-meeting-sunday-jan-15-2651.md) | [6 💬](https://ts2068.groups.io/g/main/message/2651) | 2023-01-16 | David Anderson |
| [ts2068 Pico saving basic programs from cassette to micro SD card](../threads/t/ts2068-pico-saving-basic-programs-from-cassette-to-micro-sd--6390.md) | [6 💬](https://ts2068.groups.io/g/main/message/6390) | 2024-03-26 | Ricardo Calcagno |
| [TS1500](../threads/t/ts1500-165.md) | [6 💬](https://ts2068.groups.io/g/main/message/165) | 2021-07-01 | toyer1 |
| [Hardwar Picture](../threads/t/hardwar-picture-3282.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3282) | 2023-04-24 | panderson1196 |
| [ZX Spectrum Cartridges](../threads/t/zx-spectrum-cartridges-6676.md) | [5 💬](https://ts2068.groups.io/g/main/message/6676) | 2024-07-22 | Jack Boatwright |
| [VCF exhibiting](../threads/t/vcf-exhibiting-8988.md) | [5 💬](https://ts2068.groups.io/g/main/message/8988) | 2026-01-20 | David Anderson |
| [TS-Pico and 2040 printer?](../threads/t/ts-pico-and-2040-printer-6352.md) | [5 💬](https://ts2068.groups.io/g/main/message/6352) | 2024-03-16 | David Anderson |
| [Sinclair related but not a personal computer...](../threads/t/sinclair-related-but-not-a-personal-computer-5617.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/5617) | 2024-01-13 | Carl Miles |
| [Found this on ebay.](../threads/t/found-this-on-ebay-1018.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1018) | 2022-03-18 | Greg Bennett |
| [Centre for Computing History](../threads/t/centre-for-computing-history-6855.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6855) | 2024-07-28 | Ryan Gray |
| [Kilozed: ZX81-Inspired Keycaps](../threads/t/kilozed-zx81-inspired-keycaps-9194.md) | [4 💬](https://ts2068.groups.io/g/main/message/9194) | 2026-04-06 | info |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [ZX Microdrive replicas](../threads/t/zx-microdrive-replicas-8522.md) | [4 💬](https://ts2068.groups.io/g/main/message/8522) | 2025-09-21 | David Anderson |
| [Timex Sinclair 2068 - Using Variables both Text and Numerical - Guidance 90 93 2](../threads/t/timex-sinclair-2068-using-variables-both-text-and-numerical--7889.md) | [4 💬](https://ts2068.groups.io/g/main/message/7889) | 2025-04-03 | Ryan Gray |
| [Gobbleman needs fixing](../threads/t/gobbleman-needs-fixing-3266.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3266) | 2023-04-22 | larry lorenson |
| [A history of Timex in Portugal](../threads/t/a-history-of-timex-in-portugal-2804.md) | [3 💬](https://ts2068.groups.io/g/main/message/2804) | 2023-02-08 | Ryan Gray |
| [Quick question on a ZX-80](../threads/t/quick-question-on-a-zx-80-8346.md) | [3 💬](https://ts2068.groups.io/g/main/message/8346) | 2025-07-24 | Tim H |
| [Synchro-Sette Tapes?](../threads/t/synchro-sette-tapes-1565.md) | [3 💬](https://ts2068.groups.io/g/main/message/1565) | 2022-06-09 | Adam Trionfo |
| [Reminder: Zoom meeting tomorrow, Sunday, April 24 at 2pm Eastern](../threads/t/reminder-zoom-meeting-tomorrow-sunday-april-24-at-2pm-easter-1302.md) | [3 💬](https://ts2068.groups.io/g/main/message/1302) | 2022-04-26 | David Anderson |
| [Good Morning - Where's my head at](../threads/t/good-morning-where-s-my-head-at-4193.md) | [3 💬](https://ts2068.groups.io/g/main/message/4193) | 2023-08-22 | David Anderson |
| [ZX81NU ZX81 clone](../threads/t/zx81nu-zx81-clone-7118.md) | [3 💬](https://ts2068.groups.io/g/main/message/7118) | 2024-10-02 | RichJ |
| [Bad 2068?!](../threads/t/bad-2068-9454.md) | [2 💬](https://ts2068.groups.io/g/main/message/9454) | 2026-06-02 | RichJ |
| [A Day at Infoage](../threads/t/a-day-at-infoage-7014.md) | [2 💬](https://ts2068.groups.io/g/main/message/7014) | 2024-09-13 | SuperMikeNJ |
| [Choose One of Three BASIC Type-In Programs for Adam to Type into BASIC](../threads/t/choose-one-of-three-basic-type-in-programs-for-adam-to-type--2812.md) | [2 💬](https://ts2068.groups.io/g/main/message/2812) | 2023-04-11 | Adam Trionfo |
| [For those looking for a challenge](../threads/t/for-those-looking-for-a-challenge-6465.md) | [2 💬](https://ts2068.groups.io/g/main/message/6465) | 2024-04-13 | David Anderson |
| [General Vintage Computer Festival Rules](../threads/t/general-vintage-computer-festival-rules-6434.md) | [2 💬](https://ts2068.groups.io/g/main/message/6434) | 2024-04-04 | John Mobley |
| [EPROM copier](../threads/t/eprom-copier-6429.md) [↳ #6299](https://ts2068.groups.io/g/main/message/6299) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/6429) | 2024-04-02 | RichJ |
| [British computers in America ft. Timex Sinclair](../threads/t/british-computers-in-america-ft-timex-sinclair-8744.md) | [2 💬](https://ts2068.groups.io/g/main/message/8744) | 2025-11-14 | T2 |
| [Timex Sinclair Online User Group Meeting Monday, May 1st](../threads/t/timex-sinclair-online-user-group-meeting-monday-may-1st-3310.md) | [2 💬](https://ts2068.groups.io/g/main/message/3310) | 2023-05-01 | David Anderson |
| ZX81/TS1000 tape archive | [1 💬](https://ts2068.groups.io/g/main/message/3269) | 2023-04-22 | David Anderson |
| A Monumental Breakthrough | [1 💬](https://ts2068.groups.io/g/main/message/9193) | 2026-04-04 | Gus Lahoski |
| [New Fuse!](../threads/t/new-fuse-9134.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9134) | 2026-03-26 | David Anderson |
| old tech | [1 💬](https://ts2068.groups.io/g/main/message/6138) | 2024-02-22 | Paul Holmgren |
| RCR Episode 266: The Apple II Age (And a word form Timex) | [1 💬](https://ts2068.groups.io/g/main/message/4152) | 2023-08-16 | John Mobley |
| I need a ZX Spectrum Emulator ROM | [1 💬](https://ts2068.groups.io/g/main/message/12) | 2020-10-27 | aelfstangard |
| Sinclair BASIC Variables | [1 💬](https://ts2068.groups.io/g/main/message/3413) | 2023-05-07 | John Mobley |
| [Reminder: Next Zoom meeting is Monday, April 4](../threads/t/reminder-next-zoom-meeting-is-monday-april-4-1130.md) | [3 💬](https://ts2068.groups.io/g/main/message/1130) | 2022-03-29 | David Anderson |
| [Introduction to 2068 Machine Code by Lloyd Dreger](../threads/t/introduction-to-2068-machine-code-by-lloyd-dreger-3479.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3479) | 2023-05-10 | David Anderson |
| Event: Timex Sinclair User Group Meeting (Sunday afternoon) - Sunday, February 1 | [1 💬](https://ts2068.groups.io/g/main/message/7714) | 2025-02-09 | Group Notification |