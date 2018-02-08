<!--- ---------------------  --->
<!--- ADC_init() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Analog-IO](Analog-IO)

# Description

Initializes the ADC for single-shot or continous conversion mode. Conversion is not 
automatically started by `ADC_init()`. This is either done by [ADC_measure()](ADC_measure)
(single-shot mode), or by [ADC_start_conversion()](ADC_start_conversion) (continuous mode).

Notes:
  - Only pins marked as `AINx` in respective device datasheet have ADC capability.
  - For accurate ADC results configure the respective pin as `INPUT` via [pinMode()](pinMode)
  - continuous ADC conversion consumes comparatively high power --> use single-shot mode in energy sensitive applications


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `adc.h`
- **not** loaded by `main_general.h`
- for background processing in ADC interrupt, set `#define USE_ADC_ISR` in config.h, and
  implement the ISR [ADC_ISR()](ADC_ISR) (see example "ADC_Continuous_with_ISR")


## Syntax

ADC_init(mode)


## Parameters

- input: 
  - mode: ADC conversion mode
    - `ADC_SINGLE_SHOT` : perform single measurement
    - `ADC_CONTINUOUS`  : perform continuous measurements

- output: 
  - none
  
  
## Returns

- nothing



## Example Code

The below code initializes the ADC and performs measurements on pin `AIN5`.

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
      result = ADC_measure(5);
      // ...do something with it
      delay(100);
    }

<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/ADC_Measure](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/ADC_Measure)


## Notes and Warnings

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 


## See also

  - [ADC_measure()](ADC_measure)
  - [ADC_set_channel()](ADC_set_channel)
  - [ADC_get_channel()](ADC_get_channel)
  - [ADC_start_conversion()](ADC_start_conversion)
  - [ADC_stop_conversion()](ADC_stop_conversion)
  - [ADC_check_conversion_flag()](ADC_check_conversion_flag)
  - [ADC_get_result()](ADC_get_result)
  - [ADC_reset_conversion_flag()](ADC_reset_conversion_flag)
  - [ADC_enable_interrupt()](ADC_enable_interrupt)
  - [ADC_disable_interrupt()](ADC_disable_interrupt)
  - [ADC_ISR()](ADC_ISR)

