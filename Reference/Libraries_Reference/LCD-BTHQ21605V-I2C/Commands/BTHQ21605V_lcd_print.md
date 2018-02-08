<!--- ---------------------  --->
<!--- BTHQ21605V_lcd_print() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [LCD-BTHQ21605V-I2C](LCD-BTHQ21605V-I2C)

# Description

Print string to 2x16 LCD display BTHQ21605V. 

Notes:
  - prior to printing, initialize LCD via [lcd_init()](lcd_init) command
  - only checked for 2x16 LCD Batron BTHQ21605V-COG-FSRE-I2C (Farnell 1220409).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `mub_lcd.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

BTHQ21605V_lcd_print(line,col,str)


## Parameters

- input: 
  - line:        line to print to (1 or 2)
  - col:         column to start at (1..16)
  - str:         string to print

- output: 
  - none
  
  
## Returns

- nothing. For checking if LCD is present, use [BTHQ21605V_lcd_init()](BTHQ21605V_lcd_init-I2C)


## Example Code

The below code periodically blinks "hello world" to the LCD.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main
    #include "lcd-BTHQ21605V.h"

    void setup()
    {
      // init I2C module 
      i2c_init();
  
      // init and reset LCD display
      BTHQ21605V_lcd_init(&PORT_E, 3);
  
    }

    void loop()
    {
      // print to LCD
      BTHQ21605V_lcd_print(1, 1, "hello");
      BTHQ21605V_lcd_print(2, 1, "world");
      
      // wait a bit
      delay(500);
      
      // clear LCD display
      BTHQ21605V_lcd_clear();
      
      // wait a bit
      delay(500);

    }

<!--- end indent  --->


## Relevant Tutorial

- [Libraries/LCD-BTHQ21605V](https://github.com/gicking/STM8_templates/tree/master/Projects/Libraries/LCD-BTHQ21605V)


## See also

  - [BTHQ21605V_lcd_init()](BTHQ21605V_lcd_init)
  - [BTHQ21605V_lcd_clear()](BTHQ21605V_lcd_clear)
  - [I2C](I2C)

