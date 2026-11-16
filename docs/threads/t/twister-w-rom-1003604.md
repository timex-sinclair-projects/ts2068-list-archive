# Twister w/ ROM

**19 messages** · 2015-03-19 → 2015-04-06 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** david, CoCoDemus, Cocodemus, Bill Loguidice, Juan Jose Velez, Marvio Santos, Pete Rittwage, Don Dindang, David Anderson, fuentesea

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. S-video on TS2068

*CoCoDemus · Thu, 19 Mar 2015 08:53*

```text
Hi all,

I managed to make a s-video driver amp:

https://scontent.xx.fbcdn.net/hphotos-xpa1/v/t1.0-9/11073428_10206133686243861_7502642098236645798_n.jpg?oh�61e988a1bbd9c530b78a47a90a500d&oeUB4C039

https://fbcdn-sphotos-b-a.akamaihd.net/hphotos-ak-xap1/v/t1.0-9/10995603_10206133686483867_3479002181078307454_n.jpg?oh�f1cf052c81601c258a32a1cf7776ba&oeU70FE3B&__gda__34365038_bb68e04b2ab6801fec20cacd0513be61

https://scontent.xx.fbcdn.net/hphotos-xpf1/v/t1.0-9/11070845_10206133686723873_6074647745903685540_n.jpg?oh	8d8090f884a109c28052e697c211c8&oeU7345E4


I'm still trying to get RGB out of it but still have issues. To use with a
GBS8200 or a 15Khz monitor.


Luis Felipe Antoniosi
```

### 2. Hello - and a question!

*Pete Rittwage · Thu, 19 Mar 2015 15:58*

```text
Greetings,

I recently found Richard Atkinson's website about the switchable TX2068/ZX
Spectrum and thought I would make a comment and ask a question.

I acquired one of these a while back and in order to get Spectrum
compatibility, I found a ROM from the "TS2048" and burned that to replace
the "home" ROM. I didn't bother to do anything with the "EX" ROM, it's
still in place. The 2048 ROM is 99.9% a Spectrum ROM, with only a small
patch to the startup code to send the OUT255,0 (like Richard's patch
does).

I didn't cut any traces, lift any pins, or anything- a 27256 (doubled up
2048 ROM) just worked fine without modification. I get full Spectrum
compatibility and it boots every time. Is there a problem with this
"hack"?

I didn't understand in the manual why it wants you to mod the board and
tie pin 1 to 28... Pin 1 is programming voltage, which isn't needed. Maybe
the other mods are only for the EX ROM being swapped for EPROM?

-Pete Rittwage
```

### 3. Re: [ts2068] Hello - and a question!

*Don Dindang · Fri, 20 Mar 2015 05:42*

