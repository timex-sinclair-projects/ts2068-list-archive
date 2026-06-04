# Joysticks & controllers

*Joysticks and game controllers, Kempston, and joystick interfaces.*

**18 threads · 124 messages · 2022-02-07 → 2025-06-03**

The single most repeated takeaway is that the **TS2068 has two built-in Atari 2600-style joystick ports** (digital directions plus one fire button, no paddle support), so ordinary Atari 2600/7800 controllers work safely. Adam Trionfo confirmed this empirically: his Edladdin "Supreme 78" (7800) and a Hyperkin Trooper both run on a real 2068 without damage. Carl Miles posted a detailed pin-by-pin table comparing the 2068 port against Atari, C64, Amiga, MSX and others to check whether a foreign controller is safe. When Stano couldn't get a joystick working with a Montezuma's Revenge cartridge, the consensus was that the *game* (a Spectrum port) simply didn't implement the joystick — not a hardware fault. The ports read via BASIC `STICK(n,m)`, and Carl wrote a short test loop to diagnose Adam's 2068 that seemed stuck reading "LEFT" on both ports; the culprit turned out to be a typo in the test program (line 12 should be `STICK(1,2)`), not the hardware. Kevin Steinhaus shared a polished joystick-tester program (originally by "Areil" in Portugal, translated to English) that checks both 2068 ports plus a Kempston interface and even runs on a stock Spectrum.

