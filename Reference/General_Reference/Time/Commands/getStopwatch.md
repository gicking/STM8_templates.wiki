<!--- ---------------------  --->
<!--- getStopwatch() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Time](Time)

# Description

Returns the milliseconds since one of several stopwatches was started. Stopwatches are started via [startStopwatch()](startStopwatch).
The number of different stopwatches is `NUM_STOPWATCH=5` by default. Different values can be set via `config.h`.

Notes:
  - stopwatches are based on the 1ms clock, and therefore require the TIM4 interrupt to be active. For details refer to decription of [millis()](millis).
  - automatic scheduling in background, i.e. without polling, is easily done by combining stopwatches and [attachInterruptMillis()](attachInterruptMillis)


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `stopwatch.h`
- **not** loaded by `main_general.h`
- in `config.h` set `#define USE_TIM4_UPD_ISR` for time-keeping functions (see [millis()](millis)).
- for different numbers of stopwatches, add `#define NUM_STOPWATCH newVal` in `config.h`


## Syntax

getStopwatch(n)


## Parameters

- input: 
  - n: index of stopwatch to read (0..NUM_STOPWATCH-1)

- output: 
  - none
  
  
## Returns

- milliseconds since last [startStopwatch(n)](startStopwatch)


## Example Code

The below code realizes a (very) simple scheduler using a a stopwatch.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "stopwatch.h"
    
    void setup() {
      pinMode(&PORT_D, 0, OUTPUT);
      startStopwatch(0);
    }

    void loop() {
      if (getStopwatch(0) >= 123) {
        startStopwatch(0);
        pinOutputReg(&PORT_D, pin0) ^= 1;
      }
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
  - [startClock()](startClock)
  - [stopClock()](stopClock)
  - [attachInterruptMillis()](attachInterruptMillis)
  - [detachInterruptMillis()](detachInterruptMillis)

