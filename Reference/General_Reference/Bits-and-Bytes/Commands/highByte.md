<!--- ---------------------  --->
<!--- highByte() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Extracts the high-order (leftmost) byte of a word (or the second lowest byte of a larger data type).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

h = highByte(x)


## Parameters

- input: 
  - x: a value of any type

- output: 
  - nothing
  
  
## Returns

- second lowest byte of x


## Example Code: 

    HB = highByte(0x1234);   // =0x12


## See also

  - [bit()](bit)
  - [bitClear()](bitClear)
  - [bitRead()](bitRead)
  - [bitSet()](bitSet)
  - [bitToggle()](bitToggle)
  - [bitWrite()](bitWrite)
  - [lowByte()](lowByte)
  - [concatBytes()](concatBytes)

