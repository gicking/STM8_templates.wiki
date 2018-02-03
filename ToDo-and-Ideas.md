This is an unsorted list of questions, rough ideas and planned features. Implementation details and dates depend on available time and volunteer support. Please free to send me other ideas, or ideally finished modules with example project... 

**SDCC Questions**
  - [x] how to copy routines to and [execute them from RAM](https://lujji.github.io/blog/executing-code-from-ram-on-stm8/)? Required for P-flash block operations.
  - [ ] how to reserve buffer in flash? Is it via "const char[N] at " with initialization or codeseg (like Cosmic)? Try same as RAM execution above
  - [ ] how to reserve buffer in RAM. Same questions as for flash. Check address! 
  - [ ] how to pass parameters from C to ASM with/without globals? Seems to work for 8051 and SDCC
  - [ ] better way to implement memcopy (see SDCC mailing list)
  - [ ] test far pointer memory access for Cosmic & SDCC
  - [ ] globals at fixed address (like buffer in RAM). Could be "volatile type at xxx name = 0" ?

**Feature Ideas**
  - [x] read/write P-flash. See example 'General_Examples/P-Flash_Datalogger'
  - [ ] Flash block operations. Requires code execution from RAM (see above)
  - [x] read/write D-flash / EEPROM. See example 'General_Examples/EEPROM_Datalogger'
  - [x] read/write option bytes. See example 'General_Examples/Beeper'
  - [x] activate/deactivate ROM bootloader. See example 'General_Examples/Bootloader_Activation'
  - [x] LCD support via I2C. See example 'muBoard_Examples/I2C_LCD-Display
  - [x] Halt mode with AWU (power-saving). See example 'General_Examples/Auto-Wakeup'
  - [ ] optional FIFO for all interfaces (UART, SPI,...) 
  - [x] SD card write/read via [PetitFS](PetitFS)
  - [ ] SD card write/read via FatFS
  - [ ] play wav from SD card via SPI & TIM1
  - [ ] optional peripheral clock disable (save power)
  - [ ] variable CPU clock (currently fix 16MHz)
  - [ ] switching CPU between HSI, HSE and LSI clock
  - [ ] measure LSI accuracy (see AWU module)
  - [ ] clock security features...?
  - [ ] dynamic CPU clock, depending on core load
  - [ ] UART
  - [ ] SPI master
  - [ ] SPI slave
  - [ ] I2C master
  - [ ] I2C slave
  - [ ] CAN interface
  - [ ] LIN master & slave
  - [ ] modbus RTU / ASCII Protokoll
  - [ ] 1-wire interface
  - [ ] SENT interface
  - [ ] max. complex example with everything...
  - [ ] [muBoard](https://frosch.piandmore.de/en/pam9/call/public-media/event_media/160611_Vortrag_Interpreter.pdf) specific project with full HW access (with e.g. defines)
  - [ ] check porting of (selected) Arduino libs
  - [ ] independent watchdog (on LSI) start/service/auto-start
  - [ ] fast watchdog (on fCPU) start/service
  - [ ] ADC...? HW-sequencer...?
  - [ ] DMA delayed until STM8L is support 

