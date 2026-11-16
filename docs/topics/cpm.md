# CP/M

*Running CP/M on Timex/Sinclair hardware.*

**17 threads · 227 messages · 2008-01-31 → 2026-10-29**

The TS2068 community has been drawn to CP/M as an aspiration almost since the machine's debut. In November 1983, Lon Hildreth physically traveled from Hartford to San Jose to pitch porting CP/M to the TS2068 at Digital Research — receipts from that trip surfaced in Lon's notebook forty years later. No official port came of it, but the European side fared better: the Portuguese FDD3000 system (a self-contained computer with its own UART and RS-232 channels) shipped with CP/M capability, and Gustavo Pane was still booting his silver FDD3000 unit in 2023.

The core memory-map obstacle the group worked through is that the TS2068's ROM occupies 0–16383 and display RAM sits at 16384–32767, leaving no flat 64 KB address space CP/M expects. In 2023 Eduardo Fuentes posted schematics for a bank-switching expansion board inspired by the Larken RAMDisk that can map 8 KB chunks into the entire 0–64 KB range; the ULA still reads HOME RAM for the display, so the picture is unaffected. This hardware became the foundation for Gustavo's CP/M 2.2 implementation, which places the TPA, CCP, BDOS, and CBIOS in the 64 KB dock bank and extends the CBIOS into HOME bank for I/O, using disk-image files matching the original Timex 40T SS DD (160 KB) and 80T DS DD (640 KB) formats.

In parallel, the group uncovered Clark Calkins' ZCP/M — a CP/M-derived OS he wrote around 1988 for the TS1000, designed to burn into a PROM in the 8–16 KB space. David Anderson tracked Calkins down after a comment he left on the Stringy Floppy history page appeared in a Timex Connection video; Calkins joined a Zoom in July 2023. The group pressed for open-source release and Kevin cross-referenced modern Z80 SBC projects (RC2014, easy_z80, RomWBW) to frame what an open-source TS2068 CP/M stack could look like. The thread on what makes the Z80 special drifted into this topic by way of Gary Kildall's role in marrying CP/M to the 8080/Z80 architecture.

By late 2026 the cartridge angle was under active exploration. Jon documented that the TS-Pico's tpi:memboot command can load a CP/M image from SRAM into a slot and remap it to HOME/EX-ROM, leaving the DCK port free for other peripherals; a minor hardware fix to the board would allow writes to low 16 KB on the fly, which CP/M requires. Eduardo was simultaneously reviving his RAM board design for a possible collaborative PCB, and Jon's AI skill for TS2068 development was updated with a full expanded-memory section drawing on lessons from the Spectrum 128 and both the FDD3000 and TS-Pico CP/M ports.

## Key threads

- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/701) ([#701 on groups.io](https://ts2068.groups.io/g/main/message/701)) — Eduardo Fuentes posts schematics for a full bank-switching RAM board and Gustavo Pane details his CP/M 2.2 implementation using the dock bank — the most complete hardware+software design thread.
- [CP/M source available for the T/S2068?!](https://ts2068.groups.io/g/main/message/984) ([#984 on groups.io](https://ts2068.groups.io/g/main/message/984)) — Community mobilisation around Clark Calkins' ZCP/M, the FDD3000's CP/M history, and links to modern Z80 SBC projects as reference targets.
- [Clark Calkins' CP/M-Like OS](https://ts2068.groups.io/g/main/message/978) ([#978 on groups.io](https://ts2068.groups.io/g/main/message/978)) — Calkins' Zoom meeting with the group: discussion of his ZCPM architecture, the 8–16 KB PROM approach, and community push for open-source release.
- [Timex Connection video](https://ts2068.groups.io/g/main/message/990) ([#990 on groups.io](https://ts2068.groups.io/g/main/message/990)) — Discovery of Clark Calkins via his comment on the Stringy Floppy page — the first thread to surface ZCP/M's existence to the group; drifted into this topic.
- [40 years ago this weekend](https://ts2068.groups.io/g/main/message/882) ([#882 on groups.io](https://ts2068.groups.io/g/main/message/882)) — David Anderson scans Lon Hildreth's 1983 hotel receipts from his Digital Research trip — primary-source confirmation of the original CP/M porting attempt.
- [TS2068 Cartridge based CP/M](https://ts2068.groups.io/g/main/message/15) ([#15 on groups.io](https://ts2068.groups.io/g/main/message/15)) — Ricardo Calcagno explains the tpi:memboot route and Eduardo re-opens his RAM board design for a possible PCB collaboration — the 2026 cartridge-based CP/M design thread.
- [CP/M on the Timex or Atari?](../threads/t/moire-patterns-program-1388.md) ([#1388 on groups.io](https://ts2068.groups.io/g/main/message/1388)) — David Anderson's note that Lon Hildreth brought a TS2068 and microdrives to Digital Research provides the clearest statement of the 1983 porting attempt; drifted in from an ATR8000 discussion.

## All threads (17)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ABQ User Group Meeting - Sat. Feb. 3, 2024](../threads/t/abq-user-group-meeting-sat-feb-3-2024-5879.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/5879) | 2024-02-08 | Adam Trionfo |
| ⭐ [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| ⭐ [Timex hi-resolution modes - CP/M](../threads/t/timex-hi-resolution-modes-cp-m-1001820.md) | [27 💬](https://archive.org/details/ts2068messages) | 2008-05-19 | M. Emrah Oral |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) [↳ #6277](https://ts2068.groups.io/g/main/message/6277) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-12 | Kevin |
| ⭐ [CP/M source available for the T/S2068?!](../threads/t/cp-m-source-available-for-the-t-s2068-3895.md) | [16 💬](https://ts2068.groups.io/g/main/message/3895) | 2023-06-29 | kevin.personal |
| ⭐ [TS2068 Cartridge based CP/M](../threads/t/ts2068-cartridge-based-cp-m-9732.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/9732) | 2026-10-23 | Ricardo Calcagno |
| ⭐ [What makes Z80 special?](../threads/t/what-makes-z80-special-1218.md) | [12 💬](https://ts2068.groups.io/g/main/message/1218) | 2022-04-14 | Adam Trionfo |
| ⭐ [Clark Calkins' CP/M-Like OS; was: UPDATED! Timex/Sinclair User Group Meeting Mon](../threads/t/clark-calkins-cp-m-like-os-was-updated-timex-sinclair-user-g-3949.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3949) | 2023-07-03 | Adam Trionfo |
| ⭐ [Timex Connection video](../threads/t/timex-connection-video-3880.md) [↳ #3890](https://ts2068.groups.io/g/main/message/3890) | [8 💬](https://ts2068.groups.io/g/main/message/3880) | 2023-06-23 | David Anderson |
| ⭐ Expanded memory usage: 2068 AISkill updates and a look at the Spectrum 128 and C | [1 💬](https://ts2068.groups.io/g/main/message/10079) | 2026-10-29 | Jon |
| [Average age of group members](../threads/t/average-age-of-group-members-1001578.md) | [26 💬](https://archive.org/details/ts2068messages) | 2008-01-31 | Bill Loguidice |
| [Homemade TS2068 programs?](../threads/t/homemade-ts2068-programs-1001888.md) [↳](../threads/t/homemade-ts2068-programs-1001888.md) | [11 💬](https://archive.org/details/ts2068messages) | 2008-06-24 | zxbruno |
| [2068 with micro drive on ebay](../threads/t/2068-with-micro-drive-on-ebay-1259.md) [↳ #1269](https://ts2068.groups.io/g/main/message/1269) | [9 💬](https://ts2068.groups.io/g/main/message/1259) | 2022-04-18 | David Anderson |
| [CP/M on the Timex or Atari?](../threads/t/cp-m-on-the-timex-or-atari-1277.md) | [2 💬](https://ts2068.groups.io/g/main/message/1277) | 2022-04-18 | Adam Trionfo |
| July 2022 CP/M Article with many Links | [1 💬](https://ts2068.groups.io/g/main/message/3986) | 2023-07-06 | Adam Trionfo |
| [40 years ago this weekend](../threads/t/40-years-ago-this-weekend-4718.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4718) | 2023-11-05 | David Anderson |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-26 | JEFFREY L BURRELL |