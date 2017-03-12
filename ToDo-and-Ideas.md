This is an unsorted list of questions, rough ideas and planned features. Implementation details and dates depend on available time and volunteer support. Please free to send me other ideas, or ideally finished modules with example project... 

- SDCC Questions
  - how to reserve buffer in flash?. Is it via "const char[N] at " with initialization or codeseg (like Cosmic)?. 
  - how to reserve buffer in RAM. Same questions as for flash. Check address! 
  - how to pass parameters from C to ASM with/without globals? Seems to work for 8051 and SDCC
  - better way to implement memcopy (see SDCC mailing list)
  - test far pointer memory access for Cosmic & SDCC
  - globals at fixed address (like buffer in RAM). Could be "volatile type at xxx name = 0" ?

- Feature Ideas
  - optional FIFO for all interfaces (UART, SPI,...) 
  - modbus RTU / ASCII Protokoll
  - flash block operations (require specific code in RAM, how?)
  - SD card write/read via fatFS (put lib into separate folder!)
  - datalogger to STM8 P-flash (requires allocation of space in P-flash)
  - datalogger to STM8 EEPROM
  - play wav from SD card via SPI & TIM1
  - LIN master & slave
  - CAN interface
  - I2C master & slave
  - LCD support via I2C
  - 1-wire interface
  - SENT interface
  - power saving: peripheral clocks, dynamic clock speed, depending on core load (see example)
  - implement ISRs for all interrupt sources in each module
  - max. complex example with everything...
  - muBoard specific project with full HW access (with e.g. defines)
  - check porting of (selected) Arduino libs