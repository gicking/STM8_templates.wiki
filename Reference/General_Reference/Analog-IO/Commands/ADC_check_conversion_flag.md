<!--- ---------------------  --->
<!--- ADC_check_conversion_flag() description  --->
<!--- ---------------------  --->

# Description

back to [Command Reference](Command-Reference) / [Analog-IO](Analog-IO)

Check for ADC end-of-conversion (EOC). Is required for continuous conversion mode (see [ADC_init()](ADC_init)).
 
Notes:
  - Only pins marked as `AINx` in respective device datasheet have ADC capability.
  - For accurate ADC results configure the respective pin as `INPUT` via [pinMode()](pinMode)
  - in continuous mode, EOC flag must be cleared manually via [ADC_reset_conversion_flag()](ADC_reset_conversion_flag)  
  - `ADC_check_conversion_flag()` has no effect in single shot mode
  - continuous ADC conversion consumes comparatively high power --> use single-shot mode in energy sensitive applications


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `adc.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

ADC_check_conversion_flag()


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- `True` if conversion finished, else `False`



## Example Code

The below code initializes the ADC for continuous measurements of pin `AIN5`.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "adc.h"

    void setup()
    {
      ADC_init(ADC_CONTINUOUS);
      ADC_set_channel(5);
      ADC_start_conversion();
    }

    void loop()
    {
      uint16_t result;
      if (ADC_check_conversion_flag()) {
        result = ADC_get_result(5);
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
  - [ADC_get_channel()](ADC_get_channel)
  - [ADC_start_conversion()](ADC_start_conversion)
  - [ADC_stop_conversion()](ADC_stop_conversion)
  - [ADC_get_result()](ADC_get_result)
  - [ADC_reset_conversion_flag()](ADC_reset_conversion_flag)
  - [ADC_enable_interrupt()](ADC_enable_interrupt)
  - [ADC_disable_interrupt()](ADC_disable_interrupt)
  - [ADC_ISR()](ADC_ISR)

