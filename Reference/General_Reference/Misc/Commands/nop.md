<!--- ---------------------  --->
<!--- nop() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Misc](Misc)

# Description

Performs a `NOP` (=no-operation). This is the easiest and fastest way to delay the code execution
for one clock cycle.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

nop()


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code toggles a pin with minimal eadditional delay via `nop()`. For hard real-time
control globally disable interrupts via [noInterrupts()](noInterrupts).

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main

    void setup() {
      pinMode(&PORT_D, 0, OUTPUT);
      noInterrupts();
    } // setup

    void loop() {
      while (1) {
        pinToggle(&PORT_D, 0);
        nop();
      }
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [noInterrupts()](noInterrupts)

