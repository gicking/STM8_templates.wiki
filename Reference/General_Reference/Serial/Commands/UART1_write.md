<!--- ---------------------  --->
<!--- UART1_write() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

send one byte via UART1 as soon as buffer is available (blocking). Prior to sending UART1 communication
must be configured via [UART1_begin()](UART1_begin).

Note: formatted output e.g. via `printf()` is supported by using [putcharAttach()](putcharAttach) 
with argument `UART1_write`.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uart1.h`
- **not** loaded by `main_general.h`
- for custom UART1 send interrupt set `#define USE_UART1_TXE_ISR` in `config.h`. The corresponding
  interrupt function name is [UART1_TXE_ISR](UART1_TXE_ISR)


## Syntax

UART1_write(data)


## Parameters

- input: 
  - data: byte to send (char)
  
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

  - [UART1_begin()](UART1_begin)
  - [UART1_end()](UART1_end)
  - [UART1_writeBytes()](UART1_writeBytes)
  - [UART1_available()](UART1_available)
  - [UART1_read()](UART1_read)
  - [UART1_enable_send_interrupt()](UART1_enable_send_interrupt)
  - [UART1_disable_send_interrupt()](UART1_disable_send_interrupt)
  - [UART1_enable_receive_interrupt()](UART1_enable_receive_interrupt)
  - [UART1_disable_receive_interrupt()](UART1_disable_receive_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)

