# Tape & library archiving (TAP/TZX)

*Software preservation and tape/library archiving — TAP/TZX, dumping collections, digitizing tapes.*

**109 threads · 1004 messages · 2020-08-08 → 2026-05-22**

Software preservation is one of the group's most active, longest-running efforts, driven mainly by **Adam Trionfo** and **David Anderson**, with steady help from **Ryan Gray**, **Larry Lorenson**, **Joao Encarnado (Johnny Red)**, **Jon**, **Joe VandeZande**, and others. The consensus workflow is well established: record both sides of a cassette as a raw **WAV** file (clean playback, decent level, mono is fine), then convert to **TZX/TAP** for emulators and modern hardware. Many people verify by loading the WAV (or a cleaned WAV regenerated from the TZX) on a real T/S 2068, and FUSE/EightyOne/ZEsarUX for emulation. Recommended tools recur throughout: **Audacity** for inspecting and repairing waveforms, **tzxtools**, **fuse-utils** (tapeconv to make TAP from TZX), **MAKETZX/WinTZX**, the **ZX81 Tape Converter (tapeutils)**, and **mvindahl's zx81-dat-tape-reader** (frequency-based rather than amplitude-based, which helped on marginal ZX81 tapes). Ryan Gray's 8-page PDF on using Audacity to repair a load-error tape (thread #2548) is a frequently cited how-to.

