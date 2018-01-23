<!--- ---------------------  --->
<!--- pinRead() description  --->
<!--- ---------------------  --->

# Description

Macro to directly read the input state of an I/O pin.

Notes:
  - after reset all I/O pins are configured as `INPUT`
  - if a pin has been configured as an `OUTPUT` via [`pinMode()`](pinMode), reading a state different from the state set with `pinSet()` indicates a too high sink or source current (see below "Notes and Warnings")


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `gpio.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

pinRead(port, pin)


## Parameters

- input: 
  - port: port containing the pin you wish to read, e.g. `PORT_D`
  - pin:  pin you wish to read (`pin0`..`pin7`)

- output: 
  - none
  
  
## Returns

- register for reading pin input state 


## Example Code

The below code mirrors pin `PE5` (=`io_1` on _muBoard_) to pin `PH3` (=red LED on _muBoard_).


<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main

    void setup()
    {
      // configure PE5 as input with pull-up
      pinMode(PORT_E, pin5, INPUT_PULLUP);
      
      // configure PH3 (=red LED on muBoard) as output
      pinMode(PORT_H, pin3, OUTPUT);
    }

    void loop()
    {
      // mirror pin PE5 to pin PH3
      pinSet(PORT_H, pin3) = pinRead(PORT_E, pin5);
    }

<!--- end indent  --->


## Relevant Tutorial

- [`General_Examples/Pin_Read_Write`](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Pin_Read_Write)


## Notes and Warnings

To **avoid damage**
- do not expose I/Os to voltages outside [-0.3V; Vdd+0.3V], else limit injection currents to the specificied limits 
- for `OUTPUT` pins assert that sink and source currents are below the specificied limits
- do not directly connect two `OUTPUT` pins. If e.g. half-duplex is required, use a pull-up and `OUTPUT_OPENDRAIN`, instead


## See also

  - [pinMode()](pinMode)
  - [portMode()](portMode)
  - [pinSet()](pinSet)
  - [portSet()](portSet)
  - [portRead()](portRead)
  - [configEdgeExint()](configEdgeExint)
  - [configEdgeTLI()](configEdgeTLI)

