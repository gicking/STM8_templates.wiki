# Welcome to the  _STM8\_Templates_ Wiki!

This repository provides "Arduino-like" C-libraries & -templates for the [STM8](https://en.wikipedia.org/wiki/STM8) 8-bit microcontroller family by [STMicro](http://st.com).

Due to its low cost and comprehensive feature set, the STM8 is quite popular as an entry point for embedded computing, as well as for cheap, simple gadgets (mainly from China). An incomplete list of STM8-based boards can be found [here](http://colecovision.eu/stm8/) or [here](https://github.com/TG9541/stm8ef/wiki/STM8S-Value-Line-Gadgets). Features range from simple breakout boards with or without debugger, to boards with Wifi, power relays or DC/DC converters. Just take your pick...

<p align="center"> 
  <img src="Images/STM8_logo.jpg">
</p>
<p align="center"> 
  <img src="Images/STM8_blocks.png">
</p>

This project provides 
  - function libraries for free [SDCC](http://sdcc.sourceforge.net/) and commercial [Cosmic](http://www.cosmic-software.com/) compilers for easy access of the STM8 peripherals
  - many example projects to show 
  - [Python](https://www.python.org/) based build-process for SDCC with automatic dependency detection. Just `#include` required headers (as Arduino)
  - this reference Wiki
None of the above are complete yet, but work in (slow) progress. Where sensible, compatibility with [Arduino](https://www.arduino.cc/) has been kept in this project. However, due to focus on easy porting to new STM8 boards, and some additional software features, 100% Arduino-compatibility was not always maintained. If you seek this, please check out the [sduino](https://github.com/tenbaht/sduino) project. 

This project does **not** (yet) include:
  - IDE integration for SDCC

Have fun!
Georg Icking-Konert
