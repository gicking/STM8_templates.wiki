<!--- ---------------------  --->
<!--- sw_delayMicroseconds() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Time](Time)

# Description

Pauses the program for the amount of time (in microseconds) specified as parameter. There are a thousand microseconds 
in a millisecond, and a million microseconds in a second.

Notes:
  - `sw_delayMicroseconds()` uses loops and `NOP`s (in contrast to `delay()`). It therefore does not require the TIM4 interrupt to be active.
  - since `sw_delayMicroseconds()` does not use the 1ms interrupt, it becomes inaccurate if a high interrupt load is present
  - the function has approximately 2us latency, and a resolution of 1us


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `sw_delay.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

sw_delayMicroseconds(us)


## Parameters

- input: 
  - us: the number of microseconds to pause (unsigned word)

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code toggles pin PD0 every 100us (blocking).

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    
    void setup() {
      pinMode(&PORT_D, 0, OUTPUT);
    }

    void loop() {
      pinOutputReg(&PORT_D, pin0) ^= 1;
      sw_delayMicroseconds(100);
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## Notes and Warnings

While it is easy to create a blinking LED with the `sw_delayMicroseconds()` function, the use of `sw_delayMicroseconds()` 
with long delays has significant drawbacks. No other reading of sensors, mathematical calculations, or pin 
manipulation can go on during the sw_delayMicroseconds function, so in effect, it brings most other activity to a halt. 
For alternative approaches to controlling milliseconds periods, see the [millis()](millis)
or [setTimeout()](setTimeout) functions. More knowledgeable programmers usually avoid the use of `sw_delayMicroseconds()` 
for timing of events longer than 10’s of milliseconds unless the sketch is very simple.

Certain things do go on while the `sw_delayMicroseconds()` function is controlling the STM8 however, namely 
interrupt handling and automatic hardware functions. For example, interrupt-diven serial communication and
timer-based PWM output are maintained. However, at high interrupt load, `sw_delay()` becomes inaccurate.


## See also

  - [sw_delay()](sw_delay)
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
  - [startClock()](startClock)
  - [stopClock()](stopClock)
  - [attachInterruptMillis()](attachInterruptMillis)
  - [detachInterruptMillis()](detachInterruptMillis)

