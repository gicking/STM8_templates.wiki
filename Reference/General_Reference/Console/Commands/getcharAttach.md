<!--- ---------------------  --->
<!--- getcharAttach() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Console](Console)

# Description

Connect `getchar()` used by `stdio.h` to a physical interface. Is e.g. used by `gets()` for reading
strings via UART. This function allows user input via an arbitrary interface, e.g. UART or SPI, using 
`stdio.h` input routines.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `getchar.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

getcharAttach(fct)


## Parameters

- input: 
  - fct: Name of user function to call from `getchar()` (uint8_t*(void))

- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code reads user input via UART and `getchar()` / `gets()`.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main
    #include "uart1.h"           // UART1 communication
    #include "getchar.h"         // for gets()

    void setup() {
      UART1_begin(115200);
      getcharAttach(UART1_read);
    } // setup

    void loop() {
      char    str[20];
      gets(str);
      ...
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Gets_Printf_UART](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Gets_Printf_UART)


## See also

  - [getcharDetach()](getcharDetach)

