<!--- ---------------------  --->
<!--- putcharAttach() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Console](Console)

# Description

Set output function used by `putchar()`from `stdio.h`. Is e.g. used by `printf()` for writing output via UART.
This function allows to connect an arbitrary interface, e.g. UART or SPI, to a standard user outputs.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `putchar.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

putcharAttach(fct)


## Parameters

- input: 
  - fct: Name of user function to call from `putchar()` (void*(uint8_t))

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code preiodically prints the time via UART and `putchar()` / `printf()` for 10s.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main
    #include "uart1_blocking.h"  // minimal UART1 communication
    #include "putchar.h"         // for printf()

    void setup() {
      UART1_begin(115200);
      putcharAttach(UART1_write);
    } // setup

    void loop() {
      printf("time is %d ms\n", (int) (millis()));
      if (millis>10000L)
        putcharDetach();
      delay(1000);
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Printf_UART](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Printf_UART)


## See also

  - [putcharDetach()](putcharDetach)

