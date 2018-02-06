<!--- ---------------------  --->
<!--- Predefined Constants   --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Constants](Constants)

# Description

The below, predefined macros can be used in your code as a floating point number.

For additional, predefined macros, please refer to the respective C compiler reference. 


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Predefined Macros


| Name             | Value       | Comment              |
| ---------------- | ----------- | -------------------- |
| PI               | 3.141592653 | Archimedes' constant | 
| TWO_PI           | 6.283185307 | 2*PI                 |
| HALF_PI          | 1.570796327 | PI/2                 |
| QUART_PI         | 0.785398163 | PI/4                 |
| EUL              | 2.718281828 | Euler number         |
| SQRT2            | 1.414213562 | sqrt(2)              |
| SQRT3            | 1.732050807 | sqrt(3)              |
| LOW / HIGH       | 0 / 1       | e.g. set pin state   |
| false / true     | 0 / 1       | readable conditional |


**Example Code:** `a = PI*r*r;     // area of circle with radius r`


## See also

  - [floating point format](float-format)
  - [integer format](integer-format)

