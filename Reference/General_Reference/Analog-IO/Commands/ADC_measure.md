<!--- ---------------------  --->
<!--- ADC_measure() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Analog-IO](Analog-IO)

# Description

Perform a single ADC measurement on the selected channel. Prior to a measurement
the ADC must be initialized via [ADC_init()](ADC_init). 

The ADC measurement result is `res = ((2^N)-1)*Vmeas/Vref` with `N` the ADC 
resolution (10- or 12 bits), `Vref` the reference voltage (typically 3.3V 
or 5V), and `Vmeas` the voltage to measure
 
Notes:
  - Only pins marked as `AINx` in respective device datasheet have ADC capability.
  - For accurate ADC results configure the respective pin as `INPUT` via [pinMode()](pinMode)
  - ADC measurements are not ideal for various reasons. Consider this in your projects
  - `ADC_measure()` should not be used in continuous mode (see [ADC_init()](ADC_init)), or with ADC interrupts (see [ADC_ISR()](ADC_ISR))


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `adc.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

ADC_measure(channel)


## Parameters

- input: 
  - channel: number `x` of `AINx` pin (see STM8 datasheet)
   
- output: 
  - none
  
  
## Returns

- measurement result (unsigned word)



## Example Code

The below code initializes the ADC and performs simple measurements on pin `AIN5`.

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

  - [ADC_init()](ADC_init)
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

