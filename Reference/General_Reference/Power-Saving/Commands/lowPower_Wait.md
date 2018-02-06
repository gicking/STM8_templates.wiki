<!--- ---------------------  --->
<!--- lowPower_Wait() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Power-Saving](Power-Saving)

# Description

Enter the STM8 `WAIT` low-power mode. In this mode only the CPU is stopped, while all clocks and peripherals remain active. As a consequence:
  - any peripheral interrupt can wake the device, e.g. serial interfaces
  - current consumption is in the (low) mA range

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `low-power.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

lowPower_Wait()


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
      lowPower_Wait();
      pinToggle(&PORT_D, 0);
    }

<!--- end indent  --->


## Relevant Tutorial

- [Other_Examples/Power_Saving_Modes](https://github.com/gicking/STM8_templates/tree/master/Projects/Other_Examples/Power_Saving_Modes)


## Notes and Warnings

- to decrease power consumption in active mode, disable unused peripherals and clock down the core (both not yet supported)


## See also

  - [lowPower_HaltAWU()](lowPower_HaltAWU)
  - [lowPower_Halt()](lowPower_Halt)


