<!--- ---------------------  --->
<!--- millis() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Time](Time)

# Description

Returns the number of milliseconds since the controller began running the current program. 
This number will overflow (go back to zero), after approximately 50 days.

Notes:
  - `millis()` is based on the 1ms clock, and requires the TIM4 interrupt to be active. For implementation see `timer4.c`


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `timer4.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_TIM4_UPD_ISR` to enable 1ms interrupt.


## Syntax

millis()


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Number of milliseconds since the program started (unsigned long)



## Example Code

The below code toggles pin PD0 every 500ms (non-blocking).

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "timeout.h"
    
    void setup() {
      pinMode(&PORT_D, 0, OUTPUT);
    }

    void loop() {
      if (flagMilli()) {          // every 1ms
        clearFlagMilli();
        if ((millis()%500) != 0) {  // every 500ms
          clearFlagMilli()
          pinOutputReg(&PORT_D, pin0) ^= 1;
        }
      }
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Printf_UART](https://github.com/gicking/STM8_templates/blob/master/Projects/General_Examples/Printf_UART)


## Notes and Warnings

Please note that the return value for `millis()` is an unsigned long, logic errors may occur if 
a programmer tries to do arithmetic with smaller data types such as int’s. Even signed long 
may encounter errors as its maximum value is half that of its unsigned counterpart.


## See also

  - [sw_delay()](sw_delay)
  - [sw_delayMicroseconds()](sw_delayMicroseconds)
  - [sw_delayNOP()](sw_delayNOP)
  - [delay()](delay)
  - [delayMicroseconds()](delayMicroseconds)
  - [micros()](micros)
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

