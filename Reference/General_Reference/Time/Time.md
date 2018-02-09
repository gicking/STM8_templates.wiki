back to [Command Reference](Command-Reference)

List of commands to facilitate time controlled programs. Functions existing on [Arduino](https://www.arduino.cc/) platform behave identical. However, note some new functions, e.g. call user function in 1ms interrupt or stop watches.

The "standard" Arduino commands below are auto-loaded in Arduino-like projects, i.e. which include `main_general.h`. For the others please check the respective reference. All interrupt driven functions, e.g. [delay()](delay), require `#define USE_TIM4_UPD_ISR`  in `config.h` for enabling the 1ms interrupt.


## Commands

### No Interrupts / Timers
  - [sw_delay()](sw_delay)
  - [sw_delayMicroseconds()](sw_delayMicroseconds)
  - [sw_delayNOP()](sw_delayNOP)

### With Interrupts / Timer
  - [delay()](delay)
  - [delayMicroseconds()](delayMicroseconds)
  - [millis()](millis)
  - [micros()](micros)
  - [flagMilli()](flagMilli)
  - [clearFlagMilli()](clearFlagMilli)
  - [attachInterruptMillis()](attachInterruptMillis)
  - [detachInterruptMillis()](detachInterruptMillis)
  - [setTimeout()](setTimeout)
  - [checkTimeout()](checkTimeout)
  - [startStopwatch()](startStopwatch)
  - [getStopwatch()](getStopwatch)
  - [startClock()](startClock)
  - [stopClock()](stopClock)
----------
  - [TIM4_UPD_ISR()](TIM4_UPD_ISR)

