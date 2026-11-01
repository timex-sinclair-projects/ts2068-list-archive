# CP/M

*Running CP/M on Timex/Sinclair hardware.*

**17 threads · 227 messages · 2008-01-31 → 2026-10-29**

CP/M comes up again and again, and the core problem was stated clearly: standard CP/M 2.2 needs about 64KB of plain RAM starting at address 0, and the TS2068 has ROM at 0-16383 and video RAM at 16384-32767. Historically, the working CP/M on Timex hardware ran on the disk unit, not the computer. Joao Encarnado and others described the Portuguese FDD/FDD3000, a full Z80 computer with its own UARTs, whose interface ROM is paged into the 2068. Members noted that Portuguese and Polish Timex users, and Spectrum +3 owners, had CP/M from the 1980s. Gustavo Pane still runs an FDD3 system with 64K and a proprietary CP/M he has used since 1985. Joao found the FDD3000 CP/M very bare: you could rename, delete, list and type files, but copying needed PIP.

The group also dug up the US history. Lon Hildreth took a 2068 and microdrives to Digital Research in San Jose in November 1983 to propose a port; David Anderson found the travel receipts in Lon's notebook, but the port was never released. Separately, Mark Scheck found a comment by Clark Calkins about ZCP/M, a Z80-optimized CP/M-like OS in PROM at 8K-16K. Clark joined the July 3, 2023 Zoom meeting, and it became clear his OS was for the TS1000 with the A&J Microdrive, not the 2068. Adam Trionfo linked Clark's 1988 Computer Journal article and the Register piece on CP/M's open-source status. Kevin hoped for a dual-ROM cartridge giving C128-style modes and listed modern Z80 boards that run CP/M through RomWBW (RC2014, Easy and Tiny Z80).

The current hardware work started with Eduardo Fuentes's "Real CP/M on TS-2068" (2023): a Larken-inspired RAM board that maps RAM over all of 0-64K in 8K chunks, relying on the ULA always reading video from HOME RAM, with port-7 bank switching up to 560KB planned. Gustavo reported a CP/M 2.2 that reads original Timex disk formats (40T SS 160K and 80T DS 640K, 16 sectors of 256 bytes) from raw .IMG files, runs CCP/BDOS/CBIOS in the 64K DOCK bank and uses HOME as a CBIOS extension for I/O. He said 16K of ROM is enough for a CP/M cartridge. In 2024 Eduardo asked Claudius to design the PCB while he handled the firmware and software.

In 2026 the idea moved to cartridges. Jon's cartridge-development AI skill thread drifted into "TS2068 Cartridge based CP/M": run unmodified CP/M from a PicoROM-28 or PicoCartridge that supplies writable RAM in the low 16K plus memory-mapped storage. Ricardo Calcagno explained that the TS-Pico can redirect HOME, EXROM and DCK to SRAM: load a CP/M image into a slot as a DCK, then remap it with tpi:memboot, which needs a small board fix to allow writes to the low 16K. By late October 2026 Jon had folded lessons from Spectrum 128 and CP/M ports into the AI skill's expanded-memory guide for the TS-Pico memory controller. Open questions are which route wins (RAM board, FDD-style disk unit or cartridge), the storage interface, and 80-column or hi-res console output. Yahoo-era threads (2008) touched CP/M only in passing, in side talk about hi-res 64-column displays and DivIDE.

## Key threads

- [Real CP/M on TS-2068](https://ts2068.groups.io/g/main/message/697) ([#697 on groups.io](https://ts2068.groups.io/g/main/message/697)) — Eduardo Fuentes's 64K RAM-mapping board and Gustavo Pane's CP/M 2.2 for Timex disk formats; the main hardware effort.
- [TS2068 Cartridge based CP/M](../threads/t/spectrum-emulation-cartridge-11.md) ([#11 on groups.io](https://ts2068.groups.io/g/main/message/11)) — The 2026 PicoCartridge and TS-Pico route, including Ricardo Calcagno's tpi:memboot trick for putting CP/M in RAM in the low 16K.
- [Expanded memory usage: 2068 AISkill updates and a look at the Spectrum 128 and CP/M ports](https://ts2068.groups.io/g/main/message/3) ([#3 on groups.io](https://ts2068.groups.io/g/main/message/3)) — Jon's write-up of expanded-memory lessons from the CP/M and Spectrum 128 ports on the TS-Pico.
- [CP/M source available for the T/S2068?!](https://ts2068.groups.io/g/main/message/980) ([#980 on groups.io](https://ts2068.groups.io/g/main/message/980)) — Separates Clark Calkins' TS1000 ZCP/M from the 2068 and covers the FDD3000's CP/M and RS232 features.
- [Clark Calkins' CP/M-Like OS; was: UPDATED! Timex/Sinclair User Group Meeting Monday July 3](https://ts2068.groups.io/g/main/message/974) ([#974 on groups.io](https://ts2068.groups.io/g/main/message/974)) — Clark's Zoom appearance and his 1988 Computer Journal article on a ROM-based OS for the ZX81.
- [Timex Connection video](https://ts2068.groups.io/g/main/message/986) ([#986 on groups.io](https://ts2068.groups.io/g/main/message/986)) — Where Clark Calkins' ZCP/M comment surfaced and the group tracked him down.
- [40 years ago this weekend](https://ts2068.groups.io/g/main/message/878) ([#878 on groups.io](https://ts2068.groups.io/g/main/message/878)) — Receipts showing Lon Hildreth's November 1983 trip to Digital Research about porting CP/M to the 2068.
- [CP/M on the Timex or Atari?](https://ts2068.groups.io/g/main/message/1384) ([#1384 on groups.io](https://ts2068.groups.io/g/main/message/1384)) — First mention of Lon Hildreth taking a 2068 and microdrives to Digital Research.
- [2068 with micro drive on ebay](https://ts2068.groups.io/g/main/message/1386) ([#1386 on groups.io](https://ts2068.groups.io/g/main/message/1386)) — Notes that Portuguese and Polish Timex users and +3 owners had CP/M from the early 1980s.
- [Timex hi-resolution modes - CP/M](https://ts2068.groups.io/g/main/message/1921) ([#1921 on groups.io](https://ts2068.groups.io/g/main/message/1921)) — A 2008 side discussion of whether CP/M is worth running on the 2068 and 40-column CP/M on other machines.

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