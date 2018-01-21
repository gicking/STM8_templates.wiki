<!--- ---------------------  --->
<!--- SW_RESET description  --->
<!--- ---------------------  --->

# Description

Reset the STM8 via the watchdog module. Is useful e.g. for entering bootloader after a command via serial interface. 


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `stm8as.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

SW_RESET


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code performs cyclic resets every 5 seconds.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main

    void setup() {  
      delay(5000);
      SW_RESET;
    }
    
    void loop() { }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [NOP](NOP)
  - [TRIGGER_TRAP](TRIGGER_TRAP)
  - [WAIT_FOR_INTERRUPT](WAIT_FOR_INTERRUPT)
  - [ENTER_HALT](ENTER_HALT)

