<!--- ---------------------  --->
<!--- ADC_stop_conversion() description  --->
<!--- ---------------------  --->

# Description

back to [Command Reference](Command-Reference) / [Analog-IO](Analog-IO)

Stop ADC measurements for continuous conversion (see [ADC_init()](ADC_init)), which was started via [ADC_start_conversion()](ADC_start_conversion).
 
Notes:
  - Only pins marked as `AINx` in respective device datasheet have ADC capability.
  - For accurate ADC results configure the respective pin as `INPUT` via [pinMode()](pinMode)
  - `ADC_stop_conversion()` has no effect in single shot mode
  - continuous ADC conversion consumes comparatively high power --> use single-shot mode in energy sensitive applications


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `adc.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

ADC_stop_conversion()


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code measures pins `AIN0..7` in background every 1s.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "adc.h"

    uint16_t   valADC[8];

    ISR_HANDLER(ADC_ISR, __ADC_VECTOR__) {
      ADC_reset_conversion_flag();   // mandatory!
      valADC[ADC_get_channel()] = ADC_get_result();
      if (ADC_get_channel() == 7) {
        ADC_stop_conversion();
        ADC_disable_interrupt();
      }
    }
    
    void setup() {
      ADC_init(ADC_CONTINUOUS);
    }

    void loop() {
      
      ADC_set_channel(0);
      ADC_reset_conversion_flag();  // just to be sure
      ADC_enable_interrupt();
      ADC_start_conversion();
      
      // do something with ADC results valADC[i]
      
      delay(1000);

    } // loop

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
  - [ADC_check_conversion_flag()](ADC_check_conversion_flag)
  - [ADC_get_result()](ADC_get_result)
  - [ADC_reset_conversion_flag()](ADC_reset_conversion_flag)
  - [ADC_enable_interrupt()](ADC_enable_interrupt)
  - [ADC_disable_interrupt()](ADC_disable_interrupt)
  - [ADC_ISR()](ADC_ISR)

