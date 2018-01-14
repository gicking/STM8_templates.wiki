List of general commands. These are loosely based on [Arduino](https://www.arduino.cc/) nomenclature. However, note that details may differ for various reasons, e.g. hardware functionality.

## Digital I/O
- [pinMode()](pinMode)
- [portMode()](portMode)
- [pinSet()](pinSet)
- [portSet()](portSet)
- [pinRead()](pinRead)
- [portRead()](portRead)
- [configExintEdge()](configExintEdge)


## Analog I/O
- analogRead()


## Advanced I/O
- tone()
- noTone()
- pulseIn()
- pulseInLong()
- shiftIn()
- shiftOut()
- pwm


## Time
- sw_delay()
- sw_delayMicroseconds()
- sw_delayNOP()
- delay()
- delayMicroseconds()
- millis()
- micros()
- flagMilli()
- clearFlagMilli()
- setTimeout()
- checkTimeout()
- stopClock()
- startClock()
- attachInterruptMillis()
- detachInterruptMillis()


## Timer 3
#### Time
  - highRez_delay()
  - highRez_delayMicroseconds()
  - highRez_delayNanoseconds()
#### PWM Generation
- TIM3_setFrequency
- TIM3_setDutyCycle
- TIM3_setDutyCycleAll
#### Interrupts
- TIM3_enable_UPD_interrupt()
- TIM3_disable_UPD_interrupt()
- TIM3_enable_CAPCOM_interrupt()
- TIM3_disable_CAPCOM_interrupt()


## General Math
- [abs()](abs)
- [constrain()](constrain)
- [map()](map)
- [scale()](scale)
- [max()](max)
- [min()](min)
- [pow()](pow)
- [sq()](sq)
- [sqrt()](sqrt)


## Trigonometry
- cos()
- sin()
- tan()


## Characters
- isAlpha()
- isAlphaNumeric()
- isAscii()
- isControl()
- isDigit()
- isGraph()
- isHexadecimalDigit()
- isLowerCase()
- isPrintable()
- isPunct()
- isSpace()
- isUpperCase()
- isWhitespace()


## Random Numbers
- [randomSeed()](randomSeed)
- [random()](random)
- [randomIn()](randomIn)


## Bits and Bytes
- bit()
- bitClear()
- bitRead()
- bitSet()
- bitWrite()
- highByte()
- lowByte()


## Interrupts
- interrupts()
- noInterrupts()


## Communication
- serial

