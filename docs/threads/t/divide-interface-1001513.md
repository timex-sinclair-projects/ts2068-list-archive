# DivIDE interface‏

**6 messages** · 2008-01-08 → 2008-01-09 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** Timex, Fred, Adam Trionfo, Rich Mellor

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. RE: DivIDE interface‏

*Adam Trionfo · Tue, 8 Jan 2008 12:47:*

```text
M. Emrah Oral, on Tue 1/08/08 at 12:28 PM, wrote:
>>
I think the DivIDE interface is 100% compatible with the 2068.
>>

The page says TC 2048.  There is no mention of the TS 2068.  I didn't read everything about the system, as I can't ever use it, but I presume that there is some sort of software for it.  This probably wouldn't work on the TS 2068 without modification, right?

Adam
_________________________________________________________________
Get the power of Windows + Web with the new Windows Live.
http://www.windowslive.com?ocid=TXT_TAGHM_Wave2_powerofwindows_012008
```

### 2. Re: [ts2068] RE: DivIDE interface‏

*Timex · Wed, 9 Jan 2008 00:13:*

```text
On Jan 8, 2008, at 8:47 PM, Adam Trionfo wrote:

>
> M. Emrah Oral, on Tue 1/08/08 at 12:28 PM, wrote:
>>>
> I think the DivIDE interface is 100% compatible with the 2068.
>>>
>
> The page says TC 2048.  There is no mention of the TS 2068.  I  
> didn't read everything about the system, as I can't ever use it,  
> but I presume that there is some sort of software for it.  This  
> probably wouldn't work on the TS 2068 without modification, right?

Besides the bus expansion port, the Timex ROM?

Je
```

### 3. Re: [ts2068] RE: DivIDE interface‏

*Fred · Wed, 9 Jan 2008 11:24:*

```text
On 09/01/2008, at 11:13, Johnny Red (Timex) wrote:
> On Jan 8, 2008, at 8:47 PM, Adam Trionfo wrote:
>>
>> M. Emrah Oral, on Tue 1/08/08 at 12:28 PM, wrote:
>>>> I think the DivIDE interface is 100% compatible with the 2068.
>>
>> The page says TC 2048.  There is no mention of the TS 2068.  I
>> didn't read everything about the system, as I can't ever use it,
>> but I presume that there is some sort of software for it.  This
>> probably wouldn't work on the TS 2068 without modification, right?
>
> Besides the bus expansion port, the Timex ROM?

The divIDE hardware has hardware traps on access to the ROM tape  
routines, as these are relocated on the TS you would have to use a  
Spectrum ROM for it to work.

Fred
```

### 4. Re: [ts2068] RE: DivIDE interface‏

*Timex · Wed, 9 Jan 2008 01:01:*

```text
On Jan 9, 2008, at 12:24 AM, Fred wrote:
> On 09/01/2008, at 11:13, Johnny Red (Timex) wrote:
>> On Jan 8, 2008, at 8:47 PM, Adam Trionfo wrote:
>>>
>>> M. Emrah Oral, on Tue 1/08/08 at 12:28 PM, wrote:
>>>>> I think the DivIDE interface is 100% compatible with the 2068.
>>>
>>> The page says TC 2048.  There is no mention of the TS 2068.  I
>>> didn't read everything about the system, as I can't ever use it,
>>> but I presume that there is some sort of software for it.  This
>>> probably wouldn't work on the TS 2068 without modification, right?
>>
>> Besides the bus expansion port, the Timex ROM?
>
> The divIDE hardware has hardware traps on access to the ROM tape
> routines, as these are relocated on the TS you would have to use a
> Spectrum ROM for it to work.

With a auto-boot Spectrum emulator cartridge it would work.
To use Timex hardware there is no need to have the HOME ROM enabled.
I have a converted AY player for Timex on a TOS disk (FDD) that I use  
with the TMX Portugal Spectrum emulator cartridge. And it works!!

Je
```

