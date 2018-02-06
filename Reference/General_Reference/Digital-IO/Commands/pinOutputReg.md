<!--- ---------------------  --->
<!--- pinOutputReg() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Digital-IO](Digital-IO)

# Description

Direct write access to the pin output state register.

If the pin has been configured as an `OUTPUT` with [pinMode()](pinMode), writing a state drives 
the corresponding pin voltage: Vdd for `HIGH`, 0V (ground) for `LOW`. 

Notes:
  - after reset all I/O pins are configured as `INPUT`
  - if a pin is configured as `INPUT*`, writing to `pinOutputReg()` has no effect.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `gpio.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

pinOutputReg(pPort, pin)


## Parameters

- input: 
  - pPort:  address of port to set, e.g. `&PORT_A`
  - pin:  pin **name** you wish to set (`pin0`..`pin7`)

- output: 
  - none
  
  
## Returns

- register for setting pin output state 



## Example Code

The below code makes pin `PD0` (=LED on _STM8S Discovery_) an `OUTPUT` and toggles it `HIGH` and `LOW` with 1s delay.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main

    void setup()
    {
      pinMode(&PORT_D, 0, OUTPUT);           // set PD0 as output
    }

    void loop()
    {
      pinOutputReg(&PORT_D, pin0) = HIGH;   // set PD0 on
      delay(1000);                          // wait 1s
      pinOutputReg(&PORT_D, pin0) = LOW;    // set PD0 off
      delay(1000);                          // wait 1s
    }

<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Basic_Project](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Basic_Project)


## Notes and Warnings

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
  - [pinInputReg()](pinInputReg)
  - [portOutputReg()](portOutputReg)
  - [portInputReg()](portInputReg)
  - [configEdgeExint()](configEdgeExint)
  - [configEdgeTLI()](configEdgeTLI)

