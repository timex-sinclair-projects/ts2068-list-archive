# Utilities & applications

*Productivity and utility software — word processors, spreadsheets, databases, editors, image/digitizer tools.*

**140 threads · 1363 messages · 2002-01-30 → 2026-10-23**

Utility and application software comes up in the archive mostly through preservation work, not as one running discussion. In 2009 zxbruno tried to recover Zebra Systems' Graphic Designer and its graphics tapes. Al Hartman, one of its authors, objected to Zebra software being posted without Stewart Newfeld's permission and offered to sell copies himself (about $9.95 with manual, plus Car Sign Designer and some 2068 titles such as the Zeus Assembler). On groups.io David Anderson archived Zebra tapes including Tech-Draw and Sprites 2068, plus QED, an editor by Bob Swoger. Adam Trionfo found that Tech-Draw needs the Zebra Graphics Interface and graphics tablet, and nobody yet knows how to emulate that hardware. Joe Vandezande's Zebra FDD 3-inch disks were imaged with CPCDiskXP and a Greaseweazle. Johnny Red (Joao Encarnado) pointed to the TOMATO tool for pulling TOS disk contents into TAP files, and Gustavo pane posted a directory listing of the disk images.

The group built and refined many tools for getting programs onto the machine. Tim Swenson's tsmake script combined with zmakebas turns ASCII BASIC into TAP files by mapping the 2068-only tokens (SOUND, ON ERR, RESET, STICK, FREE). Jeff Burrell studied the AROS cartridge header in the States & Capitals DCK and wrote tapToCart, a Python BASIC-to-cartridge converter. Ryan Gray fixed a bug in it and used it to get QuickFont v2.3 running as a DCK, which meant moving its machine code because PEEKs see RAM rather than the cartridge. Ryan also updated p2txt and hex2rem, used tape2wav and tzxtools to clean up TZX archives, and wrote p2ts1510 to make ROM files for Carl Miles's TS1510 clone cartridges. Jay Carlson posted a renumber program that leaves chosen line ranges alone and tested it under OS-64, Spectrum and 2068 modes. Ryan explained the 5-byte floating-point numbers stored after CHR$ 14 in BASIC lines and mapped OS-64's memory: the print and FDDRS232 drivers and the fonts sit in the unused attribute areas of the two display files. Gustavo noted that Carol Corcoran's 64-column code appears in revised form in Appendix C of the technical manual.

Other threads covered smaller utilities and the history of applications. David typed in Bob Mitchell's FRAMES-based Digital Clock and added CLEAR 65019 so the machine-code clock keeps running after NEW (restarted with RANDOMIZE USR 65020). He also shared AdamPhone, a pulse dialer with a phone directory and clock. Adam recorded the Speech Synthesizer (2068) demo by Tad Painter; it only runs with its speech library loaded, and a 1 kHz low-pass filter helped the sound. Chris Nystrom described his Text Editor 2000, which printed the left and right halves of a page on the narrow printer to be taped together. Adam archived Dan Tandberg's Metagraphics from Calliope Software, read with ZX81 Tape Converter despite errors; the Rampager monitor remains lost. Several threads drifted in from elsewhere: a newsletter-scanning post that became a digitizer PCB revival (Tim H and Willie Jones routing the board), a meeting notice that turned to François Lanciault's VU-3D AT-AT model, and a blank-tape thread.

Image conversion became a large thread of its own. In 2023 Adam asked how to show his own pictures on a 2068. David pointed to img2spec/Spectrumizer, and Bruno Florindo mentioned a new ZX Spectrum Image Composer. In 2026 David released retro-pixel-converter (github.com/factus10/retro-pixel-converter) with 2068 modes. Josef Jelinek reported bugs: the 64-column mode had square pixels instead of 2:1, extended-color bright black was wrong, and colorDist had its weights swapped. Josef then used it to convert ECM loading screens such as R-Type and Blade Runner stills. Jon built TSVideoCodec (SVD, an SCLD-aware delta codec for extended color mode) that produces TAP or cartridge video demos with AY sound through audio2ay. Open questions are how these run on real hardware and in EightyOne, and whether more memory (for example TS Pico) would allow longer slideshows.

## Key threads

