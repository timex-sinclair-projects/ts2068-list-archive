# TS Pico Team Mtg — April 26, 2023

*Gustavo, David Anderson, Jeff Burrell*

Gustavo gave a status update on the TS-Pico ROM work he and Ricardo have been doing. The previous ROM version is testing fine with Ricardo on save/load/verify. The newer in-progress version adds a handshaking protocol over port 15 (Pico pulses bit 6 to acknowledge each block), an end-of-command return byte that surfaces real error codes (IO error, tape load error, invalid argument, nonsense in BASIC, etc.) back into the TS2068, and a planned set of special return codes that let the Pico print strings to the 2068 screen and prompt for user input — used for things like DIR listings, serial port configuration dialogs, and Wi-Fi/IP setup.

On timeline, the group agreed to lock down the TS-Pico hardware (RAM vs flash, RTC module, final circuit) during May, with a software beta no later than July, so everything is ready to present in November. The battery-backed SRAM that holds the X-ROM image was discussed: Gustavo raised data-integrity concerns and floated using AT29C-style flash that the Z80 can write directly, while keeping SRAM for the cartridge bank; the group will revisit with Tim next week. A printed manual at roughly half-letter, 16–32 pages, saddle-stitched, was scoped, with content to be frozen alongside the hardware.

Jeff's FPGA video board is nearly ready to fab. He's adding 512K SRAM and a serial flash chip to the board for future use, and discussed making the Pico's low-level comms layer swappable so the Pico could talk to his FPGA over high-speed SPI (using the Pico's second core) instead of the parallel GPIO path to the 2068 — useful later for a high-quality CP/M terminal emulator. The two boards are intended as either/or: Jeff's board can host the Pico daughter card, or users can run his board alongside the standalone TS-Pico. Gustavo asked whether the FPGA should assert bank-enable; the group settled on making ROM override optional/configurable (jumper or IO-port/flash config) so the card stays transparent in pure video mode.

Gustavo also reported he ordered a Z80 DMA chip to test whether the 2068 can have its bus taken over externally via BUSREQ/BUSACK (the schematic suggests U15 direction follows bus-acknowledge), noting DRAM refresh should be safe for block moves under 256 bytes given DMA's 3-clock cycles. David sent Gustavo a Larkin DOS ROM image he dug up and will follow up with the matching manual links; Gustavo asked David to contact Keith Watson about imaging the AERCO RPM disks, since Keith mentioned having a newer AERCO ROM version (AERCO uses NMI to move FDC data and patches IN/OUT instructions in a RAM-resident ROM copy for speed).

## Highlights

- New TS-Pico ROM adds port-15 handshaking, real error return codes, and Pico-driven screen prints/prompts
- Hardware to be frozen in May, software beta by July, target presentation in November
- Jeff's FPGA video board adds 512K SRAM + serial flash; ROM override will be optional/configurable
- Plan to make the Pico comms layer swappable (parallel GPIO vs SPI) so it can talk to the FPGA on the Pico's second core
- Gustavo ordered a Z80 DMA chip to test external bus takeover on the 2068; David sent him a Larkin DOS ROM image

---

**Projects discussed:** [TS-Pico](../projects/ts-pico.md) · [FPGA "Advanced 2068"](../projects/fpga-2068.md)
**Topics:** [Pico / modern interfaces (UnoDos, etc.)](../topics/modern-interfaces.md) · [Hardware projects & new boards](../topics/hardware-projects.md) · [TS2068 / TC2068](../topics/ts2068.md) · [Video upgrades (composite, RGB, HDMI)](../topics/video-upgrades.md) · [Machine code, Z80 & assemblers](../topics/machine-code.md) · [Disk & floppy systems (Larken, AERCO, Oliger)](../topics/disk-systems.md)

> Summary generated from the meeting recording; the full transcript is kept in the group's private archive.