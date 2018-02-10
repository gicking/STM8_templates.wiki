back to [Command Reference](Command-Reference)

List of commands for Serial (=[UART](https://en.wikipedia.org/wiki/Universal_asynchronous_receiver-transmitter)) communication. Currently only the most common `8N1` byte format is supported (like [Arduino](https://www.arduino.cc/)).

The UART communication is generally used for very simple communication e.g. between microcontroller
and PCs. It is a 2-wire (Rx,Tx), point-to point connection, which relies on accurate clocks on both sides. 

The below commands are not auto-loaded in Arduino-like projects, i.e. which include `main_general.h`. See the respective description on how to include them into your projects.

**Sending and receiving via FIFO in background is planned, but not yet implemented.**

Note: formatted in-/output e.g. via `printf()` and `gets()` and UART is supported by using [putcharAttach()](putcharAttach) and [getcharAttach()](getcharAttach), respectively.
 

**Commands:**

### UART1
  - [UART1_begin()](UART1_begin)
  - [UART1_end()](UART1_end)
  - [UART1_write()](UART1_write)
  - [UART1_writeBytes()](UART1_writeBytes)
  - [UART1_available()](UART1_available)
  - [UART1_read()](UART1_read)
  - [UART1_enable_send_interrupt()](UART1_enable_send_interrupt)
  - [UART1_disable_send_interrupt()](UART1_disable_send_interrupt)
  - [UART1_enable_receive_interrupt()](UART1_enable_receive_interrupt)
  - [UART1_disable_receive_interrupt()](UART1_disable_receive_interrupt)
  ----------
  - [UART1_TXE_ISR](UART1_TXE_ISR)
  - [UART1_RXF_ISR](UART1_RXF_ISR)

