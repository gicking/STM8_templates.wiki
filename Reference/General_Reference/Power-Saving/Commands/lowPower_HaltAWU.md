<!--- ---------------------  --->
<!--- lowPower_HaltAWU() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Power-Saving](Power-Saving)

# Description

Enter the STM8 `HALT` low-power mode with auto-wake (AWU) enabled. 

The AWU feature is very useful for battery-powered devices which need to perform regular tasks at low power consumption. 
In this mode the CPU clock and all peripherals (except AWU) are stopped, main regulator is disabled and flash is put to sleep mode. 
In contrast to [lowPower_Halt()](lowPower_Halt) the AWU is active and configured as wake source. Consequence:
  - AWU or external pin interrupts can wake the device
  - current consumption is in the (medium) uA range

Note that resetting this flag via [AWU_resetFlag()](AWU_resetFlag) and interrupt function [AWU_ISR()](AWU_ISR) are mandatory (see example)! 

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `low-power.h`
- **not** loaded by `main_general.h`
- set `#define USE_AWU_ISR` in `config.h`, and implement interrupt function [AWU_ISR()](AWU_ISR)` to (at least) reset the AWU flag (see example)


## Syntax

lowPower_HaltAWU(ms)


## Parameters

- input: 
  - ms: duration of sleep phase in milliseconds. Maximum duration is 30s
  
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
  the more accurate HSI or HSE clock during the wake phases (not yet supported). 


## See also

  - [lowPower_Wait()](lowPower_Wait)
  - [lowPower_Halt()](lowPower_Halt)
  - [AWU_resetFlag()](AWU_resetFlag)
  - [AWU_ISR()](AWU_ISR)

