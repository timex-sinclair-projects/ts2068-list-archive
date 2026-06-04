# Disk & floppy systems (Larken, AERCO, Oliger)

*Floppy/disk systems and interfaces — Larken, AERCO, Oliger, Zebra FDD, disk drives and their DOSes.*

**58 threads · 381 messages · 2021-08-21 → 2026-06-03**

The TS2068 never had a single official floppy system, so the group's disk discussions revolve around a handful of competing 1980s homebrew/kit interfaces: **John Oliger's JLO** (with MAXDOS), **Larken** (LKDOS, plus the Larken 256K RAMdisk), **AERCO**, the **Timex/Zebra FDD3000** (running TOS, the Timex Operating System, on 3" Hitachi disks), and the older A&J Microdrive (wafer/stringy-floppy) tapes. A recurring newcomer question — "which disk system should I use and what's emulated?" — has a settled answer: there is **no disk-system emulator for the 2068 except FDD3000 under FUSE**, JLO DOS was supplied on a cartridge, and Larken DOS could uniquely drive Larken, Oliger, or AERCO hardware. David Anderson's timexsinclair.com "Disk Drive Systems and Mass Storage" pages and his Larken document scans on archive.org (archive.org/details/larken) are the standard starting references.

The biggest practical thread is **preservation**: David Anderson has been imaging large donated collections (Bob Swoger's ~200 Larken 5.25" disks via John Mobley; Paul Anderson's "Flip 'n' File" of Larken disks; Joe VandeZande's Zebra 3" disks) using a **Greaseweazle** flux reader. The group figured out the workflow over time: early on it produced huge 20MB SCP flux images that then needed multi-step conversion, but a Greaseweazle CLI upgrade let David image straight to compact ~380–400K raw .img byte streams, dramatically speeding things up. He then learned Python to write parsers that decode the JLO and Larken directory structures directly from disk images (e.g. working out Oliger's cylinder/offset directory math in the "Math help" thread), and extracted programs are uploaded to archive.org (zebra-fdd-disk-images, ts2068-software). For Zebra/TOS disks, the **TOMATO** command-line utility (from the FDD emulator site) can convert a TOS disk to a TAP file, though it can choke on hidden files or bad directory sectors.

On the **hardware** side, the consensus is that all these interfaces are rare, often kit-built (interface board + user-supplied drive, cables, enclosure, and power supply). **Willie Jones** has reverse-engineered and now sells **JLO clone boards** (A & B boards, plus a modified JLO printer board) on eBay, with help from Ralph McCrum — the practical answer for anyone who wants working Oliger hardware today. Common repair pitfalls surfaced: corroded Western Digital floppy-controller chips on Larken boards (symptom: drive spins continuously on power-up as if the cable were reversed), and the perennial unmarked-cable problem (which end is the red-stripe/Line 1 on JLO and Larken interfaces). Carl Miles has begun a project cloning the ZX Interface 1 (plus Wes Brzozowski's Interface Zero circuitry and David's Spectrum-ROM switcher) to get Sinclair Microdrives running on a 2068.

Still-open or limited items: there is no native 2068 disk emulation beyond FDD3000/FUSE; the **TS-Pico does not work with cartridges** (likely unsolvable due to missing control lines on the 2068 edge connector) and its printer support was a work-in-progress, though the Pico can coexist with a JLO system and you can quiet it with SAVE "tpi:tape". A&J Microdrive wafers are essentially unobtainable and the surviving media usually flakes apart. Sourcing 5.25"/3" drives and loaner 3" TOS disks for imaging remains an ongoing community ask.

## Key threads

- [Timex Disk Systems Overview?](https://ts2068.groups.io/g/main/message/942) ([#942 on groups.io](https://ts2068.groups.io/g/main/message/942)) — The best newcomer primer: lays out the competing JLO/Larken/AERCO/FDD3000 systems, confirms only FDD3000 is emulated (FUSE), and points to the timexsinclair.com mass-storage reference pages.
- [Zebra FDD 3" disk images](https://ts2068.groups.io/g/main/message/1153) ([#1153 on groups.io](https://ts2068.groups.io/g/main/message/1153)) — Documents the Greaseweazle/CPCDiskXP imaging of Zebra TOS disks and the TOMATO utility for converting TOS disks to TAP — the practical preservation workflow for 3" media.
- [A breakthrough!](https://ts2068.groups.io/g/main/message/916) ([#916 on groups.io](https://ts2068.groups.io/g/main/message/916)) — Marks the turning point where a Greaseweazle CLI upgrade enabled direct ~400K .img captures instead of 20MB flux files, making disk preservation fast and repeatable.
- [JLO Disk Boards & Printer Board](https://ts2068.groups.io/g/main/message/517) ([#517 on groups.io](https://ts2068.groups.io/g/main/message/517)) — Willie Jones's cloned JLO floppy and printer boards (sold on eBay) — the main way to obtain working Oliger disk hardware today.
- [Larken 256K RamDisk](https://ts2068.groups.io/g/main/message/1265) ([#1265 on groups.io](https://ts2068.groups.io/g/main/message/1265)) — Central reference thread for the Larken RAMdisk, its confusing schematic/edge-connector, and shared user experience and scans.
- [Math help, please :)](https://ts2068.groups.io/g/main/message/864) ([#864 on groups.io](https://ts2068.groups.io/g/main/message/864)) — Shows the group reverse-engineering John Oliger DOS's directory-entry structure (cylinder base + offset math) to parse files directly out of disk images.
- [Larken System Software](https://ts2068.groups.io/g/main/message/1412) ([#1412 on groups.io](https://ts2068.groups.io/g/main/message/1412)) — Captures the recurring hunt for Larken DOS/utility software and a key repair clue: corroded Western Digital controller chips causing the drive-spin-on-power-up fault.
- [TS-Pico](https://ts2068.groups.io/g/main/message/735) ([#735 on groups.io](https://ts2068.groups.io/g/main/message/735)) — Clarifies TS-Pico limits with disk/cartridge/printer setups — cartridge support likely unsolvable, but the Pico can coexist with a JLO system and be silenced via SAVE "tpi:tape".

## All threads (58)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [TS2068 Repairs Dec 2023 -- Ian's Machine and Ryan's two TS2068 machines](../threads/t/ts2068-repairs-dec-2023-ian-s-machine-and-ryan-s-two-ts2068--5242.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/5242) | 2024-01-07 | Carl Miles |
| ⭐ [I Got My Spectrum divMMC Today!](../threads/t/i-got-my-spectrum-divmmc-today-639.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/639) | 2022-01-30 | Adam Trionfo |
| ⭐ [zx81 tape recovery](../threads/t/zx81-tape-recovery-2784.md) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/2784) | 2024-07-19 | larry lorenson |
| ⭐ [I am trying to setup a Sinclair ZX-80 and I need a little help](../threads/t/i-am-trying-to-setup-a-sinclair-zx-80-and-i-need-a-little-he-2885.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/2885) | 2023-02-27 | John Mobley |
| ⭐ [Help with Androids 2764 and EPROM cart; was Convert Dock File to BIN File?](../threads/t/help-with-androids-2764-and-eprom-cart-was-convert-dock-file-593.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/593) | 2022-01-04 | Adam Trionfo |
| ⭐ [Typed in a 1K "Galaxian" game for fun tonight](../threads/t/typed-in-a-1k-galaxian-game-for-fun-tonight-7020.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/7020) | 2024-09-17 | andy |
| ⭐ [Time Machine 2068](../threads/t/time-machine-2068-3735.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3735) | 2023-06-07 | David Anderson |
| ⭐ [new T/S 2068 owner](../threads/t/new-t-s-2068-owner-3934.md) | [7 💬](https://ts2068.groups.io/g/main/message/3934) | 2023-06-30 | Floppy Days Podcast - Ra |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [ZX 81 Keyboard on Ebay](../threads/t/zx-81-keyboard-on-ebay-4511.md) | [7 💬](https://ts2068.groups.io/g/main/message/4511) | 2023-10-23 | *** |
| ⭐ [Don Lancaster](../threads/t/don-lancaster-3929.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/3929) | 2023-07-01 | David Anderson |
| ⭐ [50 Years of Text Games](../threads/t/50-years-of-text-games-1698.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/1698) | 2022-06-30 | David Anderson |
| ⭐ [Book "Introducing Timex Sinclair 2000 Machine Code" by Ian Robertson Sinclair, I](../threads/t/book-introducing-timex-sinclair-2000-machine-code-by-ian-rob-4113.md) | [4 💬](https://ts2068.groups.io/g/main/message/4113) | 2023-08-13 | qwertyfan2000 |
| ⭐ [Timex Sinclair BASIC Interpreter](../threads/t/timex-sinclair-basic-interpreter-2295.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/2295) | 2022-11-06 | tbaaron |
| ⭐ [Unknown tape format?](../threads/t/unknown-tape-format-8741.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8741) | 2025-11-12 | Jackson |
| ⭐ [New uploads to Archive.org](../threads/t/new-uploads-to-archive-org-1643.md) | [3 💬](https://ts2068.groups.io/g/main/message/1643) | 2022-06-20 | David Anderson |
| ⭐ [Latest meeting now on YouTube](../threads/t/latest-meeting-now-on-youtube-662.md) | [2 💬](https://ts2068.groups.io/g/main/message/662) | 2022-01-18 | David Anderson |
| ⭐ [I Bound Two Timex Reference Books](../threads/t/i-bound-two-timex-reference-books-2247.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2247) | 2022-10-28 | Adam Trionfo |
| ⭐ [Scanning/uploading since late April](../threads/t/scanning-uploading-since-late-april-3657.md) | [2 💬](https://ts2068.groups.io/g/main/message/3657) | 2023-05-30 | David Anderson |
| ⭐ [The TENET network](../threads/t/the-tenet-network-7269.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7269) | 2024-10-29 | David Anderson |
| ⭐ Talking to an AI about a Classic Game Console or Computer | [1 💬](https://ts2068.groups.io/g/main/message/2415) | 2022-12-06 | Adam Trionfo |
| ⭐ TS Online User Group Meeting Sunday August 18 | [1 💬](https://ts2068.groups.io/g/main/message/6934) | 2024-08-16 | David Anderson |
| ⭐ Call for meeting topics: Monday, April 3 meeting | [1 💬](https://ts2068.groups.io/g/main/message/3050) | 2023-03-28 | David Anderson |
| ⭐ ZIP Files may be a big security issue | [1 💬](https://ts2068.groups.io/g/main/message/3761) | 2023-06-09 | John Mobley |
| ⭐ [TS 1500 in Boston](../threads/t/ts-1500-in-boston-4249.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4249) | 2023-09-05 | David Anderson |
| ⭐ Reminder: Timex/Sinclair Online User Group Meeting Monday August 7 | [1 💬](https://ts2068.groups.io/g/main/message/4104) | 2023-08-06 | David Anderson |
| [Question about TS-Pico](../threads/t/question-about-ts-pico-4981.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4981) | 2023-11-28 | Ricardo Calcagno |
| [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) [↳ #1010](https://ts2068.groups.io/g/main/message/1010) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-15 | Adam Trionfo |
| [My review of the Willie Jones 2068 JLO disk system clone](../threads/t/my-review-of-the-willie-jones-2068-jlo-disk-system-clone-7242.md) | [19 💬](https://ts2068.groups.io/g/main/message/7242) | 2024-10-27 | RichJ |
| [Thoughts on a magazine?](../threads/t/thoughts-on-a-magazine-493.md) | [11 💬](https://ts2068.groups.io/g/main/message/493) | 2021-12-02 | David Anderson |
| [Elite without Lens Lock Tech?](../threads/t/elite-without-lens-lock-tech-798.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/798) | 2022-02-22 | Adam Trionfo |
| [How to break out of VU-File to redirect to SDcard?](../threads/t/how-to-break-out-of-vu-file-to-redirect-to-sdcard-5095.md) [↳ #5091](https://ts2068.groups.io/g/main/message/5091) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5095) | 2023-12-06 | Ryan Gray |
| [TS1500 and 16k RAM pack](../threads/t/ts1500-and-16k-ram-pack-3517.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3517) | 2023-05-16 | Ryan Gray |
| [Those Russian Sinclair Computers](../threads/t/those-russian-sinclair-computers-838.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/838) | 2022-02-24 | Adam Trionfo |
| [2068 Basic compiler / Assembler](../threads/t/2068-basic-compiler-assembler-663.md) | [7 💬](https://ts2068.groups.io/g/main/message/663) | 2022-01-18 | Willie Jones |
| [Serial Port Works](../threads/t/serial-port-works-4023.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4023) | 2023-07-18 | kevin.personal |
| [TS2068 FujiNet](../threads/t/ts2068-fujinet-1328.md) | [7 💬](https://ts2068.groups.io/g/main/message/1328) | 2022-04-30 | thatoldnerd |
| [Battery powering a TS2068?](../threads/t/battery-powering-a-ts2068-3467.md) | [7 💬](https://ts2068.groups.io/g/main/message/3467) | 2023-05-12 | Michael A. Druckenmiller |
| [VCFSW reflections](../threads/t/vcfsw-reflections-9451.md) 📎 | [5 💬](https://ts2068.groups.io/g/main/message/9451) | 2026-06-03 | Floppy Days Podcast - Ra |
| [Sinclair BASIC question](../threads/t/sinclair-basic-question-5805.md) | [5 💬](https://ts2068.groups.io/g/main/message/5805) | 2024-01-29 | Ricardo Calcagno |
| [Emulator keyboard](../threads/t/emulator-keyboard-2209.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2209) | 2022-10-25 | Ryan Gray |
| [Wish to Purchase a 2068](../threads/t/wish-to-purchase-a-2068-311.md) | [3 💬](https://ts2068.groups.io/g/main/message/311) | 2021-08-21 | JEFFREY L BURRELL |
| [Hi-Res on T/S 1500](../threads/t/hi-res-on-t-s-1500-3558.md) | [3 💬](https://ts2068.groups.io/g/main/message/3558) | 2023-05-19 | Adam Trionfo |
| [Derby (horse race)](../threads/t/derby-horse-race-1949.md) [↳ #1941](https://ts2068.groups.io/g/main/message/1941) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1949) | 2022-09-05 | David Anderson |
| [Unbelievable facts](../threads/t/unbelievable-facts-8380.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/8380) | 2025-08-07 | Ryan Gray |
| [Mahjongg ZX81+38 clone "NO DELETE" fix!](../threads/t/mahjongg-zx81-38-clone-no-delete-fix-7135.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7135) | 2024-10-04 | RichJ |
| [Attn Thomas Hynes](../threads/t/attn-thomas-hynes-7127.md) | [2 💬](https://ts2068.groups.io/g/main/message/7127) | 2024-10-03 | David Anderson |
| Horizontal bars display on power up | [1 💬](https://ts2068.groups.io/g/main/message/579) | 2021-12-20 | Ricardo Calcagno |
| A&J Micro Drive 2000 | [1 💬](https://ts2068.groups.io/g/main/message/1353) | 2022-04-30 | Willie Jones |
| Online meeting soon? | [1 💬](https://ts2068.groups.io/g/main/message/366) | 2021-09-13 | David Anderson |
| Re sent | [1 💬](https://ts2068.groups.io/g/main/message/7244) | 2024-10-24 | RichJ |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, September 1, 2 | [1 💬](https://ts2068.groups.io/g/main/message/8412) | 2025-08-26 | Group Notification |
| Event: Timex Sinclair User Group Meeting (First Monday) - Monday, March 3, 2025  | [1 💬](https://ts2068.groups.io/g/main/message/7805) | 2025-02-25 | Group Notification |
| [Zoom meeting](../threads/t/zoom-meeting-599.md) | [7 💬](https://ts2068.groups.io/g/main/message/599) | 2022-06-19 | Richard Burt |
| [Subgroups of the main group](../threads/t/subgroups-of-the-main-group-6173.md) | [3 💬](https://ts2068.groups.io/g/main/message/6173) | 2024-02-25 | David Anderson |
| Willie Jones contact info | [1 💬](https://ts2068.groups.io/g/main/message/7047) | 2024-09-20 | RichJ |
| never mind | [1 💬](https://ts2068.groups.io/g/main/message/3606) | 2023-05-22 | Paul Anderson |
| Timex 2068 article | [1 💬](https://ts2068.groups.io/g/main/message/7050) | 2024-09-25 | qwertyfan2000 |