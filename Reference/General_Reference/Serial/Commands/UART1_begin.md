<!--- ---------------------  --->
<!--- UART1_begin() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

configure UART1 baudrate and enables sender/receiver. Use `8N1` byte format (1 start bit, 8 data bits, 1 stop bit; no parity, no flow control), like `Serial.begin()` in [Arduino](https://www.arduino.cc/).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uart1.h`
- **not** loaded by `main_general.h`
- for UART1 receive interrupt set `#define USE_UART1_RXF_ISR` in `config.h`. The corresponding
  interrupt function name is `UART1_RXF_ISR`
- for UART1 send interrupt set `#define USE_UART1_TXE_ISR` in `config.h`. The corresponding
  interrupt function name is `UART1_TXE_ISR`


## Syntax

UART1_begin(BR)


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

  - [UART1_end()](UART1_end)
  - [UART1_write()](UART1_write)
  - [UART1_writeBytes()](UART1_writeBytes)
  - [UART1_available()](UART1_available)
  - [UART1_read()](UART1_read)
  - [UART1_enable_send_interrupt()](UART1_enable_send_interrupt)
  - [UART1_disable_send_interrupt()](UART1_disable_send_interrupt)
  - [UART1_enable_receive_interrupt()](UART1_enable_receive_interrupt)
  - [UART1_disable_receive_interrupt()](UART1_disable_receive_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)

