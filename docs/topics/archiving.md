# Tape & library archiving (TAP/TZX)

*Software preservation and tape/library archiving — TAP/TZX, dumping collections, digitizing tapes.*

**170 threads · 1435 messages · 2002-11-22 → 2026-06-13**

Software preservation is the single most active throughline in the group, and the community has converged on a settled toolchain. Capture a clean WAV (a shoebox deck with a TONE control, the Realistic Minisette-9, or the TS2020 itself; Carl Miles is the standing reference here), clean up in Audacity, then run it through tzxtools (tzxwav / tzxplay / tzxmerge) or — when standalone tools choke — load the WAV in FUSE, whose adaptive algorithm rescues files nothing else will. The Fort Worth Timex Users Group's tape-header utility, run alongside FUSE, extracts auto-start lines and code addresses for re-saving. The Yahoo years relied on MakeTZX/PlayTZX/WinTZX 2.33, Warajevo, and the Lunter Z80 emulator's tape2tap. Two hard cases got their own tools: Martin Vindahl's frequency-based zx81-dat-tape-reader (looks for 3.2 kHz instead of amplitude) cracks ZX81 WAVs the rest can't, and Leandro Radel's tape2wav reverses opaque TZX blobs back to WAVs that tzxwav can then re-encode. A cross-cutting hardware lesson Ariel Ranieri keeps repeating: the TS2068's EAR jack is half-deaf, so loading from a phone or PC almost always needs a powered speaker in-line.

The preservation effort has a clean two-era arc. In the Yahoo years (2001–2019) Bruno (zxbruno) and Andrew Owen did the heavy lifting: Bruno chased authors and publishers for explicit permission and uploaded relentlessly; Andrew Owen consolidated everything into the World of Spectrum Timex archive, then dumped the full set into the group's files area in 2010 when WoS stalled — including new Interface II→Timex cart conversions. He even *recreated* never-released or lost carts (Swordfight, Penetrator, Budgeter, VU-File, VU-Calc) by snapshotting loaded state into DCK images. The single most consequential Yahoo-era thread was 2015–17's Copyright Status discussion, where Bruno got Timex (via Mr. Lou) to declare in writing that any documentation marked 'copyright Timex/Timex Computer Company' is public domain, and to confirm no Timex source code or warehouse stash survived the early-2000s facilities move.

The groups.io era (2020→) is broader and more hardware-complete. David Anderson scans books and newsletters straight to archive.org (TS Color Graphics, The Timex Sinclair 2068 Explored, OHTSUG newsletters, Creative Games for the TS2068, his own 2023 TS2068 ROM Disassembly book) and works through bulk lots — CATS user-group library tapes 8 and 9, Bob Swoger's QED, Sprites 2068, Tech-Draw, PC-Draw, Zebra material, Quicksilver Spectrum-to-2068 conversions. Adam Trionfo opened an *author-direct* recovery track: after writing to Dan Tandberg he drove to Dan's garage sale and walked out with five Calliope Software tapes (Mazeball, Metagraphics, Starblasters, two Timeblasters versions), then archived, disassembled and documented them. Rampager is the one Calliope title still hunted. Adam's flagship Library Tape Archiving project, started 2022 from Ryan Gray's loaned tapes, is still going in 2026 — Michael Hart staged the FW-TSUG-II WAVs on Drive in May. The era's emotional centerpiece is Jack Boatwright, a Yahoo-era surplus-hardware lifeline since 2002, who lost most of his saved collection in a 2024 garage fire and shipped the survivors (tapes, disks, Hot-Z ROMs, an extensive John Oliger collection, a -02 prototype 2068 board) to David in six boxes.

The community has also begun building second-order projects on top of the archive: David's WordPress catalog plugin that uses Claude to auto-describe ~1,000 archived 2068 programs from their BASIC source (rendered in a deliberately retro shareware-catalog style); Tim Swenson's ports of Cauldwell's Spectrum games to the 2068 once source archives were in reach; and a longer conversation about whether an actual American Timex museum is feasible (Tim's hard-won perspective from running two local history museums: founder-control and stewardship matter more than the collection). Several threads in this topic drifted in from elsewhere — the long Modems-and-VoIP thread becomes an archiving thread once the discussion turns to making TZX files from captured BBS audio, and the Speech Synthesizer demo thread is here because Adam recorded the demo as a preservation artifact.

## Key threads

