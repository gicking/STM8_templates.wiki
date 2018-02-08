# PetitFS Library

back to [Command Reference](Command-Reference)

Read/write to SD card via the [PetitFS](http://elm-chan.org/fsw/ff/00index_p.html) library v0.03
by ChaN (thanks!!!). 

Uses software SPI (=bitbanging) for interfacing with SD card. This is rather slow (measured 27kB/s), 
but requires no dedicated SPI and is pretty much fool-proof (porting the 
[generic example](http://elm-chan.org/fsw/ff/pfsample.zip) took less than 1h). 
If you need more functionality, use [FatFS](FatFS) instead.

**Notes:**
  - **PetitFS can only change file contents, but not create or extend them**. For this use [FatFS](FatFS)
  - SD cards generally use 3.3V -> assert correct supply and signal voltage 
  - configure PetitFS via `config.h`:
    - `#define _USE_READ   1`  enable `pf_read()` (default=0; 666B flash)
    - `#define _USE_WRITE  1`  enable `pf_write()` (default=0; 1216B flash)
    - `#define _USE_DIR    1`  enable `pf_opendir()` and `pf_readdir()` (default=0; 961B flash)
    - `#define _USE_LSEEK  1`  enable `pf_lseek()` (default=0; 613B flash)
  - define required macros for bitbanging via `config.h` (see example)
    - `#define INIT_PORT()`  configure pins for bitbang: CSN,MOSI,SCK=OUTPUT, MISO=INPUT_PULLUP 
    - `#define SPI_MOSI`     MOSI pin output register, e.g. [pinOutputReg(&PORT_C,pin6)](pinOutputReg)
    - `#define SPI_MISO`     MISO pin input register, e.g. [pinInputReg(&PORT_C,pin7)](pinInputReg)
    - `#define SPI_SCK`      CLK pin output register, e.g. [pinOutputReg(&PORT_C,pin5)](pinOutputReg)
    - `#define SPI_SD_CSN`   Chip select output register, e.g. [pinOutputReg(&PORT_F,pin0)](pinOutputReg)


## Relevant Tutorial

- [Libraries_Examples/SD-card_petitFS](https://github.com/gicking/STM8_templates/tree/master/Projects/Libraries_Examples/SD-card_petitFS)

Output:
<p align="center"> 
  <img src="Images/PetitFS.png">
</p>


**Commands:**
- `pf_print_error()` - print textual error message
- [pf_mount()](http://elm-chan.org/fsw/ff/pf/mount.html) - Mount a Volume
- [pf_open()](http://elm-chan.org/fsw/ff/pf/open.html) - Open a File
- [pf_read()](http://elm-chan.org/fsw/ff/pf/read) - Read File
- [pf_write()](http://elm-chan.org/fsw/ff/pf/write) - Write File (not create!)
- [pf_lseek()](http://elm-chan.org/fsw/ff/pf/lseek) - Move read/write Pointer
- [pf_opendir()](http://elm-chan.org/fsw/ff/pf/opendir) - Open a Directory
- [pf_readdir()](http://elm-chan.org/fsw/ff/pf/readdir) - Read a Directory Item

