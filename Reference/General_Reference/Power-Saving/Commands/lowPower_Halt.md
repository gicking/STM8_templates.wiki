<!--- ---------------------  --->
<!--- lowPower_Halt() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Power-Saving](Power-Saving)

# Description

Enter the STM8 `HALT` low-power mode. In this mode all clocks and peripherals are stopped, main regulator is disabled and flash is put to sleep mode. As a consequence:
  - only external pin interrupts can wake the device
  - current consumption is in the (low) uA range

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `low-power.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

lowPower_Halt()


## Parameters

- input: 
  - none
  
- output: 
  - none
  
  
## Returns

- Nothing


## Example Code

The below function counts number of falling edges on pin PE5 in low-power mode.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "low-power.h"
    
    uint16_t count=0;

    ISR_HANDLER(PORTE_ISR, __PORTE_VECTOR__) {
      count++;
    }

    void setup() {
      noInterrupts();
      pinMode(&PORT_E, 5, INPUT_PULLUP_INTERRUPT);
      configExintEdge(&PORT_E, FALLING);
      interrupts();
      pinMode(&PORT_D, 0, OUTPUT);
    }
    
    void loop() {
      lowPower_Halt();
      pinToggle(&PORT_D, 0);
    }

<!--- end indent  --->


## Relevant Tutorial

- [Other_Examples/Power_Saving_Modes](https://github.com/gicking/STM8_templates/tree/master/Projects/Other_Examples/Power_Saving_Modes)


## Notes and Warnings

- to decrease power consumption in active mode, disable unused peripherals and clock down the core (both not yet supported)


## See also

  - [lowPower_Wait()](lowPower_Wait)
  - [lowPower_HaltAWU()](lowPower_HaltAWU)


