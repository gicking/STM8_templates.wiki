<!--- ---------------------  --->
<!--- interrupts() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Interrupt](Interrupt)

# Description

Re-enables interrupts (after they’ve been disabled by  [noInterrupts()](noInterrupts). Interrupts allow certain important tasks
to happen in the background and are enabled by default. Some functions will not work while interrupts are disabled,
and incoming communication may be ignored if it is interrupt-driven. Interrupts can slightly disrupt the timing
of code, however, and may be disabled for particularly critical sections of code.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

interrupts()


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code disables all interrupts, performs some time-critical code, and re-enable interrupts afterwards.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main

    void setup() {}

    void loop()
    {
      noInterrupts();
      // critical, time-sensitive code here
      interrupts();
      // other code here
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [noInterrupts()](noInterrupts)
  - [startClock()](startClock)
  - [stopClock()](stopClock)
  - [attachInterruptMillis()](attachInterruptMillis)
  - [detachInterruptMillis()](detachInterruptMillis)
  - interrupt routines of modules, e.g. UART or timers


