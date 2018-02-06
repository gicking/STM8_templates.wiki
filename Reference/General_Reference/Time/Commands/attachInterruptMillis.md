<!--- ---------------------  --->
<!--- attachInterruptMillis() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Time](Time)

# Description

Dynamically attach a user function to the 1ms interrupt (TIM4 update ISR). Can be used for "shoot and forget" tasks in combination with
(blocking) [delay()](delay) in the main program. User function can be detached from 1ms interrupt via [detachInterruptMillis()](detachInterruptMillis).

Notes:
  - `attachInterruptMillis()` is called within the 1ms interrupt, and therefore requires the TIM4 interrupt to be active. 
     For implementation see `timer4.c`


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `timer4.h`
- auto-loaded in `main_general.h`
- in `config.h` set 
  - `#define USE_TIM4_UPD_ISR` to enable 1ms interrupt and 
  - `#define USE_MILLI_ISR' to support user functions in 1ms interrupt


## Syntax

attachInterruptMillis(fct)


## Parameters

- input: 
  - fct: Name of user function to execute every 1ms (void*(void))

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code toggles pin PD0 in background every 1ms for 5 seconds. Background operation can be used together 
with long [delay()](delay) in `loop()`.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "timeout.h"
    
    void toggle(void) {
	    static uint16_t count = 0;
	    pinOutputReg(&PORT_D, pin0) ^= 1;
	    if (++count == 5000)
		    detachInterruptMillis();
	  }
	
	  void setup() {
      pinMode(&PORT_D, 0, OUTPUT);
	    attachInterruptMillis(toggle);
    }

    void loop() {
      delay(1000);
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Attach_1ms_Interrupt](https://github.com/gicking/STM8_templates/blob/master/Projects/General_Examples/Attach_1ms_Interrupt)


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
  - [startClock()](startClock)
  - [stopClock()](stopClock)
  - [detachInterruptMillis()](detachInterruptMillis)

