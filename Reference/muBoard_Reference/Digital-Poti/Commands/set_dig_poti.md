<!--- ---------------------  --->
<!--- set_dig_poti() description  --->
<!--- ---------------------  --->

# Description

Set resistance of digital potentiometer on muBoard via I2C bus.

Notes:
  - initialize I2C bus first using [i2c_init()](i2c_init).
  - only checked for Analog Devices AD5280BRUZ20 (Farnell 1438441).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `mub_digPoti.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

set_dig_poti(res)


## Parameters

- input: 
  - res:         resistance washer to terminal A in `20kR/255*res` (byte)

- output: 
  - none
  
  
## Returns

- 0: success, 1: I2C error 


## Example Code

The below code ramps the resistance periodically

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main
    #include "mub_digPoti.h"

    void setup() {
      i2c_init();
    }

    void loop() {
      static uint8_t res = 0;
      set_dig_poti(res);
      sw_delay(500);
      res += 8;
    }

<!--- end indent  --->


## Relevant Tutorial

- [muBoard_Examples/I2C_dig_Poti](https://github.com/gicking/STM8_templates/tree/master/Projects/muBoard_Examples/I2C_dig_Poti)


## See also

  - [I2C](I2C)

