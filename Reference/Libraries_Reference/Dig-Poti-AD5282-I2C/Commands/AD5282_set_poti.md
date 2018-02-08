<!--- ---------------------  --->
<!--- AD5282_set_poti() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Dig-Poti-AD5282-I2C](Dig-Poti-AD5282-I2C)

# Description

Set resistance of 2-channel digital potentiometer AD5282 (200kR Farnell 1438442) via I2C bus.

Notes:
  - initialize I2C bus first using [i2c_init()](i2c_init).
    

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `digPoti-AD5282.h`
- **not** loaded by `main_general.h`
- no `#define` required in config.h
- custom I2C address can be set via `#define ADDR_I2C_AD5282 _VAL_` in config.h


## Syntax

AD5282_set_poti(ch,res)


## Parameters

- input: 
  - ch:    channel to set 0/1 (byte)
  - res:   resistance washer to terminal A in `Rmax/255*res` (byte)

- output: 
  - none
  
  
## Returns

- 0: success, 1: I2C error 


## Example Code

The below code ramps resistance of the two channels periodically

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "digPoti-AD5282.h"

    void setup() {
      i2c_init();
    }

    void loop() {
      static uint8_t res = 0;
      AD5282_set_poti(0, res);
      AD5282_set_poti(1, 255-res);
      sw_delay(500);
      res += 8;
    }

<!--- end indent  --->


## Relevant Tutorial

- [Libraries/DigPoti-AD5282](https://github.com/gicking/STM8_templates/tree/master/Projects/Libraries/DigPoti-AD5282)


## See also

  - [AD5280_set_poti](AD5280_set_poti)
  - [I2C](I2C)

