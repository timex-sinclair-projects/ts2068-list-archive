# Interface PCB

**5 messages** · 2004-09-06 → 2004-09-23 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** Jeff, Jarek Adamski, Jeff Burrell, alvin albrecht

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. Interface PCB

*Jeff · Mon, 06 Sep 2004 23:56*

```text
All;
  I have completed layout of the PCB based on the new schematics 
uploaded to the files area.  There are relatively few changes between 
the previous version and the final version.  The biggest change is 
that the serial lines to the PIC for flash programming now share a 
MAX 232 buffer with one of the serial ports via jumpers.

  A PDF version of the Gerber files is in "Interface_Gerbers.PDF."  
About 50% of the board was hand routed with the remainder 
autorouted.  As a result some of the routing may look a little 
strange - autorouters are notorious for doing strange and stupd 
things.  In addition, the Protel autorouter will willy-nilly rip up 
hand routed traces or route them again (redundant traces) or mess 
with the power plane connections even if you lock traces.  I have 
done a first pass to find this stuff but there may be more so 
consider these Gerbers to be preliminary.  Again, any comments or 
help looking at them would be helpful.

  I will wait a bit (about two weeks) for comments or suggestions 
before I send the Gerbers out for fab.  After that, it's stuffing the 
first protos (oh, joy) and releasing the magic smoke.  I plan to only 
order 5 of these boards for starters because I am sure something will 
be changing and I can't see much sense in having a bunch of obsolete 
PCBs laying around.

  I know this has taken longer than expected, but I've been feeling 
rather punk lately and so haven't been working on this as much as I 
should.  I hope to have at least one board assembled by the end of 
October.
```

### 2. Re: Interface PCB

*Jarek Adamski · Mon, 13 Sep 2004 09:58*

```text
--- In [email], "Jeff" <jburrell7@y...> wrote:

> I will wait a bit (about two weeks) for comments or
> suggestions before I send the Gerbers out for fab.
How do you see possibility of connecting YABUS modules?
 http://8bit.yarek.pl/hardware/bus.yabus/

Jarek Adamski
```

### 3. Re: [ts2068] Re: Interface PCB

*Jeff Burrell · Thu, 16 Sep 2004 06:23*

```text
Jerek;
  I've been giving that a lot of thought and will include a YABUS connector for the interface board.  I've been monitoring your emails and you seem to have several interesting peripherals available.
 
  BTW - where are you getting your AY chips?  I haven't found a source (although I haven't looked too hard either).

Jarek Adamski <[email]> wrote:
--- In [email], "Jeff" <jburrell7@y...> wrote:

> I will wait a bit (about two weeks) for comments or
> suggestions before I send the Gerbers out for fab.
How do you see possibility of connecting YABUS modules?
http://8bit.yarek.pl/hardware/bus.yabus/

Jarek Adamski



Yahoo! Groups SponsorADVERTISEMENT


---------------------------------
Yahoo! Groups Links

   To visit your group on the web, go to:
http://groups.yahoo.com/group/ts2068/
  
   To unsubscribe from this group, send an email to:
[email]
  
   Your use of Yahoo! Groups is subject to the Yahoo! Terms of Service. 


		
---------------------------------
Do you Yahoo!?
vote.yahoo.com - Register online to vote today!
```

### 4. RE: [ts2068] Interface PCB

*alvin albrecht · Thu, 16 Sep 2004 10:52*

```text
Hi Jeff,

>   I will wait a bit (about two weeks) for comments or suggestions
>before I send the Gerbers out for fab.  After that, it's stuffing the

Sorry about being unresponsive -- I've been otherwise occupied for
the past few weeks.  I will have time this weekend and would like
to comment before too much magic smoke is consumed :-)

Alvin

_________________________________________________________________
Scan and help eliminate destructive viruses from your inbound and outbound 
e-mail and attachments. 
http://join.msn.com/?pgmarket=en-ca&page=byoa/prem&xAPID=1994&DI=1034&SU=http://hotmail.com/enca&HL=Market_MSNIS_Taglines 
  Start enjoying all the benefits of MSN� Premium right now and get the 
first two months FREE*.
```

### 5. Re: Interface PCB

*Jeff · Thu, 23 Sep 2004 14:12*

```text
Alvin;
  I very much understand.  I have been slow on this project because 
of various other priorities lately.  Thanks

--- In [email], "alvin albrecht" <aralbrec@i...> wrote:
> 
> Hi Jeff,
> 
> >   I will wait a bit (about two weeks) for comments or suggestions
> >before I send the Gerbers out for fab.  After that, it's stuffing 
the
> 
> Sorry about being unresponsive -- I've been otherwise occupied for
> the past few weeks.  I will have time this weekend and would like
> to comment before too much magic smoke is consumed :-)
> 
> Alvin
> 
> _________________________________________________________________
> Scan and help eliminate destructive viruses from your inbound and 
outbound 
> e-mail and attachments. 
> http://join.msn.com/?pgmarket=en-
ca&page=byoa/prem&xAPID=1994&DI=1034&SU=http://hotmail.com/enca&HL=Mar
ket_MSNIS_Taglines 
>   Start enjoying all the benefits of MSN® Premium right now and get 
the 
> first two months FREE*.
```


## Indexed under

[Hardware projects & new boards](../../topics/hardware-projects.md)


## Indexed under

[Hardware projects & new boards](../../topics/hardware-projects.md)


## Indexed under

[Hardware projects & new boards](../../topics/hardware-projects.md)
