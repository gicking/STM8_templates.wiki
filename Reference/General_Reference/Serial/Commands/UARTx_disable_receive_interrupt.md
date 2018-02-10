<!--- ---------------------  --->
<!--- UARTx_disable_receive_interrupt() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

Selectively disable the UARTx (x=1..4) receive buffer full (RXF) interrupt service routine for 
background reception (see [Serial](Serial)). 
If UARTx receive interrupt is enabled via [UARTx_enable_receive_interrupt()](UARTx_enable_receive_interrupt), interrupt
service routine `UART1_RXF_ISR()` or `UART234_RXF_ISR()` is automatically called when a byte is 
received via the respective UART.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uartx.h` (x=1..4)
- **not** loaded by `main_general.h`
- for UART1 receive interrupt set `#define USE_UART1_RXF_ISR` in `config.h`. The corresponding
  interrupt function name is `UART1_RXF_ISR`
- for UART2,3,4 receive interrupt set `#define USE_UART234_RXF_ISR` in `config.h`. The corresponding
  interrupt function name is `UART234_RXF_ISR`


## Syntax

UARTx_disable_receive_interrupt()


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code echoes only one bytes received via UART1, then it disables the receive interrupt.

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

  - [UARTx_begin()](UARTx_begin)
  - [UARTx_read()](UARTx_read)
  - [UARTx_enable_receive_interrupt()](UARTx_enable_receive_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)
  - [UART234_TXE_ISR](UART234_TXE_ISR)
  - [UART234_RXF_ISR](UART234_RXF_ISR)