```text
I didn't understand in the manual why it wants you to mod the board and
tie pin 1 to 28... Pin 1 is programming voltage, which isn't needed. Maybe
the other mods are only for the EX ROM being swapped for EPROM?
### Because it is an Eprom, when not programming pin 1 have to be at 5V.
 
     From: "'Pete Rittwage' [email] [ts2068]" <[email]>
 To: [email] 
 Sent: Thursday, March 19, 2015 12:58 PM
 Subject: [ts2068] Hello - and a question!
   
    Greetings,

I recently found Richard Atkinson's website about the switchable TX2068/ZX
Spectrum and thought I would make a comment and ask a question.

I acquired one of these a while back and in order to get Spectrum
compatibility, I found a ROM from the "TS2048" and burned that to replace
the "home" ROM. I didn't bother to do anything with the "EX" ROM, it's
still in place. The 2048 ROM is 99.9% a Spectrum ROM, with only a small
patch to the startup code to send the OUT255,0 (like Richard's patch
does).

I didn't cut any traces, lift any pins, or anything- a 27256 (doubled up
2048 ROM) just worked fine without modification. I get full Spectrum
compatibility and it boots every time. Is there a problem with this
"hack"?

I didn't understand in the manual why it wants you to mod the board and
tie pin 1 to 28... Pin 1 is programming voltage, which isn't needed. Maybe
the other mods are only for the EX ROM being swapped for EPROM?

-Pete Rittwage

  #yiv9274873342 #yiv9274873342 -- #yiv9274873342ygrp-mkp {border:1px solid #d8d8d8;font-family:Arial;margin:10px 0;padding:0 10px;}#yiv9274873342 #yiv9274873342ygrp-mkp hr {border:1px solid #d8d8d8;}#yiv9274873342 #yiv9274873342ygrp-mkp #yiv9274873342hd {color:#628c2a;font-size:85%;font-weight:700;line-height:122%;margin:10px 0;}#yiv9274873342 #yiv9274873342ygrp-mkp #yiv9274873342ads {margin-bottom:10px;}#yiv9274873342 #yiv9274873342ygrp-mkp .yiv9274873342ad {padding:0 0;}#yiv9274873342 #yiv9274873342ygrp-mkp .yiv9274873342ad p {margin:0;}#yiv9274873342 #yiv9274873342ygrp-mkp .yiv9274873342ad a {color:#0000ff;text-decoration:none;}#yiv9274873342 #yiv9274873342ygrp-sponsor #yiv9274873342ygrp-lc {font-family:Arial;}#yiv9274873342 #yiv9274873342ygrp-sponsor #yiv9274873342ygrp-lc #yiv9274873342hd {margin:10px 0px;font-weight:700;font-size:78%;line-height:122%;}#yiv9274873342 #yiv9274873342ygrp-sponsor #yiv9274873342ygrp-lc .yiv9274873342ad {margin-bottom:10px;padding:0 0;}#yiv9274873342 #yiv9274873342actions {font-family:Verdana;font-size:11px;padding:10px 0;}#yiv9274873342 #yiv9274873342activity {background-color:#e0ecee;float:left;font-family:Verdana;font-size:10px;padding:10px;}#yiv9274873342 #yiv9274873342activity span {font-weight:700;}#yiv9274873342 #yiv9274873342activity span:first-child {text-transform:uppercase;}#yiv9274873342 #yiv9274873342activity span a {color:#5085b6;text-decoration:none;}#yiv9274873342 #yiv9274873342activity span span {color:#ff7900;}#yiv9274873342 #yiv9274873342activity span .yiv9274873342underline {text-decoration:underline;}#yiv9274873342 .yiv9274873342attach {clear:both;display:table;font-family:Arial;font-size:12px;padding:10px 0;width:400px;}#yiv9274873342 .yiv9274873342attach div a {text-decoration:none;}#yiv9274873342 .yiv9274873342attach img {border:none;padding-right:5px;}#yiv9274873342 .yiv9274873342attach label {display:block;margin-bottom:5px;}#yiv9274873342 .yiv9274873342attach label a {text-decoration:none;}#yiv9274873342 blockquote {margin:0 0 0 4px;}#yiv9274873342 .yiv9274873342bold {font-family:Arial;font-size:13px;font-weight:700;}#yiv9274873342 .yiv9274873342bold a {text-decoration:none;}#yiv9274873342 dd.yiv9274873342last p a {font-family:Verdana;font-weight:700;}#yiv9274873342 dd.yiv9274873342last p span {margin-right:10px;font-family:Verdana;font-weight:700;}#yiv9274873342 dd.yiv9274873342last p span.yiv9274873342yshortcuts {margin-right:0;}#yiv9274873342 div.yiv9274873342attach-table div div a {text-decoration:none;}#yiv9274873342 div.yiv9274873342attach-table {width:400px;}#yiv9274873342 div.yiv9274873342file-title a, #yiv9274873342 div.yiv9274873342file-title a:active, #yiv9274873342 div.yiv9274873342file-title a:hover, #yiv9274873342 div.yiv9274873342file-title a:visited {text-decoration:none;}#yiv9274873342 div.yiv9274873342photo-title a, #yiv9274873342 div.yiv9274873342photo-title a:active, #yiv9274873342 div.yiv9274873342photo-title a:hover, #yiv9274873342 div.yiv9274873342photo-title a:visited {text-decoration:none;}#yiv9274873342 div#yiv9274873342ygrp-mlmsg #yiv9274873342ygrp-msg p a span.yiv9274873342yshortcuts {font-family:Verdana;font-size:10px;font-weight:normal;}#yiv9274873342 .yiv9274873342green {color:#628c2a;}#yiv9274873342 .yiv9274873342MsoNormal {margin:0 0 0 0;}#yiv9274873342 o {font-size:0;}#yiv9274873342 #yiv9274873342photos div {float:left;width:72px;}#yiv9274873342 #yiv9274873342photos div div {border:1px solid #666666;height:62px;overflow:hidden;width:62px;}#yiv9274873342 #yiv9274873342photos div label {color:#666666;font-size:10px;overflow:hidden;text-align:center;white-space:nowrap;width:64px;}#yiv9274873342 #yiv9274873342reco-category {font-size:77%;}#yiv9274873342 #yiv9274873342reco-desc {font-size:77%;}#yiv9274873342 .yiv9274873342replbq {margin:4px;}#yiv9274873342 #yiv9274873342ygrp-actbar div a:first-child {margin-right:2px;padding-right:5px;}#yiv9274873342 #yiv9274873342ygrp-mlmsg {font-size:13px;font-family:Arial, helvetica, clean, sans-serif;}#yiv9274873342 #yiv9274873342ygrp-mlmsg table {font-size:inherit;font:100%;}#yiv9274873342 #yiv9274873342ygrp-mlmsg select, #yiv9274873342 input, #yiv9274873342 textarea {font:99% Arial, Helvetica, clean, sans-serif;}#yiv9274873342 #yiv9274873342ygrp-mlmsg pre, #yiv9274873342 code {font:115% monospace;}#yiv9274873342 #yiv9274873342ygrp-mlmsg * {line-height:1.22em;}#yiv9274873342 #yiv9274873342ygrp-mlmsg #yiv9274873342logo {padding-bottom:10px;}#yiv9274873342 #yiv9274873342ygrp-msg p a {font-family:Verdana;}#yiv9274873342 #yiv9274873342ygrp-msg p#yiv9274873342attach-count span {color:#1E66AE;font-weight:700;}#yiv9274873342 #yiv9274873342ygrp-reco #yiv9274873342reco-head {color:#ff7900;font-weight:700;}#yiv9274873342 #yiv9274873342ygrp-reco {margin-bottom:20px;padding:0px;}#yiv9274873342 #yiv9274873342ygrp-sponsor #yiv9274873342ov li a {font-size:130%;text-decoration:none;}#yiv9274873342 #yiv9274873342ygrp-sponsor #yiv9274873342ov li {font-size:77%;list-style-type:square;padding:6px 0;}#yiv9274873342 #yiv9274873342ygrp-sponsor #yiv9274873342ov ul {margin:0;padding:0 0 0 8px;}#yiv9274873342 #yiv9274873342ygrp-text {font-family:Georgia;}#yiv9274873342 #yiv9274873342ygrp-text p {margin:0 0 1em 0;}#yiv9274873342 #yiv9274873342ygrp-text tt {font-size:120%;}#yiv9274873342 #yiv9274873342ygrp-vital ul li:last-child {border-right:none !important;}#yiv9274873342
```