The **ZX81/TS1000 case is harder**: those machines have no native joystick port, so a joystick must hang off the expansion bus and impersonate keyboard input, and there was never a single standard. Claudius pointed to the catalog of competing schemes at problemkaputt.de and to the modern ZX-Pand/zxpand+ standard (Charlie Robson / SirMorris), which exposes an Atari port and lets you software-map directions and fire to any key. David Anderson repeatedly steered people to the joystick hardware-project articles indexed on timexsinclair.com (e.g. James Stephens's "Adding A Joystick To The Timex-Sinclair 1000" in SYNC v3n4, July/Aug 1983, and the ZX-81 Computer Joystick in Sinc-Link V2N2). The recurring open problem: different 1000-era programs read different keys (cursor 5-8, "0", or arbitrary keys), so a fixed adapter won't suit every game. The historical answer was a jumper-array adapter; the group's modern consensus is software-mappable hardware (zxpand+) or an Arduino-style keyboard emulator.

On the **DIY / new-board front**, Larry Lorenson championed the **JOY81 / ProgJoy** programmable joystick from sinclairzxworld (two GALs plus a 2K SRAM, settings retained until power-off, works with ZX-Wespi). Carl Miles has **integrated JOY81 directly into his TS1068 PCB** (alongside ZX-Wespi VGA/composite, 512K RAM, M1NOT mod), tested working on rev 0.1a, slated for Ingo's KiloZed case and possibly for sale at VCF Midwest. Larry's ProgJoy files are stuck in Eagle format and he asked for help converting to Gerbers. Older third-party adapters came up as precedents — Zebra Systems' port-specific adapter and Stewart Newfeld's Wico trackball adaptations — though David noted he's seen essentially no custom 1000/2068 controllers beyond those trackballs.

Collector-wise, the official **Timex TS2090 "Command Stick"** is rare and commands roughly $80-$100 on eBay/Etsy despite being a ~$20 joystick in 1983 (one untested unit at $100, another that sold for $81, a pair listed on Etsy). Notably, a thread that began as Michael Druckenmiller's failed **TS2068 serial-port card** drifted into joysticks: Joao Encarnado (Johnny Red) floated doing serial I/O through the joystick connector, and David Anderson clarified that the 2068's joystick ports are wired for **input only** (diodes sit between the I/O port and the connector), unlike Atari computers where the equivalent ports are bidirectional.

## Key threads

- [ABQ User Group Meeting - Sat. Feb. 1, 2025](https://ts2068.groups.io/g/main/message/7759) ([#7759 on groups.io](https://ts2068.groups.io/g/main/message/7759)) — Carl Miles's STICK-based BASIC joystick-test program and the diagnosis of Adam's 'stuck LEFT' 2068 ports as a program typo, not hardware.
- [ZX81 Joystick Plans?](https://ts2068.groups.io/g/main/message/3029) ([#3029 on groups.io](https://ts2068.groups.io/g/main/message/3029)) — Best survey of ZX81/TS1000 joystick options: the no-single-standard problem, archived SYNC/Sinc-Link plans, and ZX-Pand/zxpand+ key-mapping.
- [programmable joystick](https://ts2068.groups.io/g/main/message/8168) ([#8168 on groups.io](https://ts2068.groups.io/g/main/message/8168)) — JOY81/ProgJoy programmable joystick and Carl Miles integrating it into his TS1068 PCB; the current DIY state of the art.
- [Nice Joystick tester](https://ts2068.groups.io/g/main/message/711) ([#711 on groups.io](https://ts2068.groups.io/g/main/message/711)) — Kevin Steinhaus shares a clever cross-machine joystick tester covering both 2068 ports and Kempston, with a minimal one-line alternative.
- [TS2068 Serial Port Cards - Busted](https://ts2068.groups.io/g/main/message/3850) ([#3850 on groups.io](https://ts2068.groups.io/g/main/message/3850)) — Serial-card thread that drifted into joysticks; David clarifies the 2068 joystick ports are input-only (diodes), unlike bidirectional Atari ports.
- [Atari 7800 Controller on T/S 2068?](https://ts2068.groups.io/g/main/message/63) ([#63 on groups.io](https://ts2068.groups.io/g/main/message/63)) — Establishes the 2068 takes standard Atari 2600/7800 controllers safely, with a full pin-mapping table and later real-hardware confirmation.
- [Zebra joystick](https://ts2068.groups.io/g/main/message/3298) ([#3298 on groups.io](https://ts2068.groups.io/g/main/message/3298)) — Historical Zebra adapter plus the recurring wish for a per-program remappable joystick on the 1000, with an Arduino suggested as a modern fix.
- [Another TS2090 Joystick up on eBay](../threads/t/another-ts2090-joystick-up-on-ebay-7570.md) ([#7570 on groups.io](https://ts2068.groups.io/g/main/message/7570)) — Captures the rarity and collector value of the official TS2090 Command Stick on the marketplace.

## All threads (18)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Storage reaching capacity](../threads/t/storage-reaching-capacity-3752.md) [↳ #3835](https://ts2068.groups.io/g/main/message/3835) | [15 💬](https://ts2068.groups.io/g/main/message/3752) | 2023-06-22 | Michael A. Druckenmiller |
| ⭐ [Yahoo Groups Still Lurking About](../threads/t/yahoo-groups-still-lurking-about-1105.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/1105) | 2022-03-27 | Adam Trionfo |
| [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| [Spectrum demo/Kraftwerk cover](../threads/t/spectrum-demo-kraftwerk-cover-3030.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/3030) | 2023-03-25 | David Anderson |
| [Archived Programs for "30 Music Programs" Book?](../threads/t/archived-programs-for-30-music-programs-book-718.md) [↳ #711](https://ts2068.groups.io/g/main/message/711) | [4 💬](https://ts2068.groups.io/g/main/message/718) | 2022-02-07 | Adam Trionfo |
| [TS-Pico Memory](../threads/t/ts-pico-memory-6213.md) [↳ #6193](https://ts2068.groups.io/g/main/message/6193) | [4 💬](https://ts2068.groups.io/g/main/message/6213) | 2024-02-28 | Jeremiah Stoddard |
| [Zx Zine Magazine](../threads/t/zx-zine-magazine-7586.md) | [4 💬](https://ts2068.groups.io/g/main/message/7586) | 2025-02-10 | SuperMikeNJ |
| [Shaded Globe Program - How Does it Work?](../threads/t/shaded-globe-program-how-does-it-work-930.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/930) | 2022-03-05 | Adam Trionfo |
| [Building a Raspberry Pi Pico Powered ZX Spectrum - YouTube Video](../threads/t/building-a-raspberry-pi-pico-powered-zx-spectrum-youtube-vid-5831.md) | [2 💬](https://ts2068.groups.io/g/main/message/5831) | 2024-02-02 | Carl Miles |
| [Print Factory for the 2068](../threads/t/print-factory-for-the-2068-4043.md) | [2 💬](https://ts2068.groups.io/g/main/message/4043) | 2023-07-24 | Willie Jones |
| [Meeting Summary for TSU Meeting MONDAY](../threads/t/meeting-summary-for-tsu-meeting-monday-8165.md) | [2 💬](https://ts2068.groups.io/g/main/message/8165) | 2025-06-03 | David Anderson |
| Bob Swoger | [1 💬](https://ts2068.groups.io/g/main/message/2192) | 2022-10-21 | John Mobley |
| Meeting link | [1 💬](https://ts2068.groups.io/g/main/message/7774) | 2025-02-16 | David Anderson |
| Micropython versions and TS-Pico | [1 💬](https://ts2068.groups.io/g/main/message/7354) | 2024-11-29 | Ricardo Calcagno |
| [Who is Bob Swoger?](../threads/t/who-is-bob-swoger-2197.md) 📎 | [24 💬](https://ts2068.groups.io/g/main/message/2197) | 2022-12-20 | David Anderson |
| [Do T/S 2068-Exclusive Type-In Games Exist? ;was: "Sorting TimexSinclair.com Prog](../threads/t/do-t-s-2068-exclusive-type-in-games-exist-was-sorting-timexs-7072.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/7072) | 2024-09-27 | Adam Trionfo |
| [Software Collection](../threads/t/software-collection-7582.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/7582) | 2025-01-22 | Jackson |
| [Christian's flaky 2068](../threads/t/christian-s-flaky-2068-7491.md) | [2 💬](https://ts2068.groups.io/g/main/message/7491) | 2025-01-02 | David Anderson |