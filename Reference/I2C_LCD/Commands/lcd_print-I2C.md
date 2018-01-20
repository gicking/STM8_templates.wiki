<!--- ---------------------  --->
<!--- lcd_print() description  --->
<!--- ---------------------  --->

# Description

Print string to LCD display. 

Notes:
  - prior to printing, initialize LCD via [lcd_init()](lcd_init-I2C) command
  - only checked for 2x16 LCD Batron BTHQ21605V-COG-FSRE-I2C (Farnell 1220409).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `i2c_lcd.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

lcd_print(void)


## Parameters

- input: 
  - line:        line to print to (1 or 2)
  - col:         column to start at (1..16)
  - str:         string to print

- output: 
  - none
  
  
## Returns

- nothing. For checking if LCD is present, use [lcd_init()](lcd_init-I2C)


## Example Code

The below code prints "hello world" to both LCD lines.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main

    void setup()
    {
      // init LCD. Use default I2C address
      i2c_init(0x00);
  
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

- [`muBoard_Examples/I2C_LCD-Display`](https://github.com/gicking/STM8_templates/tree/master/Projects/muBoard_Examples/I2C_LCD-Display)


## See also

  - [lcd_init()](lcd_init-I2C)
  - [lcd_clear()](lcd_clear-I2C)
  - [I2C](I2C)

