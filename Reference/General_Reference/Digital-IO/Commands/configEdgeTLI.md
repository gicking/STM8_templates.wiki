<!--- ---------------------  --->
<!--- configEdgeTLI() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Digital-IO](Digital-IO)

# Description

Function to set the edge sensitivity for the top level pin interrupt (TLI). 
Note that, in contrast to port interrupts, a TLI acts only on one pin.

Notes:
  - to enable the TLI interrupt, the respective pin has be configured as `INPUT_INTERRUPT` or `INPUT_PULLUP_INTERRUPT` 
    via [pinMode()](pinMode) or [portMode()](portMode)


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `gpio.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_TLI_ISR`
- for external port interrupts use command [configEdgeExint()](configEdgeExint) instead


## Syntax

configEdgeTLI(sensitivity);


## Parameters

- input: 
  - sensitivity: edge sensitivity to set
    - `RISING`                   : TLI on rising edge
    - `FALLING`                  : TLI on falling edge

- output: 
  - none
  
  
## Returns

- nothing



## Example Code

The below code counts the number of falling edges on TLI pin PD7 (without debounce).

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"

    uint16_t   count=0;
    
    ISR_HANDLER(TLI_ISR, __TLI_VECTOR__)
    {
      count++;
    }
    
    void setup()
    {
      noInterrupts();
      configEdgeTLI(FALLING);
      pinMode(&PORT_D, 7, INPUT_PULLUP_INTERRUPT);
      interrupts(); 
    }

    void loop()
    {
      // dummy
    }

<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Pin_Interrupt](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Pin_Interrupt)


## Notes and Warnings

- before changing the edge sensitivity, globally disable interrupts via [noInterrupts()](noInterrupts). Re-enable them afterwards via [interrupts()](interrupts).
- to use TLI the respective pin must also be configured as `INPUT_INTERRUPT` or `INPUT_PULLUP_INTERRUPT` via [pinMode()](pinMode) or [portMode()](portMode)

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 
- for `OUTPUT` pins assert that sink and source currents are below the specificied limits
- do not directly connect two `OUTPUT` pins. If e.g. half-duplex is required, use a pull-up and `OUTPUT_OPENDRAIN`, instead


## See also

  - [pinMode()](pinMode)
  - [portMode()](portMode)
  - [pinLow()](pinLow)
  - [pinHigh()](pinHigh)
  - [pinToggle()](pinToggle)
  - [pinSet()](pinSet)
  - [pinRead()](pinRead)
  - [pinOutputReg()](pinOutputReg)
  - [pinInputReg()](pinInputReg)
  - [portOutputReg()](portOutputReg)
  - [portInputReg()](portInputReg)
  - [configEdgeExint()](configEdgeExint)

