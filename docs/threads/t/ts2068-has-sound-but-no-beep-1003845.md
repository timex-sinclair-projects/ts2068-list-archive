# TS2068 has sound but no beep

**2 messages** · 2016-02-02 → 2016-02-02 · Yahoo Group era · [View archive on archive.org](https://archive.org/details/ts2068messages)

**Participants:** des.1950, Eduardo Fuentes

> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), which is no longer online. Text reproduced from the [archive.org archive](https://archive.org/details/ts2068messages); email addresses masked.

## Messages

### 1. TS2068 has sound but no beep

*des.1950 · 02 Feb 2016 12:54:53 -*

```text
Hi everyone,

I just noticed that I don't have BEEP working anymore.  I use the VU-FILE program from Timex that has BEEP setup to indicate the file has completed loading and it is now not beeping.  I can do the same thing using the SOUND command and for now that is what I have changed the basic portion of the program to use for that loading notification.  Whether entered manually or by way of basic program the BEEP command will not work.

Here are my questions:

Has anyone else had this happen?

If so, were you able to fix it?

Is this just a precursor to the rest of the unit failing?

Thanks,

Dan
```

### 2. Re: [ts2068] TS2068 has sound but no beep

*Eduardo Fuentes · Wed, 3 Feb 2016 03:18:*

```text
Hi Dan,
If you look at TS-2068 Schematics you can see that the beep comes out from ULA pin 19, goes to the mic jack and to pin 6 of ua78s40 through two diodes (CR4 and CR5) and a resistence.(R49).
If you have sound then the OP AMP of ua78s40 is working.
1- Can you save data or programs?     Yes: The ULA is working OK and the problem is near CR4, CR5 or R49.    No: The most likely cause is a ULA problem.or a cold joints.2- Check for cold joints at ULA pin 19, CR4, CR5 and R49.3- Replace CR4, CR5 and R49
Regards,Eduardo. 

      De: "[email] [ts2068]" <[email]>
 Para: [email] 
 Enviado: Martes, 2 de febrero, 2016 17:54:53
 Asunto: [ts2068] TS2068 has sound but no beep
   
    Hi everyone,

I just noticed that I don't have BEEP working anymore.  I use the VU-FILE program from Timex that has BEEP setup to indicate the file has completed loading and it is now not beeping.  I can do the same thing using the SOUND command and for now that is what I have changed the basic portion of the program to use for that loading notification.  Whether entered manually or by way of basic program the BEEP command will not work.

Here are my questions:

Has anyone else had this happen?

If so, were you able to fix it?

Is this just a precursor to the rest of the unit failing?

Thanks,

Dan

  #yiv7406454583 #yiv7406454583 -- #yiv7406454583ygrp-mkp {border:1px solid #d8d8d8;font-family:Arial;margin:10px 0;padding:0 10px;}#yiv7406454583 #yiv7406454583ygrp-mkp hr {border:1px solid #d8d8d8;}#yiv7406454583 #yiv7406454583ygrp-mkp #yiv7406454583hd {color:#628c2a;font-size:85%;font-weight:700;line-height:122%;margin:10px 0;}#yiv7406454583 #yiv7406454583ygrp-mkp #yiv7406454583ads {margin-bottom:10px;}#yiv7406454583 #yiv7406454583ygrp-mkp .yiv7406454583ad {padding:0 0;}#yiv7406454583 #yiv7406454583ygrp-mkp .yiv7406454583ad p {margin:0;}#yiv7406454583 #yiv7406454583ygrp-mkp .yiv7406454583ad a {color:#0000ff;text-decoration:none;}#yiv7406454583 #yiv7406454583ygrp-sponsor #yiv7406454583ygrp-lc {font-family:Arial;}#yiv7406454583 #yiv7406454583ygrp-sponsor #yiv7406454583ygrp-lc #yiv7406454583hd {margin:10px 0px;font-weight:700;font-size:78%;line-height:122%;}#yiv7406454583 #yiv7406454583ygrp-sponsor #yiv7406454583ygrp-lc .yiv7406454583ad {margin-bottom:10px;padding:0 0;}#yiv7406454583 #yiv7406454583actions {font-family:Verdana;font-size:11px;padding:10px 0;}#yiv7406454583 #yiv7406454583activity {background-color:#e0ecee;float:left;font-family:Verdana;font-size:10px;padding:10px;}#yiv7406454583 #yiv7406454583activity span {font-weight:700;}#yiv7406454583 #yiv7406454583activity span:first-child {text-transform:uppercase;}#yiv7406454583 #yiv7406454583activity span a {color:#5085b6;text-decoration:none;}#yiv7406454583 #yiv7406454583activity span span {color:#ff7900;}#yiv7406454583 #yiv7406454583activity span .yiv7406454583underline {text-decoration:underline;}#yiv7406454583 .yiv7406454583attach {clear:both;display:table;font-family:Arial;font-size:12px;padding:10px 0;width:400px;}#yiv7406454583 .yiv7406454583attach div a {text-decoration:none;}#yiv7406454583 .yiv7406454583attach img {border:none;padding-right:5px;}#yiv7406454583 .yiv7406454583attach label {display:block;margin-bottom:5px;}#yiv7406454583 .yiv7406454583attach label a {text-decoration:none;}#yiv7406454583 blockquote {margin:0 0 0 4px;}#yiv7406454583 .yiv7406454583bold {font-family:Arial;font-size:13px;font-weight:700;}#yiv7406454583 .yiv7406454583bold a {text-decoration:none;}#yiv7406454583 dd.yiv7406454583last p a {font-family:Verdana;font-weight:700;}#yiv7406454583 dd.yiv7406454583last p span {margin-right:10px;font-family:Verdana;font-weight:700;}#yiv7406454583 dd.yiv7406454583last p span.yiv7406454583yshortcuts {margin-right:0;}#yiv7406454583 div.yiv7406454583attach-table div div a {text-decoration:none;}#yiv7406454583 div.yiv7406454583attach-table {width:400px;}#yiv7406454583 div.yiv7406454583file-title a, #yiv7406454583 div.yiv7406454583file-title a:active, #yiv7406454583 div.yiv7406454583file-title a:hover, #yiv7406454583 div.yiv7406454583file-title a:visited {text-decoration:none;}#yiv7406454583 div.yiv7406454583photo-title a, #yiv7406454583 div.yiv7406454583photo-title a:active, #yiv7406454583 div.yiv7406454583photo-title a:hover, #yiv7406454583 div.yiv7406454583photo-title a:visited {text-decoration:none;}#yiv7406454583 div#yiv7406454583ygrp-mlmsg #yiv7406454583ygrp-msg p a span.yiv7406454583yshortcuts {font-family:Verdana;font-size:10px;font-weight:normal;}#yiv7406454583 .yiv7406454583green {color:#628c2a;}#yiv7406454583 .yiv7406454583MsoNormal {margin:0 0 0 0;}#yiv7406454583 o {font-size:0;}#yiv7406454583 #yiv7406454583photos div {float:left;width:72px;}#yiv7406454583 #yiv7406454583photos div div {border:1px solid #666666;height:62px;overflow:hidden;width:62px;}#yiv7406454583 #yiv7406454583photos div label {color:#666666;font-size:10px;overflow:hidden;text-align:center;white-space:nowrap;width:64px;}#yiv7406454583 #yiv7406454583reco-category {font-size:77%;}#yiv7406454583 #yiv7406454583reco-desc {font-size:77%;}#yiv7406454583 .yiv7406454583replbq {margin:4px;}#yiv7406454583 #yiv7406454583ygrp-actbar div a:first-child {margin-right:2px;padding-right:5px;}#yiv7406454583 #yiv7406454583ygrp-mlmsg {font-size:13px;font-family:Arial, helvetica, clean, sans-serif;}#yiv7406454583 #yiv7406454583ygrp-mlmsg table {font-size:inherit;font:100%;}#yiv7406454583 #yiv7406454583ygrp-mlmsg select, #yiv7406454583 input, #yiv7406454583 textarea {font:99% Arial, Helvetica, clean, sans-serif;}#yiv7406454583 #yiv7406454583ygrp-mlmsg pre, #yiv7406454583 code {font:115% monospace;}#yiv7406454583 #yiv7406454583ygrp-mlmsg * {line-height:1.22em;}#yiv7406454583 #yiv7406454583ygrp-mlmsg #yiv7406454583logo {padding-bottom:10px;}#yiv7406454583 #yiv7406454583ygrp-msg p a {font-family:Verdana;}#yiv7406454583 #yiv7406454583ygrp-msg p#yiv7406454583attach-count span {color:#1E66AE;font-weight:700;}#yiv7406454583 #yiv7406454583ygrp-reco #yiv7406454583reco-head {color:#ff7900;font-weight:700;}#yiv7406454583 #yiv7406454583ygrp-reco {margin-bottom:20px;padding:0px;}#yiv7406454583 #yiv7406454583ygrp-sponsor #yiv7406454583ov li a {font-size:130%;text-decoration:none;}#yiv7406454583 #yiv7406454583ygrp-sponsor #yiv7406454583ov li {font-size:77%;list-style-type:square;padding:6px 0;}#yiv7406454583 #yiv7406454583ygrp-sponsor #yiv7406454583ov ul {margin:0;padding:0 0 0 8px;}#yiv7406454583 #yiv7406454583ygrp-text {font-family:Georgia;}#yiv7406454583 #yiv7406454583ygrp-text p {margin:0 0 1em 0;}#yiv7406454583 #yiv7406454583ygrp-text tt {font-size:120%;}#yiv7406454583 #yiv7406454583ygrp-vital ul li:last-child {border-right:none !important;}#yiv7406454583
```


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Repair & restoration](../../topics/repair.md)


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Repair & restoration](../../topics/repair.md)


## Indexed under

[TS2068 / TC2068](../../topics/ts2068.md) · [Repair & restoration](../../topics/repair.md)
