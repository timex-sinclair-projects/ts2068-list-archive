# CP/M

*Running CP/M on Timex/Sinclair hardware.*

**16 threads · 226 messages · 2008-01-31 → 2026-10-23**

CP/M comes up in the group again and again, and the core problem was stated clearly early on: standard CP/M 2.2 needs about 64KB of plain RAM starting at address 0, and the TS2068 has ROM in 0-16383 and video RAM in 16384-32767. Historically, the working CP/M on Timex hardware ran on the disk unit and not on the computer. Joao Encarnado and others described the Portuguese FDD/FDD3000, a full Z80 computer in its own right, with UARTs and an interface ROM paged into the TS2068. Members noted that Portuguese and Polish Timex users and Spectrum +3 owners had CP/M from the 1980s. Gustavo Pane still runs an FDD3 system with 64K and a proprietary CP/M he has used since 1985. Joao found the FDD3000 CP/M very bare: you can rename, delete, list and type files, but copying needs PIP.

The group also dug up the US history. Lon Hildreth took a 2068 and microdrives to Digital Research in San Jose in November 1983 to propose a port. David Anderson found the travel receipts in Lon's notebook, but that port was never released. Separately, Mark Scheck found a comment by Clark Calkins about ZCP/M, a Z80-optimized CP/M-like OS in PROM at 8K-16K. Clark joined the July 3, 2023 Zoom meeting, and it became clear his OS was for the TS1000 with the A&J Microdrive, not the 2068. Adam Trionfo linked Clark's 1988 Computer Journal article and the Register piece on CP/M's open-source status. Kevin hoped for a dual-ROM cartridge giving C128-style modes and listed modern Z80 boards that run CP/M through RomWBW (RC2014, Easy/Tiny Z80).

The current hardware work started with Eduardo Fuentes's 'Real CP/M on TS-2068' (2023). It is a Larken-inspired RAM expansion that maps RAM over the whole 0-64K range in 8K chunks, relying on the ULA always reading video from HOME RAM. Port-7 bank switching up to 560KB is planned. Gustavo reported a CP/M 2.2 that reads original Timex disk formats (40T SS 160K and 80T DS 640K, 16 x 256-byte sectors) from raw .IMG files. It runs CCP/BDOS/CBIOS in the 64K DOCK bank and uses HOME as a CBIOS extension for I/O. He said 16K of ROM is enough for a CP/M cartridge. In 2024, Eduardo asked Claudius to design the PCB while he handled firmware and software.

In 2026 the idea moved to cartridges. Jon's cartridge-development thread drifted into 'TS2068 Cartridge based CP/M': run unmodified CP/M from a PicoROM-28/PicoCartridge that supplies writable RAM in the low 16K plus memory-mapped storage. Ricardo Calcagno explained that the TS-Pico can redirect HOME, EXROM and DCK to SRAM: load a CP/M image into a slot, then remap it with tpi:memboot. This would need a small board fix to allow writes to the low 16K. The open questions are which route wins (RAM board, FDD-style disk unit or cartridge), the storage interface, and 80-column or hi-res console output. Older Yahoo-era threads (2008) only touched CP/M in passing, as side discussions about hi-res 64-column displays and DivIDE.

## Key threads

- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/689) ([#689 on groups.io](https://ts2068.groups.io/g/main/message/689)) — Eduardo Fuentes's 64K low-RAM mapping board and Gustavo Pane's CP/M 2.2 design using the DOCK bank and Timex disk formats are the most concrete plan for native CP/M.
- [TS2068 Cartridge based CP/M](https://ts2068.groups.io/g/main/message/3) ([#3 on groups.io](https://ts2068.groups.io/g/main/message/3)) — Sets out the 2026 cartridge route: PicoCartridge/TS-Pico SRAM remapped into the low 16K with tpi:memboot.
- [CP/M source available for the T/S2068?!](https://ts2068.groups.io/g/main/message/972) ([#972 on groups.io](https://ts2068.groups.io/g/main/message/972)) — Separates the FDD3000 CP/M, Clark Calkins' ZCP/M and Lon Hildreth's unreleased port, and records Gustavo's working FDD3 CP/M.
- [Clark Calkins' CP/M-Like OS; was: UPDATED! Timex/Sinclair User Group Meeting Monday July 3](../threads/t/ts-1500-schematic-966.md) ([#966 on groups.io](https://ts2068.groups.io/g/main/message/966)) — Clark joins the meeting; his ROM-based CP/M-like OS turns out to be for the TS1000 with the A&J Microdrive, and the thread links his 1988 article.
- [Timex Connection video](https://ts2068.groups.io/g/main/message/978) ([#978 on groups.io](https://ts2068.groups.io/g/main/message/978)) — Where Clark Calkins' ZCP/M comment was first found, which led to contacting him.
- [40 years ago this weekend](https://ts2068.groups.io/g/main/message/870) ([#870 on groups.io](https://ts2068.groups.io/g/main/message/870)) — Receipts in Lon Hildreth's notebook show his November 1983 trip to Digital Research about porting CP/M to the 2068.
- [CP/M on the Timex or Atari?](https://ts2068.groups.io/g/main/message/1376) ([#1376 on groups.io](https://ts2068.groups.io/g/main/message/1376)) — First mention of Lon Hildreth taking a 2068 and microdrives to Digital Research, plus the ATR8000 as an example of a CP/M peripheral computer.
- [2068 with micro drive on ebay](https://ts2068.groups.io/g/main/message/1378) ([#1378 on groups.io](https://ts2068.groups.io/g/main/message/1378)) — Notes that Portuguese and Polish Timex users had CP/M from the early 1980s and that Portuguese peripherals were designed with CP/M in mind.
- [Timex hi-resolution modes - CP/M](https://ts2068.groups.io/g/main/message/1913) ([#1913 on groups.io](https://ts2068.groups.io/g/main/message/1913)) — A 2008 discussion of whether a 40/64-column hi-res CP/M on the 2068 would be worth doing, given the 64K requirement.

## All threads (16)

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
| [Average age of group members](../threads/t/average-age-of-group-members-1001578.md) | [26 💬](https://archive.org/details/ts2068messages) | 2008-01-31 | Bill Loguidice |
| [Homemade TS2068 programs?](../threads/t/homemade-ts2068-programs-1001888.md) [↳](../threads/t/homemade-ts2068-programs-1001888.md) | [11 💬](https://archive.org/details/ts2068messages) | 2008-06-24 | zxbruno |
| [2068 with micro drive on ebay](../threads/t/2068-with-micro-drive-on-ebay-1259.md) [↳ #1269](https://ts2068.groups.io/g/main/message/1269) | [9 💬](https://ts2068.groups.io/g/main/message/1259) | 2022-04-18 | David Anderson |
| [CP/M on the Timex or Atari?](../threads/t/cp-m-on-the-timex-or-atari-1277.md) | [2 💬](https://ts2068.groups.io/g/main/message/1277) | 2022-04-18 | Adam Trionfo |
| July 2022 CP/M Article with many Links | [1 💬](https://ts2068.groups.io/g/main/message/3986) | 2023-07-06 | Adam Trionfo |
| [40 years ago this weekend](../threads/t/40-years-ago-this-weekend-4718.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4718) | 2023-11-05 | David Anderson |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-26 | JEFFREY L BURRELL |