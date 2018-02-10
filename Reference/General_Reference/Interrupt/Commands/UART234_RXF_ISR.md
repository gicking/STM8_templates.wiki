<!--- ---------------------  --->
<!--- UART234_RXF_ISR() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Interrupt](Interrupt)

# Description

Implementation of the shared UART2/3/4 receive buffer full (RXF) interrupt service routine for background reception 
(see [Serial](Serial)). 
If UART234 receive interrupt is enabled via [UARTx_enable_receive_interrupt()](UARTx_enable_receive_interrupt), interrupt
service routine `UART234_RXF_ISR()` is automatically called when a byte is received via UART2, UART3 or UART4.

Notes:
  - global interrupts must also be enabled, see [interrupts()](interrupts)
  

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `stm8_interrupt_vector.h`
- auto-loaded in `main_general.h`
- in `config.h` set `#define USE_UART234_RXF_ISR`, and implement the interrupt routine `UART234_RXF_ISR`


## Syntax

ISR_HANDLER(UART234_RXF_ISR, __UART234_RXF_VECTOR__)


## Parameters

- input: 
  - none
   
- output: 
  - none
  
  
## Returns

- Nothing



## Example Code

The below code echoes bytes received via UART2 in interrupts. After byte is sent,
an LED toggles.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart2.h"

    ISR_HANDLER(UART234_RXF_ISR, __UART234_RXF_VECTOR__) {
      UART2_write(UART2_read());
      UART2_enable_send_interrupt();
    }

    ISR_HANDLER(UART234_TXE_ISR, __UART234_TXE_VECTOR__) {
      pinToggle(&PORT_H, 3);
      UART2_disable_send_interrupt();   // important!
    }

    void setup() {
      UART2_begin(115200);
      UART2_enable_receive_interrupt();
      pinMode(&PORT_H, 3, OUTPUT);
    }

    void loop() {
      // do something else
    }
    
<!--- end indent  --->


## Relevant Tutorial

- [STM8S_Discovery_Examples/echo_UART_with_ISR](https://github.com/gicking/STM8_templates/tree/master/Projects/STM8S_Discovery_Examples/echo_UART_with_ISR)


## See also

  - [UARTx_begin()](UARTx_begin)
  - [UARTx_read()](UARTx_read)
  - [UARTx_enable_receive_interrupt()](UARTx_enable_receive_interrupt)
  - [UARTx_disable_receive_interrupt()](UARTx_disable_receive_interrupt)
  - [UART234_TXE_ISR](UART234_TXE_ISR)