### 4. Re: S-video on TS2068

*david · 20 Mar 2015 07:10:27 -*

```text
Very nice, Luis.

What does the file manager screen capture relate to?
```

### 5. Re: [ts2068] Re: S-video on TS2068

*CoCoDemus · Fri, 20 Mar 2015 12:41*

```text
It's the divMMC menu.


http://www.bytedelight.com/


Luis Felipe Antoniosi






On Fri, Mar 20, 2015 at 10:10 AM, [email] [ts2068] <
[email]> wrote:


>
>
> Very nice, Luis.
>
> What does the file manager screen capture relate to?
>  
>
```

### 6. Re: [ts2068] Re: S-video on TS2068

*david · 22 Mar 2015 09:31:18 -*

```text
Ah. I think from your prior messages you said you put a 2048 rom into your TS 2068 and that made the divMMC work for you?

Does the divMMC work with the stock 2068 rom?
```

### 7. Re: [ts2068] Re: S-video on TS2068

*Cocodemus · Sun, 22 Mar 2015 13:19*

```text
You have to replace the original otherwise it wont work. Even with emulator cartridge


Sent from my iPhone


> On Mar 22, 2015, at 12:31 PM, [email] [ts2068] <[email]> wrote:
> 
> Ah. I think from your prior messages you said you put a 2048 rom into your TS 2068 and that made the divMMC work for you?
> 
> Does the divMMC work with the stock 2068 rom?
> 
>
```

### 8. Re: [ts2068] Re: S-video on TS2068

*david · 22 Mar 2015 13:06:59 -*

```text
Thank you! I'm thinking about building the 128+ converter in the files section and tack a twister on it. See how it goes.
```

### 9. Twister w/ ROM

*david · 03 Apr 2015 10:16:53 -*

```text
Just a quick follow-up... not long after posting my message about building a twister, Don Dindang put some twister/Spectrum rom boards up on ebay and I purchased one.
```

### 10. Re: [ts2068] Twister w/ ROM

*Bill Loguidice · Fri, 3 Apr 2015 14:34:*

```text
Do you have an eBay link?


===================================================
Bill Loguidice, Managing Director; Armchair Arcade, Inc.
<http://www.armchairarcade.com>
===================================================
Authored Books
<http://www.amazon.com/Bill-Loguidice/e/B001U7W3YS/ref=ntt_dp_epwbk_1> and
Film <http://www.armchairarcade.com/film>; About me and other ways to get
in touch <http://about.me/billloguidice>
===================================================


On Fri, Apr 3, 2015 at 1:16 PM, [email] [ts2068] <
[email]> wrote:


>
>
> Just a quick follow-up... not long after posting my message about building
> a twister, Don Dindang put some twister/Spectrum rom boards up on ebay and
> I purchased one.
>  
>
```

### 11. Re: Twister w/ ROM

*David Anderson · Sat, 04 Apr 2015 09:04*

```text
Hi Bill,

Don's a member of this group; he's [email].

Here's the ebay link:
http://www.ebay.com/itm/121605523078

Best,
David
```

### 12. Re: [ts2068] Re: Twister w/ ROM

*Bill Loguidice · Sat, 4 Apr 2015 12:14:*

```text
Thanks, I'll try to get in touch with him. It looks like a great price.


===================================================
Bill Loguidice, Managing Director; Armchair Arcade, Inc.
<http://www.armchairarcade.com>
===================================================
Authored Books
<http://www.amazon.com/Bill-Loguidice/e/B001U7W3YS/ref=ntt_dp_epwbk_1> and
Film <http://www.armchairarcade.com/film>; About me and other ways to get
in touch <http://about.me/billloguidice>
===================================================


On Sat, Apr 4, 2015 at 9:04 AM, David Anderson [email] [ts2068]
<[email]> wrote:


>
>
> Hi Bill,
>
> Don's a member of this group; he's [email].
>
> Here's the ebay link:
> http://www.ebay.com/itm/121605523078
>
> Best,
> David
>  
>
```

