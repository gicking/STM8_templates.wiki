<!--- ---------------------  --->
<!--- AWU_haltMode() description  --->
<!--- ---------------------  --->

# Description

Enter STM8 `HALT` mode and with auto-wake after a specified duration. This feature is very useful for battery-powered
devices which need to minimize power consumption. 


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `awu.h`
- **not** loaded by `main_general.h`
- a custom AWU interrupt is required. Set `#define USE_AWU_ISR` in `config.h`, and implement
  interrupt function `AWU_ISR` (see example)


## Syntax

AWU_haltMode(ms)


## Parameters

- input: 
  - ms: duration of `HALT` mode in milliseconds from 0..30,000 (unsigned word)
  
- output: 
  - none
  
  
## Returns

- Nothing


## Example Code

The below function toggles pin PD0 every second with minimal power consumption.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "awu.h"
    
    ISR_HANDLER(AWU_ISR, __AWU_VECTOR__) {
      AWU_resetFlag();  // mandatory!
    }

    void setup() {
      pinMode(PORT_D, pin0, OUTPUT);
    }
    
    void loop() {
      pinSet(PORT_D, pin0) ^= 1;
      AWU_haltMode(1000);
    }

<!--- end indent  --->


## Relevant Tutorial

- [`General_Examples/Auto-Wakeup`](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Auto-Wakeup)


## Notes and Warnings

- **function requires the AWU interrupt to be implemented** (see example).
- to decrease power consumption further, disable unused peripherals and clock down the core (both not yet supported)
- AWU uses uncalibrated 128kHz LSI clock. More accurate timing can be reached by measuring the  LSI clock with
  the more accurate HSI or HSE clock during the wake phases (bot yet supported). 


## See also

  - [AWU_resetFlag()](AWU_resetFlag)
  - [WAIT_FOR_INTERRUPT](WAIT_FOR_INTERRUPT)
  - [ENTER_HALT](ENTER_HALT)
  
