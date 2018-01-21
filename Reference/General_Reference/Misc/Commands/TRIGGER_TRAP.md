<!--- ---------------------  --->
<!--- TRIGGER_TRAP description  --->
<!--- ---------------------  --->

# Description

Trigger the `trap` (software triggered) interrupt. Can be used for recovering from code runaways, e.g. due to EMC.
For details on this see application note [AN1015](http://www.st.com/content/st_com/en/search.html#q=AN1015-t=resources-page=1).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `stm8as.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_TRAP` and implement trap ISR finction `TRAP_ISR` (see example).



## Syntax

TRIGGER_TRAP


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code calls the trap ISR every 1 seconds.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main

    ISR_HANDLER_TRAP(TRAP_ISR) {
      pinSet(PORT_D, pin0) ^= 1;
    }

    void setup() {
      pinMode(PORT_D, pin0, OUTPUT);
    }
    
    void loop() { 
      delay(1000);
      TRIGGER_TRAP;
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [NOP](NOP)
  - [SW_RESET](SW_RESET)
  - [WAIT_FOR_INTERRUPT](WAIT_FOR_INTERRUPT)
  - [ENTER_HALT](ENTER_HALT)

