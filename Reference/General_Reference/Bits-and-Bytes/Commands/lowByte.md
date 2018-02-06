<!--- ---------------------  --->
<!--- lowByte() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Extracts the low-order (rightmost) byte of a variable (e.g. a word).


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

l = lowByte(x)


## Parameters

- input: 
  - x: a value of any type

- output: 
  - nothing
  
  
## Returns

- lowest byte of x


## Example Code: 

    LB = lowByte(0x1234);   // =0x34


## See also

  - [bit()](bit)
  - [bitClear()](bitClear)
  - [bitRead()](bitRead)
  - [bitSet()](bitSet)
  - [bitToggle()](bitToggle)
  - [bitWrite()](bitWrite)
  - [highByte()](highByte)
  - [concatBytes()](concatBytes)

