<!--- ---------------------  --->
<!--- bitToggle() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Toggle bit state of a numeric variable.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

bitToggle(x, n)


## Parameters

- input: 
  - x: the numeric variable whose bit to toggle
  - n: which bit to toggle, starting at 0 for the least-significant (rightmost) bit

- output: 
  - x: modified variable
  
  
## Returns

- Nothing


## Example Code: 

    bitToggle(reg, 1);  // toggles bit 1 of reg


## See also

  - [bit()](bit)
  - [bitClear()](bitClear)
  - [bitRead()](bitRead)
  - [bitSet()](bitSet)
  - [bitWrite()](bitWrite)
  - [highByte()](highByte)
  - [lowByte()](lowByte)
  - [concatBytes()](concatBytes)

