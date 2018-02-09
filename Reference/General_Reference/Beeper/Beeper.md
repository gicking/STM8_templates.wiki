back to [Command Reference](Command-Reference)

List of commands for controlling the STM8 `BEEP` module e.g. to generate an acoustic warning
via a buzzer. 

Notes:
  - the `BEEP` module is very basic and little flexibility regarding frequency or volume. For more 
    flexibility, e.g. for playing music, use a dedicated timer instead. 
  - beep output may be an alternate I/O function, which needs to be enabled first (see examples)


## Commands

- [beep()](beep)
- [noBeep()](noBeep)
