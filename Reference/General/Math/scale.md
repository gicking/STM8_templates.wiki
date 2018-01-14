<!--- ---------------------  --->
<!--- scale() description  --->
<!--- ---------------------  --->

# Description

Scales a number from one range to another range. Is similar to [map()](map), but is restricted to zero 0 offsets. 
That is, a value of 0 would get scaled to 0, a value of fromHigh to toHigh, values in-between to values in-between, etc.

Does not constrain values to within the range, because out-of-range values are sometimes intended and useful. 
The [constrain()](constrain) function may be used either before or after this function, if limits to the ranges are desired.

The function also handles negative numbers well, so that this example `y = scale(x, 100, -100)` is also valid and works well.

The `scale()` function uses integer math so will not generate fractions, when the math might indicate that it should do so. 
Fractional remainders are truncated, and are not rounded or averaged.

Notes:
  - Because of the way the `scale()` function is implemented, using other functions inside the brackets may lead to incorrect results.
  For example, avoid `scale(x++, a,b)`.

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

y = scale(value,fromHigh,,toHigh)


## Parameters

- input:
  - value: the number to scale
  - fromHigh: the upper bound of the value’s current range
  - toHigh: the upper bound of the value’s target range

- output: 
  - none
  
  
## Returns

- scaled value.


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
      printf("ADC = %d INC = %d mV\n", (int) raw, (int) scale(raw, 1023,5000));

      delay(200);
      
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [abs()](abs)
  - [constrain()](constrain)
  - [map()](map)
  - [max()](max)
  - [min()](min)
  - [pow()](pow)
  - [sq()](sq)
  - [sqrt()](sqrt)

