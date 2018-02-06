<!--- ---------------------  --->
<!--- concatBytes() description  --->
<!--- ---------------------  --->

back to [Command Reference](Command-Reference) / [Bits-and-Bytes](Bits-and-Bytes)

# Description

Concat two byte variables to a 16bit word variable. 


## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

w = concatBytes(hb,lb)


## Parameters

- input: 
  - hb: high byte -> [15;8] (char) 
  - lb: low byte -> [7;0] (char) 

- output: 
  - nothing
  
  
## Returns

- concatenated variable (word)


## Example Code: 

    w = concatBytes(0x34,0x12);   // =0x1234


## See also

  - [bit()](bit)
  - [bitClear()](bitClear)
  - [bitRead()](bitRead)
  - [bitSet()](bitSet)
  - [bitToggle()](bitToggle)
  - [bitWrite()](bitWrite)
  - [lowByte()](lowByte)
  - [highByte()](highByte)

