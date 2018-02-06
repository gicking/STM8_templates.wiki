<!--- ---------------------  --->
<!--- pulseIn() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Advanced-IO](Advanced-IO)

# Description

Measures the duration of a pulse (either `HIGH` or `LOW`) on a pin. For example, if `state` is `HIGH`, 
`pulseIn()` waits for the pin to go `HIGH`, starts timing, then waits for the pin to go `LOW` and
stops timing. Returns the length of the pulse in microseconds. Gives up and returns `0` if no pulse 
starts within a specified timeout.

Notes:
  - `pulseIn()` is based on the 1ms clock, and requires the TIM4 interrupt to be active. For implementation see `timer4.c`
  - for performance reasons, timeout is in milliseconds, not in microseconds as in [Arduino](https://www.arduino.cc/reference/en/language/functions/advanced-io/pulsein/)
  

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `pulse.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

pulseIn(pPort, pin, state, timeout)


## Parameters

- input: 
  - pPort:   pointer to port to measure, e.g. &PORT_A
  - pin:     pin number to measure (0..7)
  - state:   polarity to measure (`HIGH`/1 or `LOW`/0)
  - timeout: timeout in milliseconds (unsigned word)
  
- output: 
  - none
  
  
## Returns

- the length of the pulse (in microseconds) or 0 if no pulse started before the timeout


## Example Code

The below measures the duration of a `HIGH` pulse on pin `PE5` with a 100ms timeout.

<!--- start indent with 4 spaces for formating as code  --->

    void setup() {
      pinMode(&PORT_E, 5, OUTPUT);
    }

    void loop()
    {
      uint32_t duration = pulseIn(&PORT_E, 5, HIGH, 100);
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Measure_PWM](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Measure_PWM)


## Notes and Warnings

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 
- for `OUTPUT` pins assert that sink and source currents are below the specificied limits
- do not directly connect two `OUTPUT` pins. If e.g. half-duplex is required, use a pull-up and `OUTPUT_OPENDRAIN`, instead


## See also

  - none

