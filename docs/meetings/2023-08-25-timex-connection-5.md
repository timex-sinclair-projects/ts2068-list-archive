# Timex Connection #5 — August 25, 2023

*David Anderson, João*

Episode 5 of the TS-1500 deep-dive: David and João continue working through the surviving Timex Portugal document trove, this time spanning roughly April–May 1983 — the four weeks before the TS-1500 was announced in the US. They open with what looks like the **final logic translation of the SCLD VLSI** (revisions A through H, weekly through January 1983), drawn up by NCR's Miamisburg, Ohio facility, then move through a 300-baud direct-connect modem specification (with two proposed modem variants for the 1500) and a wall-mount **TS-2000 power supply** spec — the TS-2000 designation that would eventually become the TS-2068, rated at 14 V output.

The heart of the episode is the **Portugal-vs-Middlebury TS-1500 design fight**. A late-April US analysis lays out the two proposals side by side: Portugal's design reuses existing Ferranti ULAs (cheaper, but with thermal-drift problems after 20–25 minutes and no fix for late-model color TV tuning), while Middlebury's design uses the new NCR custom SCLD and a redesigned RF stage. Both versions fail RFI testing in their first runs, and an accidentally-destroyed Portugal prototype (a printer power lead plugged into the computer) holds up the comparison. The current plan as of early May is to build 500 Portugal units and 250 Middlebury engineering prototypes, with quality control producing a risk-assessment report by June 1st — a week before the public announcement of a computer they still don't know how to ship.

Along the way the pair confirm several long-suspected details from the documents: the early PCBs for the Portugal prototypes were manufactured by **Prestwick Circuits Limited (PCL) in Scotland** — strong evidence for the long-rumored link between PCL and former Timex Portugal GM Stuart Bickerstaff, who appears in the CC line. They also walk through an **April 13 TS-1510 cartridge-interface logic-design proposal** (8K and 8K+16K cartridges, chip-on-board construction, its own internal supply and heat sink — only three or four cartridges ever shipped), discuss a pulse-reshaper / "Winky board"-style fast loader that Portugal proposed as an external cassette aid, and note a second 1500 unit (from the Luis Bandeira lot) that uses a Ferranti ULA and PAL, confirming the early-phase machines. Next episode picks up in October 1983, where the QRL peripheral — with its own filtering and save/load routines that bypass the EAR/MIC path — first appears.

## Highlights

- Final-logic-translation SCLD schematics show weekly revisions A–H from late Dec 1982 through Jan 1983 at NCR Miamisburg, Ohio.
- Late-April US analysis compares Portugal's Ferranti-ULA design against Middlebury's NCR SCLD design — both failing initial RFI tests.
- Plan as of May 8 1983: 500 Portugal units + 250 Middlebury engineering prototypes, with a risk-assessment decision targeted for June 1.
- Early TS-1500 prototype PCBs were manufactured by Prestwick Circuits Limited in Scotland, tying back to former Timex Portugal GM Stuart Bickerstaff.
- April 13 TS-1510 cartridge-interface proposal: 8K and 8K+16K ROM cartridges, chip-on-board, internal power supply with heat sink.

---

**Topics:** [TS1000 / ZX81 / TS1500](../topics/ts1000-zx81.md) · [Prototypes & rarities](../topics/prototypes.md) · [Timex Computer (European: TC2048/3256)](../topics/timex-computer-euro.md) · [TS1510 cartridge interface](../topics/ts1510.md) · [Cartridges, EPROM & dumping](../topics/cartridges.md) · [Tape & library archiving (TAP/TZX)](../topics/archiving.md)

> Summary generated from the meeting recording; the full transcript is kept in the group's private archive.