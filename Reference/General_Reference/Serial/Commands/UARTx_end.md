<!--- ---------------------  --->
<!--- UARTx_end() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

disables UARTx (x=1..4) sender and receiver. Re-enable via [UARTx_begin()](UARTx_begin). 


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uartx.h` (x=1..4)
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

UARTx_end()


## Parameters

- input: 
  - none
  
- output: 
  - none
  
  
## Returns

- Nothing


## Example Code

The below function echoes 1 byte received via UART1, then disables communication.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1.h"

    void setup() {
      UART1_begin(115200);
    }

    void loop() {
      if (UART1_available()) {
        UART1_write(UARTx_read());
        UART1_end();
      }
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [UARTx_begin()](UARTx_begin)
  - [UARTx_write()](UARTx_write)
  - [UARTx_writeBytes()](UARTx_writeBytes)
  - [UARTx_available()](UARTx_available)
  - [UARTx_read()](UARTx_read)
  - [UARTx_enable_send_interrupt()](UARTx_enable_send_interrupt)
  - [UARTx_disable_send_interrupt()](UARTx_disable_send_interrupt)
  - [UARTx_enable_receive_interrupt()](UARTx_enable_receive_interrupt)
  - [UARTx_disable_receive_interrupt()](UARTx_disable_receive_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)
  - [UART234_TXE_ISR](UART234_TXE_ISR)
  - [UART234_RXF_ISR](UART234_RXF_ISR)

