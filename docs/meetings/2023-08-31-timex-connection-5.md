# Timex Connection #5 — August 31, 2023

Episode 5 of the Timex Connection picked up the Portuguese Timex Computer archive walkthrough at October 1983 (after a gap following May). The hosts opened a folder describing the QRL fast-loading mechanism — a device that attaches to the edge connector (not the ear/mic jacks), uses a square-wave signal latched through a flip-flop on port F7, and has its own EPROM-resident operating-system software at address 0x388. They identified this as the TS 1045 fast-loading device by the same Portuguese engineer (Rui Morgado) who built an earlier analog signal-cleaner, and noted Portugal's TC 2010 square-wave tape recorder as a related thread.

The documents also captured Portugal's quality complaints about a batch of four returned TS 1500s — loose membranes, off-spec center-channel-zero tuning frequencies (Vitor Shift's measurements) — and a conference call between Alvaro Oliveira, Tony Gomes, Lou Gailey, Sam Brown and NCR about an SCLD change for the 1500 and 2068, raising the question of a PAL/UHF 1500 without the Ferranti ULA. A separate Portuguese paper proposed a BEU (BU) bundle pairing a 1500 with Interface 1, microdrives and a multi-power-supply, and Pedro Esteves' joystick-interface prototype used a modified Demo ROM cartridge port-mapped to CF.

The bulk of the session worked through a detailed October 1983 1500 cost-reduction BOM and a comparison table across original, current and cost-reduced versions. Highlights: a smaller PCB, a move from an on-board populated modulator to an Aztec modulator, a 6-vs-4-foot case change, six-chip→4408 logic reduction, screw thread pitch 6-40, and the realization that a 56pF capacitor uniquely flags the original board. They also opened the FCC Part 15 application for the TS 1510 cartridge player (signed by Al Oliveira / Fred Helenes), with EMI testing by Atlantic Research Corp. (Robert Evans, Michael Nicolai) and Galactic Gunner used as the test cartridge — a title that was apparently cartridge-converted from tape just for the test and never released. A January 1984 misfiled paper showed Dundee→Portugal cartridge sample requests (Super Math, Flight Simulator, Chess, States & Capitals).

The episode closed with a May 1985 telex showing a *second* 1500 cost-reduction version still being submitted for FCC Class II permissive change, tied to Tony Gomes' push to bring the TC 2068 into the US via Middlebury — and an open question to the audience: are there any TC 2068s in Latin America (Argentina, Chile) and, if so, do they carry an FCC mark indicating they routed through the US, or did Portugal ship them directly?

## Highlights

- QRL fast-loader (TS 1045) identified: edge-connector device with EPROM OS at 0x388, square-wave signaling, by Rui Morgado
- Portugal flagged a batch of returned 1500s for loose membranes and off-spec center-channel-zero tuning frequencies
- October 1983 cost-reduction 1500 BOM decoded: smaller PCB, Aztec modulator, 4408 logic, 6-foot case, 6-40 screws
- FCC Part 15 application for the TS 1510 cartridge player used Galactic Gunner as the test cartridge (never released)
- May 1985 telex shows a second 1500 cost-reduction still seeking FCC approval alongside Gomes' TC 2068 US push via Middlebury

---

**Topics:** [Timex Computer (European: TC2048/3256)](../topics/timex-computer-euro.md) · [TS1000 / ZX81 / TS1500](../topics/ts1000-zx81.md) · [Prototypes & rarities](../topics/prototypes.md) · [TS2068 / TC2068](../topics/ts2068.md) · [Cartridges, EPROM & dumping](../topics/cartridges.md) · [TS1510 cartridge interface](../topics/ts1510.md)

> Summary generated from the meeting recording; the full transcript is kept in the group's private archive.