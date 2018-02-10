<!--- ---------------------  --->
<!--- UARTx_available() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

check if data is available in receive buffer of UARTx (x=1..4). Prior to 
reading UARTx communication must be configured via [UARTx_begin()](UARTx_begin).

Note: without background FIFO (yet), the receive buffer is only 1B, i.e. check frequently (enough)


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uartx.h` (x=1..4)
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

UARTx_available()


## Parameters

- input: 
  - none
  
- output: 
  - none
  
  
## Returns

- 1=data waiting, 0=receive buffer empty


## Example Code

The below function echoes bytes received via UART1

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1.h"

    void setup() {
      UART1_begin(115200);
    }

    void loop() {
      if (UART1_available())
        UART1_write(UART1_read());
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [General_Examples/echo_UART](https://github.com/gicking/STM8_templates/tree/master/Projects/muBoard_Examples/General_Examples/echo_UART)


## See also

  - [UARTx_begin()](UARTx_begin)
  - [UARTx_end()](UARTx_end)
  - [UARTx_write()](UARTx_write)
  - [UARTx_writeBytes()](UARTx_writeBytes)
  - [UARTx_read()](UARTx_read)
  - [UARTx_enable_send_interrupt()](UARTx_enable_send_interrupt)
  - [UARTx_disable_send_interrupt()](UARTx_disable_send_interrupt)
  - [UARTx_enable_receive_interrupt()](UARTx_enable_receive_interrupt)
  - [UARTx_disable_receive_interrupt()](UARTx_disable_receive_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)
  - [UART234_TXE_ISR](UART234_TXE_ISR)
  - [UART234_RXF_ISR](UART234_RXF_ISR)

