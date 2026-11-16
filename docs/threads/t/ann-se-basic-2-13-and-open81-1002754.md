# ANN: SE Basic 2.13 and Open81

**5 messages** · 2010-10-11 → 2010-10-31 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** cheveron

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. ANN: SE Basic 2.13 and Open81

*cheveron · Mon, 11 Oct 2010 11:09*

```text
Hi folks,

Just a line to let you know I fixed the RENUM bug in SE Basic. As far as I can tell it's actually bug-free now. Had to remove 8-bit character support, but then I only added that to fill a bit of free space. The direct download is here:

http://bit.ly/blBlIg

In other news I've put up source for the GPL version of the TS1000 ROM:

http://sites.google.com/site/open81ROM/

Cheers!

-Andrew
```

### 2. Re: ANN: SE Basic 2.13 and Open81

*cheveron · Tue, 19 Oct 2010 08:48*

```text
SE Basic is now bumped to version 2.14. I found a bug in the detokenizer that prevented lines with embedded colour codes being edited. Had to remove the 8 new characters as there was no spare room to fix it. However I added the CAT command (which toggles 8-bit character support on and off) and the MOVE source,dest,length command (which does the Z80 block copy). Hopefully it will be uploaded later this week.
```

### 3. Re: ANN: SE Basic 2.13 and Open81

*cheveron · Fri, 22 Oct 2010 08:13*

```text
And a further bump to 2.15 because I wasn't happy with having only one command that didn't do anything or how the CAT command worked. Now ERASE resets the default palette and CAT 7 sets 7-bit character set mode and CAT 8 sets 8-bit character set mode.
```

### 4. Re: ANN: SE Basic 2.13 and Open81

*cheveron · Sat, 23 Oct 2010 05:15*

```text
And another bump to 2.16 to move the UDGs down into the former print buffer area providing an extra 168 bytes for your BASIC programs. This may not be the last version, but it is stable and mature. If you have any questions there's now an SE Basic forum at:

http://sebasic.freeforums.org/
```

### 5. Re: ANN: SE Basic 2.13 and Open81

*cheveron · Sun, 31 Oct 2010 10:51*

```text
2.18 is out and fixes an error in the ON ERR code.

> http://sebasic.freeforums.org/
```


## Indexed under

[TS1000 / ZX81 / TS1500](../../topics/ts1000-zx81.md) · [BASIC programming](../../topics/basic.md)


## Indexed under

[TS1000 / ZX81 / TS1500](../../topics/ts1000-zx81.md) · [BASIC programming](../../topics/basic.md)


## Indexed under

[TS1000 / ZX81 / TS1500](../../topics/ts1000-zx81.md) · [BASIC programming](../../topics/basic.md)
