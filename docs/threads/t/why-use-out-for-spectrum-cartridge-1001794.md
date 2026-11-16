# Why Use "Out" for Spectrum Cartridge?

**8 messages** · 2008-03-27 → 2008-03-29 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** Glen Goodwin, Jarek Adamski, Adam Trionfo, fredm, rockbobster2mars, Luis Alberto D'Ardis

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. Why Use "Out" for Spectrum Cartridge?

*Adam Trionfo · Thu, 27 Mar 2008 20:51*

```text
How come the Spectrum cartridge needs the "OUT" command issued to reboot with the Spectrum ROM?  What exactly is it doing?

If I was to put in a normal T/S 2068 cartridge, it would start when the computer turned on, right?  I wouldn't have to issue a command, would I?  I know the Vic-20 had some games that required a "SYS" command to be issued.  I never knew why this was, but I suspect the answer would be the same for both computers.

Adam
_________________________________________________________________
Windows Live Hotmail is giving away Zunes.
http://www.windowslive-hotmail.com/ZuneADay/?locale=en-US&ocid=TXT_TAGLM_Mobile_Zune_V3
```

### 2. Re: [ts2068] Why Use "Out" for Spectrum Cartridge?

*fredm · Fri, 28 Mar 2008 15:27*

```text
Hi Adam,

Quoting Adam Trionfo <[email]>:
> How come the Spectrum cartridge needs the "OUT" command issued to   
> reboot with the Spectrum ROM?  What exactly is it doing?

I believe it is a setting for the memory paging system to page in the  
bottom 16K of the dock memory bank over the home memory bank,  
replacing the built in ROM with the one on the cartridge.

I think it was done that way to allow you to leave the cartridge in  
there and activate it only when you want to.

> If I was to put in a normal T/S 2068 cartridge, it would start when   
> the computer turned on, right?  I wouldn't have to issue a command,   
> would I?

There are two types of TS cartridge (LROS and AROS I think?), one  
autostarts (most of the software produced on cartridge), the other  
doesn't like the Spectrum emulator cartridge.

There is more detail in the technical manual.

HTH,
Fred
```

### 3. Re: Why Use "Out" for Spectrum Cartridge?

*Glen Goodwin · Fri, 28 Mar 2008 11:41*

```text
Adam --

Not all Speccy emulator carts require a command -- just for the
record, I have one here which I got from Rod Humphreys of the Vancouver
Sinclair Users Group years ago which puts the machine in Spectrum mode
immediately on power-up.

Glen
0/0

Adam Trionfo wrote:
> How come the Spectrum cartridge needs the "OUT" command issued to reboot with the Spectrum ROM?  What exactly is it doing?
> 
> If I was to put in a normal T/S 2068 cartridge, it would start when the computer turned on, right?  I wouldn't have to issue a command, would I?  I know the Vic-20 had some games that required a "SYS" command to be issued.  I never knew why this was, but I suspect the answer would be the same for both computers.
> 
> Adam
> _________________________________________________________________
> Windows Live Hotmail is giving away Zunes.
> http://www.windowslive-hotmail.com/ZuneADay/?locale=en-US&ocid=TXT_TAGLM_Mobile_Zune_V3
```

### 4. Re: Why Use "Out" for Spectrum Cartridge?

*Jarek Adamski · Fri, 28 Mar 2008 17:18*

```text
Hello!

--- In [email], Glen Goodwin <acme_ent@...> wrote:
> Not all Speccy emulator carts require a command
It is possible by making an LROS/AROS using Spectrum ROM
contents. Also, by forcing the /BE line on cartridge slot,
in this case ZXROM is seen in all Home, Dock and EXROM.
But such cartridge is no more compatibile to Portuguese
Timex Computer 2068 and will cause memory conflicts on
it.

> I have one here which I got from Rod Humphreys of the
> Vancouver Sinclair Users Group years ago which puts the
> machine in Spectrum mode immediately on power-up.
Could you save the ROM to WAV/TAP file?
 SAVE "ROM" CODE 0,16384
And perhaps also the top Dock memory:
 OUT 244,51:SAVE "TOP" CODE 32768,16384

Jarek Adamski
```

### 5. Re: Why Use "Out" for Spectrum Cartridge?

*Glen Goodwin · Fri, 28 Mar 2008 17:39*

