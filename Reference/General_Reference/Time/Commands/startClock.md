<!--- ---------------------  --->
<!--- startClock() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Time](Time)

# Description

Re-enables the interrupt used for time-keeping (1ms timer4 update), after it was disabled using [stopClock()](stopClock).
Note that command [noInterrupts()](noInterrupts) also disables the time-keeping interrupt.

The following functions require an enabled 1ms interrupt: [delay()](delay), [delayMicroseconds()](delayMicroseconds), 
[millis()](millis), [micros()](micros), [flagMilli()](flagMilli), [clearFlagMilli()](clearFlagMilli), 
[setTimeout()](setTimeout), [checkTimeout()](checkTimeout)


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `timer4.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_TIM4_UPD_ISR` to enable time-keeping via 1ms interrupt.


## Syntax

startClock()


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code disables the time-keeping interrupt, performs some time-critical code, and re-enable the interrupt afterwards.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main

    void setup() {}

    void loop()
    {
      stopClock();
      // critical, time-sensitive code here
      startClock();
      // other code here
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [sw_delay()](sw_delay)
  - [sw_delayMicroseconds()](sw_delayMicroseconds)
  - [sw_delayNOP()](sw_delayNOP)
  - [delay()](delay)
  - [delayMicroseconds()](delayMicroseconds)
  - [millis()](millis)
  - [micros()](micros)
  - [flagMilli()](flagMilli)
  - [clearFlagMilli()](clearFlagMilli)
  - [setTimeout()](setTimeout)
  - [checkTimeout()](checkTimeout)
  - [startStopwatch()](startStopwatch)
  - [getStopwatch()](getStopwatch)
  - [stopClock()](stopClock)
  - [attachInterruptMillis()](attachInterruptMillis)
  - [detachInterruptMillis()](detachInterruptMillis)

