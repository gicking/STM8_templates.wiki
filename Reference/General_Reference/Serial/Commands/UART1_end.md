<!--- ---------------------  --->
<!--- UART1_end() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

disables UART1 sender and receiver. Re-enable is via [UART1_begin()](UART1_begin). 


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uart1.h`
- **not** loaded by `main_general.h`
- no `#define` required


## Syntax

UART1_end()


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
        UART1_write(UART1_read());
        UART1_end();
      }
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [UART1_begin()](UART1_begin)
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

