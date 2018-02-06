<!--- ---------------------  --->
<!--- pinInputReg() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Digital-IO](Digital-IO)

# Description

Direct read access to the pin input state register.

Notes:
  - after reset all I/O pins are configured as `INPUT`
  - if a pin has been configured as an `OUTPUT` via [pinMode()](pinMode), reading a state different 
    from the set state indicates a too high sink or source current (see below "Notes and Warnings")
  - in contrast to "normal" pin functions, e


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `gpio.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

pinInputReg(pPort, pin)


## Parameters

- input: 
  - pPort:  address of port to read, e.g. `&PORT_A`
  - pin:  pin **name** you wish to read (`pin0`..`pin7`)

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
      pinMode(&PORT_E, 5, INPUT_PULLUP);
      
      // configure PH3 (=red LED on muBoard) as output
      pinMode(&PORT_H, 3, OUTPUT);
    }

    void loop()
    {
      // mirror pin PE5 to pin PH3
      pinOutputReg(&PORT_H, pin3) = pinInputReg(&PORT_E, pin5);
    }

<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/Pin_Read_Write](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Pin_Read_Write)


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
  - [pinOutputReg()](pinOutputReg)
  - [portOutputReg()](portOutputReg)
  - [portInputReg()](portInputReg)
  - [configEdgeExint()](configEdgeExint)
  - [configEdgeTLI()](configEdgeTLI)