### 13. Re: [ts2068] Re: Twister w/ ROM

*Juan Jose Velez · Mon, 6 Apr 2015 00:06:*

```text
Already sold out! It's cool that it has the ZX Spectrum bios attached to it. I hope he has more for sale soon... ---
Juan Jose Velez
      From: "Bill Loguidice [email] [ts2068]" <[email]>
 To: [email] 
 Sent: Saturday, April 4, 2015 10:14 AM
 Subject: Re: [ts2068] Re: Twister w/ ROM
   
    Thanks, I'll try to get in touch with him. It looks like a great price.
===================================================
Bill Loguidice, Managing Director; Armchair Arcade, Inc.
===================================================
Authored Books and Film; About me and other ways to get in touch
===================================================

On Sat, Apr 4, 2015 at 9:04 AM, David Anderson [email] [ts2068] <[email]> wrote:

     Hi Bill,

Don's a member of this group; he's [email].

Here's the ebay link:
http://www.ebay.com/itm/121605523078

Best,
David
   

  #yiv3054477716 #yiv3054477716 -- #yiv3054477716ygrp-mkp {border:1px solid #d8d8d8;font-family:Arial;margin:10px 0;padding:0 10px;}#yiv3054477716 #yiv3054477716ygrp-mkp hr {border:1px solid #d8d8d8;}#yiv3054477716 #yiv3054477716ygrp-mkp #yiv3054477716hd {color:#628c2a;font-size:85%;font-weight:700;line-height:122%;margin:10px 0;}#yiv3054477716 #yiv3054477716ygrp-mkp #yiv3054477716ads {margin-bottom:10px;}#yiv3054477716 #yiv3054477716ygrp-mkp .yiv3054477716ad {padding:0 0;}#yiv3054477716 #yiv3054477716ygrp-mkp .yiv3054477716ad p {margin:0;}#yiv3054477716 #yiv3054477716ygrp-mkp .yiv3054477716ad a {color:#0000ff;text-decoration:none;}#yiv3054477716 #yiv3054477716ygrp-sponsor #yiv3054477716ygrp-lc {font-family:Arial;}#yiv3054477716 #yiv3054477716ygrp-sponsor #yiv3054477716ygrp-lc #yiv3054477716hd {margin:10px 0px;font-weight:700;font-size:78%;line-height:122%;}#yiv3054477716 #yiv3054477716ygrp-sponsor #yiv3054477716ygrp-lc .yiv3054477716ad {margin-bottom:10px;padding:0 0;}#yiv3054477716 #yiv3054477716actions {font-family:Verdana;font-size:11px;padding:10px 0;}#yiv3054477716 #yiv3054477716activity {background-color:#e0ecee;float:left;font-family:Verdana;font-size:10px;padding:10px;}#yiv3054477716 #yiv3054477716activity span {font-weight:700;}#yiv3054477716 #yiv3054477716activity span:first-child {text-transform:uppercase;}#yiv3054477716 #yiv3054477716activity span a {color:#5085b6;text-decoration:none;}#yiv3054477716 #yiv3054477716activity span span {color:#ff7900;}#yiv3054477716 #yiv3054477716activity span .yiv3054477716underline {text-decoration:underline;}#yiv3054477716 .yiv3054477716attach {clear:both;display:table;font-family:Arial;font-size:12px;padding:10px 0;width:400px;}#yiv3054477716 .yiv3054477716attach div a {text-decoration:none;}#yiv3054477716 .yiv3054477716attach img {border:none;padding-right:5px;}#yiv3054477716 .yiv3054477716attach label {display:block;margin-bottom:5px;}#yiv3054477716 .yiv3054477716attach label a {text-decoration:none;}#yiv3054477716 blockquote {margin:0 0 0 4px;}#yiv3054477716 .yiv3054477716bold {font-family:Arial;font-size:13px;font-weight:700;}#yiv3054477716 .yiv3054477716bold a {text-decoration:none;}#yiv3054477716 dd.yiv3054477716last p a {font-family:Verdana;font-weight:700;}#yiv3054477716 dd.yiv3054477716last p span {margin-right:10px;font-family:Verdana;font-weight:700;}#yiv3054477716 dd.yiv3054477716last p span.yiv3054477716yshortcuts {margin-right:0;}#yiv3054477716 div.yiv3054477716attach-table div div a {text-decoration:none;}#yiv3054477716 div.yiv3054477716attach-table {width:400px;}#yiv3054477716 div.yiv3054477716file-title a, #yiv3054477716 div.yiv3054477716file-title a:active, #yiv3054477716 div.yiv3054477716file-title a:hover, #yiv3054477716 div.yiv3054477716file-title a:visited {text-decoration:none;}#yiv3054477716 div.yiv3054477716photo-title a, #yiv3054477716 div.yiv3054477716photo-title a:active, #yiv3054477716 div.yiv3054477716photo-title a:hover, #yiv3054477716 div.yiv3054477716photo-title a:visited {text-decoration:none;}#yiv3054477716 div#yiv3054477716ygrp-mlmsg #yiv3054477716ygrp-msg p a span.yiv3054477716yshortcuts {font-family:Verdana;font-size:10px;font-weight:normal;}#yiv3054477716 .yiv3054477716green {color:#628c2a;}#yiv3054477716 .yiv3054477716MsoNormal {margin:0 0 0 0;}#yiv3054477716 o {font-size:0;}#yiv3054477716 #yiv3054477716photos div {float:left;width:72px;}#yiv3054477716 #yiv3054477716photos div div {border:1px solid #666666;height:62px;overflow:hidden;width:62px;}#yiv3054477716 #yiv3054477716photos div label {color:#666666;font-size:10px;overflow:hidden;text-align:center;white-space:nowrap;width:64px;}#yiv3054477716 #yiv3054477716reco-category {font-size:77%;}#yiv3054477716 #yiv3054477716reco-desc {font-size:77%;}#yiv3054477716 .yiv3054477716replbq {margin:4px;}#yiv3054477716 #yiv3054477716ygrp-actbar div a:first-child {margin-right:2px;padding-right:5px;}#yiv3054477716 #yiv3054477716ygrp-mlmsg {font-size:13px;font-family:Arial, helvetica, clean, sans-serif;}#yiv3054477716 #yiv3054477716ygrp-mlmsg table {font-size:inherit;font:100%;}#yiv3054477716 #yiv3054477716ygrp-mlmsg select, #yiv3054477716 input, #yiv3054477716 textarea {font:99% Arial, Helvetica, clean, sans-serif;}#yiv3054477716 #yiv3054477716ygrp-mlmsg pre, #yiv3054477716 code {font:115% monospace;}#yiv3054477716 #yiv3054477716ygrp-mlmsg * {line-height:1.22em;}#yiv3054477716 #yiv3054477716ygrp-mlmsg #yiv3054477716logo {padding-bottom:10px;}#yiv3054477716 #yiv3054477716ygrp-msg p a {font-family:Verdana;}#yiv3054477716 #yiv3054477716ygrp-msg p#yiv3054477716attach-count span {color:#1E66AE;font-weight:700;}#yiv3054477716 #yiv3054477716ygrp-reco #yiv3054477716reco-head {color:#ff7900;font-weight:700;}#yiv3054477716 #yiv3054477716ygrp-reco {margin-bottom:20px;padding:0px;}#yiv3054477716 #yiv3054477716ygrp-sponsor #yiv3054477716ov li a {font-size:130%;text-decoration:none;}#yiv3054477716 #yiv3054477716ygrp-sponsor #yiv3054477716ov li {font-size:77%;list-style-type:square;padding:6px 0;}#yiv3054477716 #yiv3054477716ygrp-sponsor #yiv3054477716ov ul {margin:0;padding:0 0 0 8px;}#yiv3054477716 #yiv3054477716ygrp-text {font-family:Georgia;}#yiv3054477716 #yiv3054477716ygrp-text p {margin:0 0 1em 0;}#yiv3054477716 #yiv3054477716ygrp-text tt {font-size:120%;}#yiv3054477716 #yiv3054477716ygrp-vital ul li:last-child {border-right:none !important;}#yiv3054477716
```

