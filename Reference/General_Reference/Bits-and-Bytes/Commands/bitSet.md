<!--- ---------------------  --->
<!--- bitSet() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Sets (writes a 1 to) a bit of a numeric variable.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

bitSet(x, n)


## Parameters

- input: 
  - x: the numeric variable whose bit to set
  - n: which bit to set, starting at 0 for the least-significant (rightmost) bit

- output: 
  - x: modified variable
  
  
## Returns

- Nothing


## Example Code: 

    bitSet(reg, 2);  // set bit 2 of reg


## See also

  - [bit()](bit)
  - [bitClear()](bitClear)
  - [bitRead()](bitRead)
  - [bitToggle()](bitToggle)
  - [bitWrite()](bitWrite)
  - [highByte()](highByte)
  - [lowByte()](lowByte)
  - [concatBytes()](concatBytes)

