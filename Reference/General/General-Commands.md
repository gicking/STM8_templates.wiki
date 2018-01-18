List of general commands. These are loosely based on [Arduino](https://www.arduino.cc/) nomenclature. However, note that details may differ for various reasons, e.g. different hardware functionality of STM8 compared to ATMega.

## Digital I/O
- [pinMode()](pinMode)
- [portMode()](portMode)
- [pinSet()](pinSet)
- [portSet()](portSet)
- [pinRead()](pinRead)
- [portRead()](portRead)
- [configExintEdge()](configExintEdge)


## Advanced I/O
- tone()
- noTone()
- pulseIn()
- pulseInLong()
- shiftIn()
- shiftOut()


## Time
- [sw_delay()](sw_delay)
- [sw_delayMicroseconds()](sw_delayMicroseconds)
- [sw_delayNOP()](sw_delayNOP)
- [delay()](delay)
- [delayMicroseconds()](delayMicroseconds)
- [millis()](millis)
- [micros()](micros)
- [flagMilli()](flagMilli)
- [clearFlagMilli()](clearFlagMilli)
- [setTimeout()](setTimeout)
- [checkTimeout()](checkTimeout)
- [startStopwatch()](startStopwatch)
- [getStopwatch()](getStopwatch)
- [startClock()](startClock)
- [stopClock()](stopClock)
- [attachInterruptMillis()](attachInterruptMillis)
- [detachInterruptMillis()](detachInterruptMillis)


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
- [cos()](cos())
- [sin()](sin())
- [tan()](tan())
- [rad2deg()](rad2deg)
- [deg2rad()](deg2rad)

## Characters
- [isAlpha()](isAlpha)
- [isAlphaNumeric()](isAlphaNumeric)
- [isAscii()](isAscii)
- [isControl()](isControl)
- [isDigit()](isDigit)
- [isGraph()](isGraph)
- [isHexadecimalDigit()](isHexadecimalDigit)
- [isLowerCase()](isLowerCase)
- [isPrintable()](isPrintable)
- [isPunct()](isPunct)
- [isSpace()](isSpace)
- [isUpperCase()](isUpperCase)
- [isWhitespace()](isWhitespace)


## Random Numbers
- [randomSeed()](randomSeed)
- [random()](random)
- [randomIn()](randomIn)


## Bits and Bytes
- [bit()](bit)
- [bitClear()](bitClear)
- [bitRead()](bitRead)
- [bitSet()](bitSet)
- [bitToggle()](bitToggle)
- [bitWrite()](bitWrite)
- [highByte()](highByte)
- [lowByte()](lowByte)


## Interrupts
- [interrupts()](interrupts)
- [noInterrupts()](noInterrupts)


## Communication
- serial

