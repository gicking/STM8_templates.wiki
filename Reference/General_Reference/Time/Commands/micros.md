<!--- ---------------------  --->
<!--- micros() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Time](Time)

# Description

Returns the number of microseconds since the controller began running the current program. This number will overflow 
(go back to zero), after approximately 70 minutes. This function has a resolution of four microseconds (i.e. the 
value returned is always a multiple of four). Background is that a 8-bit timer (TIM4) is used, running at 250kHz.

Notes:
  - `micros()` is based on the 1ms clock, and requires the TIM4 interrupt to be active. For implementation see `timer4.c`


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `timer4.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_TIM4_UPD_ISR` to enable 1ms interrupt.


## Syntax

micros()


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Number of microseconds since the program started, in steps of 4us (unsigned long)



## Example Code

The below code measures the duration of a high pulse on pin PD0 in microseconds.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    
    void setup() { }

    void loop() {
      uint32_t start, stop;
      while (!pinInputReg(&PORT_D, pin0));
      start = micros();
      while (pinInputReg(&PORT_D, pin0));
      stop = micros();
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## Notes and Warnings

Please note that the return value for `micros()` is an unsigned long, logic errors may occur if 
a programmer tries to do arithmetic with smaller data types such as int’s. Even signed long 
may encounter errors as its maximum value is half that of its unsigned counterpart.


## See also

  - [sw_delay()](sw_delay)
  - [sw_delayMicroseconds()](sw_delayMicroseconds)
  - [sw_delayNOP()](sw_delayNOP)
  - [delay()](delay)
  - [delayMicroseconds()](delayMicroseconds)
  - [millis()](millis)
  - [flagMilli()](flagMilli)
  - [clearFlagMilli()](clearFlagMilli)
  - [setTimeout()](setTimeout)
  - [checkTimeout()](checkTimeout)
  - [startStopwatch()](startStopwatch)
  - [getStopwatch()](getStopwatch)
  - [startClock()](startClock)
  - [stopClock()](stopClock)
  - [attachInterruptMillis()](attachInterruptMillis)
  - [detachInterruptMillis()](detachInterruptMillis)

