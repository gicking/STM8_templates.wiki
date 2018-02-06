<!--- ---------------------  --->
<!--- isPrintable() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Characters](Characters)

# Description

Analyse if a char is printable (that is any character that produces an output, even a blank space). Returns true if thisChar is printable.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

isPrintable(thisChar)


## Parameters

- input:
  - thisChar: character to test (char)

- output: 
  - none
  
  
## Returns

- true: if thisChar is printable.
- false: otherwise


## Example Code

The below code reads a char from the terminal and checks for `isPrintable()`.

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
        if (isPrintable(UART1_read()))
          printf("isPrintable(x) = true\n");
        else
          printf("isPrintable(x) = false\n");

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
  - [isPunct()](isPunct)
  - [isSpace()](isSpace)
  - [isUpperCase()](isUpperCase)
  - [isWhitespace()](isWhitespace)

