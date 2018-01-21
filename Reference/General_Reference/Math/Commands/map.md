<!--- ---------------------  --->
<!--- map() description  --->
<!--- ---------------------  --->

# Description

Re-maps a number from one range to another. That is, a value of `fromLow` would get mapped to `toLow`, 
a value of `fromHigh` to `toHigh`, values in-between to values in-between, etc.

Does not constrain values to within the range, because out-of-range values are sometimes intended and useful. 
The [constrain()](constrain) function may be used either before or after this function, if limits to the ranges are desired.

Note that the "lower bounds" of either range may be larger or smaller than the "upper bounds" so the `map()` 
function may be used to reverse a range of numbers, for example `y = map(x, 1, 50, 50, 1)`.

The function also handles negative numbers well, so that this example `y = map(x, 1, 50, 50, -100)` is also valid and works well.

The `map()` function uses integer math so will not generate fractions, when the math might indicate that it should do so. 
Fractional remainders are truncated, and are not rounded or averaged.

Notes:
  - Because of the way the `map()` function is implemented, using other functions inside the brackets may lead to incorrect results.
  For example, avoid `map(x++, a,b,c,d)`.

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

y = map(value, fromLow,fromHigh, toLow,toHigh)


## Parameters

- input:
  - value: the number to map
  - fromLow: the lower bound of the value’s current range
  - fromHigh: the upper bound of the value’s current range
  - toLow: the lower bound of the value’s target range
  - toHigh: the upper bound of the value’s target range

- output: 
  - none
  
  
## Returns

- re-mapped value.


## Example Code

The below prints scales the raw 10-bit ADC values to 0..5000mV range.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1_blocking.h"
    #include "putchar.h"
    #include "adc2.h"
    
    void setup() {

      // init ADC2
      ADC2_init(ADC_SINGLE_SHOT);      
      
      // init UART and printf()
      UART1_begin(115200);
      putcharAttach(UART1_write);
      
    }

    void loop() {
  
      // measure AIN5(=PB5)
      uint16_t raw = ADC2_measure_single(5);
    
      // send raw and scaled result
      printf("ADC = %d INC = %d mV\n", (int) raw, (int) map(raw, 0,1023, 0,5000));

      delay(200);
      
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [abs()](abs)
  - [constrain()](constrain)
  - [scale()](scale)
  - [max()](max)
  - [min()](min)
  - [pow()](pow)
  - [sq()](sq)
  - [sqrt()](sqrt)

