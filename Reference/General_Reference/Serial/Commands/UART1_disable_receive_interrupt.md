<!--- ---------------------  --->
<!--- UART1_disable_receive_interrupt() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

Selectively disable the UART1 receive buffer full (RXF) interrupt service routine for background reception (see [Serial](Serial)). 
If UART1 receive interrupt is enabled via [UART1_enable_receive_interrupt()](UART1_enable_receive_interrupt), interrupt
service routine `UART1_RXF_ISR()` is automatically called when a byte is received.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uart1.h`
- **not** loaded by `main_general.h`
- in `config.h` set `#define USE_UART1_RXF_ISR`, and implement the interrupt routine [UART1_RXF_ISR()](UART1_RXF_ISR)


## Syntax

UART1_disable_receive_interrupt()


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code echoes only one bytes received via UART, then it disables the receive interrupt.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1.h"

    ISR_HANDLER(UART1_RXF_ISR, __UART1_RXF_VECTOR__) {
      UART1_write(UART1_read());
      UART1_disable_receive_interrupt();
    }

    void setup() {
      UART1_begin(115200);
      UART1_enable_receive_interrupt();
      delay(1000);  // allow terminal to launch
    }

    void loop() {
      // do something else
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [UART1_begin()](UART1_begin)
  - [UART1_read()](UART1_read)
  - [UART1_enable_receive_interrupt()](UART1_enable_receive_interrupt)
  - [UART1_RXF_ISR](UART1_RXF_ISR)

