<!--- ---------------------  --->
<!--- pow() description  --->
<!--- ---------------------  --->

# Description

Calculates the value of a number raised to a power. `pow()` can be used to raise a number to a fractional power. 
This is useful for generating exponential mapping of values or curves.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

y = pow(base, exponent)


## Parameters

- input:
  - base: the number (float)
  - exponent: the power to which the base is raised (float)


- output: 
  - none
  
  
## Returns

- The result of the exponentiation. (float)


## Example Code

The below code prints a table for y=x^2.5. Note that the example requires option `#define USE_FTOA` in file `config.h` for floating point output.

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
      for (x=-10.0; x<=10.0; x+=0.1) {
        y = pow(x, 2.5);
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

  - [abs()](abs)
  - [constrain()](constrain)
  - [map()](map)
  - [scale()](scale)
  - [max()](max)
  - [min()](min)
  - [sq()](sq)
  - [sqrt()](sqrt)

