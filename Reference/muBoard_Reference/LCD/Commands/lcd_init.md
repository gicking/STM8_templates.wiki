<!--- ---------------------  --->
<!--- lcd_init() description  --->
<!--- ---------------------  --->

# Description

Resets the I2C LCD display via (high active) reset pin and clears it for output. 

Notes:
  - only checked for 2x16 LCD Batron BTHQ21605V-COG-FSRE-I2C (Farnell 1220409).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `mub_lcd.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

lcd_init()


## Parameters

- input: 
  - none

- output: 
  - none
  
  
## Returns

- 1: LCD found / 0: no LCD attached


## Example Code

The below code prints "hello world" to both LCD lines.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main
    #include "mub_lcd.h"

    void setup()
    {
      // init LCD using address in "mub_lcd.h"
      i2c_init();
  
      // init and reset LCD display
      lcd_init();

      // print to LCD
      lcd_print(1, 1, "hello");
      lcd_print(2, 1, "world");
  
    }

    void loop()
    {
      // dummy
    }

<!--- end indent  --->


## Relevant Tutorial

- [muBoard_Examples/LCD-display_I2C](https://github.com/gicking/STM8_templates/tree/master/Projects/muBoard_Examples/LCD-display_I2C)


## See also

  - [lcd_clear()](lcd_clear)
  - [lcd_print()](lcd_print)
  - [I2C](I2C)


