<!--- ---------------------  --->
<!--- AWU_ISR() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Interrupt](Interrupt)

# Description

Implementation of auto-wake-up (AWU) interrupt service routine after waking from power-saving mode
"active HALT" (see [lowPower_HaltAWU()](lowPower_HaltAWU)). 
If AWU interrupt is enabled, interrupt service routine `AWU_ISR()` is automatically called after wake via AWU.

Notes:
  - global interrupts must also be enabled, see [interrupts()](interrupts)
  - after wake via AWU, the AWU flag must be cleared in ISR via [AWU_resetFlag()()](AWU_resetFlag)  


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `stm8_interrupt_vector.h`
- auto-loaded in `main_general.h`
- set `#define USE_AWU_ISR` in `config.h`, and implement interrupt function `AWU_ISR()` to (at least) reset the AWU flag (see example)


## Syntax

ISR_HANDLER(AWU_ISR, __AWU_VECTOR__)


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code measures pins `AIN0..7` in background every 1s.

<!--- start indent with 4 spaces for formating as code  --->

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

- [General_Examples/Power_Saving_Modes](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Power_Saving_Modes)


## See also

  - [lowPower_HaltAWU()](lowPower_HaltAWU)
  - [AWU_resetFlag()](AWU_resetFlag)

