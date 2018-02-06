<!--- ---------------------  --->
<!--- shiftOut() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Advanced-IO](Advanced-IO)

# Description

Shifts out a byte of data one bit at a time. Starts from either the most (i.e. the leftmost) or least (rightmost) significant bit. Each bit is written in turn to a data pin, after which a clock pin is pulsed (taken high, then low) to indicate that the bit is available.

If you’re interfacing with a device that’s clocked by rising edges, you’ll need to make sure that the clock pin is low before the call to `shiftOut()`, e.g. with a call to [pinLow()](pinLow).

Note: this is a software implementation. The STM8 also provides a [SPI](https://en.wikipedia.org/wiki/Serial_Peripheral_Interface_Bus) hardware, which is faster but only works on specific pins.

Notes:
  - after reset all I/O pins are configured as `INPUT`
  - data and clock pins need to be configured as `OUTPUT*` using [pinMode()](pinMode)
  - generally it is a good idea to synchronize master and slave frames, e.g. via a dedicated pin like in [SPI](https://en.wikipedia.org/wiki/Serial_Peripheral_Interface_Bus), or via a frame timeout


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `shift.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

shiftOut(pPortData,pinData,pPortClock,pinClock,clockWidth,bitOrder,data)


## Parameters

- input: 
  - pPortData  pointer to port for data output, e.g. &PORT_A
  - pinData    pin number for data output
  - pPortData  pointer to port for clock output, e.g. &PORT_B
  - pinClock   pin number for clock output
  - clockWidth width of clock pulse in microseconds
  - bitOrder   which order to shift out the bits (MSBFIRST / LSBFIRST)
  - data       byte to send

- output: 
  - none
  
  
## Returns

- read byte


## Example Code

The below program shifts out data to a slave via pins `PE5` and `PD2` in master mode.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "shift.h"
    
    void setup() {
      pinMode(&PORT_E, 5, OUTPUT);    // data:  muBoard io_1
      pinMode(&PORT_D, 2, OUTPUT);    // clock: muBoard io_2
      pinLow(&PORT_D, 2);
    }

    void loop() {
      static uint8_t val=0x00;
      shiftOut(&PORT_E, 5, &PORT_D, 2, 10, MSBFIRST, val++);
      delay(200);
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

  - [shiftIn()](shiftIn)
  - [pinMode()](pinMode)