- [BASIC to cartidge](https://ts2068.groups.io/g/main/message/1227) ([#1227 on groups.io](https://ts2068.groups.io/g/main/message/1227)) — Jeff Burrell's tapToCart work showed how BASIC programs become AROS DCK cartridges, with Ryan Gray's fixes and the QuickFont adaptation.
- [T/S 2068 Image Converter Utility?](https://ts2068.groups.io/g/main/message/844) ([#844 on groups.io](https://ts2068.groups.io/g/main/message/844)) — Gathered the available SCREEN$ image converters and tested them on a real 2068.
- [That Guide to Games book and a new fun toy](https://ts2068.groups.io/g/main/message/89) ([#89 on groups.io](https://ts2068.groups.io/g/main/message/89)) — Introduced retro-pixel-converter with 2068 modes and Josef Jelinek's bug report on aspect ratio, ECM colors and color weighting.
- [TS2068 SCLD-aware video codec](https://ts2068.groups.io/g/main/message/35) ([#35 on groups.io](https://ts2068.groups.io/g/main/message/35)) — Jon's TSVideoCodec produces extended-color-mode video demos as TAP or cartridge images with AY sound.
- ["64 Column Mode Support" from T/S BASIC; was: New Timex documents uploaded](https://ts2068.groups.io/g/main/message/839) ([#839 on groups.io](https://ts2068.groups.io/g/main/message/839)) — Covers the history of the 64-column and OS-64 code and Ryan Gray's OS-64 memory map.
- [Renumber Programs](https://ts2068.groups.io/g/main/message/861) ([#861 on groups.io](https://ts2068.groups.io/g/main/message/861)) — Jay Carlson's selective BASIC renumber utility, plus an explanation of how Sinclair BASIC stores line numbers.
- [A plethora of programs](../threads/t/z80-cross-compiler-for-spectrum-ts-2068-1055.md) ([#1055 on groups.io](https://ts2068.groups.io/g/main/message/1055)) — Archived Zebra Tech-Draw, Sprites 2068 and QED, and set out a TZX/WAV cleanup workflow using tape2wav and tzxtools.
- [Zebra FDD 3” sk images](https://ts2068.groups.io/g/main/message/1207) ([#1207 on groups.io](https://ts2068.groups.io/g/main/message/1207)) — Imaged the Zebra FDD disks and identified TOMATO for extracting TOS disk files.
- [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts-2068-rom-disassembly-book-1422.md) ([#1422 on groups.io](https://ts2068.groups.io/g/main/message/1422)) — Set up zmakebas with tsmake as the group's standard way to turn text BASIC into TAP files.
- [Clock program](https://ts2068.groups.io/g/main/message/1118) ([#1118 on groups.io](https://ts2068.groups.io/g/main/message/1118)) — A FRAMES-based machine-code clock made to survive NEW using CLEAR, plus the AdamPhone dialer.

## All threads (140)

↳ marks a thread where this topic begins mid-conversation — the link jumps to the message where it starts.

| Thread | Msgs | Activity | Started by |
|--------|------|----------|-----------|
| ⭐ [Some news. Also looking for Zebra Systems Graphics designer](../threads/t/some-news-also-looking-for-zebra-systems-graphics-designer-1002351.md) 📎 | [68 💬](https://archive.org/details/ts2068messages) | 2009-08-22 | Timex |
| ⭐ [BASIC to cartidge](../threads/t/basic-to-cartidge-2138.md) 📎 | [55 💬](https://ts2068.groups.io/g/main/message/2138) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ ["64 Column Mode Support" from T/S BASIC; was: New Timex documents uploaded](../threads/t/64-column-mode-support-from-t-s-basic-was-new-timex-document-4481.md) 📎 | [49 💬](https://ts2068.groups.io/g/main/message/4481) | 2023-11-30 | Adam Trionfo |
| ⭐ [Timex Digitizer was: Even more newsletters, featuring Willie Jones!](../threads/t/timex-digitizer-was-even-more-newsletters-featuring-willie-j-1654.md) 📎 | [45 💬](https://ts2068.groups.io/g/main/message/1654) | 2022-07-20 | David Anderson |
| ⭐ [Zebra FDD 3” sk images](../threads/t/zebra-fdd-3-sk-images-2274.md) 📎 | [44 💬](https://ts2068.groups.io/g/main/message/2274) | 2022-12-05 | Adam Trionfo |
| ⭐ [Demo Recording of Speech Synthesizer (2068)](../threads/t/demo-recording-of-speech-synthesizer-2068-1321.md) 📎 | [40 💬](https://ts2068.groups.io/g/main/message/1321) | 2024-04-09 | Adam Trionfo |
| ⭐ [Archiving "Metagraphics" by Calliope Software](../threads/t/archiving-metagraphics-by-calliope-software-3128.md) 📎 | [35 💬](https://ts2068.groups.io/g/main/message/3128) | 2023-08-18 | Adam Trionfo |
| ⭐ [Timex Programming Tools; was: Archiving 1983 'Timeblasters' (3-20-83 Version) by](../threads/t/timex-programming-tools-was-archiving-1983-timeblasters-3-20-3167.md) [↳ #3194](https://ts2068.groups.io/g/main/message/3194) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/3167) | 2023-04-26 | Adam Trionfo |
| ⭐ [New batch of REDESIGNED TS1510 CLONE Interface and Cartridges for purchase...](../threads/t/new-batch-of-redesigned-ts1510-clone-interface-and-cartridge-7339.md) [↳ #7480](https://ts2068.groups.io/g/main/message/7480) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/7339) | 2026-03-09 | Carl Miles |
| ⭐ [T/S 2068 Image Converter Utility?](../threads/t/t-s-2068-image-converter-utility-4895.md) 📎 | [34 💬](https://ts2068.groups.io/g/main/message/4895) | 2023-11-27 | Adam Trionfo |
| ⭐ [Renumber Programs](../threads/t/renumber-programs-4663.md) 📎 | [33 💬](https://ts2068.groups.io/g/main/message/4663) | 2023-11-18 | Jay Carlson |
| ⭐ [A plethora of programs](../threads/t/a-plethora-of-programs-3424.md) 📎 | [30 💬](https://ts2068.groups.io/g/main/message/3424) | 2023-05-09 | Adam Trionfo |
| ⭐ [Clock program](../threads/t/clock-program-2877.md) 📎 | [25 💬](https://ts2068.groups.io/g/main/message/2877) | 2023-03-03 | Adam Trionfo |
| ⭐ [That Guide to Games book and a new fun toy](../threads/t/that-guide-to-games-book-and-a-new-fun-toy-9261.md) [↳ #9262](https://ts2068.groups.io/g/main/message/9262) 📎 | [23 💬](https://ts2068.groups.io/g/main/message/9261) | 2026-04-29 | David Anderson |
| ⭐ [TS2068 Music Maker; was: Thank you, Tim Swenson!](../threads/t/ts2068-music-maker-was-thank-you-tim-swenson-736.md) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/736) | 2022-03-07 | Adam Trionfo |
| ⭐ [Blank Tape Recommendations?; was: Graphics One Liner - Archiving Interest?](../threads/t/blank-tape-recommendations-was-graphics-one-liner-archiving--977.md) 📎 | [20 💬](https://ts2068.groups.io/g/main/message/977) | 2022-03-14 | Adam Trionfo |
| ⭐ [TS2068 SCLD-aware video codec](../threads/t/ts2068-scld-aware-video-codec-9652.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/9652) | 2026-08-18 | Jon |
| ⭐ [QuickFont](../threads/t/quickfont-1590.md) 📎 | [16 💬](https://ts2068.groups.io/g/main/message/1590) | 2024-02-12 | Ryan Gray |
| ⭐ [A work in progress software catalog](../threads/t/a-work-in-progress-software-catalog-9137.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/9137) | 2026-04-04 | David Anderson |
| ⭐ [Sinclair Spectrum / TS 2068 TAP2BAS recommendations](../threads/t/sinclair-spectrum-ts-2068-tap2bas-recommendations-2256.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/2256) | 2022-11-02 | JEFFREY L BURRELL |
| ⭐ [Print "Byte Power" to from T/S 2068 Emulator?](../threads/t/print-byte-power-to-from-t-s-2068-emulator-961.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/961) | 2022-03-16 | Adam Trionfo |
| ⭐ [Five more detailed questions about creating a TS2068 AROS cartridge image](../threads/t/five-more-detailed-questions-about-creating-a-ts2068-aros-ca-1797.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/1797) | 2022-09-15 | qwertyfan2000 |
| ⭐ [Michaud/SMUG video digitizer](../threads/t/michaud-smug-video-digitizer-1773.md) | [13 💬](https://ts2068.groups.io/g/main/message/1773) | 2022-07-17 | David Anderson |
| ⭐ [BATCODE](../threads/t/batcode-7771.md) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/7771) | 2025-02-17 | Timothy Swenson |
| ⭐ [Those New Mexico Timex Fans](../threads/t/those-new-mexico-timex-fans-3585.md) [↳ #3595](https://ts2068.groups.io/g/main/message/3595) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3585) | 2023-05-22 | Carl Miles |
| ⭐ [Working TS2068 VU-3D Cartridge .dck file](../threads/t/working-ts2068-vu-3d-cartridge-dck-file-9609.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9609) | 2026-08-25 | Jon |
| ⭐ [zmakebas and BASIC Backslash?](../threads/t/zmakebas-and-basic-backslash-752.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/752) | 2022-02-14 | David Anderson |
| ⭐ [Retro-pixel-converter updates](../threads/t/retro-pixel-converter-updates-9498.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9498) | 2026-06-28 | Josef Jelinek |
| ⭐ [David's image converter and 'The Crown' remastered?](../threads/t/david-s-image-converter-and-the-crown-remastered-9275.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/9275) | 2026-04-19 | David Anderson |
| ⭐ [Wide video modes](../threads/t/wide-video-modes-8416.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/8416) | 2025-08-28 | David Anderson |
| ⭐ [Elite TS2068: A Spectrum to TS2068 Cartridge Conversion](../threads/t/elite-ts2068-a-spectrum-to-ts2068-cartridge-conversion-9633.md) [↳ #9634](https://ts2068.groups.io/g/main/message/9634) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9633) | 2026-08-11 | Adam Trionfo |
| ⭐ [ROM patcher Python Script by Claude](../threads/t/rom-patcher-python-script-by-claude-9144.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/9144) | 2026-04-02 | Ricardo Calcagno |
| ⭐ [How to break out of VU-File to redirect to SDcard?](../threads/t/how-to-break-out-of-vu-file-to-redirect-to-sdcard-5095.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/5095) | 2023-12-06 | Ryan Gray |
| ⭐ [Calendar Print](../threads/t/calendar-print-2570.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/2570) | 2023-01-04 | Ryan Gray |
| ⭐ [The Box Trilogy by C. Vernon Tidwell ; was: Sprites 2068 - Sprite Development an](../threads/t/the-box-trilogy-by-c-vernon-tidwell-was-sprites-2068-sprite--1511.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/1511) | 2022-05-24 | Adam Trionfo |
| ⭐ [Zmakebas fixed ON ERR and added DELETE](../threads/t/zmakebas-fixed-on-err-and-added-delete-8216.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/8216) | 2025-06-22 | Ryan Gray |
| ⭐ [New software archive location](../threads/t/new-software-archive-location-3590.md) | [7 💬](https://ts2068.groups.io/g/main/message/3590) | 2023-06-04 | David Anderson |
| ⭐ [Software you can download for the 2068](../threads/t/software-you-can-download-for-the-2068-1081.md) | [5 💬](https://ts2068.groups.io/g/main/message/1081) | 2022-03-31 | Adam Trionfo |
| ⭐ [TSWriter](../threads/t/tswriter-9901.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/9901) | 2026-10-02 | Jon |
| ⭐ [TASWIDE [from Ryan's old tapes]](../threads/t/taswide-from-ryan-s-old-tapes-2546.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2546) | 2022-12-29 | Ryan Gray |
| ⭐ [MSCRIPT [From Ryan's old tapes]](../threads/t/mscript-from-ryan-s-old-tapes-2544.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/2544) | 2022-12-27 | Adam Trionfo |
| ⭐ [Fuse Utilities: listbasic fixing 2068 keywords](../threads/t/fuse-utilities-listbasic-fixing-2068-keywords-8217.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/8217) | 2025-06-22 | Ryan Gray |
| ⭐ [New .TZX of Timex utilities](../threads/t/new-tzx-of-timex-utilities-1002016.md) | [4 💬](https://archive.org/details/ts2068messages) | 2008-12-10 | zxbruno |
| ⭐ [SMUG Digitizer Programs](../threads/t/smug-digitizer-programs-4017.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/4017) | 2023-08-08 | David Anderson |
| ⭐ [ZX81 utilities](../threads/t/zx81-utilities-2800.md) | [3 💬](https://ts2068.groups.io/g/main/message/2800) | 2023-02-06 | Ryan Gray |
| ⭐ [.dck file utility](../threads/t/dck-file-utility-9021.md) | [3 💬](https://ts2068.groups.io/g/main/message/9021) | 2026-02-04 | Ryan Gray |
| ⭐ [Binary in REM statements in text files](../threads/t/binary-in-rem-statements-in-text-files-8985.md) | [3 💬](https://ts2068.groups.io/g/main/message/8985) | 2026-01-18 | Ryan Gray |
| ⭐ [BasinC Developing Environment for Spectrum](../threads/t/basinc-developing-environment-for-spectrum-1382.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/1382) | 2022-05-03 | Adam Trionfo |
| ⭐ [Sektor 2068 Disk Editor Program](../threads/t/sektor-2068-disk-editor-program-6788.md) | [2 💬](https://ts2068.groups.io/g/main/message/6788) | 2024-07-18 | Adam Trionfo |
| ⭐ [USCII - Hires zx81 basic](../threads/t/uscii-hires-zx81-basic-2597.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2597) | 2023-01-02 | Greg Bennett |
| ⭐ [Calendar Printer](../threads/t/calendar-printer-7494.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/7494) | 2025-01-03 | Ryan Gray |
| ⭐ [2068-Leap V2 - Cartridge Builder](../threads/t/2068-leap-v2-cartridge-builder-10047.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/10047) | 2026-10-23 | Charlie Day |
| ⭐ Speech2ay / TS2068 Audio Lab demo: AY Speech / sound effects tools for the TS206 | [1 💬](https://ts2068.groups.io/g/main/message/9819) | 2026-09-04 | Jon |
| ⭐ [Modified listbasic for FUSE utilities](../threads/t/modified-listbasic-for-fuse-utilities-9130.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/9130) | 2026-03-25 | Ryan Gray |
| ⭐ [Homebrew 64 column printing](../threads/t/homebrew-64-column-printing-2547.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/2547) | 2022-12-26 | Ryan Gray |
| ⭐ [LARKEN Diskette to TAP  File Port Utility](../threads/t/larken-diskette-to-tap-file-port-utility-1000529.md) | [1 💬](https://archive.org/details/ts2068messages) | 2004-09-27 | hatulzabad |
| ⭐ [SNA to LROS cartridge converter](../threads/t/sna-to-lros-cartridge-converter-1002994.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-08-11 | cheveron |
| ⭐ Screen Address Calculator | [1 💬](https://ts2068.groups.io/g/main/message/8228) | 2025-06-22 | andydansby |
| ⭐ Pascal on the TS1000 | [1 💬](https://ts2068.groups.io/g/main/message/1276) | 2022-04-18 | David Anderson |
| ⭐ P file to TS1510 cartridge ROM image converter | [1 💬](https://ts2068.groups.io/g/main/message/8027) | 2025-05-05 | Ryan Gray |
| ⭐ Online TAP to DCK converter | [1 💬](https://ts2068.groups.io/g/main/message/7893) | 2025-03-30 | David Anderson |
| ⭐ [Window by David Ellis](../threads/t/window-by-david-ellis-4015.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4015) | 2023-07-15 | David Anderson |
| [New file uploaded to ts2068](../threads/t/new-file-uploaded-to-ts2068-1000940.md) [↳](../threads/t/new-file-uploaded-to-ts2068-1000940.md) | [55 💬](https://archive.org/details/ts2068messages) | 2019-08-03 | ts2068 |
| [Next meeting Monday, 8/8](../threads/t/next-meeting-monday-8-8-1825.md) [↳ #1831](https://ts2068.groups.io/g/main/message/1831) 📎 | [21 💬](https://ts2068.groups.io/g/main/message/1825) | 2022-08-08 | David Anderson |
| [questions on TS2068 (and TS1500) carts](../threads/t/questions-on-ts2068-and-ts1500-carts-1000332.md) [↳](../threads/t/questions-on-ts2068-and-ts1500-carts-1000332.md) | [18 💬](https://archive.org/details/ts2068messages) | 2004-06-29 | Jack Boatwright |
| [Timex One-Shot "Newsletter" Page?](../threads/t/timex-one-shot-newsletter-page-3508.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/3508) | 2023-05-16 | Adam Trionfo |
| [What if... TS 2068 loading screens](../threads/t/what-if-ts-2068-loading-screens-9626.md) 📎 | [17 💬](https://ts2068.groups.io/g/main/message/9626) | 2026-08-18 | Josef Jelinek |
| [Zxzine #10 is available](../threads/t/zxzine-10-is-available-5576.md) 📎 | [15 💬](https://ts2068.groups.io/g/main/message/5576) | 2024-01-17 | Adam Trionfo |
| [TS2068 software](../threads/t/ts2068-software-1000568.md) | [14 💬](https://archive.org/details/ts2068messages) | 2004-12-21 | Jarek Adamski |
| [Multi-Draw 2068 - How to Use it?](../threads/t/multi-draw-2068-how-to-use-it-909.md) 📎 | [14 💬](https://ts2068.groups.io/g/main/message/909) | 2022-03-04 | Adam Trionfo |
| [OS-64 DCK File?](../threads/t/os-64-dck-file-6821.md) [↳ #6828](https://ts2068.groups.io/g/main/message/6828) 📎 | [13 💬](https://ts2068.groups.io/g/main/message/6821) | 2024-07-23 | Adam Trionfo |
| [Audio sequencer](../threads/t/audio-sequencer-9302.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/9302) | 2026-04-29 | *** |
| [On Typing In BASIC Games; was: 64 Column BASIC routines - TAP format - Update 1 ](../threads/t/on-typing-in-basic-games-was-64-column-basic-routines-tap-fo-2416.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/2416) | 2022-12-08 | David Anderson |
| [Time Machine 2068](../threads/t/time-machine-2068-3735.md) 📎 | [12 💬](https://ts2068.groups.io/g/main/message/3735) | 2023-06-07 | David Anderson |
| [2068 mouse was ZXDesk 2068 port](../threads/t/2068-mouse-was-zxdesk-2068-port-9918.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/9918) | 2026-10-05 | Adam Trionfo |
| [RLEs from the Chicago Area Timex Sinclair User Group](../threads/t/rles-from-the-chicago-area-timex-sinclair-user-group-6774.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/6774) | 2024-07-20 | Adam Trionfo |
| [Timex/Sinclair Online User Group meeting 4/24/22 Comments](../threads/t/timex-sinclair-online-user-group-meeting-4-24-22-comments-1339.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/1339) | 2022-05-06 | David Anderson |
| [Some art drawn on the TS 2068](../threads/t/some-art-drawn-on-the-ts-2068-898.md) 📎 | [11 💬](https://ts2068.groups.io/g/main/message/898) | 2022-03-03 | David Anderson |
| [How to Load Banner Designer?](../threads/t/how-to-load-banner-designer-6092.md) 📎 | [10 💬](https://ts2068.groups.io/g/main/message/6092) | 2024-02-21 | Ryan Gray |
| ["Chroma Soft" for T/S 1000: A Review from 1987](../threads/t/chroma-soft-for-t-s-1000-a-review-from-1987-6242.md) 📎 | [9 💬](https://ts2068.groups.io/g/main/message/6242) | 2024-03-06 | Adam Trionfo |
| [IDE for Sinclair software development](../threads/t/ide-for-sinclair-software-development-4843.md) | [9 💬](https://ts2068.groups.io/g/main/message/4843) | 2023-11-16 | David Anderson |
| [More 'Turtle Graphics' Example Program?](../threads/t/more-turtle-graphics-example-program-156.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/156) | 2021-06-30 | Adam Trionfo |
| [Ham radio](../threads/t/ham-radio-2549.md) | [8 💬](https://ts2068.groups.io/g/main/message/2549) | 2022-12-28 | Adam Trionfo |
| [Spectrum Terminal](../threads/t/spectrum-terminal-5647.md) 📎 | [8 💬](https://ts2068.groups.io/g/main/message/5647) | 2024-01-17 | Adam Trionfo |
| [AY-3 Sound Chip Article](../threads/t/ay-3-sound-chip-article-7325.md) | [8 💬](https://ts2068.groups.io/g/main/message/7325) | 2024-11-20 | josef.jelinek |
| [Reminder: Timex/Sinclair Online User Group Meeting Monday Mar 4](../threads/t/reminder-timex-sinclair-online-user-group-meeting-monday-mar-6175.md) [↳ #6278](https://ts2068.groups.io/g/main/message/6278) | [7 💬](https://ts2068.groups.io/g/main/message/6175) | 2024-03-08 | David Anderson |
| [Bob Mitcheil Toolkit for the 2068](../threads/t/bob-mitcheil-toolkit-for-the-2068-4446.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/4446) | 2023-10-17 | paulholm |
| [T/S 2068 PD Software Catalog?](../threads/t/t-s-2068-pd-software-catalog-704.md) 📎 | [7 💬](https://ts2068.groups.io/g/main/message/704) | 2022-02-03 | Adam Trionfo |
| [Awesome TS 2068 Music!](../threads/t/awesome-ts-2068-music-1001421.md) | [7 💬](https://archive.org/details/ts2068messages) | 2008-01-08 | Adam Trionfo |
| ["Z-Term 64" Terminal Program](../threads/t/z-term-64-terminal-program-5902.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/5902) | 2024-02-06 | Adam Trionfo |
| [Landscape design software](../threads/t/landscape-design-software-3859.md) 📎 | [6 💬](https://ts2068.groups.io/g/main/message/3859) | 2023-06-20 | Mark Scheck |
| [TS Tracker demo](../threads/t/ts-tracker-demo-9382.md) | [5 💬](https://ts2068.groups.io/g/main/message/9382) | 2026-05-20 | David Anderson |
| [RPNZL Forth-like environment for 16K TS 1000/ZX-81 user manual - group purchase?](../threads/t/rpnzl-forth-like-environment-for-16k-ts-1000-zx-81-user-manu-2357.md) | [5 💬](https://ts2068.groups.io/g/main/message/2357) | 2022-11-19 | David Anderson |
| [Pro/File 2068 Database Online?](../threads/t/pro-file-2068-database-online-1557.md) | [5 💬](https://ts2068.groups.io/g/main/message/1557) | 2022-06-16 | Adam Trionfo |
| [Tom Woods and the Astrocade?](../threads/t/tom-woods-and-the-astrocade-1594.md) | [5 💬](https://ts2068.groups.io/g/main/message/1594) | 2022-06-14 | Adam Trionfo |
| ["Extended Paint" T/S 2068 Program by Dave Franson](../threads/t/extended-paint-t-s-2068-program-by-dave-franson-7488.md) | [5 💬](https://ts2068.groups.io/g/main/message/7488) | 2025-01-29 | David Anderson |
| [New TS2068 Software](../threads/t/new-ts2068-software-1000808.md) | [4 💬](https://archive.org/details/ts2068messages) | 2005-12-11 | Paulo Leite |
| [ZX Spectrum Question](../threads/t/zx-spectrum-question-6635.md) 📎 | [4 💬](https://ts2068.groups.io/g/main/message/6635) | 2024-06-15 | Claudius |
| [CASBOARD software...](../threads/t/casboard-software-1000006.md) | [4 💬](https://archive.org/details/ts2068messages) | 2002-01-30 | hatulzabad |
| [Another TS-2068 High color homage](../threads/t/another-ts-2068-high-color-homage-9730.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/9730) | 2026-08-25 | Josef Jelinek |
| [A Few Questions](../threads/t/a-few-questions-7177.md) | [3 💬](https://ts2068.groups.io/g/main/message/7177) | 2024-10-09 | Thomas Hynes |
| [Keyboard Tutorial T/S 2068 Video Idea](../threads/t/keyboard-tutorial-t-s-2068-video-idea-6937.md) | [3 💬](https://ts2068.groups.io/g/main/message/6937) | 2024-08-19 | Adam Trionfo |
| [Textwriter 2000](../threads/t/textwriter-2000-6521.md) | [3 💬](https://ts2068.groups.io/g/main/message/6521) | 2024-05-01 | Kurt Hildebrant |
| [30 Music Programs for the Timex Sinclair 2068](../threads/t/30-music-programs-for-the-timex-sinclair-2068-1002612.md) | [3 💬](https://archive.org/details/ts2068messages) | 2010-03-26 | zxbruno |
| [Capital Area Timex Sinclair (CATS) User Group membership file ca 1988](../threads/t/capital-area-timex-sinclair-cats-user-group-membership-file--8284.md) 📎 | [3 💬](https://ts2068.groups.io/g/main/message/8284) | 2025-07-13 | David Anderson |
| [i got VU-3d program!](../threads/t/i-got-vu-3d-program-1000781.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-11-13 | mataron_a_kevin |
| [Another ZX Spectrum image tool](../threads/t/another-zx-spectrum-image-tool-9306.md) | [2 💬](https://ts2068.groups.io/g/main/message/9306) | 2026-04-24 | David Anderson |
| [Want to Buy Timex 2068 and VU-3D Software  (US Version)](../threads/t/want-to-buy-timex-2068-and-vu-3d-software-us-version-1000690.md) | [2 💬](https://archive.org/details/ts2068messages) | 2005-05-26 | sgregoryboyd |
| [VOC file conversions](../threads/t/voc-file-conversions-1003459.md) | [2 💬](https://archive.org/details/ts2068messages) | 2013-09-02 | David Solly |
| [How are things coming with the ability to store data files on the TSPico?](../threads/t/how-are-things-coming-with-the-ability-to-store-data-files-o-9047.md) | [2 💬](https://ts2068.groups.io/g/main/message/9047) | 2026-02-28 | David Ellis |
| [Updates for the 6 programs I posted to this site.](../threads/t/updates-for-the-6-programs-i-posted-to-this-site-6493.md) | [2 💬](https://ts2068.groups.io/g/main/message/6493) | 2024-04-14 | RichJ |
| [TS2068 software/timexsinclair.org](../threads/t/ts2068-software-timexsinclair-org-1000567.md) | [2 💬](https://archive.org/details/ts2068messages) | 2004-12-06 | Andrew Owen |
| [Romatic Robot Videoface review](../threads/t/romatic-robot-videoface-review-2059.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/2059) | 2022-10-03 | David Anderson |
| ["VU-3D" for the Timex/Sinclair 2068](../threads/t/vu-3d-for-the-timex-sinclair-2068-1846.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1846) | 2022-08-08 | Adam Trionfo |
| [NEW music program for TS-2068](../threads/t/new-music-program-for-ts-2068-1002584.md) | [2 💬](https://archive.org/details/ts2068messages) | 2010-03-11 | MISTER BEEP |
| [Timex GUI](../threads/t/timex-gui-5244.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/5244) | 2023-12-17 | Ryan Gray |
| [New T/S Programms -- Any Ideas](../threads/t/new-t-s-programms-any-ideas-1000025.md) | [2 💬](https://archive.org/details/ts2068messages) | 2002-05-13 | David Solly |
| [Online TAP to Cartridge Converter](../threads/t/online-tap-to-cartridge-converter-8219.md) | [2 💬](https://ts2068.groups.io/g/main/message/8219) | 2025-06-17 | qwertyfan2000 |
| [Using "Musicola" by Canaan Software](../threads/t/using-musicola-by-canaan-software-1480.md) 📎 | [2 💬](https://ts2068.groups.io/g/main/message/1480) | 2022-05-18 | Adam Trionfo |
| [Latest meeting now on YouTube](../threads/t/latest-meeting-now-on-youtube-662.md) | [2 💬](https://ts2068.groups.io/g/main/message/662) | 2022-01-17 | David Anderson |
| [A parts inventory program by Rich Jelen](../threads/t/a-parts-inventory-program-by-rich-jelen-7587.md) | [2 💬](https://ts2068.groups.io/g/main/message/7587) | 2025-01-24 | David Anderson |
| zmakebas multiplatform builds | [1 💬](https://ts2068.groups.io/g/main/message/9692) | 2026-08-19 | Tim H |
| Z80 assembler on the web | [1 💬](https://ts2068.groups.io/g/main/message/9674) | 2026-08-15 | Charlie Day |
| Updates: TS-Tracker, fig-forth | [1 💬](https://ts2068.groups.io/g/main/message/9525) | 2026-06-29 | David Anderson |
| Spectrum screen editor | [1 💬](https://ts2068.groups.io/g/main/message/9259) | 2026-04-12 | David Anderson |
| [Tape header read utility](../threads/t/tape-header-read-utility-6368.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/6368) | 2024-03-17 | Ryan Gray |
| [Budgeter Cartridge](../threads/t/budgeter-cartridge-1003017.md) | [1 💬](https://archive.org/details/ts2068messages) | 2011-08-22 | Rick |
| ZX81-Screen-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8754) | 2025-11-16 | David Anderson |
| MTerm II available | [1 💬](https://ts2068.groups.io/g/main/message/6077) | 2024-02-14 | David Anderson |
| Hot Z Assembler/Disassembler Questions | [1 💬](https://ts2068.groups.io/g/main/message/2087) | 2022-10-04 | Adam Trionfo |
| OS-64 Archived Programs? | [1 💬](https://ts2068.groups.io/g/main/message/2043) | 2022-09-29 | Adam Trionfo |
| ZX-Editor | [1 💬](https://ts2068.groups.io/g/main/message/8215) | 2025-06-16 | Ryan Gray |
| [T/S 2068 Word Processors](../threads/t/t-s-2068-word-processors-4012.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/4012) | 2023-07-13 | Adam Trionfo |
| [ZXir QLive](../threads/t/zxir-qlive-3290.md) | [4 💬](https://ts2068.groups.io/g/main/message/3290) | 2023-04-24 | larry lorenson |
| [Zebra talker](../threads/t/zebra-talker-3755.md) | [3 💬](https://ts2068.groups.io/g/main/message/3755) | 2023-06-08 | Mark Scheck |
| [Old Programmes.........](../threads/t/old-programmes-1001927.md) | [2 💬](https://archive.org/details/ts2068messages) | 2008-06-28 | Joe Blogs |
| [Print Factory for the 2068](../threads/t/print-factory-for-the-2068-4043.md) | [2 💬](https://ts2068.groups.io/g/main/message/4043) | 2023-07-23 | Willie Jones |
| YARD IMPROVEMENT PLANNER..... MIA OR.... NEVER RELEASED? | [1 💬](https://ts2068.groups.io/g/main/message/22) | 2020-12-30 | Luis Alberto D'Ardis |
| [rtdos.com toolbar](../threads/t/rtdos-com-toolbar-1001657.md) | [1 💬](https://archive.org/details/ts2068messages) | 2008-02-05 | Jeff Wood |
| [Moon Unit calling Thin Muffin](../threads/t/moon-unit-calling-thin-muffin-3991.md) 📎 | [1 💬](https://ts2068.groups.io/g/main/message/3991) | 2023-07-08 | David Anderson |