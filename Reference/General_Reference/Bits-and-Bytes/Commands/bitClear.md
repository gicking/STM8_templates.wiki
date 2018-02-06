<!--- ---------------------  --->
<!--- bitClear() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Clears (writes a 0 to) a bit of a numeric variable.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

bitClear(x, n)


## Parameters

- input: 
  - x: the numeric variable whose bit to clear
  - n: which bit to clear, starting at 0 for the least-significant (rightmost) bit

- output: 
  - x: modified variable
  
  
## Returns

- Nothing


## Example Code: 

    bitClear(reg, 2);  // clear bit 2 of reg


## See also

  - [bit()](bit)
  - [bitRead()](bitRead)
  - [bitSet()](bitSet)
  - [bitToggle()](bitToggle)
  - [bitWrite()](bitWrite)
  - [highByte()](highByte)
  - [lowByte()](lowByte)
  - [concatBytes()](concatBytes)

