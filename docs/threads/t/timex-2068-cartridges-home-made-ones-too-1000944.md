# Timex 2068 cartridges... home made ones too

**10 messages** · 2006-04-24 → 2006-05-15 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** M. Emrah Oral, Jarek Adamski, rafael mnrq, Teo Zenios, joe schmoe, oralm2

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. Timex 2068 cartridges... home made ones too

*M. Emrah Oral · Mon, 24 Apr 2006 11:11*

```text
Hi.. Does anybody know if there is a way to make cartridges for the  Timex2068 at home, with off-the-shelf components, like standard EPROMs  ? Is there a circuit or PCB diagram anywhere ? I would like to make a  few cartridges. (ie. ZX SPectrum emulator, Manic Miner, etc..) for the  whole retro experience.
  
  also, I have a ZX spectrum ROM ship from a real zx spectrum. I removed  it from the PCB. It is in working condition. Is there a way I can use  that to make a ZX spectrum emulator cartridge for my 2068 ? Are the  pinouts the same as, say, a standard EPROM chip ?
  
  Anybody know ?
  
  Thanks a lot.. Have a great day...
  
		
---------------------------------
Yahoo! Messenger with Voice. Make PC-to-Phone Calls to the US (and 30+ countries) for 2¢/min or less.
```

### 2. Re: [ts2068] Timex 2068 cartridges... home made ones too

*Jarek Adamski · Mon, 24 Apr 2006 20:53*

```text
Hello!

Some time ago I have had an idea to make some universal
boards for Timex 2068 cartridges.

Yesterday I saw an offer of selling 100 29F040 memory
chips (512kB in-system reprogrammable ROM) at 0.40$ each.
Now I'm thinking what could be done with them.

You can use the ZX Spectrum ROM. AFAIK there are two
versions of it and the most common has two low level
active chip select inputs (pins 20 and 27). The pin
27 is the main difference to EPROM chip.

If you have any ideas for the cartride boards, we can
discuss them and finally make a ~50 pieces.

-- 
Jarek Adamski
```

### 3. Re: [ts2068] Timex 2068 cartridges... home made ones too

*Teo Zenios · Mon, 24 Apr 2006 15:53*

```text
----- Original Message ----- 
From: "Jarek Adamski" <[email]>
To: <[email]>
Sent: Monday, April 24, 2006 2:53 PM
Subject: Re: [ts2068] Timex 2068 cartridges... home made ones too


> Hello!
> 
> Some time ago I have had an idea to make some universal
> boards for Timex 2068 cartridges.
> 
> Yesterday I saw an offer of selling 100 29F040 memory
> chips (512kB in-system reprogrammable ROM) at 0.40$ each.
> Now I'm thinking what could be done with them.
> 
> You can use the ZX Spectrum ROM. AFAIK there are two
> versions of it and the most common has two low level
> active chip select inputs (pins 20 and 27). The pin
> 27 is the main difference to EPROM chip.
> 
> If you have any ideas for the cartride boards, we can
> discuss them and finally make a ~50 pieces.
> 
> -- 
> Jarek Adamski
> 
Do you have a target price for a finished ROM cartridge?
```

### 4. Re: [ts2068] Timex 2068 cartridges... home made ones too

*M. Emrah Oral · Mon, 24 Apr 2006 13:41*

```text
It would be really cool if it was possibble (?) to make a cartridge  (512K ?) with a bunch of things on it. Such as multiple games (and a  startup menu screen or something...) Like those ATARI 2600 cartridges  where you could choose between games.. The ZX Spectrum  ROM chip I  have has  a logo that looks awfully like the HITACHI logo, if not  identical. It would be great to use it in my 2068, since it belonged to  my first Speccy I got back in 1983. The speccy died long time ago, but  if it's "mind" could live in my 2068, that would be very cool.
  
  I am not sure what the "In-system programmable" part means, but if it  means that the cartridges can be "flashed" with binary images using the  2068 that would be great!! 

Teo Zenios <[email]> wrote:  
----- Original Message ----- 
From: "Jarek Adamski" <[email]>
To: 
Sent: Monday, April 24, 2006 2:53 PM
Subject: Re: [ts2068] Timex 2068 cartridges... home made ones too


> Hello!
> 
> Some time ago I have had an idea to make some universal
> boards for Timex 2068 cartridges.
> 
> Yesterday I saw an offer of selling 100 29F040 memory
> chips (512kB in-system reprogrammable ROM) at 0.40$ each.
> Now I'm thinking what could be done with them.
> 
> You can use the ZX Spectrum ROM. AFAIK there are two
> versions of it and the most common has two low level
> active chip select inputs (pins 20 and 27). The pin
> 27 is the main difference to EPROM chip.
> 
> If you have any ideas for the cartride boards, we can
> discuss them and finally make a ~50 pieces.
> 
> -- 
> Jarek Adamski
> 
Do you have a target price for a finished ROM cartridge?



 
Yahoo! Groups Links



 




		
---------------------------------
How low will we go? Check out Yahoo! Messengers low  PC-to-Phone call rates.
```

