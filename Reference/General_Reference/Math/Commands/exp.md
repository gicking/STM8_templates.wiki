<!--- ---------------------  --->
<!--- exp() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Math](Math)

# Description

Calculate the `e` (`EUL`, see [constants](predefined-constants)) raised to the given power arg.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

y = exp(x)


## Parameters

- input:
  - x: exponent (float) 


- output: 
  - none
  
  
## Returns

- base-e exponential of x (float)


## Example Code

The below code prints a table for y=e^x. Note that the example requires option `#define USE_FTOA` in file `config.h` for floating point output.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1_blocking.h"
    #include "putchar.h"
    
    void setup() {

      float x,y;
      char  s1[20], s2[20];
      
      // init UART and printf()
      UART1_begin(115200);
      putcharAttach(UART1_write);
      
      // allow the terminal to launch
      sw_delay(1000);
      
      // print math table
      for (x=0.0; x<=10.0; x+=0.1) {
        y = exp(x);
        printf("%s  %s\n", floatToString(s1,x,2), floatToString(s2,y,2));
      }
      
    }

    void loop() {
      // dummy
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

- [pow()](pow)
- [sq()](sq)
- [sqrt()](sqrt)
- [log()](log)

