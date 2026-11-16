# (2) TS2068 JOYSTICK ports?

**1 message** · 2010-03-14 → 2010-03-14 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** MISTER BEEP

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. Re: [ts2068] (2) TS2068 JOYSTICK ports?

*MISTER BEEP · Sun, 14 Mar 2010 07:43*

```text
Hello, thank you very much! 
I wrote it all down!! 
Greetings,
MB



 



  


    
      
________________________      
      The joystick connectors used on the ts2068 are the standard 9-pin "D" connectors that use a 5-switch joystick.

Pin    Signal Name          I/O Port Bit    Function
1        DIR1 (neg)              0                 stick up
2        DIR2 (neg)              1                 stick down
3        DIR3 (neg)             
 2                 stick left
4       DIR4 (neg)               3                 stick right
5        ---------                   ----                NOT USED
6       BUTTON (neg)         7                 push button
7       
 5V                       ----                 5 volt power
8       READ STROBE (n) --                  address bit 8 or 9*
9       GND                    ----                  power ground


*When addreess bit 8 is high, the READ stobe to the left joystick is driven low.  When address bit 9 is high, the READ strobe to the right joystick is driven low.

I have an old Atari joystick that worked perfectly for asbout 28
 years.

You probably know this but the STICK function reads the position of the joysticks.  Reading the values of the stick itself are a bit more complicated but the table below outlines the values:

0  -- on center (not moving)
1  -- up
5  -- up and to the left (diagonal)
4  -- left
6  -- left and down
2  -- down
10 -- down and right
8  -- right
9  -- up and right

Using binary numbers, the diagonal dircetions are read by combining the adjacent values.  For instance up left equals 5; 1 is up, plus left =4 .

5   1   9
4   0   8
6   2   10


--- On Sat, 3/13/10, MISTER BEEP <mister_beep1@ yahoo.com> wrote:

From: MISTER BEEP
 <mister_beep1@ yahoo.com>
Subject: [ts2068] TS2068 JOYSTICK ports?
To: ts2068@yahoogroups. com
Date: Saturday, March 13, 2010, 12:35 PM







 



    
      
      
      Hi there. 



Lately I try to compile some list of games working on TS2068 without need of any ZX-cardridge. Maybe finally I'll make a small WWW sites with these informations and screenshots (and DOWNLOADs of course). 



However in the process, I found that TS2068 joystick ports are NOT Kempston. 

In comparison to TC2048, that has Kempston joystick built-in. 



Can anybody tell me what standard of joystick is built-in the TS2068? 



Thanks. 

MB
```


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Joysticks & controllers](../../topics/joysticks.md)


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Joysticks & controllers](../../topics/joysticks.md)


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Joysticks & controllers](../../topics/joysticks.md)
