<!--- ---------------------  --->
<!--- Floating Constants     --->
<!--- ---------------------  --->

# Description

Similar to integer constants, floating point constants are used to make code more readable. Floating point constants are swapped at compile time for the value to which the expression evaluates.

**Example Code:** `n = 0.005;  // 0.005 is a floating point constant`


# Notes and Warnings

  - Floating point constants can also be expressed in a variety of scientific notation. 'E' and 'e' are both accepted as valid exponent indicators.
  - `double` is not supported by SDCC or Cosmic compilers. Therefore you have to be wary of increased rounding errors.

| Floating-Point Constant | Evaluates To  | Also Evaluates To |
| ----------------------- | ------------- | ----------------- |
| 10.0                    | 10            |                   |                                                               |
| 2.34E5                  | 2.34 * 10^5   | 234000            |                                                               |
| 67e-12                  | 67.0 * 10^-12 | 0.000000000067    |                                                               |


## See also

  - [integer constants](integer-constants)
  - [predefined constants](predefined-constants)
  
