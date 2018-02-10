The _STM8\_Templates_ are written in C and are compatible with [SDCC](http://sdcc.sourceforge.net/) and [Cosmic](http://www.cosmic-software.com/) compilers. For standard C commands, functions, operators etc. see the respective compiler manual or search the internet, e.g. [here](https://www.gnu.org/software/gnu-c-manual/gnu-c-manual.html). 

Where sensible, commands are loosely based on [Arduino](https://www.arduino.cc/) conventions.
However, due to different hardware functionality, lack of C++ function overloading or 
additional functions, commands may differ. Please refer to the respective command 
reference for details. 


**General Commands**
- [Command Index](Command-Index-General)
- [Number Formats and Constants](Constants)
- [Digital I/O](Digital-IO) Control
- [Analog I/O](Analog-IO) Control
- [Advanced I/O](Advanced-IO) Control
- [Time](Time) Keeping Functions
- [Math](Math) Functions
- [Characters](Characters) Checking
- [Random Number](Random-Numbers) Generation
- [Bits and Bytes](Bits-and-Bytes) Manipulation
- [Interrupt](Interrupt) Handling
- [Serial](Serial) UART Communication
- [Console](Console) Input and Output
- [Misc](Misc) Low-Level Commands
- [Beeper](Beeper) Control
- [Power Saving](Power-Saving) Modes
- UART Communication (=Serial)
- [I2C](I2C) Bus (=Wire)
- SPI Bus
- LIN Bus
- CAN Bus
  
**Libraries**
- [LCD BTHQ21605V](LCD-BTHQ21605V-I2C): 2x16 LCD display via I2C
- [Poti AD5280](Dig-Poti-AD5280-I2C): 1-channel digital potentiometer via I2C
- [Poti AD5282](Dig-Poti-AD5282-I2C): 2-channel digital potentiometer via I2C
- freemodbus: Modbus slave via Serial
- [PetitFS](PetitFS): minimal read/write SD-card via bitbang (no file creation)
- [FatFS](FatFS): read/write SD card via SPI

**Board Specific Commands**
- [STM8S Discovery](STM8S-Discovery-Reference)
- [muBoard](MuBoard-Reference) Commands