### 14. RE: [ts2068] Re: Twister w/ ROM

*Marvio Santos · Mon, 6 Apr 2015 08:50:*

```text
Oh man! I totally missed out on it! I tried the first time I saw the Email, but I guess it was a bad link, and the second it was sold already? Who made this again? Anyway we can buy it outside Ebay? Could you put up some more for sale? I reeeallly could use something like that!

Thanks
Marvio

To: [email]
From: [email]
Date: Mon, 6 Apr 2015 00:06:33 +0000
Subject: Re: [ts2068] Re: Twister w/ ROM














 

 



  


    
      
      
      
Already sold out! It's cool that it has the ZX Spectrum bios attached to it. I hope he has more for sale soon... ---
Juan Jose Velez
        From: "Bill Loguidice [email] [ts2068]" <[email]>
 To: [email] 
 Sent: Saturday, April 4, 2015 10:14 AM
 Subject: Re: [ts2068] Re: Twister w/ ROM
   

 



  


    
      
      
      Thanks, I'll try to get in touch with him. It looks like a great price.===================================================
Bill Loguidice, Managing Director; Armchair Arcade, Inc.
===================================================Authored Books and Film; About me and other ways to get in touch
===================================================
On Sat, Apr 4, 2015 at 9:04 AM, David Anderson [email] [ts2068] <[email]> wrote:























 

 





  




    
      
      
      Hi Bill,

Don's a member of this group; he's [email].

Here's the ebay link:
http://www.ebay.com/itm/121605523078

Best,
David
```

### 15. Re: [ts2068] Re: Twister w/ ROM

*Cocodemus · Mon, 6 Apr 2015 11:11:*

