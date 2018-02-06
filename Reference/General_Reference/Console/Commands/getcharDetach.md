<!--- ---------------------  --->
<!--- getcharDetach() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Console](Console)

# Description

Reset input function for `getchar()` to dummy. Is e.g. used by `gets()` for reading strings via UART.
This function allows to disconnect an arbitrary interface, e.g. UART or SPI, from a for standard user inputs.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `getchar.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

getcharDetach()


## Parameters

- input: 
  - none
  
- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code reads one user input via UART and `gets()`. Afterwards release again.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main
    #include "uart1_blocking.h"  // minimal UART1 communication
    #include "getchar.h"         // for gets()

    void setup() {
      UART1_begin(115200);
      getcharAttach(UART1_readBlock);
    } // setup

    void loop() {
      char    str[20];
      gets(str);
      getcharDetach();
      ...
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [getcharAttach()](getcharAttach)

