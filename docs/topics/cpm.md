# CP/M

*Running CP/M on Timex/Sinclair hardware.*

**16 threads · 217 messages · 2008-01-31 → 2026-08-25**

The group's CP/M discussion keeps returning to one hardware fact: real CP/M needs 64K of plain RAM from address 0, and a stock TS2068 has ROM at 0–16383 and the display file at 16384–32767. Historically, the working route was the Timex FDD/FDD3000, which carried its own Z80 and RAM and ran a proprietary CP/M; Portuguese and Polish Timex users had CP/M from the early 1980s. Gustavo Pane still runs an FDD3 (silver) system with 64K on a US 2068 and has been building a CP/M 2.2 that reads the original Timex 40T SS (160K) and 80T DS (640K) formats, with the DOCK bank's 64K holding the CCP, BDOS and CBIOS. Joao Encarnado added that the FDD exposes its RS232 ports as TOS streams (OPEN #*, PRINT #*), and remembered FDD3000 CP/M as a very bare OS that needed PIP to copy files. On the history side, David Anderson found Lon Hildreth's November 1983 receipts for a trip from Hartford to Digital Research in San Jose to pitch a 2068 CP/M port, which never shipped.

In 2023, Clark Calkins' ZCP/M surfaced through a comment on David's site and a 1988 Computer Journal article. It was a ROM-based, CP/M-like OS for the TS1000 (in the 8K–16K space) written while Clark worked with A&J Microdrive and Exatron's Stringy Floppy. Clark joined the July 3, 2023 Zoom meeting, and Kevin hoped for an open-source release. In August 2023 Eduardo Fuentes proposed "Real CP/M on TS-2068": an expansion board, inspired by the Larken RAM disk, that maps RAM over the full 0–64K in 8K chunks (the ULA always reads the display from HOME RAM) with port-7 banking up to about 560K. Claudius offered to do the PCB, and Kevin suggested a boot-loader ROM. In 2026 Chris Nystrom asked about cartridge-based CP/M, and Jon suggested a PicoROM/PicoCartridge that supplies writable low RAM, possibly working with Eduardo's board.

Much of the tagged material is drift. The 2008 Yahoo threads (hi-res modes, the average-age thread, homemade programs) only touch CP/M through asides about 40-column CP/M, DivIDE and Kaypro games. Other threads that only mention CP/M in passing: the ABQ meeting (a Kaypro II that misbehaved at 5 MHz), "What makes Z80 special?" (Kildall's CP/M as part of the Z80's rise), the Shorter TS Pico Commands thread (Gustavo's 1985 link to a CP/M machine's hard disk), Jeffrey Burrell's Multicomp FPGA CP/M giveaway, the ATR8000 video, and the July 2022 article on CP/M's open-source status.

## Key threads

- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/682) ([#682 on groups.io](https://ts2068.groups.io/g/main/message/682)) — Eduardo's full-64K RAM expansion design and Gustavo's CP/M 2.2 using Timex disk formats and the DOCK bank.
- [CP/M source available for the T/S2068?!](../threads/t/t-s-2068-review-from-965.md) ([#965 on groups.io](https://ts2068.groups.io/g/main/message/965)) — Sorts out Clark's ZCP/M (TS1000) from FDD3000 CP/M; Gustavo's FDD3 still runs, and the FDD's RS232 streams are explained.
- [Timex Connection video](https://ts2068.groups.io/g/main/message/971) ([#971 on groups.io](https://ts2068.groups.io/g/main/message/971)) — Where Clark Calkins' ZCP/M for the Timex first surfaced, leading to contact with him.
- [Clark Calkins' CP/M-Like OS; was: UPDATED! Timex/Sinclair User Group Meeting Monday July 3](https://ts2068.groups.io/g/main/message/959) ([#959 on groups.io](https://ts2068.groups.io/g/main/message/959)) — Clark joins a meeting; his 1988 Computer Journal article on a ROM-based OS, plus recollections of FDD3000 CP/M.
- [40 years ago this weekend](https://ts2068.groups.io/g/main/message/863) ([#863 on groups.io](https://ts2068.groups.io/g/main/message/863)) — Lon Hildreth's 1983 receipts document Timex's trip to Digital Research about porting CP/M to the 2068.
- [CP/M on the Timex or Atari?](../threads/t/dan-s-roy-s-zx81-motherboard-upgrade-1369.md) ([#1369 on groups.io](https://ts2068.groups.io/g/main/message/1369)) — First mention that Lon Hildreth took a 2068 and microdrives to Digital Research.
- [TS2068 Cartridge development AI skill / docs / FAQ](https://ts2068.groups.io/g/main/message/19) ([#19 on groups.io](https://ts2068.groups.io/g/main/message/19)) — 2026 proposal for cartridge-based CP/M using a Pico cartridge that supplies low RAM.
- [2068 with micro drive on ebay](https://ts2068.groups.io/g/main/message/1371) ([#1371 on groups.io](https://ts2068.groups.io/g/main/message/1371)) — Notes that Portuguese and Polish Timex users had CP/M from the early 1980s, and that David tracked down Clark.
- [Timex hi-resolution modes - CP/M](https://ts2068.groups.io/g/main/message/1906) ([#1906 on groups.io](https://ts2068.groups.io/g/main/message/1906)) — Yahoo-era aside on the 64K requirement and 40-column CP/M; mostly a tape-sharing thread.

## All threads (16)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [ABQ User Group Meeting - Sat. Feb. 3, 2024](../threads/t/abq-user-group-meeting-sat-feb-3-2024-5879.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/5879) | 2024-02-08 | Adam Trionfo |
| ⭐ [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| ⭐ [Timex hi-resolution modes - CP/M](../threads/t/timex-hi-resolution-modes-cp-m-1001820.md) | [27 💬](https://archive.org/details/ts2068messages) | 2008-05-19 | M. Emrah Oral |
| ⭐ [Shorter TS Pico Commands](../threads/t/shorter-ts-pico-commands-6230.md) [↳ #6277](https://ts2068.groups.io/g/main/message/6277) | [16 💬](https://ts2068.groups.io/g/main/message/6230) | 2024-03-12 | Kevin |
| ⭐ [CP/M source available for the T/S2068?!](../threads/t/cp-m-source-available-for-the-t-s2068-3895.md) | [16 💬](https://ts2068.groups.io/g/main/message/3895) | 2023-06-29 | kevin.personal |
| ⭐ [What makes Z80 special?](../threads/t/what-makes-z80-special-1218.md) | [12 💬](https://ts2068.groups.io/g/main/message/1218) | 2022-04-14 | Adam Trionfo |
| ⭐ [Clark Calkins' CP/M-Like OS; was: UPDATED! Timex/Sinclair User Group Meeting Mon](../threads/t/clark-calkins-cp-m-like-os-was-updated-timex-sinclair-user-g-3949.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3949) | 2023-07-03 | Adam Trionfo |
| ⭐ [Timex Connection video](../threads/t/timex-connection-video-3880.md) [↳ #3890](https://ts2068.groups.io/g/main/message/3890) | [8 💬](https://ts2068.groups.io/g/main/message/3880) | 2023-06-23 | David Anderson |
| ⭐ [TS2068 Cartridge development AI skill / docs / FAQ](../threads/t/ts2068-cartridge-development-ai-skill-docs-faq-9732.md) [↳ #9749](https://ts2068.groups.io/g/main/message/9749) | [5 💬](https://ts2068.groups.io/g/main/message/9732) | 2026-08-25 | Jon |
| [Average age of group members](../threads/t/average-age-of-group-members-1001578.md) | [26 💬](https://archive.org/details/ts2068messages) | 2008-01-31 | Bill Loguidice |
| [Homemade TS2068 programs?](../threads/t/homemade-ts2068-programs-1001888.md) [↳](../threads/t/homemade-ts2068-programs-1001888.md) | [11 💬](https://archive.org/details/ts2068messages) | 2008-06-24 | zxbruno |
| [2068 with micro drive on ebay](../threads/t/2068-with-micro-drive-on-ebay-1259.md) [↳ #1269](https://ts2068.groups.io/g/main/message/1269) | [9 💬](https://ts2068.groups.io/g/main/message/1259) | 2022-04-18 | David Anderson |
| [CP/M on the Timex or Atari?](../threads/t/cp-m-on-the-timex-or-atari-1277.md) | [2 💬](https://ts2068.groups.io/g/main/message/1277) | 2022-04-18 | Adam Trionfo |
| July 2022 CP/M Article with many Links | [1 💬](https://ts2068.groups.io/g/main/message/3986) | 2023-07-06 | Adam Trionfo |
| [40 years ago this weekend](../threads/t/40-years-ago-this-weekend-4718.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4718) | 2023-11-05 | David Anderson |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-26 | JEFFREY L BURRELL |