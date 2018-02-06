<!--- ---------------------  --->
<!--- isUpperCase() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Characters](Characters)

# Description

Analyse if a char is upper case (that is a letter in upper case). Returns true if thisChar is upper case.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

isUpperCase(thisChar)


## Parameters

- input:
  - thisChar: character to test (char)

- output: 
  - none
  
  
## Returns

- true: if thisChar is upper case.
- false: otherwise


## Example Code

The below code reads a char from the terminal and checks for `isUpperCase()`.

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
        if (isUpperCase(UART1_read()))
          printf("isUpperCase(x) = true\n");
        else
          printf("isUpperCase(x) = false\n");

    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## See also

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
  - [isWhitespace()](isWhitespace)

