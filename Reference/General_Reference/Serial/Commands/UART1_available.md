<!--- ---------------------  --->
<!--- UART1_available() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

check if data is available in receive buffer. Prior to reading UART1 communication
must be configured via [UART1_begin()](UART1_begin).

Note: without background FIFO (yet), the receive buffer is only 1B, i.e. check frequently (enough)


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uart1.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

UART1_available()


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

  - [UART1_begin()](UART1_begin)
  - [UART1_end()](UART1_end)
  - [UART1_write()](UART1_write)
  - [UART1_writeBytes()](UART1_writeBytes)
  - [UART1_read()](UART1_read)
  - [UART1_enable_send_interrupt()](UART1_enable_send_interrupt)
  - [UART1_disable_send_interrupt()](UART1_disable_send_interrupt)
  - [UART1_enable_receive_interrupt()](UART1_enable_receive_interrupt)
  - [UART1_disable_receive_interrupt()](UART1_disable_receive_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)

