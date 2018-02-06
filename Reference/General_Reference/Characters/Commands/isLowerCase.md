<!--- ---------------------  --->
<!--- isLowerCase() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Characters](Characters)

# Description

Analyse if a char is lower case (that is a letter in lower case). Returns true if thisChar contains a letter in lower case.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

isLowerCase(thisChar)


## Parameters

- input:
  - thisChar: character to test (char)

- output: 
  - none
  
  
## Returns

- true: if thisChar is lower case.
- false: otherwise


## Example Code

The below code reads a char from the terminal and checks for `isLowerCase()`.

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
        if (isLowerCase(UART1_read()))
          printf("isLowerCase(x) = true\n");
        else
          printf("isLowerCase(x) = false\n");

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
  - [isPrintable()](isPrintable)
  - [isPunct()](isPunct)
  - [isSpace()](isSpace)
  - [isUpperCase()](isUpperCase)
  - [isWhitespace()](isWhitespace)

