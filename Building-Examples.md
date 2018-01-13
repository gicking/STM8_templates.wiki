To compile and upload a STM8 program: 
  - copy a suitable template project from folder `Projects`. See respective `Readme` for a description of template descriptions.
  - change to new project folder 
  - set STM8 board or device and library options in `config.h`:
    - for supported devices see ['stm8as.h'](https://github.com/gicking/STM8_templates/blob/master/Library/Base/stm8as.h)
    - for optional '#defines' in 'config.h' see [Command-Reference](Command-Reference)
  - adapt `build_upload.py`, e.g. set upload method, PC serial port name and optional serial monitor
  - add required modules via `#include` in any project file, e.g. `main.c`
  - add new functions required. New files must be in or below project folder and end with `*.c`
  - double-click on `build_upload.py`
    - compiles all project sources and required modules from 'Library'
    - uploads the code to the STM8 via serial or debug interface (set in `build_upload.py`)
    - optionally opens a serial monitor @ 115.2kBaud after upload (also set in `build_upload.py`)
  - for cleaning up output, double-click on `clean.py`
  - example [Printf_UART](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Printf_UART):
<p align="center"> 
  <img src="Images/build_process.png">
</p>

It's that simple! No need to add required library modules manually to a Makefile  :smiley:

Note: 
  - SDCC requires ISR declaration in source containing main()
    - for Arduino-like projects like `Basic_Project` this is done automatically
    - for non-Arduino projects like `Minimal-C_with_ISR`, just `#include "stm8_interrupt_vector.h"` in the source containing main()
  - the libraries and build process can be used together with the "STM8 Standard Peripheral Library" (SPL), which is available from the [STMicro homepage](http://www.st.com). However:
    - to use the SPL with SDCC [a patch](https://github.com/gicking/STM8-SPL_SDCC_patch) is required
    - SPL is published under a proprietary license, which is **not** [OSS](https://github.com/gicking/STM8-SPL_SDCC_patch/issues/1) ->
      - assert that your projects using the SPL **do not violate the SPL license**
      - the proprietary license is the reason why I don't publish the modified source directly 
    - the SPL device headers are incompatible with the STM8 Template headers. Therefore, interface functions are required between the two. Example projects are provided in `Projects/STM8_StdPeriphLib`
    - the build process requires all dependent sources and headers to be located in or below `Library`. If you use a SPL, just copy the respective SPL device library folder into `Library. Under Linux using links works, for Windows seemingly a copy is required.