### 5. Re: [ts2068] Timex 2068 cartridges... home made ones too

*Jarek Adamski · Tue, 25 Apr 2006 00:40*

```text
The 512kB cartridge would wake up always with one 16kB page,
where a startup menu can be placed. This gives 31 possible
"ROMs".

Hitachi ROM is OK, just the pin 27 should be connected to
/MREQ pin 20 to /DOCK and pin 22 to /RD.

The 29F040 "is a 5-volt-only in-system Flash programmable
and erasable read only memory (PEROM)", also known as
Flash EPROM. You can load ROM contents from tape and call
a procedure to move into the PEROM chip.

With extra 32kB static memory, the cardridge could use
a bit modified ZXVGS UPB. So the rest of PEROM (480kB)
would be seen as CP/M disk, writeable with SAVE * from
BASIC. ZXVGS can load .TAP and .Z80 files and do some
more. http://zxvgs.yarek.com

The target price for ZXVGS cartridge would be $25.
At this moment I have no idea for the cases that could
be used.


-- 
Jarek Adamski
```

### 6. Re: [ts2068] Timex 2068 cartridges... home made ones too

*joe schmoe · Sat, 6 May 2006 14:42:*

```text
I have seen bare boards for the cartridges in Erics
collection that would work for what you have in
mind...after the inventory, these will be for sale.
thanks,
Neil


__________________________________________________
Do You Yahoo!?
Tired of spam?  Yahoo! Mail has the best spam protection around 
http://mail.yahoo.com
```

### 7. Re: Timex 2068 cartridges... home made ones too

*oralm2 · Mon, 08 May 2006 19:39*

```text
I would like to buy at least one of them :)

--- In [email], joe schmoe <pxx1_2000_32724@...> wrote:
>
> 
> I have seen bare boards for the cartridges in Erics
> collection that would work for what you have in
> mind...after the inventory, these will be for sale.
> thanks,
> Neil
> 
> 
> __________________________________________________
> Do You Yahoo!?
> Tired of spam?  Yahoo! Mail has the best spam protection around 
> http://mail.yahoo.com
>
```

### 8. Re: [ts2068] Timex 2068 cartridges... home made ones too

*rafael mnrq · Mon, 15 May 2006 10:05*

```text
Tomé un TS 2068, saqué la ROM 16k, inserte en su lugar la ZX ROM.
  Eso fue todo. Trabaja muy bien
   
  I take out 16K TS2068 ROM. I placed ZX ROM instead, That´s all.
   
  Rafael
  Bogotá
   
      
  

"M. Emrah Oral" <[email]> wrote:   Hi.. Does anybody know if there is a way to make cartridges for the Timex2068 at home, with off-the-shelf components, like standard EPROMs ? Is there a circuit or PCB diagram anywhere ? I would like to make a few cartridges. (ie. ZX SPectrum emulator, Manic Miner, etc..) for the whole retro experience.

also, I have a ZX spectrum ROM ship from a real zx spectrum. I removed it from the PCB. It is in working condition. Is there a way I can use that to make a ZX spectrum emulator cartridge for my 2068 ? Are the pinouts the same as, say, a standard EPROM chip ?

Anybody know ?

Thanks a lot.. Have a great day...
    
---------------------------------
  Yahoo! Messenger with Voice. Make PC-to-Phone Calls to the US (and 30+ countries) for 2¢/min or less. 
    
---------------------------------
  YAHOO! GROUPS LINKS 

    
    Visit your group "ts2068" on the web.
    
    To unsubscribe from this group, send an email to:
 [email]
    
    Your use of Yahoo! Groups is subject to the Yahoo! Terms of Service. 

    
---------------------------------
  



			
---------------------------------
Yahoo! Mail goes everywhere you do.  Get it on your phone.
```

