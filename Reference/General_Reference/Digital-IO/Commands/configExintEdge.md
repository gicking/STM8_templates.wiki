<!--- ---------------------  --->
<!--- configExintEdge() description  --->
<!--- ---------------------  --->

# Description

Function to set external interrupt (EXTI) sensitivity for complete port, or top-level interrupt (TLI) pin. Note that for port interrupts, all 8 port pins share the same edge sensitivity.

Notes:
  - after reset edge sensitivity of all ports is `LOW`. To avoid stalling the device in case of a static low pin, change edge sensitivity prior to enabling the external interrupt.
  - to enable an external interrupt, the respective pin has be configured as `INPUT_INTERRUPT` or `INPUT_PULLUP_INTERRUPT` via [pinMode()](pinMode) or [portMode()](portMode)


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `gpio.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_PORTx_ISR` (x=`A..F`) for single port, or `#define USE_PORT_ISR` for all EXINT-capable ports `PA..PF`. Note that for each activated port, a respective interrupt service routine is required.


## Syntax

configExintEdge(port, sensitivity);


## Parameters

- input: 
  - port:        port to configure, e.g. `PORT_A`, or `TLI`for pin interrupt
  - sensitivity: edge sensitivity to set
    - `LOW`                      : EXTI on low level. Warning: **can stall device on pin static low**
    - `CHANGE`                   : EXTI on both edges
    - `RISING`                   : EXTI/TLI on rising edge
    - `FALLING`                  : EXTI/TLI on falling edge

- output: 
  - none
  
  
## Returns

- nothing



## Example Code

The below code counts the number of falling edges on pin PE5 (without debounce).

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"

    uint16_t   count=0;
    
    ISR_HANDLER(PORTE_ISR, __PORTE_VECTOR__)
    {
      count++
    }
    
    void setup()
    {
      noInterrupts();
      pinMode(PORT_E, pin5, INPUT_PULLUP_INTERRUPT);
      configExintEdge(PORT_E, FALLING);
      interrupts(); 
    }

    void loop()
    {
      // dummy
    }

<!--- end indent  --->


## Relevant Tutorial

- port interrupt: [`General_Examples/Port_Interrupt`](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Port_Interrupt)
- pin interrupt: [`General_Examples/Pin_Interrupt`](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Pin_Interrupt)


## Notes and Warnings

- before changing the edge sensitivity, globally disable interrupts via [noInterrupts()](noInterrupts). Re-enable them afterwards via [interrupts()](interrupts).
- to use EXTIs the respective pins must also be configured as `INPUT_INTERRUPT` or `INPUT_PULLUP_INTERRUPT` via [pinMode()](pinMode) or [portMode()](portMode)
- use port edge sensitivity `LOW` with care, e.g. disable in ISR. Else a port pin with static low level can stall the device
- xxx TLI  (correspond to `INT`pins in Arduino) only need to be 

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 
- for `OUTPUT` pins assert that sink and source currents are below the specificied limits
- do not directly connect two `OUTPUT` pins. If e.g. half-duplex is required, use a pull-up and `OUTPUT_OPENDRAIN`, instead


## See also

  - [pinMode()](pinMode)
  - [portMode()](portMode)
  - [pinSet()](pinSet)
  - [portSet()](portSet)
  - [pinRead()](pinRead)
  - [portRead()](portRead)

