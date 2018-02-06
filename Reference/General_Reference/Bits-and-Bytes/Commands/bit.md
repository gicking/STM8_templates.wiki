<!--- ---------------------  --->
<!--- bit() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Computes the value of the specified bit (bit 0 is 1, bit 1 is 2, bit 2 is 4, etc.).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

bit(n)


## Parameters

- input: 
  - n: the bit whose value to compute

- output: 
  - none
  
  
## Returns

- The value of the bit.


## Example Code: 

    reg |= bit(3);  // set bit 3 of reg


## See also

  - [bitClear()](bitClear)
  - [bitRead()](bitRead)
  - [bitSet()](bitSet)
  - [bitToggle()](bitToggle)
  - [bitWrite()](bitWrite)
  - [highByte()](highByte)
  - [lowByte()](lowByte)
  - [concatBytes()](concatBytes)

