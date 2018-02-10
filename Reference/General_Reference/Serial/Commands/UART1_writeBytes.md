<!--- ---------------------  --->
<!--- UART1_writeBytes() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Serial](Serial)

# Description

send array of bytes via UART1 (blocking). Prior to sending UART1 communication
must be configured via [UART1_begin()](UART1_begin).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `uart1.h`
- **not** loaded by `main_general.h`
- for custom UART1 send interrupt set `#define USE_UART1_TXE_ISR` in `config.h`. The corresponding
  interrupt function name is [UART1_TXE_ISR](UART1_TXE_ISR)


## Syntax

UART1_write(num,buf)


## Parameters

- input: 
  - num: number of bytes to send (uint8_t)
  - buf: byte array to send (char)
  
- output: 
  - none
  
  
## Returns

- Nothing


## Example Code

The below function periodically sends 5 bytes to UART1

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1.h"

    void setup() {
      UART1_begin(115200);
    }

    void loop() {
      char buf[5] = {'1','2','3','\r','\n'};
      UART1_writeBytes(5,buf);
      delay(1000);
    }
    
<!--- end indent  --->


## Relevant Tutorial

- _tdb_

## See also

  - [UART1_begin()](UART1_begin)
  - [UART1_end()](UART1_end)
  - [UART1_write()](UART1_write)
  - [UART1_available()](UART1_available)
  - [UART1_read()](UART1_read)
  - [UART1_enable_send_interrupt()](UART1_enable_send_interrupt)
  - [UART1_disable_send_interrupt()](UART1_disable_send_interrupt)
  - [UART1_enable_receive_interrupt()](UART1_enable_receive_interrupt)
  - [UART1_disable_receive_interrupt()](UART1_disable_receive_interrupt)
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)

