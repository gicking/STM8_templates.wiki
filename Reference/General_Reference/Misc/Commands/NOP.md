<!--- ---------------------  --->
<!--- NOP description  --->
<!--- ---------------------  --->

# Description

Performs a NOP (=no-operation). This is the easiest and fastest way to delay the code execution for one
clock cycle.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `stm8as.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

NOP


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code toggles a pin with minimal eadditional delay via `NOP`.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main

    void setup() {
      pinMode(PORT_D, pin0, OUTPUT);
      while (1) {
        pinSet(PORT_D, pin0) ^= 1;
        NOP;
      }
    } // setup

    void loop() { }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [SW_RESET](SW_RESET)
  - [TRIGGER_TRAP](TRIGGER_TRAP)
  - [WAIT_FOR_INTERRUPT](WAIT_FOR_INTERRUPT)
  - [ENTER_HALT](ENTER_HALT)