### 9. Re: [ts2068] Timex 2068 cartridges... home made ones too

*rafael mnrq · Mon, 15 May 2006 10:05*

```text
Tomé un TS 2068, saqué la ROM 16k, inserte en su lugar la ZX ROM.
  Eso fue todo. Trabaja muy bien
   
  I take out 16K TS2068 ROM. I placed ZX ROM instead, That´s all.
   
  Rafael
  Bogotá
   
      
  

"M. Emrah Oral" <[email]> wrote:   Hi.. Does anybody know if there is a way to make cartridges for the Timex2068 at home, with off-the-shelf components, like standard EPROMs ? Is there a circuit or PCB diagram anywhere ? I would like to make a few cartridges. (ie. ZX SPectrum emulator, Manic Miner, etc..) for the whole retro experience.

also, I have a ZX spectrum ROM ship from a real zx spectrum. I removed it from the PCB. It is in working condition. Is there a way I can use that to make a ZX spectrum emulator cartridge for my 2068 ? Are the pinouts the same as, say, a standard EPROM chip ?

Anybody know ?

Thanks a lot.. Have a great day...
    
---------------------------------
  Yahoo! Messenger with Voice. Make PC-to-Phone Calls to the US (and 30+ countries) for 2¢/min or less. 
    
---------------------------------
  YAHOO! GROUPS LINKS 

    
    Visit your group "ts2068" on the web.
    
    To unsubscribe from this group, send an email to:
 [email]
    
    Your use of Yahoo! Groups is subject to the Yahoo! Terms of Service. 

    
---------------------------------
  




		
---------------------------------
New Yahoo! Messenger with Voice. Call regular phones from your PC and save big.
```

### 10. Re: [ts2068] Timex 2068 cartridges... home made ones too

*M. Emrah Oral · Mon, 15 May 2006 10:18*

```text
Yes, but there are two ROM chips.. I don't know which one..

rafael mnrq <[email]> wrote:            Tomé un TS 2068, saqué la ROM 16k, inserte en su lugar la ZX ROM.
  Eso fue todo. Trabaja muy bien
   
  I take out 16K TS2068 ROM. I placed ZX ROM instead, That´s all.
   
  Rafael
  Bogotá
   
      

   

"M. Emrah Oral" <[email]> wrote:   Hi.. Does anybody know if there is a way to make cartridges for the Timex2068 at home, with off-the-shelf components, like standard EPROMs ? Is there a circuit or PCB diagram anywhere ? I would like to make a few cartridges. (ie. ZX SPectrum emulator, Manic Miner, etc..) for the whole retro experience.

also, I have a ZX spectrum ROM ship from a real zx spectrum. I removed it from the PCB. It is in working condition. Is there a way I can use that to make a ZX spectrum emulator cartridge for my 2068 ? Are the pinouts the same as, say, a standard EPROM chip ?

Anybody know ?

Thanks a lot.. Have a great day...
    
---------------------------------
  Yahoo! Messenger with Voice. Make PC-to-Phone Calls to the US (and 30+ countries) for 2¢/min or less. 

   

---------------------------------
New Yahoo! Messenger with Voice. Call regular phones from your PC and save big.        
      
---------------------------------
   YAHOO! GROUPS LINKS 
 
    
    Visit your group "ts2068" on the web.
    
    To unsubscribe from this group, send an email to:
 [email]
    
    Your use of Yahoo! Groups is subject to the Yahoo! Terms of Service. 
 
    
---------------------------------
 
 
     

		
---------------------------------
Blab-away for as little as 1¢/min. Make  PC-to-Phone Calls using Yahoo! Messenger with Voice.
```


## Indexed under

[Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Hardware projects & new boards](../../topics/hardware-projects.md)


## Indexed under

[Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Hardware projects & new boards](../../topics/hardware-projects.md)


## Indexed under

[Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Hardware projects & new boards](../../topics/hardware-projects.md)
