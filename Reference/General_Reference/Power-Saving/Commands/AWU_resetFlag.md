<!--- ---------------------  --->
<!--- AWU_resetFlag() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Power-Saving](Power-Saving)

# Description

Reset auto-wakeup (AWU) flag after wake from STM8 "Active Halt" mode. Note that resetting this flag is mandatory (see example)! 

The AWU feature is very useful for battery-powered devices which need to
perform regular tasks at low power consumption. 


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `low-power.h`
- **not** loaded by `main_general.h`
- a custom AWU interrupt is required. Set `#define USE_AWU_ISR` in `config.h`, and implement
  interrupt function `AWU_ISR` (see example)


## Syntax

AWU_resetFlag()


## Parameters

- input: 
  - none
  
- output: 
  - none
  
  
## Returns

- Nothing


## Example Code

The below function toggles pin PD0 every second with minimal power consumption.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "low-power.h"
    
    ISR_HANDLER(AWU_ISR, __AWU_VECTOR__) {
      AWU_resetFlag();  // mandatory!
    }

    void setup() {
      pinMode(&PORT_D, 0, OUTPUT);
    }
    
    void loop() {
      lowPower_HaltAWU(1000);
      pinToggle(&PORT_D, 0);
    }

<!--- end indent  --->


## Relevant Tutorial

- [Other_Examples/Power_Saving_Modes](https://github.com/gicking/STM8_templates/tree/master/Projects/Other_Examples/Power_Saving_Modes)


## Notes and Warnings

- **function requires the AWU interrupt to be implemented** (see example).
- to decrease power consumption in active mode, disable unused peripherals and clock down the core (both not yet supported)
- AWU uses uncalibrated 128kHz LSI clock. More accurate timing can be reached by measuring the  LSI clock with
  the more accurate HSI or HSE clock during the wake phases (bot yet supported). 


## See also

  - [lowPower_HaltAWU()](lowPower_HaltAWU)


