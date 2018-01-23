<!--- ---------------------  --->
<!--- portSet() description  --->
<!--- ---------------------  --->

# Description

Macro to directly set the output states of all 8 pins of an I/O port simultaneously. This allows fast write access e.g. for parallel interfaces. 

For all port pins, which have been configured as an `OUTPUT` with [`pinMode()`](pinMode), writing a state drives the corresponding pin voltage: Vdd for `HIGH`, 0V (ground) for `LOW`. 

Notes:
  - after reset all I/O port pins are configured as `INPUT`
  - for port pins configured as `INPUT*`, `portSet()` has no effect.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `gpio.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

portSet(port)


## Parameters

- input: 
  - port: port you wish to set, e.g. `PORT_A`

- output: 
  - none
  
  
## Returns

- register for setting port pin states 


## Example Code

The below code makes pins `PD0..3` to output, push-pull, fast, and pins `PD4..7` to input, pull-up, no interrupt. Then toggle all output port pins `HIGH` and `LOW` with 1s delay.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main

    void setup()
    {
      // set PD0..3 to output/push-pull/fast, and  
      portMode(PORT_D, 0b00001111, 0b11111111, 0b00001111);
    }

    void loop()
    {
      portSet(PORT_D) = 0b11111111;   // set PD0..3 on, others don't care
      delay(1000);                    // wait 1s
      portSet(PORT_D) = 0b00000000;   // set PD0..3 off, others don't care
      delay(1000);                    // wait 1s
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## Notes and Warnings

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 
- for `OUTPUT` pins assert that sink and source currents are below the specificied limits
- do not directly connect two `OUTPUT` pins. If e.g. half-duplex is required, use a pull-up and `OUTPUT_OPENDRAIN`, instead


## See also

  - [pinMode()](pinMode)
  - [portMode()](portMode)
  - [pinSet()](pinSet)
  - [pinRead()](pinRead)
  - [portRead()](portRead)
  - [configEdgeExint()](configEdgeExint)
  - [configEdgeTLI()](configEdgeTLI)

