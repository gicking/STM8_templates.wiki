<!--- ---------------------  --->
<!--- min() description  --->
<!--- ---------------------  --->

# Description

Calculates the minimum of two numbers.

Notes:
  - Because of the way the `min()` function is implemented, using other functions inside the brackets may lead to incorrect results.
  For example, avoid `min(a++,b)`.

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

z = min(x, y)


## Parameters

- input:
  - x: the first number, any data type
  - y: the second number, any data type

- output: 
  - none
  
  
## Returns

- The smaller of the two parameter values.


## Example Code

The below code finds the maximum and minimum random number and prints it.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1_blocking.h"
    #include "putchar.h"
    
    long   minVal=INT32_MAX, maxVal=INT32_MIN;

    void setup() {

      // init UART and printf()
      UART1_begin(115200);
      putcharAttach(UART1_write);
      
    }

    void loop() {
  
      // get random number and check for new min/max
      long r = random();
      minVal = min(r, minVal);
      maxVal = max(r, maxVal);

      // every 1s send new found min/max
      if ((millis() % 1000) == 0)
        printf("%ld  %ld\n", minVal, maxVal);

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
  - [pow()](pow)
  - [sq()](sq)
  - [sqrt()](sqrt)

