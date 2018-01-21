<!--- ---------------------  --->
<!--- abs() description  --->
<!--- ---------------------  --->

# Description

Calculates the absolute value of a number.

Notes:
  - Because of the way the `abs()` function is implemented, using other functions inside the brackets may lead to incorrect results.
  For example, avoid `abs(x++)`.

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

y = abs(x)


## Parameters

- input:
  - x: the number

- output: 
  - none
  
  
## Returns

- x if x is greater than or equal to 0.
- -x if x is less than 0.


## Example Code

The below code prints the absolute value of numbers from -5..5.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"    // board-independent main
    #include "uart1_blocking.h"  // minimal UART1 communication
    #include "putchar.h"         // for printf()
        
    void setup()
    {
      int i;

      // init UART1 to 115.2kBaud, 8N1, full duplex
      UART1_begin(115200);

      // use UART1 for printf() output
      putcharAttach(UART1_write);

      // allow terminal to launch
      delay(1000);

      // print values
      for (i=-5; i<=5; i++)
        printf("%d  %d\n", i, abs(i));

    }

    void loop()
    {
      // dummy
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [constrain()](constrain)
  - [map()](map)
  - [scale()](scale)
  - [max()](max)
  - [min()](min)
  - [pow()](pow)
  - [sq()](sq)
  - [sqrt()](sqrt)

