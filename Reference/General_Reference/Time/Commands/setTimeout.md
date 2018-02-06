<!--- ---------------------  --->
<!--- setTimeout() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Time](Time)

# Description

Start one of multiple timeout clocks. Expiry of the timeouts can be checked via [checkTimeout()](checkTimeout).
The number of different timeouts is `NUM_TIMEOUTS=5` by default. Different values can be set via `config.h`.

Notes:
  - timeouts are based on the 1ms clock, and therefore require the TIM4 interrupt to be active. For details refer to decription of [millis()](millis).
  - automatic scheduling in background, i.e. without polling, is easily done by combining timeouts and [attachInterruptMillis()](attachInterruptMillis) (see example).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `timeout.h`
- **not** loaded by `main_general.h`
- in `config.h` set `#define USE_TIM4_UPD_ISR` for time-keeping functions (see [millis()](millis)).
- for different numbers of timeouts, add `#define NUM_TIMEOUTS newVal` in `config.h`


## Syntax

setTimeout(n, ms)


## Parameters

- input: 
  - n: index of timeout clock to set (0..NUM_TIMEOUTS-1)
  - ms: timeout period in milliseconds 

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code realizes a (very) simple scheduler using a timout clock.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "timeout.h"
    
    void setup() {
      pinMode(&PORT_D, 0, OUTPUT);
      setTimeout(0, 123);
    }

    void loop() {
      if (checkTimeout(0)) {
        setTimeout(0, 123);
        pinOutputReg(&PORT_D, pin0) ^= 1;
      }
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Attach_1ms_Interrupt](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Attach_1ms_Interrupt)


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
  - [checkTimeout()](checkTimeout)
  - [startStopwatch()](startStopwatch)
  - [getStopwatch()](getStopwatch)
  - [startClock()](startClock)
  - [stopClock()](stopClock)
  - [attachInterruptMillis()](attachInterruptMillis)
  - [detachInterruptMillis()](detachInterruptMillis)

