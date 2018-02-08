# FatFS Library

back to [Command Reference](Command-Reference)

Read/write to SD card via the [FatFS](http://www.elm-chan.org/fsw/ff/00index_e.html) library v0.13
by ChaN (thanks!!!). 

Uses software SPI (=bitbanging) for interfacing with SD card. This is rather slow (measured 27kB/s), 
but requires no dedicated SPI and is pretty much fool-proof (porting the 
[generic example](http://www.elm-chan.org/fsw/ff/ffsample.zip) took less than 1h). 
If you only require less functionality, use [PetitFS](PetitFS) instead.

**Notes:**
  - SD cards generally use 3.3V -> assert correct supply and signal voltage 
  - define required macros for bitbanging via `config.h` (see example)
    - `#define INIT_PORT()`  configure pins for bitbang: CSN,MOSI,SCK=OUTPUT, MISO=INPUT_PULLUP 
    - `#define SPI_MOSI`     MOSI pin output register, e.g. [pinOutputReg(&PORT_C,pin6)](pinOutputReg)
    - `#define SPI_MISO`     MISO pin input register, e.g. [pinInputReg(&PORT_C,pin7)](pinInputReg)
    - `#define SPI_SCK`      CLK pin output register, e.g. [pinOutputReg(&PORT_C,pin5)](pinOutputReg)
    - `#define SPI_SD_CSN`   Chip select output register, e.g. [pinOutputReg(&PORT_F,pin0)](pinOutputReg)


## Relevant Tutorial

- [Libraries_Examples/SD-card_fatFS](https://github.com/gicking/STM8_templates/tree/master/Projects/Libraries_Examples/SD-card_fatFS)


**Commands** (not all enabled by default, see file `ffconf.h`):
- Misc
  - `f_print_error()` - print textual error message
- File Access
  - [f_open()](http://www.elm-chan.org/fsw/ff/doc/f_open.html) - Open/Create a file
  - [f_close()](http://www.elm-chan.org/fsw/ff/doc/f_close.html) - Close an open file
  - [f_read()](http://www.elm-chan.org/fsw/ff/doc/f_read.html) - Read data from the file
  - [f_write()](http://www.elm-chan.org/fsw/ff/doc/f_write.html) - Write data to the file
  - [f_lseek()](http://www.elm-chan.org/fsw/ff/doc/f_lseek.html) - Move read/write pointer, Expand size
  - [f_truncate()](http://www.elm-chan.org/fsw/ff/doc/f_truncate.html) - Truncate file size
  - [f_sync()](http://www.elm-chan.org/fsw/ff/doc/f_sync.html) - Flush cached data
  - [f_forward()](http://www.elm-chan.org/fsw/ff/doc/f_forward.html) - Forward data to the stream
  - [f_expand()](http://www.elm-chan.org/fsw/ff/doc/f_expand.html) - Allocate a contiguous block to the file
  - [f_gets()](http://www.elm-chan.org/fsw/ff/doc/f_gets.html) - Read a string
  - [f_putc()](http://www.elm-chan.org/fsw/ff/doc/f_putc.html) - Write a character
  - [f_puts()](http://www.elm-chan.org/fsw/ff/doc/f_puts.html) - Write a string
  - [f_printf()](http://www.elm-chan.org/fsw/ff/doc/f_printf.html) - Write a formatted string
  - [f_tell()](http://www.elm-chan.org/fsw/ff/doc/f_tell.html) - Get current read/write pointer
  - [f_eof()](http://www.elm-chan.org/fsw/ff/doc/f_eof.html) - Test for end-of-file
  - [f_size()](http://www.elm-chan.org/fsw/ff/doc/f_size.html) - Get size
  - [f_error()](http://www.elm-chan.org/fsw/ff/doc/f_error.html) - Test for an error

- Directory Access
  - [f_opendir()](http://www.elm-chan.org/fsw/ff/doc/f_opendir.html) - Open a directory
  - [f_closedir()](http://www.elm-chan.org/fsw/ff/doc/f_closedir.html) - Close an open directory
  - [f_readdir()](http://www.elm-chan.org/fsw/ff/doc/f_readdir.html) - Read an directory item
  - [f_findfirst()](http://www.elm-chan.org/fsw/ff/doc/f_findfirst.html) - Open a directory and read the first item matched
  - [f_findnext()](http://www.elm-chan.org/fsw/ff/doc/f_findnext.html) - Read a next item matched

- File and Directory Management
  - [f_stat()](http://www.elm-chan.org/fsw/ff/doc/f_stat.html) - Check existance of a file or sub-directory
  - [f_unlink()](http://www.elm-chan.org/fsw/ff/doc/f_unlink.html) - Remove a file or sub-directory
  - [f_rename()](http://www.elm-chan.org/fsw/ff/doc/f_rename.html) - Rename/Move a file or sub-directory
  - [f_chmod()](http://www.elm-chan.org/fsw/ff/doc/f_chmod.html) - Change attribute of a file or sub-directory
  - [f_utime()](http://www.elm-chan.org/fsw/ff/doc/f_utime.html) - Change timestamp of a file or sub-directory
  - [f_mkdir()](http://www.elm-chan.org/fsw/ff/doc/f_mkdir.html) - Create a sub-directory
  - [f_chdir()](http://www.elm-chan.org/fsw/ff/doc/f_chdir.html) - Change current directory
  - [f_chdrive()](http://www.elm-chan.org/fsw/ff/doc/f_chdrive.html) - Change current drive
  - [f_getcwd()](http://www.elm-chan.org/fsw/ff/doc/f_getcwd.html) - Retrieve the current directory and drive

- Volume Management and System Configuration
  - [f_mount()](http://www.elm-chan.org/fsw/ff/doc/f_mount.html) - Register/Unregister the work area of the volume
  - [f_mkfs()](http://www.elm-chan.org/fsw/ff/doc/f_mkfs.html) - Create an FAT volume on the logical drive
  - [f_fdisk()](http://www.elm-chan.org/fsw/ff/doc/f_fdisk.html) - Create logical drives on the physical drive
  - [f_getfree()](http://www.elm-chan.org/fsw/ff/doc/f_getfree.html) - Get total size and free size on the volume
  - [f_getlabel()](http://www.elm-chan.org/fsw/ff/doc/f_getlabel.html) - Get volume label
  - [f_setlabel()](http://www.elm-chan.org/fsw/ff/doc/f_setlabel.html) - Set volume label
  - [f_setcp()](http://www.elm-chan.org/fsw/ff/doc/f_setcp.html) - Set active code page


