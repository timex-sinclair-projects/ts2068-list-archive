# Simple Needs...

**8 messages** · 2004-07-20 → 2004-07-27 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** Jack Boatwright, rafael mnrq, bowlingusa1, David Solly, Bryan Vines, aralbrec

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. Re: [ts2068]  Spectrum Emulators Available

*Jack Boatwright · Tue, 20 Jul 2004 08:48*

```text
Group,

There are 4 working Spectrum emulators available.  These were
designed by Alvin and put together by yours truly.

They have the capability of adding a 32K RAM chip but currently do
not have one as I ran out.  Come with complete instructions,
written by Alvin, that include schematics.  These emulators are
the version that need to be activated by an OUT call, they do not
auto-boot into Spectrum mode.

For you hackers, there are also 3 boards that have problems of one
sort or another (meaning they are not working, yet) that I have
not had time to trouble-shoot.  They do not have emulator or RAM
chips installed, but are available if someone would like to get
them going.

Jack


----- Original Message ----- 
From: "bowlingusa1" <[email]>
To: <[email]>
Sent: Tuesday, July 20, 2004 5:34 AM
Subject: [ts2068] Simple Needs...


> I have a simple need.  I am pretty much a non-techie person, but
I
> would like to be able to run Spectrum programs on my 2068.  Can
> anyone sell me a hardware Speccie emulator?  Or is there any
other
> way that I can run Spectrum programs on my 2068?
>
>
>
>       Yahoo! Groups Sponsor
>             ADVERTISEMENT
>
>
>
>
>
> ----------------------------------------------------------------
----------------
> Yahoo! Groups Links
>
>   a.. To visit your group on the web, go to:
>   http://groups.yahoo.com/group/ts2068/
>
>   b.. To unsubscribe from this group, send an email to:
>   [email]
>
>   c.. Your use of Yahoo! Groups is subject to the Yahoo! Terms
of Service.
>
>
```

### 2. Simple Needs...

*bowlingusa1 · Tue, 20 Jul 2004 12:34*

```text
I have a simple need.  I am pretty much a non-techie person, but I 
would like to be able to run Spectrum programs on my 2068.  Can 
anyone sell me a hardware Speccie emulator?  Or is there any other 
way that I can run Spectrum programs on my 2068?
```

### 3. RE: [ts2068] Simple Needs...

*David Solly · Tue, 20 Jul 2004 12:54*

```text
Hello....

There are many "Spectrum" program that do run on a TS 2068 without 
modification.  (The reverse of this is also true.)  You might want to try 
loading the programs you have on an unmodified TS 2068 first before 
searching for an emulator chip.

Hope this helps somewhat.

David Solly


----Original Message Follows----
From: "bowlingusa1" <[email]>
Reply-To: [email]
To: [email]
Subject: [ts2068] Simple Needs...
Date: Tue, 20 Jul 2004 12:34:19 -0000

I have a simple need.  I am pretty much a non-techie person, but I
would like to be able to run Spectrum programs on my 2068.  Can
anyone sell me a hardware Speccie emulator?  Or is there any other
way that I can run Spectrum programs on my 2068?

_________________________________________________________________
Take charge with a pop-up guard built on patented Microsoft� SmartScreen 
Technology. 
http://join.msn.com/?pgmarket=en-ca&page=byoa/prem&xAPID=1994&DI=1034&SU=http://hotmail.com/enca&HL=Market_MSNIS_Taglines 
  Start enjoying all the benefits of MSN� Premium right now and get the 
first two months FREE*.
```

### 4. Re: [ts2068]  Spectrum Emulators Available

*Bryan Vines · Tue, 20 Jul 2004 18:29*

