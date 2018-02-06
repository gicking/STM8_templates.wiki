<!--- ---------------------  --->
<!--- bitWrite() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Writes a bit of a numeric variable.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

bitWrite(x, n, b)


## Parameters

- input: 
  - x: the numeric variable to which to write
  - n: which bit of the number to write, starting at 0 for the least-significant (rightmost) bit
  - b: the value to write to the bit (false(=0) or true(=1))

- output: 
  - x: modified variable
  
  
## Returns

- Nothing


## Example Code: 

    bitWrite(reg, 7, true);  // sets bit 7 of reg


## See also

  - [bit()](bit)
  - [bitClear()](bitClear)
  - [bitRead()](bitRead)
  - [bitSet()](bitSet)
  - [bitToggle()](bitToggle)
  - [highByte()](highByte)
  - [lowByte()](lowByte)
  - [concatBytes()](concatBytes)

