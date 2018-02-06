<!--- ---------------------  --->
<!--- inRange() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Math](Math)

# Description

Checks whther a value `x` is within a given number range `[low;high]`.

Notes:
  - Because of the way the `inRange()` function is implemented, using other functions inside the brackets may lead to incorrect results.
  For example, avoid `inRange(a++,b,c)`.

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

inRange(x,low,high)


## Parameters

- input:
  - x: number to check, any data type
  - low: lower limit to check
  - high: upper limit to check

- output: 
  - none
  
  
## Returns

- check result (bool)


## Example Code

The below code checks whether a random number is within [100;200].

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    
    void setup() { }

    void loop() {
      if (inRange(random(),100,200)) {
        // do one thing...
      }
      else {
        // do another thing...
      }
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

- [constrain()](constrain)
- [map()](map)
- [scale()](scale)