```text
Jack,

I'd be interested in picking up one of those Spectrum
emulator boards. I also have a question. I have a
"cartridge" file of the Zebra Systems OS64 cartridge.
I played with it a little bit with the FUSE emulator
on my regular desktop computer. It's kinda cool,
fulfilling the promise of a 64-column display and all
that. I don't know what else it does; I've never been
able to find any documentation on it.

I did some business with Stewart Newfeld of Zebra
Systems recently, winning a couple of books on an eBay
auction. I inquired about the OS64 cartridge; none
were available. When I asked whether he would mind if
I managed to get the OS64 data back on a cartridge,
Stewart said he didn't care (actually, the response
was "I don't care if you clone it. Good luck.").

Anyway, do you know of any easy way to take the data
stored in a Dock file (i.e., OS_64.DCK), burn that
back to an eprom and actually have it work?

Thanks!
--
Bryan Vines

--- Jack Boatwright <[email]> wrote:
> Group,
> 
> There are 4 working Spectrum emulators available. 
> These were
> designed by Alvin and put together by yours truly.
> 
> They have the capability of adding a 32K RAM chip
> but currently do
> not have one as I ran out.  Come with complete
> instructions,
> written by Alvin, that include schematics.  These
> emulators are
> the version that need to be activated by an OUT
> call, they do not
> auto-boot into Spectrum mode.
> 
> For you hackers, there are also 3 boards that have
> problems of one
> sort or another (meaning they are not working, yet)
> that I have
> not had time to trouble-shoot.  They do not have
> emulator or RAM
> chips installed, but are available if someone would
> like to get
> them going.
> 
> Jack
> 


		
__________________________________
Do you Yahoo!?
New and Improved Yahoo! Mail - Send 10MB messages!
http://promotions.yahoo.com/new_mail
```

### 5. Re: Spectrum Emulators Available

*aralbrec · Wed, 21 Jul 2004 17:59*

```text
--- In [email], Bryan Vines <bryankvines@y...> wrote:

> Anyway, do you know of any easy way to take the data
> stored in a Dock file (i.e., OS_64.DCK), burn that
> back to an eprom and actually have it work?

You can burn it to an EPROM and replace
the Spectrum emulator EPROM on the cartridge.
I believe Jack has an EPROM burner for his 2068.
On my own board, I used a 32k EPROM and attached
a switch to select which half of the 16K sat
in the 0-16k area.  I had both OS64 and a
Spectrum ROM selectable by switch.

The big project being discussed will also be
able to do Spectrum emulation and other
so-far-not-done things like emulate the
various Spectrum joysticks with the built-in
2068 joysticks and redirect AY sound to the
internal 2068 sound chip.  It should also be
able to run OS64, possibly with a few minor
modifications to the code (OS64 expects to
sit in the cartridge dock when in fact it
will be in an expansion bank, in all
likelihood, though I don't see harm in
running the cartridge signals to the
FPGA and leaving the option open that
the project can support cartridge images).

However, the NVRAM cartridge I spoke of a while
back would allow dozens of cartridge images
to be stored, selectable when the computer
powers up if a set of "menu keys" are pressed.
I still intend to go ahead with this at some
point as I know, especially initially, not
everyone will want to put up the $ for a bigger
project.  The big project's board might be
finished soon enough, but the project will
probably not be in an advanced state for a
year or more.  Although the chips and whatnot
will be in place, the hardware configuration
of the FPGA will take time (you program
the hardware in FPGAs as if you program software)
and the actual software drivers will take time
as well.  In a year or so I expect we'll have 2068s
connected to the internet and then I would expect
everyone will want one :-)

Alvin
```

### 6. Re: [ts2068] Simple Needs...

*rafael mnrq · Fri, 23 Jul 2004 19:41*

```text
--- bowlingusa1 <[email]> wrote:
Excuse for my poor English, please.

I'm on the easiest way:
I have two TS2068, one of them original. The second
one
without 16K rom, 16 K Zx-Spectrum instead.

If I need TS 2068, I turn on first one
If I need ZX-Spec, I turn on second one. 99 % soft.

8k rom un-touched.

Rafael
Bog-Col


		
__________________________________
Do you Yahoo!?
Yahoo! Mail Address AutoComplete - You start. We finish.
http://promotions.yahoo.com/new_mail
```

