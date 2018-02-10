back to [Command Reference](Command-Reference)

List of commands for Serial (=[UART](https://en.wikipedia.org/wiki/Universal_asynchronous_receiver-transmitter)) communication. Byte format is `8N1` (most common).

The UART communication is generally used for very simple communication e.g. between microcontroller
and PCs. It is a 2-wire (Rx,Tx), point-to point connection, which relies on accurate clocks on both sides. 

The naming convention for UARTs differ in STM8 datasheets and reference manuals. 
Below please find an overview of the different nomenclature, and respective hardware 
functionality (which not used by standard functions).  Check your respective device datasheet 
for a description of implemented UARTs.

| Datasheet | Reference | Hardware Functionality          |
| --------- | --------- | ------------------------------- |
| USART     | UART1     | UART, SPI emulation, LIN master |
| LINUART   | UART2,3,4 | UART, LIN master, LIN slave     |


Note: formatted in-/output e.g. via `printf()` and `gets()` and UART is supported by using [putcharAttach()](putcharAttach) and [getcharAttach()](getcharAttach), respectively.
 

**Commands:**

### UART1
  - [UARTx_begin()](UARTx_begin)
  - [UARTx_end()](UARTx_end)
  - [UARTx_write()](UARTx_write)
  - [UARTx_writeBytes()](UARTx_writeBytes)
  - [UARTx_available()](UARTx_available)
  - [UARTx_read()](UARTx_read)
  - [UARTx_enable_send_interrupt()](UARTx_enable_send_interrupt)
  - [UARTx_disable_send_interrupt()](UARTx_disable_send_interrupt)
  - [UARTx_enable_receive_interrupt()](UARTx_enable_receive_interrupt)
  - [UARTx_disable_receive_interrupt()](UARTx_disable_receive_interrupt)
  ----------
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)
  - [UART234_TXE_ISR](UART234_TXE_ISR)
  - [UART234_RXF_ISR](UART234_RXF_ISR)

