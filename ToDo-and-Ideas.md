This is an unsorted list of questions, rough ideas and planned features. Implementation details and dates depend on available time and volunteer support. Please free to send me other ideas, or ideally finished modules with example project... 

- SDCC Questions
  - how to reserve buffer in flash?. Is it via "const char[N] at " with initialization or codeseg (like Cosmic)?. 
  - how to reserve buffer in RAM. Same questions as for flash. Check address! 
  - how to pass parameters from C to ASM with/without globals? Seems to work for 8051 and SDCC
  - better way to implement memcopy (see SDCC mailing list)
  - test far pointer memory access for Cosmic & SDCC
  - globals at fixed address (like buffer in RAM). Could be "volatile type at xxx name = 0" ?
  - how to copy routines to and exectue them from RAM? Required for P-flash block operations

- Feature Ideas
  - optional FIFO for all interfaces (UART, SPI,...) 
  - modbus RTU / ASCII Protokoll
  - SD card write/read via fatFS (put lib into separate folder!)
  - play wav from SD card via SPI & TIM1
  - optional peripheral clock disable (save power)
  - flash block operations (require specific code in RAM, how?)
  - variable CPU clock (currently fix 16MHz)
  - switching CPU between HSI, HSE and LSI clock
  - measure LSI accuracy (see AWU module)
  - clock security features...?
  - dynamic CPU clock, depending on core load (see example)
  - switching on/off peripheral clocks 
  - LIN master & slave
  - CAN interface
  - I2C master & slave
  - LCD support via I2C
  - 1-wire interface
  - SENT interface
  - optional attach() for all interrupt sources
  - max. complex example with everything...
  - muBoard specific project with full HW access (with e.g. defines)
  - check porting of (selected) Arduino libs
  - Halt mode with AWU (power-saving)
  - independent watchdog (on LSI) start/service/auto-start
  - fast watchdog (on fCPU) start/service
  - ADC...? HW-sequencer...?
  - DMA delayed until STM8L is support 

- Implemented Features from above List
  - read/write P-flash. See example 'General_Examples/P-Flash_Datalogger'
  - read/write D-flash / EEPROM. See example 'General_Examples/EEPROM_Datalogger'
  - read/write option bytes. See example 'General_Examples/Beeper'
  - activate/deactivate ROM bootloader. See example 'General_Examples/Bootloader_Activation'

