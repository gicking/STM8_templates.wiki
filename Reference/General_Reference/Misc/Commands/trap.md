<!--- ---------------------  --->
<!--- trap() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Misc](Misc)

# Description

Trigger the software trap interrupt. While I don't really see the use case for calling the `TRAP_ISR` 
from a regular program flow, it does allow to react on code runaways, e.g. under 
[EMC](https://en.wikipedia.org/wiki/Electromagnetic_compatibility). Basically fill all unused memory 
with `0x83`(=TRAP), and if the program counter accidentally jumps there, the `TRAP_ISR` is triggered.
This is described nicely the application note [AN1015](http://www.st.com/resource/en/application_note/cd00004037.pdf).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_TRAP`


## Syntax

trap()


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code toggles an LED in the `TRAP_ISR` when pin `PE5` is low.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main

    ISR_HANDLER_TRAP(TRAP_ISR) {
      pinToggle(&PORT_H, 2);   // toggle LED
      sw_delay(100);           // allow for blinking, else too fast
    }
    
    void setup() {
      pinMode(&PORT_E, 5, INPUT_PULLUP);  // trigger input
      pinMode(&PORT_H, 2, OUTPUT);        // LED
    }
    
    void loop() {
      uint8_t s = pinRead(&PORT_E, 5);
      if (s == 0)
        trap();
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [Other_Examples/Trap_Interrupt](https://github.com/gicking/STM8_templates/tree/master/Projects/Other_Examples/Trap_Interrupt)


## See also

  - none

