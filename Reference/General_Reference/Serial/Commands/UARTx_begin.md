<!--- ---------------------  --->
<!--- UARTx_begin() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

configure UARTx (x=1..4) baudrate and enables sender/receiver. Use `8N1` byte format (1 start bit, 
8 data bits, 1 stop bit; no parity, no flow control), like `Serial.begin()` in [Arduino](https://www.arduino.cc/).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uartx.h` (x=1..4)
- **not** loaded by `main_general.h`
- for UART1 receive interrupt set `#define USE_UART1_RXF_ISR` in `config.h`. The corresponding
  interrupt function name is `UART1_RXF_ISR`
- for UART1 send interrupt set `#define USE_UART1_TXE_ISR` in `config.h`. The corresponding
  interrupt function name is `UART1_TXE_ISR`
- for UART2,3,4 receive interrupt set `#define USE_UART234_RXF_ISR` in `config.h`. The corresponding
  interrupt function name is `UART234_RXF_ISR`
- for UART2,3,4 send interrupt set `#define USE_UART234_TXE_ISR` in `config.h`. The corresponding
  interrupt function name is `UART234_TXE_ISR`


## Syntax

UARTx_begin(BR)


## Parameters

- input: 
  - BR: communication baudrate in Baud (unsigned long)
  
- output: 
  - none
  
  
## Returns

- Nothing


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

  - [UARTx_end()](UARTx_end)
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

