# MLT format in ZXVGS

**1 message** · 2006-06-14 → 2006-06-14 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** Jarek Adamski

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. MLT format in ZXVGS

*Jarek Adamski · Wed, 14 Jun 2006 16:26*

```text
Hello!

MLT screen format comes from MB-02 interface, which
displayed it on normal ZX Spectrum using Z80DMA chip.
But such files can be displayed on Timex computers
without extra hardware.

Only simple attribbutes remaping is needed, because
Timex uses attribbutes in the same lines order as the
first 6kB screen data (0,8,16,24,32,40,48,56,1,9...)
while MLT stores lines as they are displayed
(0,1,2,3,4,5,6,7,8,9...).

I've made MLT.RZX for ZXVGS that makes the neccessary
convertion and also moves BASIC program up, to 30720,
to avoid data clash. To activate conversion, MLT
pictures should be loaded with 14336 length (their
normal length is 12288):
 LOAD *"IMAGE.MLT" CODE 16384,14336

Jarek Adamski
```


## Indexed under

[Games](../../topics/games.md) · [Spectrum emulation & software](../../topics/spectrum-emulation.md)


## Indexed under

[Games](../../topics/games.md) · [Spectrum emulation & software](../../topics/spectrum-emulation.md)


## Indexed under

[Games](../../topics/games.md) · [Spectrum emulation & software](../../topics/spectrum-emulation.md)
