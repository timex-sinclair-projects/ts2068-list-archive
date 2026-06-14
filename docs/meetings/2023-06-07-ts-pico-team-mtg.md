# TS Pico Team Mtg — June 7, 2023

*Tim, David, Jeff Burrell, Gustavo*

TS-Pico team working meeting focused on getting two new TS2068 interfaces — Tim's TS-Pico cartridge and Jeff Burrell's FPGA expansion — to coexist peacefully on the bus, alongside legacy peripherals. Tim opened with manufacturing news: his v1 prototype is at the PCB house (two-day turnaround) with a few known bodges (a misrouted pull-up on the joystick, easily addressed by using a TTL chip or a single bodge wire). Edge-connector workshop tips followed — David's $60 Harbor Freight belt sander vs. Jeff's Dremel diamond burr for notching the ends of closed Spectrum/ZX81 edge connectors, since true open-ended TS-style connectors are no longer made.

The core technical discussion was bus arbitration when two intelligent boards both want to assert Bank Enable (BE). Gustavo walked through schematics he'd circulated — a simple AND/OR gate scheme for two boards, and a more elaborate dual-buffered design with per-bus data isolation for many boards. After working through priority, contention, and the Z80 M1 timing budget, the group landed on a pragmatic plan: keep daisy-in / daisy-out alone, and steal the unused pin 30B (bus ISO) as a "bus master" signal. Tim's TS-Pico will drive BE and pin 30 together; Jeff's FPGA will sniff pin 30 and get off the bus when it sees it asserted. The expansion riser will carry a three-position jumper per slot so legacy peripherals (Oliger, Larken) that only know about BE can still be made to assert pin 30 for the smart boards behind them.

Gustavo then demoed his rewritten Timex bank-switching code running under an emulator: a full reimplementation of the OPEN / CLOSE / SAVE / LOAD / VERIFY / MERGE / CAT / FORMAT channel routines wired into the original Timex bank-dispatcher, with a properly patched home ROM and X-ROM. He also showed his special Spectrum ROM build — a patched 2048-style image that runs in the home bank on a TS2068 (not on a real Spectrum) and can hand control to the Pico, useful mainly for running Spectrum games. The group discussed CPM viability (needs 64K in DOCK plus home ROM kept around for keyboard routines), confirmed Tim's RAM can be enabled for writes, and sketched a memory map: lower 16K of home and lower 8K of X-ROM come from Tim's board; everything else is up for grabs in Jeff's 512K FPGA RAM.

Wrap-up actions: Tim will revise the board over the weekend to fit a $2 AliExpress plastic case (mounting holes, drop one connector, add the three-way jumpers) and share it for review. Jeff is finishing an FPGA design document listing all I/O ports for distribution to David and Gustavo. Gustavo offered to add a BASIC command-string layer (e.g. SAVE *"VED:..."  ) on top of Jeff's I/O-port interface as a follow-on gift project, and Jeff floated embedding a small soft-core CPU (PIC-class, possibly Z80 or 6502) inside the FPGA later for higher-level commands like line/circle drawing.

## Highlights

- Tim's TS-Pico v1 prototype board sent to PCB house; minor bodges identified before populating
- Bus-arbitration decision: pin 30B (bus ISO) adopted as the 'bus master' signal so TS-Pico and Jeff's FPGA can coexist
- Three-position jumper per expansion slot to let legacy Oliger/Larken boards participate via BE → pin 30
- Gustavo demoed his patched Timex bank-switching ROM with full OPEN/CLOSE/SAVE/LOAD/VERIFY/MERGE/CAT/FORMAT channel routines, plus a TS2068-only Spectrum ROM build
- Memory-map plan agreed: TS-Pico owns lower 16K home + lower 8K X-ROM; rest of address space served from Jeff's FPGA's 512K RAM, enabling CPM and Spectrum-ROM use cases

---

**Projects discussed:** [TS-Pico](../projects/ts-pico.md) · [FPGA "Advanced 2068"](../projects/fpga-2068.md)
**Topics:** [Pico / modern interfaces (UnoDos, etc.)](../topics/modern-interfaces.md) · [Hardware projects & new boards](../topics/hardware-projects.md) · [TS2068 / TC2068](../topics/ts2068.md) · [Disk & floppy systems (Larken, AERCO, Oliger)](../topics/disk-systems.md) · [Spectrum emulation & software](../topics/spectrum-emulation.md) · [CP/M](../topics/cpm.md)

> Summary generated from the meeting recording; the full transcript is kept in the group's private archive.