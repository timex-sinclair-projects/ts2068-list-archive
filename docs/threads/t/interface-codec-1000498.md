# Interface Codec

**3 messages** · 2004-08-05 → 2004-08-09 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** Jeff, aralbrec, Jeff Burrell

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. Interface Codec

*Jeff · Thu, 05 Aug 2004 21:06*

```text
Alvin;
  I've been looking at the PCM3008 codec for use on the interface.  
While it is not the most convenient to use it is cheap and gives a 
reasonable cost/performance benefit.  Analog Devices has a line of 
really nice ones (AD1885 for example) but they seem like they have 
more features than would be necessary.
```

### 2. Re: [ts2068] Re: Interface Codec

*Jeff Burrell · Mon, 9 Aug 2004 14:30:*

```text
I'm looking at the AD188X devices.  They have gain/mute/attenuation for each channel.  Inputs are mic (2), CD (stereo), line (stereo), video (stereo), BEEP, and mono telephone.  Outputs are mono, stereo line, and stereo headphones.  It also has variable sample rates and uses the AC'97 protocol which is pretty easy to implement in an FPGA.

aralbrec <[email]> wrote:--- In [email], "Jeff" <jburrell7@y...> wrote:

>   I've been looking at the PCM3008 codec for use on the interface.  
> While it is not the most convenient to use it is cheap and gives a 
> reasonable cost/performance benefit.  Analog Devices has a line of 
> really nice ones (AD1885 for example) but they seem like they have 
> more features than would be necessary.

I haven't had time over the last week to look at
very much but I did grab this datasheet.  It looks
like a good part.  A few others at ti's site have
AGC on their ADC inputs, which would be nice, as
well as standard analog output drivers, again nice.
If one of these things had digital volume control,
I'd be in heaven :-)  I'll have a gander at AD's
site when I have a chance.

Alvin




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
Yahoo! Mail - 50x more storage than other providers!
```

### 3. Re: Interface Codec

*aralbrec · Mon, 09 Aug 2004 19:04*

```text
--- In [email], "Jeff" <jburrell7@y...> wrote:

>   I've been looking at the PCM3008 codec for use on the interface.  
> While it is not the most convenient to use it is cheap and gives a 
> reasonable cost/performance benefit.  Analog Devices has a line of 
> really nice ones (AD1885 for example) but they seem like they have 
> more features than would be necessary.

I haven't had time over the last week to look at
very much but I did grab this datasheet.  It looks
like a good part.  A few others at ti's site have
AGC on their ADC inputs, which would be nice, as
well as standard analog output drivers, again nice.
If one of these things had digital volume control,
I'd be in heaven :-)  I'll have a gander at AD's
site when I have a chance.

Alvin
```


## Indexed under

[Hardware projects & new boards](../../topics/hardware-projects.md)


## Indexed under

[Hardware projects & new boards](../../topics/hardware-projects.md)


## Indexed under

[Hardware projects & new boards](../../topics/hardware-projects.md)