### 5. Re: [ts2068] RE: DivIDE interface‏

*Fred · Wed, 9 Jan 2008 12:14:*

```text
On 09/01/2008, at 12:01, Johnny Red (Timex) wrote:
> On Jan 9, 2008, at 12:24 AM, Fred wrote:
>>
>> The divIDE hardware has hardware traps on access to the ROM tape
>> routines, as these are relocated on the TS you would have to use a
>> Spectrum ROM for it to work.
>
> With a auto-boot Spectrum emulator cartridge it would work.
> To use Timex hardware there is no need to have the HOME ROM enabled.
> I have a converted AY player for Timex on a TOS disk (FDD) that I use
> with the TMX Portugal Spectrum emulator cartridge. And it works!!


Yes, however you get the Spectrum ROM in place, it should work (I  
*think* non-booting is fine as long as you page in before using the  
patched tape routines).

Snapshot loading should be fine either way.

Fred
```

### 6. RE: [ts2068] RE: DivIDE interface‏

*Rich Mellor · Wed, 9 Jan 2008 20:09:*

```text
So, can we clarify what needs to happen.
 
A DivIDE Plus interface costs about $130 plus shipping ($10 more if you need the through connector).  To get it to work with the TS2068, there would be the need to make a twister adaptor (cost approx $20).  The same twister could presumably also be used with the PlusD disk interface.
 
This solves the hardware - however the software is then a problem.  Someone would need to look at the PlusD operating system and the firmware for the DivIDE Plus to come up with a solution (possibly in the battery backed RAM) which would start the TS2068 with the Spectrum ROM and necessary firmware to use these devices.
 
The problem is that we do not have any TS2068s to try.  Bill Loguidice will soon have a DivIDE Plus and a TS2068, but would need the twister.
 
The question has to be what amount of interest is there in such a project - if there was sufficient interest, then if everyone clubbed together to purchase the hardware, I would let it go at cost so that someone could experiment on getting it to work with the TS2068.
 
Rich Mellor
www.rwapsoftware.co.uk


To: [email]: [email]: Wed, 9 Jan 2008 12:14:22 +1100Subject: Re: [ts2068] RE: DivIDE interface‏




On 09/01/2008, at 12:01, Johnny Red (Timex) wrote:> On Jan 9, 2008, at 12:24 AM, Fred wrote:>>>> The divIDE hardware has hardware traps on access to the ROM tape>> routines, as these are relocated on the TS you would have to use a>> Spectrum ROM for it to work.>> With a auto-boot Spectrum emulator cartridge it would work.> To use Timex hardware there is no need to have the HOME ROM enabled.> I have a converted AY player for Timex on a TOS disk (FDD) that I use> with the TMX Portugal Spectrum emulator cartridge. And it works!!Yes, however you get the Spectrum ROM in place, it should work (I *think* non-booting is fine as long as you page in before using the patched tape routines).Snapshot loading should be fine either way.Fred 






_________________________________________________________________
Telly addicts unite!
http://www.searchgamesbox.com/tvtown.shtml
```


## Indexed under

[ZX Spectrum](../../topics/zx-spectrum.md) · [Disk & floppy systems (Larken, AERCO, Oliger)](../../topics/disk-systems.md) · [Pico / modern interfaces (UnoDos, etc.)](../../topics/modern-interfaces.md)


## Indexed under

[ZX Spectrum](../../topics/zx-spectrum.md) · [Disk & floppy systems (Larken, AERCO, Oliger)](../../topics/disk-systems.md) · [Pico / modern interfaces (UnoDos, etc.)](../../topics/modern-interfaces.md)


## Indexed under

[ZX Spectrum](../../topics/zx-spectrum.md) · [Disk & floppy systems (Larken, AERCO, Oliger)](../../topics/disk-systems.md) · [Pico / modern interfaces (UnoDos, etc.)](../../topics/modern-interfaces.md)
