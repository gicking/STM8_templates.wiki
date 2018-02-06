<!--- ---------------------  --->
<!--- bitRead() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Reads a bit of a number.


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

bitRead(x, n)


## Parameters

- input: 
  - x: the number from which to read
  - n: which bit to read, starting at 0 for the least-significant (rightmost) bit

- output: 
  - nothing
  
  
## Returns

- the value of the bit (0 or 1).


## Example Code: 

    a = bitRead(reg, 6);  // read bit 6 of reg


## See also

  - [bit()](bit)
  - [bitClear()](bitClear)
  - [bitSet()](bitSet)
  - [bitToggle()](bitToggle)
  - [bitWrite()](bitWrite)
  - [highByte()](highByte)
  - [lowByte()](lowByte)
  - [concatBytes()](concatBytes)

