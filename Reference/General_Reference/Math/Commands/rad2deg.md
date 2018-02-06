<!--- ---------------------  --->
<!--- rad2deg() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Math](Math)

# Description

Convert angles in radians to degrees (=x*180/pi).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

deg = rad2deg(rad)


## Parameters

- input:
  - rad: The angle in radians (float)
  
- output: 
  - none
  
  
## Returns

- The angle in degrees (float).


## Example Code

The below code prints a table of angles in radians and degrees. Note that the example requires option `#define USE_FTOA` in file `config.h` for floating point output.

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
      for (x=0.0; x<=(2.0*PI); x+=0.1) {
        y = rad2deg(x);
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

- [deg2rad()](deg2rad)
- [sin()](sin)
- [cos()](cos)
- [tan()](tan)
- [asin()](asin)
- [acos()](acos)
- [atan()](atan)
- [atan2()](atan2)

