<!--- ---------------------  --->
<!--- pinMode() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Digital-IO](Digital-IO)

# Description

Configures the specified I/O pin as input or output. Inputs can optionally be configured with pull-up and/or external (port) interrupt. Outputs can optionally be configured as open-drain and/or slow mode e.g. for better EMC behavior.

Notes:
  - after reset all I/O pins are configured as `INPUT`
  - for external port interrupts, also set edge sensitivity via [configEdgeExint()](configEdgeExint)
  - for top level pin interrupt, also set edge sensitivity via [configEdgeTLI()](configEdgeTLI)


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `gpio.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

pinMode(pPort, pin, mode)


## Parameters

- input: 
  - pPort: address of port to configure, e.g. `&PORT_A`
  - pin:   pin you wish to configure (0...7)
  - mode:  configuration to set
    - `INPUT`                    :  configure as input, float, no port interrupt
    - `INPUT_INTERRUPT`          :  configure as input, float, with port interrupt
    - `INPUT_PULLUP`             :  configure as input, pull-up, no port interrupt
    - `INPUT_PULLUP_INTERRUPT`   :  configure as input, pull-up, with port interrupt
    - `OUTPUT_OPENDRAIN_SLOW`    :  configure as output, open-drain, slow
    - `OUTPUT_OPENDRAIN`         :  configure as output, open-drain, fast
    - `OUTPUT_SLOW`              :  configure as output, push-pull, slow
    - `OUTPUT`                   :  configure as output, push-pull, fast

- output: 
  - none
  
  
## Returns

- nothing


## Example Code

The below code makes pin `PD0` (=LED on _STM8S Discovery_) an `OUTPUT` and toggles it `HIGH` and `LOW` with 1s delay.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main

    void setup()
    {
      pinMode(&PORT_D, 0, OUTPUT);    // set PD0 as output
    }

    void loop()
    {
      pinHigh(&PORT_D, 0);            // set PD0 on
      delay(1000);                    // wait 1s
      pinLow(&PORT_D, 0);             // set PD0 off
      delay(1000);                    // wait 1s
    }

<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Basic_Project](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Basic_Project)


## Notes and Warnings

- `pinMode()` does for a single port pin, what [portMode()](portMode) does for all 8 port pins. 
Advantage is a more simple API with one parameter instead of three bitmasks.
Disadvantage is that only one pin can be configured at any time.

EXINT specific:
- after reset the edge sensitivity of all EXINT ports is `LOW`. If a pin is static low when configured as input with interrupt, this will stall the device. Therefore set the edge sensitivity first via [configEdgeExint()](configEdgeExint)
- a floating pin configured as input with interrupt enabled can generate excessive interrupt load and effectively stall the device. Therefore configure EXINT pins with pull-up or assert stable levels via the external circuit 

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 
- for `OUTPUT` pins assert that sink and source currents are below the specificied limits
- do not directly connect two `OUTPUT` pins. If e.g. half-duplex is required, use a pull-up and `OUTPUT_OPENDRAIN`, instead


## See also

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
  - [configEdgeTLI()](configEdgeTLI)

