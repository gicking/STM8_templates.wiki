<!--- ---------------------  --->
<!--- UARTx_enable_send_interrupt() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

Selectively enable the UARTx (x=1..4) transmit buffer empty (TXE) interrupt for background sending (see [Serial](Serial)). 
If UARTx send interrupt is enabled via [UARTx_enable_send_interrupt()](UARTx_enable_send_interrupt), interrupt service routine `UART1_TXE_ISR()` or `UART234_TXE_ISR()` is automatically called after shift buffer of respective UART is free.

Notes:
  - global interrupts must also be enabled, see [interrupts()](interrupts)
  - to avoid stalling the device, disable the UARTx_TXE interrupt via 
    [UARTx_disable_send_interrupt()](UARTx_disable_send_interrupt), if no data is pending


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uartx.h` (x=1..4)
- **not** loaded by `main_general.h`
- for UART1 send interrupt set `#define USE_UARTx_TXE_ISR` in `config.h`. The corresponding
  interrupt function name is `UARTx_TXE_ISR`
- for UART2,3,4 send interrupt set `#define USE_UART234_TXE_ISR` in `config.h`. The corresponding
  interrupt function name is `UART234_TXE_ISR`


## Syntax

UARTx_enable_send_interrupt()


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code echoes bytes received via UART1 in interrupts. After byte is sent,
an LED toggles.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1.h"

    ISR_HANDLER(UART1_RXF_ISR, __UART1_RXF_VECTOR__) {
      UART1_write(UART1_read());
      UART1_enable_send_interrupt();
    }

    ISR_HANDLER(UART1_TXE_ISR, __UART1_TXE_VECTOR__) {
      pinToggle(&PORT_H, 3);
      UART1_disable_send_interrupt();   // important!
    }

    void setup() {
      UART1_begin(115200);
      UART1_enable_receive_interrupt();
      pinMode(&PORT_H, 3, OUTPUT);    // muBoard LED
    }

    void loop() {
      // do something else
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/echo_UART_with_ISR](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/echo_UART_with_ISR)


## See also

  - [UARTx_begin()](UARTx_begin)
  - [UARTx_write()](UARTx_write)
  - [UARTx_disable_send_interrupt()](UARTx_disable_send_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)
  - [UART234_TXE_ISR](UART234_TXE_ISR)
  - [UART234_RXF_ISR](UART234_RXF_ISR)