```text
Jarek --

I have an EPROM programmer here -- if you like I can read the
ROM in hex format and email it to you.  Let me know.

Glen
0/0

Jarek Adamski wrote:
> Hello!
> 
> --- In [email], Glen Goodwin <acme_ent@...> wrote:
>> Not all Speccy emulator carts require a command
> It is possible by making an LROS/AROS using Spectrum ROM
> contents. Also, by forcing the /BE line on cartridge slot,
> in this case ZXROM is seen in all Home, Dock and EXROM.
> But such cartridge is no more compatibile to Portuguese
> Timex Computer 2068 and will cause memory conflicts on
> it.
> 
>> I have one here which I got from Rod Humphreys of the
>> Vancouver Sinclair Users Group years ago which puts the
>> machine in Spectrum mode immediately on power-up.
> Could you save the ROM to WAV/TAP file?
>  SAVE "ROM" CODE 0,16384
> And perhaps also the top Dock memory:
>  OUT 244,51:SAVE "TOP" CODE 32768,16384
> 
> Jarek Adamski
> 
>
```

### 6. Re: Why Use "Out" for Spectrum Cartridge?

*Jarek Adamski · Fri, 28 Mar 2008 22:20*

```text
--- In [email], Glen Goodwin <acme_ent@...> wrote:
> I have an EPROM programmer here -- if you like I can read the
> ROM in hex format and email it to you.  Let me know.
OK, if this is simpler for you. I'm interested.
But please save it as binary.

Have a good time!
-- 
Jarek Adamski
```

### 7. RE: [ts2068] Re: Why Use "Out" for Spectrum Cartridge?

*Luis Alberto D'Ardis · Sat, 29 Mar 2008 04:45*

```text
please, send me a copy to me too :D

kind regards.

ps: that eprom programmer is able to read a bios? i mean, a pc bios?

ty 4 all.
________________________________
> To: [email]
> From: [email]
> Date: Fri, 28 Mar 2008 17:39:50 -0500
> Subject: [ts2068] Re: Why Use "Out" for Spectrum Cartridge?
> 
> 
> Jarek --
> 
> I have an EPROM programmer here -- if you like I can read the
> ROM in hex format and email it to you. Let me know.
> 
> Glen
> 0/0
> 
> Jarek Adamski wrote:
>> Hello!
>>
>> --- In [email], Glen Goodwin  wrote:
>>> Not all Speccy emulator carts require a command
>> It is possible by making an LROS/AROS using Spectrum ROM
>> contents. Also, by forcing the /BE line on cartridge slot,
>> in this case ZXROM is seen in all Home, Dock and EXROM.
>> But such cartridge is no more compatibile to Portuguese
>> Timex Computer 2068 and will cause memory conflicts on
>> it.
>>
>>> I have one here which I got from Rod Humphreys of the
>>> Vancouver Sinclair Users Group years ago which puts the
>>> machine in Spectrum mode immediately on power-up.
>> Could you save the ROM to WAV/TAP file?
>> SAVE "ROM" CODE 0,16384
>> And perhaps also the top Dock memory:
>> OUT 244,51:SAVE "TOP" CODE 32768,16384
>>
>> Jarek Adamski
>>
>>
> 
> 

_________________________________________________________________
Express yourself instantly with MSN Messenger! Download today it's FREE!
http://messenger.msn.click-url.com/go/onm00200471ave/direct/01/
```

### 8. Re: Why Use "Out" for Spectrum Cartridge?

*rockbobster2mars · Sat, 29 Mar 2008 02:11*

```text
My Spectrum cart is an outboard unit that plugs into the expansion
connector. There is a small switch to set in Spectrum or 2068 mode and
it starts up in the selected mode.

I took the ROM out and put it in the Larken socket and in there it
required the OUT command to make it go.

--- In [email], Adam Trionfo <ballyalley@...> wrote:
>
> 
> How come the Spectrum cartridge needs the "OUT" command issued to
reboot with the Spectrum ROM?  What exactly is it doing?
> 
> If I was to put in a normal T/S 2068 cartridge, it would start when
the computer turned on, right?  I wouldn't have to issue a command,
would I?  I know the Vic-20 had some games that required a "SYS"
command to be issued.  I never knew why this was, but I suspect the
answer would be the same for both computers.
> 
> Adam
> _________________________________________________________________
> Windows Live Hotmail is giving away Zunes.
>
http://www.windowslive-hotmail.com/ZuneADay/?locale=en-US&ocid=TXT_TAGLM_Mobile_Zune_V3
>
```


## Indexed under

[Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Machine code, Z80 & assemblers](../../topics/machine-code.md) · [Spectrum emulation & software](../../topics/spectrum-emulation.md)


## Indexed under

[Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Machine code, Z80 & assemblers](../../topics/machine-code.md) · [Spectrum emulation & software](../../topics/spectrum-emulation.md)


## Indexed under

[Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Machine code, Z80 & assemblers](../../topics/machine-code.md) · [Spectrum emulation & software](../../topics/spectrum-emulation.md)