### 7. Re: [ts2068]  Spectrum Emulators Available

*Jack Boatwright · Mon, 26 Jul 2004 22:33*

```text
Having re-read this post I see that I left out some information.
These are cartridge emulators that work in the DOCK port.  They
will work with the TS2068 and should also work with the TC2068 and
UK2086.

They do not auto-boot into Spectrum mode so can be left in the
DOCK at all times if so desired, changing to Spectrum mode with
the "OUT 244,3" command and back to TS mode using "OUT 244,0".

There were only 20 of these particular cartridge emulators made.
Still 3 working ones left ... and the 3 that need repair(s).

Jack

----- Original Message ----- 
From: "Jack Boatwright" <[email]>
To: <[email]>
Sent: Tuesday, July 20, 2004 8:48 AM
Subject: Re: [ts2068] Spectrum Emulators Available


> Group,
>
> There are 4 working Spectrum emulators available.  These were
> designed by Alvin and put together by yours truly.
>
> They have the capability of adding a 32K RAM chip but currently
do
> not have one as I ran out.  Come with complete instructions,
> written by Alvin, that include schematics.  These emulators are
> the version that need to be activated by an OUT call, they do
not
> auto-boot into Spectrum mode.
>
> For you hackers, there are also 3 boards that have problems of
one
> sort or another (meaning they are not working, yet) that I have
> not had time to trouble-shoot.  They do not have emulator or RAM
> chips installed, but are available if someone would like to get
> them going.
>
> Jack
>
>
> ----- Original Message ----- 
> From: "bowlingusa1" <[email]>
> To: <[email]>
> Sent: Tuesday, July 20, 2004 5:34 AM
> Subject: [ts2068] Simple Needs...
>
>
> > I have a simple need.  I am pretty much a non-techie person,
but
> I
> > would like to be able to run Spectrum programs on my 2068.
Can
> > anyone sell me a hardware Speccie emulator?  Or is there any
> other
> > way that I can run Spectrum programs on my 2068?
> >
> >
> >
> >       Yahoo! Groups Sponsor
> >             ADVERTISEMENT
> >
> >
> >
> >
> >
>
> ----------------------------------------------------------------
> ----------------
> > Yahoo! Groups Links
> >
> >   a.. To visit your group on the web, go to:
> >   http://groups.yahoo.com/group/ts2068/
> >
> >   b.. To unsubscribe from this group, send an email to:
> >   [email]
> >
> >   c.. Your use of Yahoo! Groups is subject to the Yahoo! Terms
> of Service.
> >
> >
>
```

### 8. Re: [ts2068] Simple Needs...

*rafael mnrq · Tue, 27 Jul 2004 20:11*

```text
<[email]>

Excuse for my poor English, please.
 
I'm on the easiest way:
I have two TS2068, one of them original. The second
one without 16K rom, 16 K Zx-Spectrum instead.
 
If I need TS 2068, I turn on first one
If I need ZX-Spec, I turn on second one. 99 % soft
run.
 
8k rom un-touched.
--------------------------------------------
I made a PCB with 8255 IC, 3 ports for TS2068
I made a PCB with 8255 IC, 3 ports for PC
Easily interconnection TS2068 - PC
 
Rafael
Bog-Col



		
__________________________________
Do you Yahoo!?
New and Improved Yahoo! Mail - Send 10MB messages!
http://promotions.yahoo.com/new_mail
```


## Indexed under

[Spectrum emulation & software](../../topics/spectrum-emulation.md) · [For sale, wanted & collections](../../topics/marketplace.md)


## Indexed under

[Spectrum emulation & software](../../topics/spectrum-emulation.md) · [For sale, wanted & collections](../../topics/marketplace.md)


## Indexed under

[Spectrum emulation & software](../../topics/spectrum-emulation.md) · [For sale, wanted & collections](../../topics/marketplace.md)