```text
Just talk to him he mades them on demand


Sent from my iPhone


> On Apr 6, 2015, at 8:50 AM, Marvio Santos [email] [ts2068] <[email]> wrote:
> 
> Oh man! I totally missed out on it! I tried the first time I saw the Email, but I guess it was a bad link, and the second it was sold already? Who made this again? Anyway we can buy it outside Ebay? Could you put up some more for sale? I reeeallly could use something like that!
> 
> Thanks
> Marvio
> 
> To: [email]
> From: [email]
> Date: Mon, 6 Apr 2015 00:06:33 +0000
> Subject: Re: [ts2068] Re: Twister w/ ROM
> 
>  
> 
> Already sold out! It's cool that it has the ZX Spectrum bios attached to it. I hope he has more for sale soon...
>  
> ---
> Juan Jose Velez
> 
> From: "Bill Loguidice [email] [ts2068]" <[email]>
> To: [email] 
> Sent: Saturday, April 4, 2015 10:14 AM
> Subject: Re: [ts2068] Re: Twister w/ ROM

> 
>  
> Thanks, I'll try to get in touch with him. It looks like a great price.
> 
> ===================================================
> Bill Loguidice, Managing Director; Armchair Arcade, Inc.
> ===================================================
> Authored Books and Film; About me and other ways to get in touch
> ===================================================
> 
> On Sat, Apr 4, 2015 at 9:04 AM, David Anderson [email] [ts2068] <[email]> wrote:
>  
> Hi Bill,
> 
> Don's a member of this group; he's [email].
> 
> Here's the ebay link:
> http://www.ebay.com/itm/121605523078
> 
> Best,
> David
> 
> 
> 
> 
>
```

### 16. RE: [ts2068] Re: Twister w/ ROM

*Marvio Santos · Mon, 6 Apr 2015 13:56:*

```text
I guess that was my question.




To him, who? :) 


Sorry, that I'm not the most active member in this community (hangs head in shame), but I really don't know who made the board in the first place, but it would be Oh so nice to have one so I could use my TS2068 more fully! 


Thanks all
Marvio
From: [email]
To: [email]
Date: Mon, 6 Apr 2015 11:11:10 -0400
Subject: Re: [ts2068] Re: Twister w/ ROM




























 


 






  




    
      
      
      
Just talk to him he mades them on demand


Sent from my iPhone
On Apr 6, 2015, at 8:50 AM, Marvio Santos [email] [ts2068] <[email]> wrote:






















































 




 












    
      
      
      






Oh man! I totally missed out on it! I tried the first time I saw the Email, but I guess it was a bad link, and the second it was sold already? Who made this again? Anyway we can buy it outside Ebay? Could you put up some more for sale? I reeeallly could use something like that!


Thanks
Marvio


To: [email]
From: [email]
Date: Mon, 6 Apr 2015 00:06:33 +0000
Subject: Re: [ts2068] Re: Twister w/ ROM




















































 




 










  








    
      
      
      
Already sold out! It's cool that it has the ZX Spectrum bios attached to it. I hope he has more for sale soon... ---
Juan Jose Velez

        From: "Bill Loguidice [email] [ts2068]" <[email]>
 To: [email] 
 Sent: Saturday, April 4, 2015 10:14 AM
 Subject: Re: [ts2068] Re: Twister w/ ROM
   


 










  








    
      
      
      Thanks, I'll try to get in touch with him. It looks like a great price.===================================================
Bill Loguidice, Managing Director; Armchair Arcade, Inc.


===================================================Authored Books and Film; About me and other ways to get in touch
===================================================
On Sat, Apr 4, 2015 at 9:04 AM, David Anderson [email] [ts2068] <[email]> wrote:


























































































 


 


















  
















    
      
      
      Hi Bill,


Don's a member of this group; he's [email].


Here's the ebay link:
http://www.ebay.com/itm/121605523078


Best,
David
```

### 17. Re: S-video on TS2068

*fuentesea · 06 Apr 2015 12:37:48 -*

```text
Hi Luis, Do you have some schematics to share?
 

 I'm interested in your RGB converter too.
 

 Regards,
 Eduardo.
```

### 18. Re: [ts2068] Re: Twister w/ ROM

*Juan Jose Velez · Mon, 6 Apr 2015 20:28:*

