back to [Command Reference](Command-Reference)

Description how to implement interrupt service routines (ISR), and a list of ISR-related commands. 
Due to differences in compiler and hardware, ISRs are implemented quite differently from the 
[Arduino](https://www.arduino.cc/) platform. However, general functionality is similar.

An ISR is a routine, which is called not by the user program, but is triggered by a peripheral when an event occurs. Events
may be pin state changes, timer updates, data reception via a serial interface, and so on. A good
introduction on ISRs (including common pitfalls) can be found [here](https://www.embedded.com/design/programming-languages-and-tools/4397803/Interrupts-short-and-simple--Part-1---Good-programming-practices) or [here](https://www.tutorialspoint.com/embedded_systems/es_interrupts.htm). Generally ISRs require more care than procedural software, similar to parallel programming,
but they are essential for handling asynchronous events.

Since interrupt sources are STM8 device dependent, please check the datasheet of your respective STM8 device for a list
of available ISRs. In `STM8_templates` an ISR is always implemented as follows:
  1) declare the respective ISR by `#define USE_xxx_ISR` in file `config.h`
  2) implement the respective interrupt handler as `ISR_HANDLER(xxx_ISR, __xxx_VECTOR__)`
  3) configure and enable the respective interrupt, e.g. in `setup()`. 

It generally is a good idea to globally disable all interrupts prior to configuring interrupts, and re-enabling them 
afterwards. Ignoring this can lead to strange effects, which can be difficult to debug.

The below minimalist example counts the number of falling edges on pin PE5. Note that `loop()`here contains
no functionality, all action happens "in the background" in `PORTE_ISR`.
Declaring `PORTE_ISR` is done by `#define USE_PORTE_ISR` in `config.h` (plus mandatory `USE_TIM4_UPD_ISR`). 


<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"

    uint16_t   count=0;
    
    ISR_HANDLER(PORTE_ISR, __PORTE_VECTOR__)
    {
      count++
    }
    
    void setup()
    {
      noInterrupts();
      pinMode(&PORT_E, 5, INPUT_PULLUP_INTERRUPT);
      configExintEdge(&PORT_E, FALLING);
      interrupts(); 
    }

    void loop()
    {
      // dummy
    }

<!--- end indent  --->

For bare-metal programs without Arduino "look & feel", i.e. without `#include "main_general.h"`, no ISR is active by default. Only
ISRs explicitely configured and implemented by the user are active. An minimal example is [General_Examples/Minimal-C](https://github.com/gicking/STM8_templates/tree/master/Projects/General_Examples/Minimal-C).

To minimize memory consumption also for Arduino-like programs, i.e. with `#include "main_general.h"`, only the 1ms 
interrupt (=TIM4_UPD) is active by default. This interrupt is essential for the [time-keeping functions](Time). 
Therefore, **Arduino-like programs programs require `#define USE_TIM4_UPD_ISR` in file `config.h`** (see above point 1).

ISR names and -vectors are defined in file `stm8_interrupt_vector.h`, or see the list below. 
Interrupts are globally enabled and disabled via:
  - [interrupts()](interrupts)
  - [noInterrupts()](noInterrupts)


The naming convention for an interrupt `XYZ` is:
  - handler name: `XYZ_ISR` -> first parameter in `ISR_HANDLER()`
  - ISR number: `__XYZ_VECTOR__` -> second parameter in `ISR_HANDLER()`
  - declaration : `#define USE_XYZ_ISR` in `config.h`


| Interrupt                      | Comment                             |
| ------------------------------ | ----------------------------------- |
| [TLI](TLI_ISR)                 | pin interrupt                       |
| [AWU](AWU_ISR)                 | auto-wake (mandatory for AWU)       |
| CLK                            | clock failure                       |
| [PORTA](PORTx_ISR)             | port A external interrupt           |
| [PORTB](PORTx_ISR)             | port B external interrupt           |
| [PORTC](PORTx_ISR)             | port C external interrupt           |
| [PORTD](PORTx_ISR)             | port D external interrupt           |
| [PORTE](PORTx_ISR)             | port E external interrupt           |
| [PORTF](PORTx_ISR)             | port F externalinterrupt            |
| [UART1_TXE](UART1_TXE_ISR)     | UART1 transmit buffer empty         |
| [UART1_RXF](UART1_RXF_ISR)     | UART1 receive buffer full           |
| [UART234_TXE](UART234_RXF_ISR) | UART2/3/4 transmit buffer empty     |
| [UART234_RXF](UART234_RXF_ISR) | UART2/3/4 receive buffer full       |
| SPI                      | SPI transfer complete               |
| I2C                      | I2C transmit complete               |
| [ADC](ADC_ISR)                 | ADC conversion ready                |
| CAN_RX        | CAN bus data receive                |
| CAN_TX        | CAN bus data send                   |
| TIM1_UPD      | timer 1 update                      |
| TIM1_CAPCOM   | timer 1 capture/compare             |
| TIM2_UPD      | timer 2 update                      |
| TIM2_CAPCOM   | timer 2 capture/compare             |
| TIM3_UPD      | timer 3 update                      |
| TIM3_CAPCOM   | timer 3 capture/compare             |
| [TIM4_UPD](TIM4_UPD_ISR)       | timer 4 update (used for SW clock) |
| TIM5_UPD      | timer 5 update                      |
| TIM5_CAPCOM   | timer 5 capture/compare             |
| TIM6_UPD      | timer 6 update                      |
| FLASH         | flash operation complete            |

