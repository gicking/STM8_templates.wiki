<!--- ---------------------  --->
<!--- reset() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Misc](Misc)

# Description

Reset the STM8 using the watchdog module `WWDG`. See reference manual for details. May be useful to
activate option bytes which are only read during the controller startup (for example see [beep()](beep))


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

reset()


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code triggers a reset when pin `PE5` is low.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main

    void setup() {
      pinMode(&PORT_E, 5, INPUT_PULLUP);
      sw_delay(100);
    }

    void loop() {
      if (pinRead(&PORT_E,5) == 0)
        reset();
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - none