- [Copyright Status of 2068 ROMs](../threads/t/copyright-status-of-2068-roms-1003796.md) ([archive.org](https://archive.org/details/ts2068messages)) — Yahoo-era 2015–17 thread where Bruno gets Timex to declare all copyright-Timex documentation public domain and confirm no source/warehouse survived the early-2000s move — the legal foundation everything since rests on.
- [Timex Archive uploaded](../threads/t/timex-archive-uploaded-1002737.md) ([archive.org](https://archive.org/details/ts2068messages)) — Andrew Owen's 2010 dump of the entire WoS Timex archive (plus his new Interface II→Timex cart conversions) into the group's files area after the WoS project stalled — the Yahoo era's consolidation moment.
- [missing carts recreated](https://archive.org/details/ts2068messages) ([archive.org](https://archive.org/details/ts2068messages)) — Andrew Owen's 2011 reconstructions of carts that were never released or are lost (Swordfight, Penetrator, Budgeter, VU-File, VU-Calc) via DCK snapshots — preservation by recreation, not just digitization.
- [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) ([#2347 on groups.io](https://ts2068.groups.io/g/main/message/2347)) — Adam's flagship groups.io-era project, started 2022 from Ryan's loaned library tape and still active in 2026 (FW-TSUG-II WAVs now staged on Drive by Michael Hart) — best single thread for the modern workflow.
- [Archiving 'Timeblasters' by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) ([#3129 on groups.io](https://ts2068.groups.io/g/main/message/3129)) — Exemplar of the author-direct recovery model: Adam writes to Dan Tandberg, walks out of his garage sale with five Calliope tapes, then archives + disassembles them — work impossible in the Yahoo years when Dan was uncontacted.
- [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) ([#3424 on groups.io](https://ts2068.groups.io/g/main/message/3424)) — David's 2023 bulk-archiving weekend pulling Tech-Draw, Sprites 2068, Bob Swoger's QED and Zebra material off purchased tapes — also where Ryan introduces tape2wav as the rescue path when tzxtools can't decode a WAV.
- [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) ([#5436 on groups.io](https://ts2068.groups.io/g/main/message/5436)) — Multi-day deep dive on why FUSE will load a WAV that standalone tools choke on (its adaptive algorithm), with Ryan documenting the Audacity-then-FUSE-then-tape-header-utility rescue workflow that's become standard.
- [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) ([#2784 on groups.io](https://ts2068.groups.io/g/main/message/2784)) — Larry's discovery of Martin Vindahl's zx81-dat-tape-reader (frequency-based, 3.2 kHz detection instead of amplitude) — the tool that unlocks the otherwise unrecoverable ZX81 WAV case.
- [From Eric Johnson, by way of Jack Boatwright](../threads/t/from-eric-johnson-by-way-of-jack-boatwright-6541.md) ([#6541 on groups.io](https://ts2068.groups.io/g/main/message/6541)) — Jack — a Yahoo-era surplus-hardware lifeline since 2002 — loses most of his saved collection to a 2024 garage fire and ships the survivors (tapes, Oliger hardware, a -02 prototype 2068 board) to David. Clearest cross-era continuity thread.
- [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) ([#9137 on groups.io](https://ts2068.groups.io/g/main/message/9137)) — 2026 second-order use of the archive: David's WordPress plugin auto-describes ~1,000 archived 2068 programs from their BASIC source and renders them as a retro shareware catalog — what preservation enables once it's done.

## All threads (170)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Modems and Voice-Over-IP Lines](../threads/t/modems-and-voice-over-ip-lines-5281.md) 📎 | [84 💬](https://ts2068.groups.io/g/main/message/5281) | 2024-03-12 | Adam Trionfo |
| ⭐ [T/S 2068 Library Tape Archiving Process](../threads/t/t-s-2068-library-tape-archiving-process-2347.md) 📎 | [64 💬](https://ts2068.groups.io/g/main/message/2347) | 2026-05-22 | Adam Trionfo |
| ⭐ [Local Timex Users; was: I Have Unscanned Timex/Sinclair Books](../threads/t/local-timex-users-was-i-have-unscanned-timex-sinclair-books-87.md) 📎 | [56 💬](https://ts2068.groups.io/g/main/message/87) | 2022-06-07 | Adam Trionfo |
| ⭐ [Help me fix a file in The Crown?](../threads/t/help-me-fix-a-file-in-the-crown-5436.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/5436) | 2024-01-09 | Ryan Gray |
| ⭐ [Grimm’s Fairy Trails](../threads/t/grimm-s-fairy-trails-2700.md) [↳ #2754](https://ts2068.groups.io/g/main/message/2754) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/2700) | 2023-01-31 | Adam Trionfo |
| ⭐ [Demo Recording of Speech Synthesizer (2068)](../threads/t/demo-recording-of-speech-synthesizer-2068-1321.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/1321) | 2024-04-09 | Adam Trionfo |
| ⭐ [Archiving "Timeblasters" by Calliope Software](../threads/t/archiving-timeblasters-by-calliope-software-3129.md) 📎 | [37 💬](https://ts2068.groups.io/g/main/message/3129) | 2023-05-05 | Adam Trionfo |
| ⭐ [Archiving "Metagraphics" by Calliope Software](../threads/t/archiving-metagraphics-by-calliope-software-3128.md) 📎 | [35 💬](https://ts2068.groups.io/g/main/message/3128) | 2023-08-18 | Adam Trionfo |
| ⭐ [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| ⭐ [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-09 | Adam Trionfo |
| ⭐ [Archived "Starblasters" by Dan Tandberg](../threads/t/archived-starblasters-by-dan-tandberg-3061.md) 📎 | [27 💬](https://ts2068.groups.io/g/main/message/3061) | 2023-05-16 | Adam Trionfo |
| ⭐ [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/2784) | 2024-07-18 | larry lorenson |
| ⭐ [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-14 | Adam Trionfo |
| ⭐ [Adventures in .tap and .tzx](../threads/t/adventures-in-tap-and-tzx-2668.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2668) | 2023-01-20 | Adam Trionfo |
| ⭐ [A couple tapes for you to play around with](../threads/t/a-couple-tapes-for-you-to-play-around-with-2628.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/2628) | 2023-01-09 | David Anderson |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-04 | David Anderson |
| ⭐ [From Eric Johnson, by way of Jack Boatwright](../threads/t/from-eric-johnson-by-way-of-jack-boatwright-6541.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/6541) | 2024-05-16 | David Anderson |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [Timex Newsletter Achiving](../threads/t/timex-newsletter-achiving-1368.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/1368) | 2022-05-04 | Adam Trionfo |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-16 | Adam Trionfo |
| ⭐ [Tilez [from Ryan's old tapes]](../threads/t/tilez-from-ryan-s-old-tapes-2627.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/2627) | 2023-03-20 | Ryan Gray |
| ⭐ [Timex Archive uploaded](../threads/t/timex-archive-uploaded-1002737.md) | [14 💬](https://archive.org/details/ts2068messages) | 2011-04-07 | cheveron |
| ⭐ [Help with a wav file?](../threads/t/help-with-a-wav-file-3340.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/3340) | 2023-04-30 | Michael A. Druckenmiller |
| ⭐ [Typed in a 1K "Galaxian" game for fun tonight](../threads/t/typed-in-a-1k-galaxian-game-for-fun-tonight-7020.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7020) | 2024-09-16 | andy |
| ⭐ [Playing "Thief" by Ryan Gray](../threads/t/playing-thief-by-ryan-gray-2454.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2454) | 2022-12-18 | Adam Trionfo |
| ⭐ [Looks like I found the documentation for my Diagnostics Cartridge...](../threads/t/looks-like-i-found-the-documentation-for-my-diagnostics-cart-6591.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6591) | 2024-05-28 | Carl Miles |
| ⭐ [missing carts recreated](../threads/t/missing-carts-recreated-1002987.md) | [11 💬](https://archive.org/details/ts2068messages) | 2011-08-15 | cheveron |
| ⭐ [Where to download TS2068 programs?](../threads/t/where-to-download-ts2068-programs-1003822.md) | [10 💬](https://archive.org/details/ts2068messages) | 2015-12-23 | eebuckeye |
| ⭐ [ZX Appeal newsletters - scanned](../threads/t/zx-appeal-newsletters-scanned-1002531.md) | [9 💬](https://archive.org/details/ts2068messages) | 2010-03-03 | zxbruno |
| ⭐ [Do T/S 2068-Exclusive Type-In Games Exist? ;was: "Sorting TimexSinclair.com Prog](../threads/t/do-t-s-2068-exclusive-type-in-games-exist-was-sorting-timexs-7072.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7072) | 2024-09-27 | Adam Trionfo |
| ⭐ [50 Timex programs uploaded to groups.yahoo.com/group/ts2068/files/Software/](../threads/t/50-timex-programs-uploaded-to-groups-yahoo-com-group-ts2068--1000799.md) | [8 💬](https://archive.org/details/ts2068messages) | 2005-12-11 | Andrew Owen |
| ⭐ [Type-In Program Suggestions (Master List?)](../threads/t/type-in-program-suggestions-master-list-185.md) | [8 💬](https://ts2068.groups.io/g/main/message/185) | 2021-07-02 | Adam Trionfo |
| ⭐ [Ottawa-Hull usergroup newsletter indexed](../threads/t/ottawa-hull-usergroup-newsletter-indexed-135.md) | [8 💬](https://ts2068.groups.io/g/main/message/135) | 2021-07-01 | David Anderson |
| ⭐ [High resolution scans of SYNC available](../threads/t/high-resolution-scans-of-sync-available-8858.md) | [7 💬](https://ts2068.groups.io/g/main/message/8858) | 2025-12-29 | David Anderson |
| ⭐ [Timex literature and software preservation project?](../threads/t/timex-literature-and-software-preservation-project-1001353.md) | [7 💬](https://archive.org/details/ts2068messages) | 2007-08-31 | zxbruno |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [Help needed to prepare JPGs before creating PDFs](../threads/t/help-needed-to-prepare-jpgs-before-creating-pdfs-1002497.md) | [6 💬](https://archive.org/details/ts2068messages) | 2009-11-11 | zxbruno |
| ⭐ [A breakthrough!](../threads/t/a-breakthrough-3936.md) | [6 💬](https://ts2068.groups.io/g/main/message/3936) | 2023-06-30 | David Anderson |
| ⭐ [Digitizing T/S 2068 & ZX Spectrum Documentation](../threads/t/digitizing-t-s-2068-zx-spectrum-documentation-1000947.md) | [6 💬](https://archive.org/details/ts2068messages) | 2006-05-04 | hatulzabad |
| ⭐ [Example of using Audacity](../threads/t/example-of-using-audacity-2548.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2548) | 2023-01-19 | Richard Burt |
| ⭐ [tape2tap utility and Warajevo tape to tap utility -- help needed](../threads/t/tape2tap-utility-and-warajevo-tape-to-tap-utility-help-neede-1003187.md) | [5 💬](https://archive.org/details/ts2068messages) | 2012-03-13 | hatulzabad |
| ⭐ [I give you Space War and Star Trek](../threads/t/i-give-you-space-war-and-star-trek-2239.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/2239) | 2022-10-27 | David Anderson |
| ⭐ [Lattice of Coincidence](../threads/t/lattice-of-coincidence-5847.md) | [5 💬](https://ts2068.groups.io/g/main/message/5847) | 2024-02-05 | David Anderson |
| ⭐ [Another book being scanned](../threads/t/another-book-being-scanned-1002632.md) | [5 💬](https://archive.org/details/ts2068messages) | 2010-04-09 | zxbruno |
| ⭐ [Rescuing 'The Crown'](../threads/t/rescuing-the-crown-4932.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4932) | 2023-11-22 | Jon |
| ⭐ [WAV to TAP](../threads/t/wav-to-tap-1031.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/1031) | 2022-03-21 | David Anderson |
| ⭐ [More 2068 programs](../threads/t/more-2068-programs-896.md) | [5 💬](https://ts2068.groups.io/g/main/message/896) | 2022-03-03 | David Anderson |
| ⭐ [MSCRIPT [From Ryan's old tapes]](../threads/t/mscript-from-ryan-s-old-tapes-2544.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2544) | 2022-12-27 | Adam Trionfo |
| ⭐ [New .TZX of Timex utilities](../threads/t/new-tzx-of-timex-utilities-1002016.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-12-10 | zxbruno |
| ⭐ [Kio's Sinclair ZX Computers Archive](../threads/t/kio-s-sinclair-zx-computers-archive-4620.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4620) | 2023-11-01 | Ryan Gray |
| ⭐ [Program Preservation: was; Re: Awesome TS 2068 Music!‏](../threads/t/program-preservation-was-re-awesome-ts-2068-music-1001432.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-01-07 | Luis Alberto D'Ardis |
| ⭐ [Software Collection](../threads/t/software-collection-7582.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7582) | 2025-01-22 | Jackson |
| ⭐ [Larken disk imaging is complete!](../threads/t/larken-disk-imaging-is-complete-3659.md) | [4 💬](https://ts2068.groups.io/g/main/message/3659) | 2023-05-30 | David Anderson |
| ⭐ [ZX81 tape conversion walkthrough](../threads/t/zx81-tape-conversion-walkthrough-7294.md) | [4 💬](https://ts2068.groups.io/g/main/message/7294) | 2024-11-13 | Tim H |
| ⭐ [OCRed version of the user guide](../threads/t/ocred-version-of-the-user-guide-1002759.md) | [3 💬](https://archive.org/details/ts2068messages) | 2010-11-17 | cheveron |
| ⭐ [New uploads to Archive.org](../threads/t/new-uploads-to-archive-org-1643.md) | [3 💬](https://ts2068.groups.io/g/main/message/1643) | 2022-06-19 | David Anderson |
| ⭐ [New additions to archive.org](../threads/t/new-additions-to-archive-org-1440.md) | [3 💬](https://ts2068.groups.io/g/main/message/1440) | 2022-05-12 | David Anderson |
| ⭐ [Larken 5 1/4 disk images from Bob Swoger](../threads/t/larken-5-1-4-disk-images-from-bob-swoger-3658.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3658) | 2023-06-01 | David Anderson |
| ⭐ [TAPir program](../threads/t/tapir-program-7309.md) | [3 💬](https://ts2068.groups.io/g/main/message/7309) | 2024-11-15 | Ricardo Calcagno |
| ⭐ [Another Claude story](../threads/t/another-claude-story-9162.md) | [2 💬](https://ts2068.groups.io/g/main/message/9162) | 2026-04-02 | David Anderson |
| ⭐ [Yet another Timex Sinclair newsletters](../threads/t/yet-another-timex-sinclair-newsletters-1575.md) | [2 💬](https://ts2068.groups.io/g/main/message/1575) | 2022-06-10 | François Lanciault |
| ⭐ [Scanning/uploading since late April](../threads/t/scanning-uploading-since-late-april-3657.md) | [2 💬](https://ts2068.groups.io/g/main/message/3657) | 2023-05-30 | David Anderson |
| ⭐ A new(er) TAP to Cart conversion tool | [1 💬](https://ts2068.groups.io/g/main/message/9494) | 2026-06-13 | David Anderson |
| ⭐ ZX81/TS1000 tape archive | [1 💬](https://ts2068.groups.io/g/main/message/3269) | 2023-04-22 | David Anderson |
| ⭐ List of CATS tapes | [1 💬](https://ts2068.groups.io/g/main/message/2781) | 2023-01-31 | David Anderson |
| ⭐ [LARKEN Diskette to TAP  File Port Utility](../threads/t/larken-diskette-to-tap-file-port-utility-1000529.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-09-27 | hatulzabad |
| ⭐ A "behind the scenes" view of TS 2068 development | [1 💬](https://ts2068.groups.io/g/main/message/8796) | 2025-11-29 | David Anderson |
| ⭐ [Window by David Ellis](../threads/t/window-by-david-ellis-4015.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4015) | 2023-07-15 | David Anderson |
| ⭐ Books, magazines, newsletters, software available on Google Drive | [1 💬](https://ts2068.groups.io/g/main/message/7234) | 2024-10-19 | David Anderson |
| [Zebra Systems Videos Posted](../threads/t/zebra-systems-videos-posted-1001981.md) | [28 💬](https://archive.org/details/ts2068messages) | 2008-12-13 | Timex |
| [An American museum?](../threads/t/an-american-museum-6863.md) | [27 💬](https://ts2068.groups.io/g/main/message/6863) | 2024-08-19 | David Anderson |
| [HAM License?](../threads/t/ham-license-5419.md) 📎 | [22 💬](https://ts2068.groups.io/g/main/message/5419) | 2024-01-30 | Adam Trionfo |
| [Does Anyone Own "Creative Games for the Timex Sinclair 2068?"](../threads/t/does-anyone-own-creative-games-for-the-timex-sinclair-2068-1441.md) 📎 | [19 💬](https://ts2068.groups.io/g/main/message/1441) | 2022-05-17 | Adam Trionfo |
| [Storage reaching capacity](../threads/t/storage-reaching-capacity-3752.md) | [15 💬](https://ts2068.groups.io/g/main/message/3752) | 2023-06-22 | Michael A. Druckenmiller |
| [Multi-Draw 2068 - How to Use it?](../threads/t/multi-draw-2068-how-to-use-it-909.md) [↳ #927](https://ts2068.groups.io/g/main/message/927) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/909) | 2022-03-04 | Adam Trionfo |
| [2068 Software](../threads/t/2068-software-1000128.md) | [12 💬](https://archive.org/details/ts2068messages) | 2002-11-22 | Edwin Krampitz, Jr. |
| [Archive.org hacked and down.](../threads/t/archive-org-hacked-and-down-7189.md) | [12 💬](https://ts2068.groups.io/g/main/message/7189) | 2024-10-24 | David Anderson |
| [Copyright Status of 2068 ROMs](../threads/t/copyright-status-of-2068-roms-1003796.md) | [11 💬](https://archive.org/details/ts2068messages) | 2017-03-31 | jburrell7 |
| [RLEs from the Chicago Area Timex Sinclair User Group](../threads/t/rles-from-the-chicago-area-timex-sinclair-user-group-6774.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6774) | 2024-07-20 | Adam Trionfo |
| [ts2068 compilation of programs run without emulator](../threads/t/ts2068-compilation-of-programs-run-without-emulator-1003534.md) 📎 | [11 💬](https://archive.org/details/ts2068messages) | 2014-01-26 | Chris Raynak |
| [Loading video games from vinyl records \| ZX Spectrum Thompson Twins Adventure G](../threads/t/loading-video-games-from-vinyl-records-zx-spectrum-thompson--6549.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6549) | 2024-05-20 | Adam Trionfo |
| ["Chroma Soft" for T/S 1000: A Review from 1987](../threads/t/chroma-soft-for-t-s-1000-a-review-from-1987-6242.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6242) | 2024-03-06 | Adam Trionfo |
| [Possible lost software found?](../threads/t/possible-lost-software-found-1002581.md) | [9 💬](https://archive.org/details/ts2068messages) | 2010-03-29 | zxbruno |
| [Archiving: "More or Less" by Paul Bingham - Is it Archived?](../threads/t/archiving-more-or-less-by-paul-bingham-is-it-archived-931.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/931) | 2022-03-14 | Adam Trionfo |
| [Archiving "Mazeball" by Calliope Software](../threads/t/archiving-mazeball-by-calliope-software-3155.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3155) | 2023-04-19 | Adam Trionfo |
| [Composite to VGA adapter?](../threads/t/composite-to-vga-adapter-1003057.md) [↳](../threads/t/composite-to-vga-adapter-1003057.md) | [8 💬](https://archive.org/details/ts2068messages) | 2011-11-07 | David |
| [ZX Spectrum Software Catalog](../threads/t/zx-spectrum-software-catalog-1392.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/1392) | 2022-05-04 | Jeff Mazur |
| [Out of Curiosity - TS 2068 Peripheral](../threads/t/out-of-curiosity-ts-2068-peripheral-7109.md) | [7 💬](https://ts2068.groups.io/g/main/message/7109) | 2024-10-02 | Thomas Hynes |
| [Link with 81 hires games](../threads/t/link-with-81-hires-games-6854.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/6854) | 2024-08-09 | Adam Trionfo |
| [Twister Boards - good news](../threads/t/twister-boards-good-news-1003021.md) [↳](../threads/t/twister-boards-good-news-1003021.md) | [7 💬](https://archive.org/details/ts2068messages) | 2011-08-26 | zxspectrum128 |
| [Scanning books](../threads/t/scanning-books-1001750.md) | [7 💬](https://archive.org/details/ts2068messages) | 2008-03-07 | Adam Trionfo |
| [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| [2026 TS Calendar](../threads/t/2026-ts-calendar-8907.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/8907) | 2026-01-07 | Ryan Gray |
| [PG Offline Export Options](../threads/t/pg-offline-export-options-1106.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1106) | 2022-03-29 | Adam Trionfo |
| [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [Before I upload this](../threads/t/before-i-upload-this-1001869.md) | [6 💬](https://archive.org/details/ts2068messages) | 2008-06-04 | zxbruno |
| [Halley's Comet](../threads/t/halley-s-comet-4155.md) [↳ #4174](https://ts2068.groups.io/g/main/message/4174) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/4155) | 2023-08-25 | David Anderson |
| [books listed on the site](../threads/t/books-listed-on-the-site-3614.md) | [6 💬](https://ts2068.groups.io/g/main/message/3614) | 2023-05-25 | David Anderson |
| [Permissions obtained to share Timex material online](../threads/t/permissions-obtained-to-share-timex-material-online-1002418.md) | [5 💬](https://archive.org/details/ts2068messages) | 2009-08-13 | zxbruno |
| [Started scanning another TS book](../threads/t/started-scanning-another-ts-book-1001770.md) | [5 💬](https://archive.org/details/ts2068messages) | 2008-03-19 | Adam Trionfo |
| [TAP to MP3 or WAV](../threads/t/tap-to-mp3-or-wav-4120.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/4120) | 2023-08-14 | Michael A. Druckenmiller |
| [How to load .tzx files to Timex 2068](../threads/t/how-to-load-tzx-files-to-timex-2068-561.md) | [5 💬](https://ts2068.groups.io/g/main/message/561) | 2021-12-15 | Willie Jones |
| [A new program …](../threads/t/a-new-program-3409.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3409) | 2023-05-08 | David Anderson |
| [Recovering tape programs](../threads/t/recovering-tape-programs-7002.md) | [4 💬](https://ts2068.groups.io/g/main/message/7002) | 2024-09-12 | larry lorenson |
| [Email Still FUBAR'ed So Oh David!!](../threads/t/email-still-fubar-ed-so-oh-david-6518.md) | [4 💬](https://ts2068.groups.io/g/main/message/6518) | 2024-05-22 | Paul Holmgren |
| [Fundraising to support preserving our history](../threads/t/fundraising-to-support-preserving-our-history-2439.md) | [4 💬](https://ts2068.groups.io/g/main/message/2439) | 2022-12-09 | David Anderson |
| [BBS Newsletters Archive Progress](../threads/t/bbs-newsletters-archive-progress-6027.md) | [4 💬](https://ts2068.groups.io/g/main/message/6027) | 2024-02-12 | David Anderson |
| [User group newsletters Info sought](../threads/t/user-group-newsletters-info-sought-7711.md) | [4 💬](https://ts2068.groups.io/g/main/message/7711) | 2025-02-18 | Paul Holmgren |
| [Archived Programs for "30 Music Programs" Book?](../threads/t/archived-programs-for-30-music-programs-book-718.md) | [4 💬](https://ts2068.groups.io/g/main/message/718) | 2022-02-07 | Adam Trionfo |
| [New TS2068 Site - Lots of Software](../threads/t/new-ts2068-site-lots-of-software-1000879.md) | [3 💬](https://archive.org/details/ts2068messages) | 2006-02-06 | Paulo Leite |
| [New magazines/newsletters on archive.org](../threads/t/new-magazines-newsletters-on-archive-org-1003739.md) | [3 💬](https://archive.org/details/ts2068messages) | 2015-08-31 | david |
| [TS2068 archive](../threads/t/ts2068-archive-1000566.md) | [3 💬](https://archive.org/details/ts2068messages) | 2004-12-07 | Andrew Owen |
| [T/S 2068 / Spectrum Software List; was: "Re: hello I'm using the google translat](../threads/t/t-s-2068-spectrum-software-list-was-re-hello-i-m-using-the-g-1003181.md) | [3 💬](https://archive.org/details/ts2068messages) | 2012-02-09 | Adam Trionfo |
| [Graph-All (Ryan's tape archiving)](../threads/t/graph-all-ryan-s-tape-archiving-2462.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2462) | 2022-12-12 | Ryan Gray |
| [Big tape collection on eBay](../threads/t/big-tape-collection-on-ebay-2430.md) | [3 💬](https://ts2068.groups.io/g/main/message/2430) | 2022-12-08 | David Anderson |
| [FDD disks successfully imaged](../threads/t/fdd-disks-successfully-imaged-2220.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2220) | 2022-10-25 | David Anderson |
| [Unknown tape format?](../threads/t/unknown-tape-format-8741.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8741) | 2025-11-12 | Jackson |
| [Books for Scanning?](../threads/t/books-for-scanning-1002717.md) | [3 💬](https://archive.org/details/ts2068messages) | 2010-07-06 | Adam Trionfo |
| [Capital Area Timex Sinclair (CATS) User Group membership file ca 1988](../threads/t/capital-area-timex-sinclair-cats-user-group-membership-file--8284.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8284) | 2025-07-13 | David Anderson |
| [Synchro-Sette Tapes?](../threads/t/synchro-sette-tapes-1565.md) | [3 💬](https://ts2068.groups.io/g/main/message/1565) | 2022-06-09 | Adam Trionfo |
| [Update: Official World of Spectrum Timex Archive](../threads/t/update-official-world-of-spectrum-timex-archive-1002256.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-04-22 | cheveron |
| [TS-2068 /1000 Files (PDF's) of Hardware](../threads/t/ts-2068-1000-files-pdf-s-of-hardware-1001651.md) | [3 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Neil |
| [Scanning Timex Books](../threads/t/scanning-timex-books-1001720.md) | [3 💬](https://archive.org/details/ts2068messages) | 2008-03-05 | Adam Trionfo |
| [Using CDs for the TS computers.](../threads/t/using-cds-for-the-ts-computers-7908.md) | [3 💬](https://ts2068.groups.io/g/main/message/7908) | 2025-04-01 | Christian Mann |
| [Thank You Paul and John](../threads/t/thank-you-paul-and-john-3577.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/3577) | 2023-05-19 | David Anderson |
| [Audio digitizing programs?](../threads/t/audio-digitizing-programs-8.md) | [3 💬](https://ts2068.groups.io/g/main/message/8) | 2020-08-08 | David Ellis |
| [Added new scanned magazines to Archive.org](../threads/t/added-new-scanned-magazines-to-archive-org-1003847.md) | [2 💬](https://archive.org/details/ts2068messages) | 2016-02-28 | david |
| [Metagraphics and Timeblasters](../threads/t/metagraphics-and-timeblasters-3142.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/3142) | 2023-04-16 | David Anderson |
| [TS2068 software/timexsinclair.org](../threads/t/ts2068-software-timexsinclair-org-1000567.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-12-06 | Andrew Owen |
| [It is finished*](../threads/t/it-is-finished-2103.md) | [2 💬](https://ts2068.groups.io/g/main/message/2103) | 2022-10-09 | David Anderson |
| [A brief update](../threads/t/a-brief-update-2013.md) | [2 💬](https://ts2068.groups.io/g/main/message/2013) | 2022-09-22 | David Anderson |
| [118 Timex Programs on a 60-Minutes Tape?](../threads/t/118-timex-programs-on-a-60-minutes-tape-1864.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1864) | 2022-08-17 | Adam Trionfo |
| [Library Disks for LIST User Group?](../threads/t/library-disks-for-list-user-group-1849.md) | [2 💬](https://ts2068.groups.io/g/main/message/1849) | 2022-08-08 | Adam Trionfo |
| [Downloads for the Timex Sinclair 2068](../threads/t/downloads-for-the-timex-sinclair-2068-1000172.md) | [2 💬](https://archive.org/details/ts2068messages) | 2003-02-15 | grey_six |
| [Some newsletter scans](../threads/t/some-newsletter-scans-1002406.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-08-09 | zxbruno |
| ['TS2068 Treasures' is Back](../threads/t/ts2068-treasures-is-back-1002317.md) | [2 💬](https://archive.org/details/ts2068messages) | 2009-06-15 | Paulo Leite |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-17 | qwertyfan2000 |
| [Received 10 New Cassette Tapes and pulled-out Tape Recorder](../threads/t/received-10-new-cassette-tapes-and-pulled-out-tape-recorder-1040.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1040) | 2022-03-18 | Adam Trionfo |
| [Scanning Timex Books‏](../threads/t/scanning-timex-books-1001749.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-03-07 | Adam Trionfo |
| [I found this old TS2068 tape...](../threads/t/i-found-this-old-ts2068-tape-1001335.md) | [2 💬](https://archive.org/details/ts2068messages) | 2007-08-07 | zxbruno |
| [New books uploaded to archive.org](../threads/t/new-books-uploaded-to-archive-org-3641.md) | [2 💬](https://ts2068.groups.io/g/main/message/3641) | 2023-05-27 | David Anderson |
| [TS 1000 related video playlist on YouTube](../threads/t/ts-1000-related-video-playlist-on-youtube-3295.md) | [2 💬](https://ts2068.groups.io/g/main/message/3295) | 2023-05-22 | David Anderson |
| ["Mathematically-Minded" Tape?](../threads/t/mathematically-minded-tape-3378.md) | [2 💬](https://ts2068.groups.io/g/main/message/3378) | 2023-05-03 | Adam Trionfo |
| convert p /tzx file to wav zx81 | [1 💬](https://ts2068.groups.io/g/main/message/3272) | 2023-04-23 | larry lorenson |
| Calliope Software/Dan Tandberg Copyrighted Material | [1 💬](https://ts2068.groups.io/g/main/message/3161) | 2023-04-18 | Adam Trionfo |
| [First tape converted](../threads/t/first-tape-converted-6856.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6856) | 2024-07-27 | Joe VandeZande |
| [Updating Lunter's Tape to PC Interface](../threads/t/updating-lunter-s-tape-to-pc-interface-1003599.md) | [1 💬](https://archive.org/details/ts2068messages) | 2014-12-12 | hatulzabad |
| Cassettes and Cartridges Archiving | [1 💬](https://ts2068.groups.io/g/main/message/2828) | 2023-02-16 | John Mobley |
| [Looking for Conquest by Lloyd Dreger](../threads/t/looking-for-conquest-by-lloyd-dreger-9073.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9073) | 2026-03-12 | David Anderson |
| Tape Archiving Ideas? | [1 💬](https://ts2068.groups.io/g/main/message/2659) | 2023-01-16 | Adam Trionfo |
| [World of Spectrum now has a Timex Archive](../threads/t/world-of-spectrum-now-has-a-timex-archive-1002769.md) | [1 💬](https://archive.org/details/ts2068messages) | 2010-11-30 | cheveron |
| [Software Scans](../threads/t/software-scans-1000177.md) | [1 💬](https://archive.org/details/ts2068messages) | 2003-02-24 | jboatno41 |
| [timexsinclair.org moved servers...](../threads/t/timexsinclair-org-moved-servers-1002307.md) | [1 💬](https://archive.org/details/ts2068messages) | 2009-06-09 | Louis Florit |
| [(4) Some digital music for pure Timex 2048 (the TAP file)](../threads/t/4-some-digital-music-for-pure-timex-2048-the-tap-file-1002155.md) | [1 💬](https://archive.org/details/ts2068messages) | 2009-03-31 | Fghbdh Dfudytbutyubyt |
| [Blank Cassette Tapes used by Jacob Bullock](../threads/t/blank-cassette-tapes-used-by-jacob-bullock-1014.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/1014) | 2022-03-13 | Adam Trionfo |
| [Help with "Crater 2068 - 2A" was: Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/help-with-crater-2068-2a-was-archived-2068-crater-2b-by-paul-953.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/953) | 2022-03-08 | Adam Trionfo |
| [Archived "2068 Crater - 2B" By Paul Bingman](../threads/t/archived-2068-crater-2b-by-paul-bingman-939.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/939) | 2022-03-04 | Adam Trionfo |
| [Eleven T/S 2068 Book Covers (Front and Back) Scanned and Uploaded](../threads/t/eleven-t-s-2068-book-covers-front-and-back-scanned-and-uploa-1001697.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-02-23 | Adam Trionfo |
| ["Tantalizing Games" Book Cover Scans Uploaded](../threads/t/tantalizing-games-book-cover-scans-uploaded-1001696.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-02-22 | Adam Trionfo |
| Andertone email list | [1 💬](https://ts2068.groups.io/g/main/message/3730) | 2023-06-06 | David Anderson |
| [Data Expansion Forth Worth Newsletter, vol. 3, no. 9 (Audio Comments)](../threads/t/data-expansion-forth-worth-newsletter-vol-3-no-9-audio-comme-3653.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3653) | 2023-05-27 | Adam Trionfo |
| QZX Magazine | [1 💬](https://ts2068.groups.io/g/main/message/3604) | 2023-05-22 | Paul Anderson |
| [Byte Power Tape Magazine (Fall 1987)](../threads/t/byte-power-tape-magazine-fall-1987-3440.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3440) | 2023-05-08 | Adam Trionfo |
| [From a parallel universe](../threads/t/from-a-parallel-universe-2054.md) | [6 💬](https://ts2068.groups.io/g/main/message/2054) | 2022-10-02 | David Anderson |
| [New files uploaded](../threads/t/new-files-uploaded-1002245.md) | [5 💬](https://archive.org/details/ts2068messages) | 2009-04-20 | hernyman2001 |
| [www.timexsinclair.org: Time for a site upgrade?](../threads/t/www-timexsinclair-org-time-for-a-site-upgrade-1001336.md) | [3 💬](https://archive.org/details/ts2068messages) | 2007-08-07 | Louis Florit |
| [Added "Star Wahs" by Dale from Astrogames' Tape A3.](../threads/t/added-star-wahs-by-dale-from-astrogames-tape-a3-2870.md) | [2 💬](https://ts2068.groups.io/g/main/message/2870) | 2023-02-22 | Adam Trionfo |
| [Attn: Paulo Leite re:TS2068 treasures page](../threads/t/attn-paulo-leite-re-ts2068-treasures-page-1002514.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-01-12 | zxbruno |
| [Moon Unit calling Thin Muffin](../threads/t/moon-unit-calling-thin-muffin-3991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3991) | 2023-07-08 | David Anderson |