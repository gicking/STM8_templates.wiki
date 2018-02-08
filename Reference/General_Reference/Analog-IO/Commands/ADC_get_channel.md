<!--- ---------------------  --->
<!--- ADC_get_channel() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Analog-IO](Analog-IO)

# Description

Read the currently set ADC channel previously set by [ADC_set_channel()](ADC_set_channel). 
 
Notes:
  - Only pins marked as `AINx` in respective device datasheet have ADC capability.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `adc.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

ADC_get_channel()


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- number of currently set ADC channel (`x` of `AINx` pin, see STM8 datasheet)



## Example Code

The below code performs alternating measurenets on `AIN5` and `AIN6` pins.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "adc.h"

    void setup()
    {
      ADC_init(ADC_SINGLE_SHOT);
    }

    void loop()
    {
      uint16_t result;
      if (ADC_check_conversion_flag()) {
        if (ADC_get_channel() == 5)
          result = ADC_measure(6);
        else
          result = ADC_measure(5);      
        ADC_reset_conversion_flag();
      }
      // ...do something with it
      delay(100);
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## Notes and Warnings

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 


## See also

  - [ADC_init()](ADC_init)
  - [ADC_measure()](ADC_measure)
  - [ADC_set_channel()](ADC_set_channel)
  - [ADC_start_conversion()](ADC_start_conversion)
  - [ADC_stop_conversion()](ADC_stop_conversion)
  - [ADC_check_conversion_flag()](ADC_check_conversion_flag)
  - [ADC_get_result()](ADC_get_result)
  - [ADC_reset_conversion_flag()](ADC_reset_conversion_flag)
  - [ADC_enable_interrupt()](ADC_enable_interrupt)
  - [ADC_disable_interrupt()](ADC_disable_interrupt)
  - [ADC_ISR()](ADC_ISR)

