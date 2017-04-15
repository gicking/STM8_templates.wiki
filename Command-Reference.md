<<<<<<< HEAD
# Command Reference

The STM8 Templates are based on C as implemented by [SDCC](http://sdcc.sourceforge.net/) and [Cosmic](http://www.cosmic-software.com/) compilers. For standard C commands, functions, operators etc. see the respective compiler manual or search the internet. Here we only describe the specific extensions.

## Constants

| name                            | description                                        |
| ------------------------------- | -------------------------------------------------- |
| HIGH / LOW                      | constants for 1 / 0, e.g. for 'pinSet()'           |
| true / false                    | constants for 1 / 0, e.g. for 'if'                 |
| B00000000 – B11111111           | Binary number literals             |
|                   |              |
|                   |              |


| Name                         | Module          | #define in “config.h“     | Description                                                               |
|------------------------------|-----------------|---------------------------|---------------------------------------------------------------------------|
| setup()                      | main_general.h  |                           | user initialization routine. Called once after start of program           |
| loop()                       | main_general.h	 |                           | user loop routine. Called continuously                                    |

HIGH / LOW	"misc.h
(auto loaded)"		constants for 1 / 0, e.g. for pinSet()
true / false 	"misc.h
(auto loaded)"		constants for 1 / 0, e.g. for if
boolean	"misc.h
(auto loaded)"		Boolean variable. Same as uint8_t
string	"misc.h
(auto loaded)"		Character array. Same as char*
char(d)	"misc.h
(auto loaded)"		Converts a value to the char data type. Same as ((char) d)
byte(d)	"misc.h
(auto loaded)"		Converts a value to the byte data type. Same as ((uint8_t) a)
int()	"misc.h
(auto loaded)"		Converts a value to the int data type. 
word(a)	"misc.h
(auto loaded)"		Convert a value to the word data type.
wordConcat(hb,lb)	"misc.h
(auto loaded)"		Convert a word from two bytes.
long(c) 	"misc.h
(auto loaded)"		Converts a value to the long data type. 
float(d)	"misc.h
(auto loaded)"		Converts a value to the float data type. 
min(a,b)	"misc.h
(auto loaded)"		minimum of 2 numbers; do not use as function argument
max(a,b)	"misc.h
(auto loaded)"		maximum of 2 numbers; do not use as function argument
abs(a)	"misc.h
(auto loaded)"		absolute value of a number; do not use as function argument
constrain(x, low, high)	"misc.h
(auto loaded)"		clip value to range [low;high]; do not use as function argument
map(x,inMin,inMax,outMin,outMax)	"misc.h
(auto loaded)"		re-map a number from one range to another
pow(x,y)	"misc.h
(auto loaded)"		Calculates the value of a number raised to a power. 
sqrt(x)	"misc.h
(auto loaded)"		Calculates the square root of a number. 
sin(a)	"misc.h
(auto loaded)"		Calculates the sine of an angle (in radians). The result is in [-1;1]. 
cos(a)	"misc.h
(auto loaded)"		Calculates the cosine of an angle (in radians). The result is in [-1;1]. 
tan(a)	"misc.h
(auto loaded)"		Calculates the tangent of an angle (in radians). The result is in [-inf;inf]
isAlphaNumeric(a) 	"misc.h
(auto loaded)"		Analyse if a char is alphanumeric. 
isAlpha(a) 	"misc.h
(auto loaded)"		Analyse if a char is is alpha. 
isAscii(a) 	"misc.h
(auto loaded)"		Analyse if a char is ASCII. 
isWhitespace(a) 	"misc.h
(auto loaded)"		Analyse if a char is a white space. 
isControl(a) 	"misc.h
(auto loaded)"		Analyse if a char is a control character. 
isDigit(a) 	"misc.h
(auto loaded)"		Analyse if a char is a digit. 
isGraph(a) 	"misc.h
(auto loaded)"		Analyse if a char is a printable character. 
isLowerCase(a) 	"misc.h
(auto loaded)"		Analyse if a char is a lower case character. 
isPrintable(a) 	"misc.h
(auto loaded)"		Analyse if a char is a printable character. 
isPunct(a) 	"misc.h
(auto loaded)"		Analyse if a char is punctuation character. 
isSpace(a) 	"misc.h
(auto loaded)"		Analyse if a char is a space character. 
isUpperCase(a) 	"misc.h
(auto loaded)"		Analyse if a char is a upper case character. 
isHexadecimalDigit(a) 	"misc.h
(auto loaded)"		Analyse if a char is a valid hexadecimal digit. 
randomSeed(d)	"misc.h
(auto loaded)"		seed the random number generator used by the random()
random()	"misc.h
(auto loaded)"		generate a pseudo random number within [0;INT16_MAX]
lowByte(x)	"misc.h
(auto loaded)"		Extracts the low-order (rightmost) byte of a variable (e.g. a word)
highByte	"misc.h
(auto loaded)"		Extracts the high-order (leftmost) byte of a word (or the second lowest byte of a larger data type). 
bitRead(byte, bit)	"misc.h
(auto loaded)"		read single bit position in byte
bitWrite(byte, bit, value)	"misc.h
(auto loaded)"		set single bit value in byte to value
bitSet(byte, bit)	"misc.h
(auto loaded)"		set single bit in data to '1'
bitClear(byte, bit)	"misc.h
(auto loaded)"		clear single bit in data to '0'
bitToggle(byte, bit)	"misc.h
(auto loaded)"		toggle single bit state in byte
bit(n)	"misc.h
(auto loaded)"		calculate bit value of bit n
interrupts()	"misc.h
(auto loaded)"		Globally enable interrupts
noInterrupts() 	"misc.h
(auto loaded)"		Globally disable interrupts
round(x)	"misc.h
(auto loaded)"		round x to the nearest integer
ceil(x)	"misc.h
(auto loaded)"		round x upwards to the nearest integer
floor(x)	"misc.h
(auto loaded)"		round x downwards to the nearest integer
toASCII(c) 	"misc.h
(auto loaded)"		return lower 7 bits of 1B argument (ASCII range)
toUpperCase(c) 	"misc.h
(auto loaded)"		converts an alpha to upper case letter
toLowerCase(c) 	"misc.h
(auto loaded)"		converts an alpha to lower case letter
log2(d)	"misc.h
(auto loaded)"		Integer calculation of (rough) log2(x), i.e. determine binary power to reach number
floatToString(buf, value, digits)	"misc.h
(auto loaded)"	USE_FTOA	"convert float to string for printing floats. No scientific notation.
Is rather large → only include if required"
B00000000 … B11111111	"binary.h
(auto loaded)"	none	binary literals
pinMode(port, pin, mode)	"gpio
(auto loaded)"		"Set pin direction and optional features. Pin modes are 
INPUT,  INPUT_INTERRUPT, INPUT_PULLUP, INPUT_PULLUP_INTERRUPT
OUTPUT, OUTPUT_OPENDRAIN"
pinSet(port, pin)	"gpio
(auto loaded)"		Set pin state
pinRead(port, pin)	"gpio
(auto loaded)"		Read pin state
portSet(port)	"gpio
(auto loaded)"		Set port state (8 pins)
portRead(port)	"gpio
(auto loaded)"		Read port state (8 pins)
attachInterruptPort(portAddr, fctName, edge)	"gpio
(auto loaded)"	USE_PORT_ISR	"Attach user routine to port interrupt (=EXINTx). 
Edges are LOW, CHANGE, RISING, FALLING, PREV_SETTING
Enable pin interrupt via pinMode()"
detachInterruptPort(portAddr)	"gpio
(auto loaded)"	USE_PORT_ISR	"Detach user routine from port interrupt (=EXINTx).
Disable pin interrupt via pinMode()"
attachInterruptPin(fctName, edge)	"gpio
(auto loaded)"	USE_TLI_ISR	"Attach user routine to pin D7 interrupt (=TLI). 
Edges are LOW, CHANGE, RISING, FALLING, PREV_SETTING
Enable pin interrupt via pinMode()"
detachInterruptPin()	"gpio
(auto loaded)"	USE_TLI_ISR	"Detach user routine from pin D7 interrupt (=TLI).
Disable pin interrupt via pinMode()"
sw_delay(uint32_t N)	"sw_delay
(auto loaded)"		"Delay code for approximately N milliseconds without timer. Timing depends on interrupt load (inline blocking)
For compiler / optimization dependent latency see sw_delay.h"
sw_delayMicroseconds(uint16_t N)	"sw_delay
(auto loaded)"		"Delay code for approximately N microseconds without timer. Timing depends on interrupt load (inline blocking)
For compiler / optimization dependent latency see sw_delay.h"
sw_delayNOP(uint8_t N)	"sw_delay
(auto loaded)"		"Delay code for Nx NOP() (inline blocking)
For compiler / optimization dependent latency see sw_delay.h"
ASM(mnem)	"stm8as
(auto loaded)"		Inline STM8 assembler
NOP	"stm8as
(auto loaded)"		NOP operation (1 CPU cycle)
WAIT_FOR_INTERRUPT	"stm8as
(auto loaded)"		Halt core with clock running. Resume execution, e.g. by timer interrupt
ENTER_HALT	"stm8as
(auto loaded)"		Halt core and clock. Resume execution e.g. by auto-wakeup, see “awu“
uint32_t millis()	"timer4
(auto loaded)"		Milliseconds since start of program
uint32_t micros()	"timer4
(auto loaded)"		Microseconds since start of program with 4µs resolution
flagMilli()	"timer4
(auto loaded)"		Check if 1ms has passed. Reset by clearFlagMilli()
clearFlagMilli()	"timer4
(auto loaded)"		Reset flagMilli() flag for 1ms
resetTime()	"timer4
(auto loaded)"		Reset millis and micros to 0 
attachInterruptMillis(fct)	"timer4
(auto loaded)"	USE_MILLI_ISR	Attach user routine to 1ms interrupt (=TIM4UPD)
detachInterruptMillis()	"timer4
(auto loaded)"	USE_MILLI_ISR	Detach user routine from 1ms interrupt (=TIM4UPD)
UART1_begin(baudrate)	uart1_blocking		initialize UART1 baudrate and enable sender & receiver
UART1_end()	uart1_blocking		disable sender & receiver
UART1_listen()	uart1_blocking		enable sender & receiver. Retain previous settings
UART1_write(data)	uart1_blocking		send 1 byte via UART1
UART1_writeBytes(num, buf);	uart1_blocking		send N bytes via UART1
UART1_available()	uart1_blocking		check  if byte received via UART1
UART1_read()	uart1_blocking		read byte from UART1 receive buffer. Non-blocking
putcharAttach(fct)	putchar		"set send routine (1B) for stdio putchar / printf; 
For printing floats, use below float2str() helper routine"
putcharDetach()	putchar		detach send routine from stdio putchar / printf

=======
to do
>>>>>>> 2e3479cff1d22eded1d4abbb9ed6dcd2021ebef3
