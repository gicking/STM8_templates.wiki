<!--- ---------------------  --->
<!--- PORTx_ISR() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Interrupt](Interrupt)

# Description

Implementation of external port interrupt (EXINT). Note that, in contrast to [pin interrupts](TLI_ISR), 
a port interrupt acts per all activated pins of a port (0..7). 

If EXINT interrupt is enabled for a port & pin, interrupt service routine `PORTx_ISR()` (`x=A..F`) is 
automatically called if the selected edge is detected on the pin.

Not all ports are EXINT capable. See respective device datasheet for details.

Notes:
  - to enable the EXINT interrupt for a pin, it has be configured as `INPUT_INTERRUPT` or `INPUT_PULLUP_INTERRUPT` 
    via [pinMode()](pinMode) or [portMode()](portMode)
  - edge sensitivity is configured via [configEdgeExint()](configEdgeExint). Edge sensitivity is per port.
  - use edge sensitivity `LOW` with care, e.g. disable EXINT in ISR. Else a port pin with static low level can stall the device
  - global interrupts must also be enabled, see [interrupts()](interrupts)


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `stm8_interrupt_vector.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_PORTx_ISR` (x=`A..F`) for the respective GPIO port


## Syntax

ISR_HANDLER(PORTA_ISR, __PORTA_VECTOR__)
ISR_HANDLER(PORTB_ISR, __PORTB_VECTOR__)
ISR_HANDLER(PORTC_ISR, __PORTC_VECTOR__)
ISR_HANDLER(PORTD_ISR, __PORTD_VECTOR__)
ISR_HANDLER(PORTE_ISR, __PORTE_VECTOR__)
ISR_HANDLER(PORTF_ISR, __PORTF_VECTOR__)


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code counts the number of falling edges on pin PE5 (without debounce).

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"

    uint16_t   count=0;
    
    ISR_HANDLER(PORTE_ISR, __PORTE_VECTOR__) {
      count++;
    }
    
    void setup()
    {
      noInterrupts();
      configEdgeExint(&PORT_E, FALLING);
      pinMode(&PORT_E, 5, INPUT_PULLUP_INTERRUPT);
      interrupts(); 
    }

    void loop()
    {
      // dummy
    }

<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Port_Interrupt](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Port_Interrupt)


## Notes and Warnings

- before changing the edge sensitivity, globally disable interrupts via [noInterrupts()](noInterrupts). Re-enable them afterwards via [interrupts()](interrupts).
- to use EXINTs the respective pins must also be configured as `INPUT_INTERRUPT` or `INPUT_PULLUP_INTERRUPT` via [pinMode()](pinMode) or [portMode()](portMode)
- use port edge sensitivity `LOW` with care, e.g. disable EXINT in ISR. Else a port pin with static low level can stall the device

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 
- for `OUTPUT` pins assert that sink and source currents are below the specificied limits
- do not directly connect two `OUTPUT` pins. If e.g. half-duplex is required, use a pull-up and `OUTPUT_OPENDRAIN`, instead


## See also

  - [pinMode()](pinMode)
  - [portMode()](portMode)
  - [configEdgeExint()](configEdgeExint)
  - [interrupts()](interrupts)
  - [noInterrupts()](noInterrupts)

