<!--- ---------------------  --->
<!--- isControl() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Characters](Characters)

# Description

Analyse if a char is a control character. Returns true if thisChar is a control character.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

isControl(thisChar)


## Parameters

- input:
  - thisChar: character to test (char)

- output: 
  - none
  
  
## Returns

- true: if thisChar is a control character.
- false: otherwise


## Example Code

The below code reads a char from the terminal and checks for `isControl()`.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"
    #include "uart1_blocking.h"
    #include "putchar.h"
    
    void setup() {

      // init UART, printf() and gets()
      UART1_begin(115200);
      putcharAttach(UART1_write);
    
    } // setup

    void loop() {

      if (UART1_available())
        if (isControl(UART1_read()))
          printf("isControl(x) = true\n");
        else
          printf("isControl(x) = false\n");

    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

  - [isAlpha()](isAlpha)
  - [isAlphaNumeric()](isAlphaNumeric)
  - [isAscii()](isAscii)
  - [isDigit()](isDigit)
  - [isGraph()](isGraph)
  - [isHexadecimalDigit()](isHexadecimalDigit)
  - [isLowerCase()](isLowerCase)
  - [isPrintable()](isPrintable)
  - [isPunct()](isPunct)
  - [isSpace()](isSpace)
  - [isUpperCase()](isUpperCase)
  - [isWhitespace()](isWhitespace)

