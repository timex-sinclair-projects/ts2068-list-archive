# TAP-to-Cart — TS2068 Cartridge Conversion

🔧 Project · 🌲 Evergreen · **Owner:** Jeff Burrell · 2022-07 → 2022-11

*Converts a TS2068 TAP (tape) file into a cartridge image — a BIN for burning to EPROM and a DCK for emulators — so tape software can be run from, or made into, a cartridge.*

## Links

- [GitHub — 2068-TAP-To-Cart (Python)](https://github.com/timex-sinclair-projects/2068-TAP-To-Cart)
- [Online converter (taptodck)](https://timexsinclair.com/taptodck/)

## About

Jeff Burrell worked out how a TS2068 program maps into a DOCK-bank AROS cartridge image (documenting the .dck/AROS header bytes, using the 16K "States and Capitols" cartridge as a worked example) and wrote DCK-creation utilities — first a Windows-specific PowerBASIC version, then the cross-platform **Python** tool now hosted as `2068-TAP-To-Cart`. It's evergreen: complete and usable, and doesn't need ongoing change to stay valuable.

It sits in a small ecosystem of community converters worth knowing about: a **.NET console converter** that another member (qwertyfan2000) was building with hooks for inserting relocatable Z80 machine code; David's **online web converter** (taptodck on timexsinclair.com, TAP → EPROM binary + DCK); and Ryan Gray's **`.dck` info utility** in his `zx81-utils`. The standard Spectrum tools **TAP2BAS** (TAP → BASIC) and **bas2tap** (BASIC → TAP) are the usual front-end to all of these.

## Related discussions

- [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) — 55 msg · 2022-11-02 · groups.io
- [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) — 15 msg · 2022-11-02 · groups.io
- [Five more detailed questions about creating a TS2068 AROS cartridge im](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) — 13 msg · 2022-09-15 · groups.io
- [Documentation for creating and testing T/S 2068 DCK files with DOSBox](../threads/t/documentation-for-creating-and-testing-t-s-2068-dck-files-wi-7551.md) — 2 msg · 2025-01-30 · groups.io
- [Online TAP to DCK converter](https://ts2068.groups.io/g/main/message/7893) — 1 msg · 2025-03-30 · groups.io
- [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) — 2 msg · 2025-06-17 · groups.io
- [.dck file utility](../threads/t/dck-file-utility-9021.md) — 3 msg · 2026-02-04 · groups.io

## In the meetings

Discussed in 8 meeting recaps:

- [August 4, 2025 — TSU Meeting MONDAY](../meetings/2025-08-04-tsu-meeting-monday.md)
- [July 7, 2025 — TSU Meeting MONDAY](../meetings/2025-07-07-tsu-meeting-monday.md)
- [May 5, 2025 — TSU Meeting MONDAY](../meetings/2025-05-05-tsu-meeting-monday.md)
- [April 13, 2025 — TSU Meeting SUNDAY](../meetings/2025-04-13-tsu-meeting-sunday.md)
- [January 6, 2025 — TSU Meeting MONDAY](../meetings/2025-01-06-tsu-meeting-monday.md)
- [June 5, 2023 — TSU Meeting MONDAY](../meetings/2023-06-05-tsu-meeting-monday.md)
- [November 7, 2022 — Timex Sinclair User Group Meeting](../meetings/2022-11-07-timex-sinclair-user-group-meeting.md)
- [September 25, 2022 — Timex Sinclair User Group Meeting with European Friends](../meetings/2022-09-25-timex-sinclair-user-group-meeting-with-european-fr.md)

---

**Topics:** [Cartridges, EPROM & dumping](../topics/cartridges.md) · [BASIC programming](../topics/basic.md) · [Utilities & applications](../topics/utilities.md)
