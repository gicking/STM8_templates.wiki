<!--- ---------------------  --->
<!--- sw_delayNOP() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Time](Time)

# Description

Pauses the program for very short times up to approximately 100 microseconds using `NOP`s. 

Notes:
  - `sw_delayNOP()` uses loops and `NOP`s (in contrast to `delay()`). It therefore does not require the TIM4 interrupt to be active.
  - since `sw_delayNOP()` does not use the 1ms interrupt, it becomes inaccurate if a high interrupt load is present
  - the function latency and resolution depends on compiler, clock frequency, and optimization level, so please check your respective setup

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `sw_delay.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

sw_delayNOP(us)


## Parameters

- input: 
  - us: the number of NOPs to pause (unsigned byte)

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code toggles pin PD0 every few NOPs without interrupts (blocking).

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    
    void setup() {
      pinMode(&PORT_D, 0, OUTPUT);
	    noInterrupts();
    }

    void loop() {
      pinOutputReg(&PORT_D, pin0) ^= 1;
      sw_delayNOP(5);
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## Notes and Warnings

Generally `sw_delayNOP()` makes sense only for extremely short timings. If timing is crucial, interrupts should be disabled
via [noInterrupts()](noInterrupts), in order to avoid interruption of the execution by ISRs. Remember to re-activate
the interrupts again via [interrupts()](interrupts), afterwards.


## See also

  - [sw_delay()](sw_delay)
  - [sw_delayMicroseconds()](sw_delayMicroseconds)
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
  - [startClock()](startClock)
  - [stopClock()](stopClock)
  - [attachInterruptMillis()](attachInterruptMillis)
  - [detachInterruptMillis()](detachInterruptMillis)

