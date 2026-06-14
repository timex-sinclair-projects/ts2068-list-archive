# David & Joao — July 6, 2023

*David Anderson, João Ramos*

Third episode of the Timex Connection series with David Anderson and João Ramos, continuing the deep dive into the TS1500's origins by working through the 1983 paperwork. João opened with museum news — he has consolidated the rest of his Spectrum/Timex collection at the museum, and the recent Street Gaming festival in Portugal drove a batch of Spectrum repairs (composite mods, membrane swaps) so an original Spectrum could be used at the event rather than a clone. He then showed a black-cased computer with a 'Sinclair Spectrum' sticker built on an issue 2/3 Spectrum board, and explained — based on testimony from Timex Portugal's Luís Bandeira — that during a problem with the main Spectrum case mould, Sinclair authorised Portugal to run a few hundred machines in a slightly different case for the small Portuguese market. The same grill-pattern case later became the silver TS1500 shell, and David and João concluded that Gary Grimes most likely picked up the grill motif from the existing 1500 case when designing the 2068, since the cases had to be in hand by late 1982 for the press releases.

The bulk of the meeting was a page-by-page walk through Kim Paternoster's February 1983 TS1500 product-specification draft and the surrounding February memos. Highlights from the spec: a 40-key silicone rubber tactile keyboard (adopting the Portuguese proposal), single-key keyword entry with 22 graphic characters, automatic syntax checking on line entry, default TV channel 2 with software-selectable channel 3 (no hardware switch on the 1500, unlike the TS1000 — though an unpopulated switch footprint survives on at least one PAL/UHF Ferranti-ULA board), and the curious note that a ROM-based BASIC program should not contain a line 3 because of the channel-select behaviour. They also flagged the RAM-pack mapping: with a 16K pack attached, the pack occupies the first 16K block and the internal 16K is remapped above it — the opposite of what most US articles assumed, but sensible for compatibility with other 16K peripherals.

Hardware archaeology on João's Ferranti-ULA 1500 showed an 8248 (late Nov 1982) date code on the ULA and 8217/8243 RAM, consistent with this being the earliest 1500 variant — produced before the SCLD master-IC version that the February spec describes. The TA227P modulator/PLL-oscillator spec is dated August 1982, suggesting work on the 1500 was already under way months before the first surviving December 1982 document. Other February memos covered the cassette interface (Patrick, Belpaso, Yoder, White), power-supply loading hand-calculations, mechanical/connector fatigue tests, the shared TS1500/TS2000 wall-mount AC adapter, and prototype modulator component changes.

They closed with a brief discussion of feedback on the series (view counts on the more physical first episode were higher, but both agreed the documentary deep-dives are worth doing for the record), a quick unsuccessful Windows search of the document index for any NCR references that might tie back to the F-numbers on the SCLD chips, and an agreement to pick up in March 1983 next time — with three months of TS1500 development still to cover before the May launch.

## Highlights

- Portuguese 'Sinclair Spectrum' machines in a black TS1500-style case were a small authorised run during a Spectrum case-mould problem (per Luís Bandeira).
- The TS1500 grill-pattern case predates Gary Grimes' 2068 design — Grimes likely took the grill cue from the existing 1500.
- Kim Paternoster's Feb 1983 TS1500 spec confirms 40-key rubber keyboard, syntax-check-on-entry, and software channel select (no hardware switch).
- RAM-pack mapping on the 1500: the external 16K becomes the first block and internal RAM shifts above it — opposite of the common US assumption.
- Ferranti-ULA 1500 (ULA dated 8248, Aug-82 modulator spec) predates the SCLD version, pushing the project's start earlier than the first surviving Dec-82 memo.

---

**Topics:** [TS1000 / ZX81 / TS1500](../topics/ts1000-zx81.md) · [Prototypes & rarities](../topics/prototypes.md) · [Timex Computer (European: TC2048/3256)](../topics/timex-computer-euro.md) · [Repair & restoration](../topics/repair.md) · [User group meetings & events](../topics/meetings.md)

> Summary generated from the meeting recording; the full transcript is kept in the group's private archive.