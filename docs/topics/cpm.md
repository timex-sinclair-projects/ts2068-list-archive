# CP/M

*Running CP/M on Timex/Sinclair hardware.*

**9 threads · 128 messages · 2022-01-26 → 2024-03-27**

CP/M never officially shipped on the TS2068 in the US, and a recurring thread in this group is the history of *why*. Lon Hildreth (a Timex programmer) actually traveled from Hartford, CT to San Jose, CA on Nov. 3-5, 1983 to meet with Digital Research about porting CP/M to the 2068 — David Anderson scanned the original receipts and Lon's notebook to document this. The FDD3000 (released by Timex of Portugal) did provide a CP/M solution, but it ran on the disk drive, which was a full computer in its own right. To touch real CP/M, the Albuquerque group restored a donated Kaypro II (CP/M 2.2), and Carl Miles found it only copied disks reliably at 2.5MHz, not 5MHz.

The practical takeaway for running *real* CP/M on a 2068 is well-understood. Eduardo Fuentes laid out and designed an expansion board for it: CP/M needs a continuous 64KB plain-RAM bank, but the 2068's 0-16383 area is ROM and 16384-32767 is video RAM. His Larken-RAM-Disk-inspired board maps the full 0-64K range in 8K chunks; the ULA always uses HOME RAM for display, so banking RAM into the video area doesn't break the screen. He planned port-7 bank switching (Larken-style) for up to 560KB. Gustavo Pane — who actually ran a proprietary CP/M with the FDD3 back in 1990 — summarized the full requirements: continuous 64K bank, boot from non-volatile device (special cartridge), high-speed disk channel, 80-column video, TMX keyboard and printer, with a modern option of a USB-connected terminal emulator. He noted you can start from scratch with just the original Digital Research CP/M 2.2 distribution disk if no Timex sources surface. Jeff Burrell flagged the key hardware caution: the SRAM must not drive the bus when the cartridge-port storage card is responding.

On existing/source code: Clark Calkins wrote a CP/M-*derived* OS (his "ZCPM") for the TS1000/ZX81 — driver code to interface the TS1000 to the A&J Microdrive, with the OS living in the 8K-16K space (Hunter Board territory). It was described in his article "Designing Operating Systems: A ROM BASED O.S. for the Z81" (The Computer Journal, May/June 1988), originally conceived as a cheap data-collection computer. Clark joined a July 3, 2023 Zoom meeting; the group hoped he'd release the code and its never-before-seen utilities under an open-source license. Members also note CP/M itself became open source (clarified in 2022 — see Liam Proven's Register article and John Elliott's seasip.info reference page), and that the Spectrum Next runs CP/M.

Still open: there's no finished, shipping CP/M for the stock 2068 — it remains a community project combining Eduardo's RAM/banking board, a serial card, and a disk or SD interface. Tangential CP/M hardware mentioned includes the ATR8000 (Atari Z80 CP/M peripheral) and DIY Grant-Searle/Multicomp FPGA CP/M machines that Jeff Burrell built and gave away.

## Key threads

- [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) ([#4074 on groups.io](https://ts2068.groups.io/g/main/message/4074)) — Eduardo Fuentes's 64K-bank expansion board design — the concrete hardware path to real CP/M, explaining the ROM/video-RAM obstacles and the ULA/HOME-RAM trick.
- [CP/M source available for the T/S2068?!](../threads/t/cp-m-source-available-for-the-t-s2068-3895.md) ([#3895 on groups.io](https://ts2068.groups.io/g/main/message/3895)) — Gustavo Pane's full requirements list for CP/M on the 2068 plus discussion of available source and the FDD3000 angle.
- [Clark Calkins' CP/M-Like OS](../threads/t/clark-calkins-cp-m-like-os-was-updated-timex-sinclair-user-g-3949.md) ([#3949 on groups.io](https://ts2068.groups.io/g/main/message/3949)) — Background on Clark Calkins's ZCPM for the TS1000/ZX81, his Computer Journal article, and the push to open-source his code.
- [CP/M on the Timex or Atari?](../threads/t/cp-m-on-the-timex-or-atari-1277.md) ([#1277 on groups.io](https://ts2068.groups.io/g/main/message/1277)) — First mention that Lon Hildreth took a 2068 to Digital Research to pitch a CP/M port — the historical hook the group kept returning to.
- [40 years ago this weekend](../threads/t/40-years-ago-this-weekend-4718.md) ([#4718 on groups.io](https://ts2068.groups.io/g/main/message/4718)) — David Anderson's scanned 1983 receipts documenting Lon Hildreth's actual trip to Digital Research to discuss porting CP/M to the 2068.
- [ABQ User Group Meeting - Sat. Feb. 3, 2024](../threads/t/abq-user-group-meeting-sat-feb-3-2024-5879.md) ([#5879 on groups.io](https://ts2068.groups.io/g/main/message/5879)) — Restoration and hands-on test of a real Kaypro II CP/M machine, including the 5MHz-vs-2.5MHz disk-copy issue.
- [July 2022 CP/M Article with many Links](https://ts2068.groups.io/g/main/message/3986) ([#3986 on groups.io](https://ts2068.groups.io/g/main/message/3986)) — Pointers to CP/M's open-source clarification and John Elliott's reference site, plus the Spectrum Next CP/M note.

## All threads (9)

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Real CP/M on TS-2068](../threads/t/real-cp-m-on-ts-2068-4074.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4074) | 2024-03-27 | Eduardo Fuentes |
| ⭐ [You must see this](../threads/t/you-must-see-this-4465.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/4465) | 2023-10-21 | David Anderson |
| ⭐ [CP/M source available for the T/S2068?!](../threads/t/cp-m-source-available-for-the-t-s2068-3895.md) | [16 💬](https://ts2068.groups.io/g/main/message/3895) | 2023-06-29 | kevin.personal@aerialsea |
| ⭐ [Clark Calkins' CP/M-Like OS; was: UPDATED! Timex/Sinclair User Group Meeting Mon](../threads/t/clark-calkins-cp-m-like-os-was-updated-timex-sinclair-user-g-3949.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/3949) | 2023-07-03 | Adam Trionfo |
| [ABQ User Group Meeting - Sat. Feb. 3, 2024](../threads/t/abq-user-group-meeting-sat-feb-3-2024-5879.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/5879) | 2024-02-08 | Adam Trionfo |
| [CP/M on the Timex or Atari?](../threads/t/cp-m-on-the-timex-or-atari-1277.md) | [2 💬](https://ts2068.groups.io/g/main/message/1277) | 2022-04-18 | Adam Trionfo |
| July 2022 CP/M Article with many Links | [1 💬](https://ts2068.groups.io/g/main/message/3986) | 2023-07-06 | Adam Trionfo |
| [40 years ago this weekend](../threads/t/40-years-ago-this-weekend-4718.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4718) | 2023-11-05 | David Anderson |
| Off Topic CP/M Freebie | [1 💬](https://ts2068.groups.io/g/main/message/678) | 2022-01-26 | JEFFREY L BURRELL |