Recurring questions have clear answers. *How do I get a working file off a dodgy WAV?* Check amplitude and the leader frequency (1200 Hz pilot mentioned), clean it in Audacity, try a frequency-based reader, and as a last resort break into BASIC on real hardware (Oliger NMI, or use MERGE) to fix headers — the saga of fixing **'The Crown'** (#5436, #4932) is the canonical worked example, pieced back together with Audacity + tzxtools + fuse-utils. *What about disks?* David images Larken 5.25" and Zebra 3" disks with a **Greaseweazle** (later versions can dump straight to a compact .img byte stream instead of huge SCP flux files), then extracts programs — sometimes writing custom code, sometimes using **TOMATO** to make TAPs from TOS disks. *Where does it all go?* Archived material is uploaded to **archive.org** (e.g. timex-sinclair-software-archive, ts2068-software) and indexed on **timexsinclair.com**, with each ZIP ideally containing the WAV, a media scan, and TZX/TAP. The group adopted the **TOSEC naming convention** for filenames.

Major preservation hauls came from user-group library tapes (CATS/CATUG, ISTUG, the T/S 2068 Library Tape Ryan lent) and from large private collections — notably **Bob Swoger's** (via John Mark Mobley) and material from **Jack Boatwright** and **Eric Johnson**. Sadly, Jack Boatwright lost most of his saved collection in a 2024 garage fire, underscoring the urgency. Recovered programs include Tech-Draw, Sprites 2068, PC-DRAW, MSCRIPT, Diamond Mike, Thief, and RLE image collections (viewable via a short LOAD "" SCREEN$ slideshow loop). Dan Tandberg's Calliope Software titles (Starblasters, Timeblasters, Metagraphics) were archived with the author's blessing, though Mazeball's tape turned out blank — prompting the tip that copyright-deposit printouts at the Library of Congress can sometimes recover lost source code.

A parallel track is **re-typing** unarchived listings from magazines/books (Sync, Timex/Sinclair User, Time Designs, all on archive.org) as a legitimate preservation method, since old media suffers bit-rot; **zmakebas** plus Tim Swenson's **tsmake** pre-processor convert ASCII BASIC to TAP, and a Text-To-Speech "SpeakBasic" aid was offered for proofreading type-ins. There is no master tracking list of what's archived vs. needs typing (an open request), and David's site search and software-sorting/cataloging are still evolving (a Claude-generated WordPress catalog of ~1,000 programs is a 2026 development). Other still-open concerns: archive.org's fragility (it was hacked/down in Oct 2024) spurring talk of personal backups, and migrating the old **Yahoo Groups** message archive into the current list.

## Key threads

- [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) ([#2347 on groups.io](https://ts2068.groups.io/g/main/message/2347)) — The flagship case study: recording a user-group library tape to WAV and the full discussion of how to salvage and share the data.
- [Example of using Audacity](../threads/t/example-of-using-audacity-2548.md) ([#2548 on groups.io](https://ts2068.groups.io/g/main/message/2548)) — Ryan Gray's 8-page how-to PDF on repairing a load-error tape in Audacity — the group's go-to practical reference for waveform cleanup.
- [New software archive location](../threads/t/new-software-archive-location-3590.md) ([#3590 on groups.io](https://ts2068.groups.io/g/main/message/3590)) — David lays out the standard pipeline (WAV + media scan + TZX/TAP, TOSEC names, FUSE+tapeconv) and the archive.org home for preserved software.
- [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) ([#5436 on groups.io](https://ts2068.groups.io/g/main/message/5436)) — Canonical worked example of recovering a stubborn program by fixing headers, MERGE tricks, and piecing together WAVs — paired with #4932 'Rescuing The Crown'.
- [A breakthrough! (Greaseweazle disk imaging)](../threads/t/a-breakthrough-3936.md) ([#3936 on groups.io](https://ts2068.groups.io/g/main/message/3936)) — Documents the disk-preservation workflow: Greaseweazle imaging of Larken disks straight to compact .img files, enabled by donations and Python.
- [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) ([#3424 on groups.io](https://ts2068.groups.io/g/main/message/3424)) — Shows the payoff of working through donated collections (Bob Swoger's) and the decision to adopt the TOSEC naming convention.
- [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) ([#2784 on groups.io](https://ts2068.groups.io/g/main/message/2784)) — Introduces the frequency-based mvindahl zx81-dat-tape-reader for marginal ZX81 tapes where amplitude-based tools fail.
- [Archive.org hacked and down](../threads/t/archive-org-hacked-and-down-7189.md) ([#7189 on groups.io](https://ts2068.groups.io/g/main/message/7189)) — Raises the still-open problem of relying on archive.org and the need for distributed personal backups of preserved material.

## All threads (109)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-22 | Adam Trionfo |
| ⭐ [Local Timex Users; was: I Have Unscanned Timex/Sinclair Books](../threads/t/local-timex-users-was-i-have-unscanned-timex-sinclair-books-87.md) 📎 | [56 💬](https://ts2068.groups.io/g/main/message/87) | 2022-06-07 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Timex Digitizer was: Even more newsletters, featuring Willie Jones!](../threads/t/timex-digitizer-was-even-more-newsletters-featuring-willie-j-1654.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/1654) | 2022-07-20 | David Anderson |
| ⭐ [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| ⭐ [Archiving "Timeblasters" by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) 📎 | [37 💬](https://ts2068.groups.io/g/main/message/3129) | 2023-05-05 | Adam Trionfo |
| ⭐ [Archiving "Metagraphics" by Calliope Software](../threads/t/archiving-metagraphics-by-calliope-software-3128.md) 📎 | [35 💬](https://ts2068.groups.io/g/main/message/3128) | 2023-08-18 | Adam Trionfo |
| ⭐ [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-09 | Adam Trionfo |
| ⭐ ["Diamond Mike" for T/S 2068 Archived](../threads/t/diamond-mike-for-t-s-2068-archived-3368.md) 📎 | [29 💬](https://ts2068.groups.io/g/main/message/3368) | 2024-02-03 | Adam Trionfo |
| ⭐ [Archived "Starblasters" by Dan Tandberg](../threads/t/archived-starblasters-by-dan-tandberg-3061.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/3061) | 2023-05-16 | Adam Trionfo |
| ⭐ [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/2784) | 2024-07-18 | larry lorenson |
| ⭐ [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/736) | 2022-03-07 | Adam Trionfo |
| ⭐ [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-14 | Adam Trionfo |
| ⭐ [My review of the Willie Jones 2068 JLO disk system clone](../threads/t/my-review-of-the-willie-jones-2068-jlo-disk-system-clone-7242.md) | [19 💬](https://ts2068.groups.io/g/main/message/7242) | 2024-10-27 | RichJ |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [A couple tapes for you to play around with](../threads/t/a-couple-tapes-for-you-to-play-around-with-2628.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2628) | 2023-01-09 | David Anderson |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-04 | David Anderson |
| ⭐ [Timex Newsletter Achiving](../threads/t/timex-newsletter-achiving-1368.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/1368) | 2022-05-04 | Adam Trionfo |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-16 | Adam Trionfo |
| ⭐ [On Typing In BASIC Games; was: 64 Column BASIC routines - TAP format - Update 1 ](../threads/t/on-typing-in-basic-games-was-64-column-basic-routines-tap-fo-2416.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2416) | 2022-12-08 | David Anderson |
| ⭐ [Games to Learn By Inc. Catalog](../threads/t/games-to-learn-by-inc-catalog-7792.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7792) | 2025-03-03 | Jon |
| ⭐ [RLEs from the Chicago Area Timex Sinclair User Group](../threads/t/rles-from-the-chicago-area-timex-sinclair-user-group-6774.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6774) | 2024-07-20 | Adam Trionfo |
| ⭐ [High resolution scans of SYNC available](../threads/t/high-resolution-scans-of-sync-available-8858.md) | [7 💬](https://ts2068.groups.io/g/main/message/8858) | 2025-12-29 | David Anderson |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [A breakthrough!](../threads/t/a-breakthrough-3936.md) | [6 💬](https://ts2068.groups.io/g/main/message/3936) | 2023-06-30 | David Anderson |
| ⭐ [Example of using Audacity](../threads/t/example-of-using-audacity-2548.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2548) | 2023-01-19 | Richard Burt |
| ⭐ [I give you Space War and Star Trek](../threads/t/i-give-you-space-war-and-star-trek-2239.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2239) | 2022-10-27 | David Anderson |
| ⭐ [Lattice of Coincidence](../threads/t/lattice-of-coincidence-5847.md) | [5 💬](https://ts2068.groups.io/g/main/message/5847) | 2024-02-05 | David Anderson |
| ⭐ [Rescuing 'The Crown'](../threads/t/rescuing-the-crown-4932.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4932) | 2023-11-22 | Jon |
| ⭐ [WAV to TAP](../threads/t/wav-to-tap-1031.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1031) | 2022-03-21 | David Anderson |
| ⭐ [More 2068 programs](../threads/t/more-2068-programs-896.md) | [5 💬](https://ts2068.groups.io/g/main/message/896) | 2022-03-03 | David Anderson |
| ⭐ [MSCRIPT [From Ryan's old tapes]](../threads/t/mscript-from-ryan-s-old-tapes-2544.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2544) | 2022-12-27 | Adam Trionfo |
| ⭐ [Kio's Sinclair ZX Computers Archive](../threads/t/kio-s-sinclair-zx-computers-archive-4620.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4620) | 2023-11-01 | Ryan Gray |
| ⭐ [Software Collection](../threads/t/software-collection-7582.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7582) | 2025-01-22 | Jackson |
| ⭐ [Larken disk imaging is complete!](../threads/t/larken-disk-imaging-is-complete-3659.md) | [4 💬](https://ts2068.groups.io/g/main/message/3659) | 2023-05-30 | David Anderson |
| ⭐ [ZX81 tape conversion walkthrough](../threads/t/zx81-tape-conversion-walkthrough-7294.md) | [4 💬](https://ts2068.groups.io/g/main/message/7294) | 2024-11-13 | Tim H |
| ⭐ [New uploads to Archive.org](../threads/t/new-uploads-to-archive-org-1643.md) | [3 💬](https://ts2068.groups.io/g/main/message/1643) | 2022-06-19 | David Anderson |
| ⭐ [New additions to archive.org](../threads/t/new-additions-to-archive-org-1440.md) | [3 💬](https://ts2068.groups.io/g/main/message/1440) | 2022-05-12 | David Anderson |
| ⭐ [Larken 5 1/4 disk images from Bob Swoger](../threads/t/larken-5-1-4-disk-images-from-bob-swoger-3658.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3658) | 2023-06-01 | David Anderson |
| ⭐ [TAPir program](../threads/t/tapir-program-7309.md) | [3 💬](https://ts2068.groups.io/g/main/message/7309) | 2024-11-15 | Ricardo Calcagno |
| ⭐ [Another Claude story](../threads/t/another-claude-story-9162.md) | [2 💬](https://ts2068.groups.io/g/main/message/9162) | 2026-04-02 | David Anderson |
| ⭐ [Yet another Timex Sinclair newsletters](../threads/t/yet-another-timex-sinclair-newsletters-1575.md) | [2 💬](https://ts2068.groups.io/g/main/message/1575) | 2022-06-10 | François Lanciault |
| ⭐ [Scanning/uploading since late April](../threads/t/scanning-uploading-since-late-april-3657.md) | [2 💬](https://ts2068.groups.io/g/main/message/3657) | 2023-05-30 | David Anderson |
| ⭐ ZX81/TS1000 tape archive | [1 💬](https://ts2068.groups.io/g/main/message/3269) | 2023-04-22 | David Anderson |
| ⭐ List of CATS tapes | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-01-31 | David Anderson |
| ⭐ A "behind the scenes" view of TS 2068 development | [1 💬](https://ts2068.groups.io/g/main/message/8796) | 2025-11-29 | David Anderson |
| ⭐ [Window by David Ellis](../threads/t/window-by-david-ellis-4015.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4015) | 2023-07-15 | David Anderson |
| ⭐ Books, magazines, newsletters, software available on Google Drive | [1 💬](https://ts2068.groups.io/g/main/message/7234) | 2024-10-19 | David Anderson |
| [Core War](../threads/t/core-war-3900.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/3900) | 2023-07-29 | David Anderson |
| [From Eric Johnson, by way of Jack Boatwright](../threads/t/from-eric-johnson-by-way-of-jack-boatwright-6541.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/6541) | 2024-05-16 | David Anderson |
| ["2068 Buggy Software" Archived](../threads/t/2068-buggy-software-archived-1573.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/1573) | 2022-06-10 | Adam Trionfo |
| [Help with a wav file?](../threads/t/help-with-a-wav-file-3340.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/3340) | 2023-04-30 | Michael A. Druckenmiller |
| [Playing "Thief" by Ryan Gray](../threads/t/playing-thief-by-ryan-gray-2454.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2454) | 2022-12-18 | Adam Trionfo |
| [Archive.org hacked and down.](../threads/t/archive-org-hacked-and-down-7189.md) | [12 💬](https://ts2068.groups.io/g/main/message/7189) | 2024-10-24 | David Anderson |
| [Brother, can you spare a disk drive?](../threads/t/brother-can-you-spare-a-disk-drive-3396.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/3396) | 2023-05-11 | David Anderson |
| [Archiving: "More or Less" by Paul Bingham - Is it Archived?](../threads/t/archiving-more-or-less-by-paul-bingham-is-it-archived-931.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/931) | 2022-03-14 | Adam Trionfo |
| [Archiving "Mazeball" by Calliope Software](../threads/t/archiving-mazeball-by-calliope-software-3155.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3155) | 2023-04-19 | Adam Trionfo |
| [Type-In Program Suggestions (Master List?)](../threads/t/type-in-program-suggestions-master-list-185.md) | [8 💬](https://ts2068.groups.io/g/main/message/185) | 2021-07-02 | Adam Trionfo |
| [Do T/S 2068-Exclusive Type-In Games Exist? ;was: "Sorting TimexSinclair.com Prog](../threads/t/do-t-s-2068-exclusive-type-in-games-exist-was-sorting-timexs-7072.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7072) | 2024-09-27 | Adam Trionfo |
| [Search in Dave's Website](../threads/t/search-in-dave-s-website-1899.md) | [7 💬](https://ts2068.groups.io/g/main/message/1899) | 2022-09-03 | David Anderson |
| [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| [Clobber Castle, and old type-in](../threads/t/clobber-castle-and-old-type-in-3110.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3110) | 2023-04-14 | Ryan Gray |
| [PG Offline Export Options](../threads/t/pg-offline-export-options-1106.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1106) | 2022-03-29 | Adam Trionfo |
| [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [books listed on the site](../threads/t/books-listed-on-the-site-3614.md) | [6 💬](https://ts2068.groups.io/g/main/message/3614) | 2023-05-25 | David Anderson |
| [TAP to MP3 or WAV](../threads/t/tap-to-mp3-or-wav-4120.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4120) | 2023-08-14 | Michael A. Druckenmiller |
| [How to load .tzx files to Timex 2068](../threads/t/how-to-load-tzx-files-to-timex-2068-561.md) | [5 💬](https://ts2068.groups.io/g/main/message/561) | 2021-12-15 | Willie Jones |
| [A new program …](../threads/t/a-new-program-3409.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3409) | 2023-05-08 | David Anderson |
| [Recovering tape programs](../threads/t/recovering-tape-programs-7002.md) | [4 💬](https://ts2068.groups.io/g/main/message/7002) | 2024-09-12 | larry lorenson |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [Fundraising to support preserving our history](../threads/t/fundraising-to-support-preserving-our-history-2439.md) | [4 💬](https://ts2068.groups.io/g/main/message/2439) | 2022-12-09 | David Anderson |
| [BBS Newsletters Archive Progress](../threads/t/bbs-newsletters-archive-progress-6027.md) | [4 💬](https://ts2068.groups.io/g/main/message/6027) | 2024-02-12 | David Anderson |
| [User group newsletters Info sought](../threads/t/user-group-newsletters-info-sought-7711.md) | [4 💬](https://ts2068.groups.io/g/main/message/7711) | 2025-02-18 | Paul Holmgren |
| [Archived Programs for "30 Music Programs" Book?](../threads/t/archived-programs-for-30-music-programs-book-718.md) | [4 💬](https://ts2068.groups.io/g/main/message/718) | 2022-02-07 | Adam Trionfo |
| [Graph-All (Ryan's tape archiving)](../threads/t/graph-all-ryan-s-tape-archiving-2462.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2462) | 2022-12-12 | Ryan Gray |
| [Big tape collection on eBay](../threads/t/big-tape-collection-on-ebay-2430.md) | [3 💬](https://ts2068.groups.io/g/main/message/2430) | 2022-12-08 | David Anderson |
| [FDD disks successfully imaged](../threads/t/fdd-disks-successfully-imaged-2220.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2220) | 2022-10-25 | David Anderson |
| [Unknown tape format?](../threads/t/unknown-tape-format-8741.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8741) | 2025-11-12 | Jackson |
| [Capital Area Timex Sinclair (CATS) User Group membership file ca 1988](../threads/t/capital-area-timex-sinclair-cats-user-group-membership-file--8284.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8284) | 2025-07-13 | David Anderson |
| [Synchro-Sette Tapes?](../threads/t/synchro-sette-tapes-1565.md) | [3 💬](https://ts2068.groups.io/g/main/message/1565) | 2022-06-09 | Adam Trionfo |
| [Using CDs for the TS computers.](../threads/t/using-cds-for-the-ts-computers-7908.md) | [3 💬](https://ts2068.groups.io/g/main/message/7908) | 2025-04-01 | Christian Mann |
| [Thank You Paul and John](../threads/t/thank-you-paul-and-john-3577.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3577) | 2023-05-19 | David Anderson |
| [Audio digitizing programs?](../threads/t/audio-digitizing-programs-8.md) | [3 💬](https://ts2068.groups.io/g/main/message/8) | 2020-08-08 | David Ellis |
| [Metagraphics and Timeblasters](../threads/t/metagraphics-and-timeblasters-3142.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3142) | 2023-04-16 | David Anderson |
| [It is finished*](../threads/t/it-is-finished-2103.md) | [2 💬](https://ts2068.groups.io/g/main/message/2103) | 2022-10-09 | David Anderson |
| [A brief update](../threads/t/a-brief-update-2013.md) | [2 💬](https://ts2068.groups.io/g/main/message/2013) | 2022-09-22 | David Anderson |
| [118 Timex Programs on a 60-Minutes Tape?](../threads/t/118-timex-programs-on-a-60-minutes-tape-1864.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1864) | 2022-08-17 | Adam Trionfo |
| [Library Disks for LIST User Group?](../threads/t/library-disks-for-list-user-group-1849.md) | [2 💬](https://ts2068.groups.io/g/main/message/1849) | 2022-08-08 | Adam Trionfo |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-17 | qwertyfan2000 |
| [Received 10 New Cassette Tapes and pulled-out Tape Recorder](../threads/t/received-10-new-cassette-tapes-and-pulled-out-tape-recorder-1040.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1040) | 2022-03-18 | Adam Trionfo |
| [New books uploaded to archive.org](../threads/t/new-books-uploaded-to-archive-org-3641.md) | [2 💬](https://ts2068.groups.io/g/main/message/3641) | 2023-05-27 | David Anderson |
| [TS 1000 related video playlist on YouTube](../threads/t/ts-1000-related-video-playlist-on-youtube-3295.md) | [2 💬](https://ts2068.groups.io/g/main/message/3295) | 2023-05-22 | David Anderson |
| ["Mathematically-Minded" Tape?](../threads/t/mathematically-minded-tape-3378.md) | [2 💬](https://ts2068.groups.io/g/main/message/3378) | 2023-05-03 | Adam Trionfo |
| convert p /tzx file to wav zx81 | [1 💬](https://ts2068.groups.io/g/main/message/3272) | 2023-04-23 | larry lorenson |
| Calliope Software/Dan Tandberg Copyrighted Material | [1 💬](https://ts2068.groups.io/g/main/message/3161) | 2023-04-18 | Adam Trionfo |
| [First tape converted](../threads/t/first-tape-converted-6856.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6856) | 2024-07-27 | Joe VandeZande |
| Cassettes and Cartridges Archiving | [1 💬](https://ts2068.groups.io/g/main/message/2828) | 2023-02-16 | John Mobley |
| [Looking for Conquest by Lloyd Dreger](../threads/t/looking-for-conquest-by-lloyd-dreger-9073.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9073) | 2026-03-12 | David Anderson |
| Tape Archiving Ideas? | [1 💬](https://ts2068.groups.io/g/main/message/2659) | 2023-01-16 | Adam Trionfo |
| [Blank Cassette Tapes used by Jacob Bullock](../threads/t/blank-cassette-tapes-used-by-jacob-bullock-1014.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1014) | 2022-03-13 | Adam Trionfo |
| [Help with "Crater 2068 - 2A" was: Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/help-with-crater-2068-2a-was-archived-2068-crater-2b-by-paul-953.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/953) | 2022-03-08 | Adam Trionfo |
| [Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/archived-2068-crater-2b-by-paul-bingman-939.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/939) | 2022-03-04 | Adam Trionfo |
| Andertone email list | [1 💬](https://ts2068.groups.io/g/main/message/3730) | 2023-06-06 | David Anderson |
| [Data Expansion Forth Worth Newsletter, vol. 3, no. 9 (Audio Comments)](../threads/t/data-expansion-forth-worth-newsletter-vol-3-no-9-audio-comme-3653.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3653) | 2023-05-27 | Adam Trionfo |
| QZX Magazine | [1 💬](https://ts2068.groups.io/g/main/message/3604) | 2023-05-22 | Paul Anderson |
| [Byte Power Tape Magazine (Fall 1987)](../threads/t/byte-power-tape-magazine-fall-1987-3440.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3440) | 2023-05-08 | Adam Trionfo |
| [Added "Star Wahs" by Dale from Astrogames' Tape A3.](../threads/t/added-star-wahs-by-dale-from-astrogames-tape-a3-2870.md) | [2 💬](https://ts2068.groups.io/g/main/message/2870) | 2023-02-22 | Adam Trionfo |
| [Moon Unit calling Thin Muffin](../threads/t/moon-unit-calling-thin-muffin-3991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3991) | 2023-07-08 | David Anderson |