<!--- ---------------------  --->
<!--- portInputReg() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Digital-IO](Digital-IO)

# Description

Direct read access to the port input state register. This allows fast read access e.g. for parallel interfaces. 

Notes:
  - after reset all I/O pins are configured as `INPUT`
  - if a pin has been configured as an `OUTPUT` via [pinMode()](pinMode), reading a state different from the 
    set state indicates a too high sink or source current (see below "Notes and Warnings")


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `gpio.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

portInputReg(pPort)


## Parameters

- input: 
  - pPort: address of port you wish to read, e.g. `&PORT_D`

- output: 
  - none
  
  
## Returns

- register for reading port input states 


## Example Code

The below code mirrors the 8 input pins `PE0..7` to `PH0..7`.


<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main

    void setup()
    {
      // configure port E as input float, no interrupt  
      portMode(&PORT_E, 0b00000000, 0b00000000, 0b00000000);

      // configure port H as output, push-pull, fast  
      portMode(&PORT_H, 0b11111111, 0b11111111, 0b11111111);
    }

    void loop()
    {
      // mirror port PE to port PH
      portOutputReg(&PORT_H) = portInputReg(&PORT_E);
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
  - [pinLow()](pinLow)
  - [pinHigh()](pinHigh)
  - [pinToggle()](pinToggle)
  - [pinSet()](pinSet)
  - [pinRead()](pinRead)
  - [pinOutputReg()](pinOutputReg)
  - [pinInputReg()](pinInputReg)
  - [portOutputReg()](portOutputReg)
  - [configEdgeExint()](configEdgeExint)
  - [configEdgeTLI()](configEdgeTLI)

