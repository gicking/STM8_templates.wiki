back to [Command Reference](Command-Reference)

List of commands for measuring voltages via the Analog-Digital-Converter (ADC). Pins
marked as `AINx` in respective STM8 datasheet have ADC capability.

Due to additional functionalities, e.g. ADC processing in interrupts, the below functions differ 
from [Arduino](https://www.arduino.cc/). See respective command reference for details.

For accurate ADC results configure the respective pin as `INPUT` via command [pinMode()](pinMode). 

The ADC measurement result is `res = ((2^N)-1)*Vmeas/Vref` with `N` the ADC 
resolution (10- or 12 bits), `Vref` the reference voltage (typically 3.3V 
or 5V), and `Vmeas` the voltage to measure


## Commands
- Standard
  - [ADC_init()](ADC_init)
  - [ADC_measure()](ADC_measure)
  - [ADC_set_channel()](ADC_set_channel)
  - [ADC_get_channel()](ADC_get_channel)
  - [ADC_start_conversion()](ADC_start_conversion)
  - [ADC_stop_conversion()](ADC_stop_conversion)
  - [ADC_check_conversion_flag()](ADC_check_conversion_flag)
  - [ADC_get_result()](ADC_get_result)
  - [ADC_reset_conversion_flag()](ADC_reset_conversion_flag)

- Interrupts (`#define USE_ADC_ISR` in config.h)
  - [ADC_enable_interrupt()](ADC_enable_interrupt)
  - [ADC_disable_interrupt()](ADC_disable_interrupt)
  - [ADC_ISR()](ADC_ISR)

