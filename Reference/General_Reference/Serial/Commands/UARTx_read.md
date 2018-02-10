<!--- ---------------------  --->
<!--- UARTx_read() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

blocking read of byte received via UARTx (x=1..4). Prior to receiving via UART, communication
must be configured via [UARTx_begin()](UARTx_begin).

Notes:
  - formatted input e.g. via `gets()` is supported by using [getcharAttach()](getcharAttach) 
    with argument `UARTx_read`
  - `UARTx_read()` halts code execution until a byte has been received. To avoid stalling, first check
    receive buffer via [UARTx_available()](UARTx_available), or receive via interrupt [UART1_RXF_ISR](UART1_RXF_ISR)
    or [UART234_RXF_ISR](UART234_RXF_ISR), respectively


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uartx.h` (x=1..4)
- **not** loaded by `main_general.h`
- for UART1 receive interrupt set `#define USE_UART1_RXF_ISR` in `config.h`. The corresponding
  interrupt function name is `UART1_RXF_ISR`
- for UART2,3,4 receive interrupt set `#define USE_UART234_RXF_ISR` in `config.h`. The corresponding
  interrupt function name is `UART234_RXF_ISR`


## Syntax

c = UART1_read()


## Parameters

- input: 
  - none
  
- output: 
  - none
  
  
## Returns

  - read byte (char)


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

  - [UART1_begin()](UART1_begin)
  - [UART1_end()](UART1_end)
  - [UART1_write()](UART1_write)
  - [UART1_writeBytes()](UART1_writeBytes)
  - [UART1_available()](UART1_available)
  - [UART1_enable_send_interrupt()](UART1_enable_send_interrupt)
  - [UART1_disable_send_interrupt()](UART1_disable_send_interrupt)
  - [UART1_enable_receive_interrupt()](UART1_enable_receive_interrupt)
  - [UART1_disable_receive_interrupt()](UART1_disable_receive_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)
  - [UART234_TXE_ISR](UART234_TXE_ISR)
  - [UART234_RXF_ISR](UART234_RXF_ISR)

