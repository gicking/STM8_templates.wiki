<!--- ---------------------  --->
<!--- isWhitespace() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Characters](Characters)

# Description

Analyse if a char is a white space, that is space, formfeed ('\f'), newline ('\n'), carriage return ('\r'), 
horizontal tab ('\t'), and vertical tab ('\v')). Returns true if thisChar contains a white space.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

isWhitespace(thisChar)


## Parameters

- input:
  - thisChar: character to test (char)

- output: 
  - none
  
  
## Returns

- true: if thisChar is a white space.
- false: otherwise


## Example Code

The below code reads a char from the terminal and checks for `isWhitespace()`.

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
        if (isWhitespace(UART1_read()))
          printf("isWhitespace(x) = true\n");
        else
          printf("isWhitespace(x) = false\n");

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
  - [isUpperCase()](isUpperCase)

