back to [Command Reference](Command-Reference)

List of commands for user input and output via serial interface and `stdio.h` functions. Specifically use
  - [putcharAttach()](putcharAttach) e.g. for formatted printing via `printf()` via UART interface. 
    This corresponds to `Serial.print()` on [Arduino](https://www.arduino.cc/) platform.
  - [getcharAttach()](getcharAttach) e.g. for user input via `gets()` via UART interface. 
    This corresponds to `Serial.read()` on [Arduino](https://www.arduino.cc/) platform.

The below commands are not auto-loaded in Arduino-like projects, i.e. which include `main_general.h`. See the respective description on how to include them into your projects.


## Commands

- [putcharAttach()](putcharAttach)
- [putcharDetach()](putcharDetach)
- [getcharAttach()](getcharAttach)
- [getcharDetach()](getcharDetach)