```text
David already told us who, his name is Don:
Don's a member of this group; he's [email].


Here's the ebay link:
http://www.ebay.com/itm/121605523078
 
I contacted him on eBay, he told me he will let me know as soon as he has more for sale.
---
Juan Jose Velez
      From: "Marvio Santos [email] [ts2068]" <[email]>
 To: [email] 
 Sent: Monday, April 6, 2015 12:56 PM
 Subject: RE: [ts2068] Re: Twister w/ ROM
   
    
I guess that was my question.




To him, who? :) 


Sorry, that I'm not the most active member in this community (hangs head in shame), but I really don't know who made the board in the first place, but it would be Oh so nice to have one so I could use my TS2068 more fully! 


Thanks all
Marvio




From: [email]
To: [email]
Date: Mon, 6 Apr 2015 11:11:10 -0400
Subject: Re: [ts2068] Re: Twister w/ ROM


     
Just talk to him he mades them on demand


Sent from my iPhone
On Apr 6, 2015, at 8:50 AM, Marvio Santos [email] [ts2068] <[email]> wrote:




    
Oh man! I totally missed out on it! I tried the first time I saw the Email, but I guess it was a bad link, and the second it was sold already? Who made this again? Anyway we can buy it outside Ebay? Could you put up some more for sale? I reeeallly could use something like that!


Thanks
Marvio


To: [email]
From: [email]
Date: Mon, 6 Apr 2015 00:06:33 +0000
Subject: Re: [ts2068] Re: Twister w/ ROM


     
Already sold out! It's cool that it has the ZX Spectrum bios attached to it. I hope he has more for sale soon... ---
Juan Jose Velez
      From: "Bill Loguidice [email] [ts2068]" <[email]>
 To: [email] 
 Sent: Saturday, April 4, 2015 10:14 AM
 Subject: Re: [ts2068] Re: Twister w/ ROM
   
    Thanks, I'll try to get in touch with him. It looks like a great price.
===================================================
Bill Loguidice, Managing Director; Armchair Arcade, Inc.
===================================================
Authored Books and Film; About me and other ways to get in touch
===================================================


On Sat, Apr 4, 2015 at 9:04 AM, David Anderson [email] [ts2068] <[email]> wrote:


     Hi Bill,


Don's a member of this group; he's [email].


Here's the ebay link:
http://www.ebay.com/itm/121605523078


Best,
David
   


  


   
    
  


      #yiv2234364378 #yiv2234364378 -- #yiv2234364378ygrp-mkp {border:1px solid #d8d8d8;font-family:Arial;margin:10px 0;padding:0 10px;}#yiv2234364378 #yiv2234364378ygrp-mkp hr {border:1px solid #d8d8d8;}#yiv2234364378 #yiv2234364378ygrp-mkp #yiv2234364378hd {color:#628c2a;font-size:85%;font-weight:700;line-height:122%;margin:10px 0;}#yiv2234364378 #yiv2234364378ygrp-mkp #yiv2234364378ads {margin-bottom:10px;}#yiv2234364378 #yiv2234364378ygrp-mkp .yiv2234364378ad {padding:0 0;}#yiv2234364378 #yiv2234364378ygrp-mkp .yiv2234364378ad p {margin:0;}#yiv2234364378 #yiv2234364378ygrp-mkp .yiv2234364378ad a {color:#0000ff;text-decoration:none;}#yiv2234364378 #yiv2234364378ygrp-sponsor #yiv2234364378ygrp-lc {font-family:Arial;}#yiv2234364378 #yiv2234364378ygrp-sponsor #yiv2234364378ygrp-lc #yiv2234364378hd {margin:10px 0px;font-weight:700;font-size:78%;line-height:122%;}#yiv2234364378 #yiv2234364378ygrp-sponsor #yiv2234364378ygrp-lc .yiv2234364378ad {margin-bottom:10px;padding:0 0;}#yiv2234364378 #yiv2234364378actions {font-family:Verdana;font-size:11px;padding:10px 0;}#yiv2234364378 #yiv2234364378activity {background-color:#e0ecee;float:left;font-family:Verdana;font-size:10px;padding:10px;}#yiv2234364378 #yiv2234364378activity span {font-weight:700;}#yiv2234364378 #yiv2234364378activity span:first-child {text-transform:uppercase;}#yiv2234364378 #yiv2234364378activity span a {color:#5085b6;text-decoration:none;}#yiv2234364378 #yiv2234364378activity span span {color:#ff7900;}#yiv2234364378 #yiv2234364378activity span .yiv2234364378underline {text-decoration:underline;}#yiv2234364378 .yiv2234364378attach {clear:both;display:table;font-family:Arial;font-size:12px;padding:10px 0;width:400px;}#yiv2234364378 .yiv2234364378attach div a {text-decoration:none;}#yiv2234364378 .yiv2234364378attach img {border:none;padding-right:5px;}#yiv2234364378 .yiv2234364378attach label {display:block;margin-bottom:5px;}#yiv2234364378 .yiv2234364378attach label a {text-decoration:none;}#yiv2234364378 blockquote {margin:0 0 0 4px;}#yiv2234364378 .yiv2234364378bold {font-family:Arial;font-size:13px;font-weight:700;}#yiv2234364378 .yiv2234364378bold a {text-decoration:none;}#yiv2234364378 dd.yiv2234364378last p a {font-family:Verdana;font-weight:700;}#yiv2234364378 dd.yiv2234364378last p span {margin-right:10px;font-family:Verdana;font-weight:700;}#yiv2234364378 dd.yiv2234364378last p span.yiv2234364378yshortcuts {margin-right:0;}#yiv2234364378 div.yiv2234364378attach-table div div a {text-decoration:none;}#yiv2234364378 div.yiv2234364378attach-table {width:400px;}#yiv2234364378 div.yiv2234364378file-title a, #yiv2234364378 div.yiv2234364378file-title a:active, #yiv2234364378 div.yiv2234364378file-title a:hover, #yiv2234364378 div.yiv2234364378file-title a:visited {text-decoration:none;}#yiv2234364378 div.yiv2234364378photo-title a, #yiv2234364378 div.yiv2234364378photo-title a:active, #yiv2234364378 div.yiv2234364378photo-title a:hover, #yiv2234364378 div.yiv2234364378photo-title a:visited {text-decoration:none;}#yiv2234364378 div#yiv2234364378ygrp-mlmsg #yiv2234364378ygrp-msg p a span.yiv2234364378yshortcuts {font-family:Verdana;font-size:10px;font-weight:normal;}#yiv2234364378 .yiv2234364378green {color:#628c2a;}#yiv2234364378 .yiv2234364378MsoNormal {margin:0 0 0 0;}#yiv2234364378 o {font-size:0;}#yiv2234364378 #yiv2234364378photos div {float:left;width:72px;}#yiv2234364378 #yiv2234364378photos div div {border:1px solid #666666;height:62px;overflow:hidden;width:62px;}#yiv2234364378 #yiv2234364378photos div label {color:#666666;font-size:10px;overflow:hidden;text-align:center;white-space:nowrap;width:64px;}#yiv2234364378 #yiv2234364378reco-category {font-size:77%;}#yiv2234364378 #yiv2234364378reco-desc {font-size:77%;}#yiv2234364378 .yiv2234364378replbq {margin:4px;}#yiv2234364378 #yiv2234364378ygrp-actbar div a:first-child {margin-right:2px;padding-right:5px;}#yiv2234364378 #yiv2234364378ygrp-mlmsg {font-size:13px;font-family:Arial, helvetica, clean, sans-serif;}#yiv2234364378 #yiv2234364378ygrp-mlmsg table {font-size:inherit;font:100%;}#yiv2234364378 #yiv2234364378ygrp-mlmsg select, #yiv2234364378 input, #yiv2234364378 textarea {font:99% Arial, Helvetica, clean, sans-serif;}#yiv2234364378 #yiv2234364378ygrp-mlmsg pre, #yiv2234364378 code {font:115% monospace;}#yiv2234364378 #yiv2234364378ygrp-mlmsg * {line-height:1.22em;}#yiv2234364378 #yiv2234364378ygrp-mlmsg #yiv2234364378logo {padding-bottom:10px;}#yiv2234364378 #yiv2234364378ygrp-msg p a {font-family:Verdana;}#yiv2234364378 #yiv2234364378ygrp-msg p#yiv2234364378attach-count span {color:#1E66AE;font-weight:700;}#yiv2234364378 #yiv2234364378ygrp-reco #yiv2234364378reco-head {color:#ff7900;font-weight:700;}#yiv2234364378 #yiv2234364378ygrp-reco {margin-bottom:20px;padding:0px;}#yiv2234364378 #yiv2234364378ygrp-sponsor #yiv2234364378ov li a {font-size:130%;text-decoration:none;}#yiv2234364378 #yiv2234364378ygrp-sponsor #yiv2234364378ov li {font-size:77%;list-style-type:square;padding:6px 0;}#yiv2234364378 #yiv2234364378ygrp-sponsor #yiv2234364378ov ul {margin:0;padding:0 0 0 8px;}#yiv2234364378 #yiv2234364378ygrp-text {font-family:Georgia;}#yiv2234364378 #yiv2234364378ygrp-text p {margin:0 0 1em 0;}#yiv2234364378 #yiv2234364378ygrp-text tt {font-size:120%;}#yiv2234364378 #yiv2234364378ygrp-vital ul li:last-child {border-right:none !important;}#yiv2234364378
```

### 19. Re: [ts2068] Re: Twister w/ ROM

*david · 06 Apr 2015 16:14:45 -*

```text
Sorry for the confusion, all. I don't recall if mentioned: there's a jumper on the board that switches between Spectrum ROM and SE Basic:
OpenSE BASIC http://sourceforge.net/projects/sebasic/ 
 
 OpenSE BASIC http://sourceforge.net/projects/sebasic/ Download OpenSE BASIC. A free replacement firmware for the T/S 2000 derived from the T/S 1000 ROM.
 
 
 
 View on sourceforge.net http://sourceforge.net/projects/sebasic/ 
 Preview by Yahoo 
 
 
  


Don has other projects, too but I hope he'll stop in and let everyone know what they are :)

David
```


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Video upgrades (composite, RGB, HDMI)](../../topics/video-upgrades.md) · [Games](../../topics/games.md)


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Video upgrades (composite, RGB, HDMI)](../../topics/video-upgrades.md) · [Games](../../topics/games.md)


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Cartridges, EPROM & dumping](../../topics/cartridges.md) · [Video upgrades (composite, RGB, HDMI)](../../topics/video-upgrades.md) · [Games](../../topics/games.md)
